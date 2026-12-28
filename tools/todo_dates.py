#!/usr/bin/env python3
"""Flag owner to-do dates that have passed or are coming up soon.

Read only: it reads decisions/owner-todo.md and changes nothing.

    python3 tools/todo_dates.py                    # today's US Central date, 3-day window
    python3 tools/todo_dates.py --days 5           # wider window
    python3 tools/todo_dates.py --today 2026-12-27 # pretend it is another day (for testing)
    python3 tools/todo_dates.py --json             # one line of JSON for other scripts

It finds dates written like "Dec 20", "Sunday Dec 20", "Dec 14 to 20" and
"Dec 28 to Jan 2" in every section except "## Done", and works out the year
from today (a date more than 6 months back is read as next year). Lines that
say "on or after" / "after" are opening dates (the step may start), the rest
are treated as deadlines or due dates.

Each date gets one of:
  PASSED     the date (or the end of a range) is before today
  ENDS TONIGHT  today is the last day of a range ("Dec 21 to 27") or of a
             "by"/"until" date: tonight's 9:17 pm run is the last look, so
             treat it as expired and put the Boss item on the belt tonight
  TODAY      it is today, or today falls inside a range
  SOON       it is 1 to --days days away
Dates further out are listed only with --all.

Exit code: 0 nothing flagged, 1 something is SOON, TODAY or ENDS TONIGHT,
2 something PASSED.
What to do with the result (for example "a publish date passed: put an item on
the belt for the Boss") is up to the Analyst; this script never adds items.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_FILE = os.path.join(ROOT, "decisions", "owner-todo.md")

MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
MON = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?"
# "Dec 20", "Dec 14 to 20", "Dec 28 to Jan 2", "Dec 14-20"
DATE_RE = re.compile(
    r"\b" + MON + r"\s+(\d{1,2})\b"
    r"(?:\s*(?:to|-|–|through)\s*(?:" + MON + r"\s+)?(\d{1,2})\b)?")
OPENS_RE = re.compile(r"\b(on or after|after|from)\s*$", re.I)
# "by Dec 20", "by Sunday Dec 20", "until Jan 17": the date is a last day
BY_RE = re.compile(r"\b(by|until|no later than)\s+(?:(?:mon|tue|wed|thu|fri|sat|sun)[a-z]*,?\s+)?$", re.I)


def central_today():
    if ZoneInfo is not None:
        try:
            return dt.datetime.now(ZoneInfo("America/Chicago")).date()
        except Exception:
            pass
    # Fallback: UTC minus 6 hours (Central Standard Time)
    return (dt.datetime.utcnow() - dt.timedelta(hours=6)).date()


def pick_year(month, day, today):
    """Choose the year that puts the date closest to today (within about 6 months)."""
    best = None
    for year in (today.year - 1, today.year, today.year + 1):
        try:
            d = dt.date(year, month, day)
        except ValueError:
            continue
        if best is None or abs((d - today).days) < abs((best - today).days):
            best = d
    return best


def strip_md(text):
    return re.sub(r"[*`_]", "", text).strip()


def find_dates(path, today):
    found = []
    section = ""
    with open(path, encoding="utf-8") as fh:
        for lineno, raw in enumerate(fh, 1):
            line = raw.rstrip("\n")
            if line.startswith("#"):
                section = line.lstrip("#").strip()
                continue
            if section.lower() == "done" or line.lower().startswith("last updated"):
                continue
            plain = strip_md(line)
            for m in DATE_RE.finditer(plain):
                mon1, day1, mon2, day2 = m.group(1), int(m.group(2)), m.group(3), m.group(4)
                start = pick_year(MONTHS[mon1[:3].lower()], day1, today)
                if start is None:
                    continue
                end = start
                if day2:
                    month2 = MONTHS[(mon2 or mon1)[:3].lower()]
                    end = pick_year(month2, int(day2), start)
                    if end is None or end < start:
                        end = start
                kind = "opens" if OPENS_RE.search(plain[:m.start()]) else "due"
                found.append({
                    "line": lineno,
                    "section": section,
                    "text": m.group(0),
                    "start": start.isoformat(),
                    "end": end.isoformat(),
                    "kind": kind,
                    "by": bool(BY_RE.search(plain[:m.start()])),
                    "context": plain[:140],
                })
    return found


def classify(item, today, days):
    start = dt.date.fromisoformat(item["start"])
    end = dt.date.fromisoformat(item["end"])
    if end < today:
        return "PASSED", (today - end).days
    if today == end and (start != end or item.get("by")):
        return "ENDS TONIGHT", 0
    if start <= today <= end:
        return "TODAY", 0
    away = (start - today).days
    if away <= days:
        return "SOON", away
    return "LATER", away


def main():
    ap = argparse.ArgumentParser(description="Flag owner to-do dates (read only).")
    ap.add_argument("--file", default=DEFAULT_FILE)
    ap.add_argument("--today", help="YYYY-MM-DD (default: today's US Central date)")
    ap.add_argument("--days", type=int, default=3, help="how many days ahead counts as soon (default 3)")
    ap.add_argument("--all", action="store_true", help="also list dates further out")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    today = dt.date.fromisoformat(args.today) if args.today else central_today()
    items = find_dates(args.file, today)
    for it in items:
        it["status"], it["days"] = classify(it, today, args.days)

    shown = [it for it in items if args.all or it["status"] != "LATER"]
    order = {"PASSED": 0, "ENDS TONIGHT": 1, "TODAY": 2, "SOON": 3, "LATER": 4}
    shown.sort(key=lambda it: (order[it["status"]], it["start"], it["line"]))

    if args.json:
        print(json.dumps({"today": today.isoformat(), "days": args.days, "dates": shown}))
    else:
        print(f"Owner to-do dates, today {today.isoformat()} (US Central), window {args.days} days. Read only.")
        if not shown:
            print("Nothing passed or coming up.")
        for it in shown:
            if it["status"] == "PASSED" and it["kind"] == "opens":
                when = f"open for {it['days']} day(s), step not done yet?"
            elif it["status"] == "PASSED":
                when = f"passed {it['days']} day(s) ago"
            elif it["status"] == "ENDS TONIGHT":
                when = "last night tonight, treat as expired"
            elif it["status"] == "TODAY":
                when = "today" if it["start"] == it["end"] else "running now"
            else:
                when = f"in {it['days']} day(s)"
            label = "opens" if it["kind"] == "opens" else "due"
            print(f"{it['status']:<12} {it['text']:<16} {label}, {when}  (line {it['line']}, {it['section']})")
            print(f"             {it['context']}")

    statuses = {it["status"] for it in items}
    if "PASSED" in statuses:
        return 2
    if statuses & {"ENDS TONIGHT", "TODAY", "SOON"}:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
