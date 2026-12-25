#!/usr/bin/env python3
"""Count the station map's COUNTS numbers from the repository.

Read only by default: prints each number, how it was counted, and (if the
station page is found) the number the page shows now, marking differences.

    python3 tools/station_counts.py                     # print the numbers
    python3 tools/station_counts.py --json              # one line of JSON
    python3 tools/station_counts.py --write FILE.html   # update only the COUNTS line in FILE
    python3 tools/station_counts.py --check             # what on the page is out of date (exit 1 if any)

--write changes nothing but the numbers inside `const COUNTS = { ... };`.
Keys this script can't count are left as they are. It never publishes the page;
republishing the station is a separate step.

How each number is counted:
  conveyor     files in conveyor/items/ whose `status:` is open or in-progress
  lessons      lines starting with "- " in conveyor/lessons.md
  reports      dated .md reports in research/scout/ and research/prospecting/
  approved     sum of the "Judges: X approved, Y denied" first lines of those reports
  denied       (same lines)
  prospects    ideas judged in research/prospecting/ (approved + denied there)
  drafts       .png files in art/drafts/
  finals       .png files in art/final/
  mediaDrafts  files under media/drafts/ (all subfolders, not .gitkeep/README)
  mediaFinals  files under media/final/ (same rule)

--check (read only) also looks past the numbers and lists what needs a hand
update before republishing:
  - COUNTS numbers that differ from the repository
  - the TODO box, if its "updated" date is older than the "Last updated" date
    in decisions/owner-todo.md
  - room reports (REPORTS) whose "updated" date is older than that room's
    newest dated file (Boss decisions, Problem Solver reports, Scout and
    Prospector reports, finance files, Market Watcher reports)
  - "N shared lessons" in any room report, if N isn't the lessons count
Exit code 0 = all current, 1 = something to update. Dates are US Central;
`--today YYYY-MM-DD` pretends a different day (for testing).
"""
import argparse
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

try:
    from zoneinfo import ZoneInfo
except ImportError:  # very old Python
    ZoneInfo = None

ROOT = Path(__file__).resolve().parent.parent
COUNTS_RE = re.compile(r"const COUNTS\s*=\s*\{([^}]*)\}\s*;")
JUDGES_RE = re.compile(r"Judges:\s*(\d+)\s+approved,\s*(\d+)\s+denied", re.I)
DATED_MD = re.compile(r"^\d{4}-\d{2}-\d{2}-.*\.md$")
SKIP = {".gitkeep", "README.md"}


def conveyor_open(root):
    n = 0
    for f in sorted((root / "conveyor" / "items").glob("*.md")):
        for line in f.read_text(encoding="utf-8").splitlines()[:15]:
            m = re.match(r"status:\s*(\S+)", line.strip())
            if m:
                if m.group(1).lower() in ("open", "in-progress"):
                    n += 1
                break
    return n


def lessons(root):
    p = root / "conveyor" / "lessons.md"
    return sum(1 for l in p.read_text(encoding="utf-8").splitlines() if l.startswith("- "))


def judges(folder):
    reports, approved, denied = 0, 0, 0
    if not folder.is_dir():
        return reports, approved, denied
    for f in sorted(folder.iterdir()):
        if not (f.is_file() and DATED_MD.match(f.name)):
            continue
        reports += 1
        head = "\n".join(f.read_text(encoding="utf-8").splitlines()[:5])
        m = JUDGES_RE.search(head)
        if m:
            approved += int(m.group(1))
            denied += int(m.group(2))
    return reports, approved, denied


def files(folder, pattern="**/*"):
    if not folder.is_dir():
        return 0
    return sum(1 for f in folder.glob(pattern) if f.is_file() and f.name not in SKIP)


def count(root=ROOT):
    sr, sa, sd = judges(root / "research" / "scout")
    pr, pa, pd = judges(root / "research" / "prospecting")
    return {
        "conveyor": conveyor_open(root),
        "lessons": lessons(root),
        "reports": sr + pr,
        "approved": sa + pa,
        "denied": sd + pd,
        "prospects": pa + pd,
        "drafts": files(root / "art" / "drafts", "*.png"),
        "finals": files(root / "art" / "final", "*.png"),
        "mediaDrafts": files(root / "media" / "drafts"),
        "mediaFinals": files(root / "media" / "final"),
    }


def read_page_counts(text):
    m = COUNTS_RE.search(text)
    if not m:
        return None, None
    pairs = re.findall(r"(\w+)\s*:\s*(-?\d+)", m.group(1))
    return m, {k: int(v) for k, v in pairs}


def write(path, new):
    text = path.read_text(encoding="utf-8")
    m, old = read_page_counts(text)
    if m is None:
        sys.exit(f"No 'const COUNTS = {{ ... }};' line found in {path}")
    merged = dict(old)
    merged.update(new)
    # keep the page's key order, add any new keys at the end
    keys = list(old) + [k for k in new if k not in old]
    line = "const COUNTS = { " + ", ".join(f"{k}: {merged[k]}" for k in keys) + " };"
    path.write_text(text[: m.start()] + line + text[m.end():], encoding="utf-8")
    return old, merged


MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
FILE_DATE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})-")
# room id on the page -> (folder, file-name ending) pairs whose newest dated file
# means the room's manager has news to report
ROOM_SOURCES = {
    "core": [("decisions", "-boss-decision.md")],
    "fixit": [("decisions", "-problem-solver.md")],
    "research": [("research/scout", ".md")],
    "prospecting": [("research/prospecting", ".md")],
    "observatory": [("finance", ".md")],
    "vault": [("investing/daily", "-report.md"), ("investing/weekly", "-week-ahead.md")],
}


def central_today():
    if ZoneInfo is not None:
        return datetime.now(ZoneInfo("America/Chicago")).date()
    return date.today()


def parse_short_date(text, today):
    """'Dec 21, 9:30 pm' or '23 Dec 2026' -> date (no year: the year nearest today)."""
    m = re.search(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", text)
    if m and m.group(2).lower() in MONTHS:
        return date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))
    m = re.search(r"([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2})(?:,?\s+(\d{4}))?", text)
    if not m or m.group(1).lower() not in MONTHS:
        return None
    mon, day = MONTHS[m.group(1).lower()], int(m.group(2))
    if m.group(3):
        return date(int(m.group(3)), mon, day)
    # the year that puts the date closest to today (so "Dec 30" read on Jan 2 is last year)
    return min((date(y, mon, day) for y in (today.year - 1, today.year, today.year + 1)),
               key=lambda d: abs((d - today).days))


def newest_file_date(root, sources, today):
    best = None
    for folder, ending in sources:
        f = root / folder
        if not f.is_dir():
            continue
        for p in f.iterdir():
            m = FILE_DATE.match(p.name)
            if p.is_file() and m and p.name.endswith(ending):
                d = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
                if d <= today and (best is None or d > best[0]):
                    best = (d, f"{folder}/{p.name}")
    return best


def read_reports(text):
    """room id -> (updated text, whole line) from the page's REPORTS block."""
    m = re.search(r"const REPORTS\s*=\s*\{(.*?)\n\};", text, re.S)
    out = {}
    if not m:
        return out
    for line in m.group(1).splitlines():
        r = re.match(r"\s*(\w+)\s*:\s*\{.*updated:\s*\"([^\"]*)\"", line)
        if r:
            out[r.group(1)] = (r.group(2), line)
    return out


def check(page_text, root=ROOT, today=None):
    """List of plain-words problems with the page (empty list = all current)."""
    today = today or central_today()
    problems = []
    new = count(root)
    shown = read_page_counts(page_text)[1] or {}
    for k, v in new.items():
        if k in shown and shown[k] != v:
            problems.append(f"COUNTS {k}: page shows {shown[k]}, repository has {v} (fix with --write)")

    todo_page = re.search(r"const TODO\s*=\s*\{\s*updated:\s*\"([^\"]*)\"", page_text)
    todo_file = root / "decisions" / "owner-todo.md"
    if todo_page and todo_file.is_file():
        fm = re.search(r"Last updated:\s*(\d{4})-(\d{2})-(\d{2})", todo_file.read_text(encoding="utf-8"))
        pd = parse_short_date(todo_page.group(1), today)
        if fm and pd:
            fd = date(int(fm.group(1)), int(fm.group(2)), int(fm.group(3)))
            if pd < fd:
                problems.append(f"TODO box: updated {pd}, but owner-todo.md was updated {fd}; copy the top 3 again")

    reports = read_reports(page_text)
    for room, sources in ROOM_SOURCES.items():
        if room not in reports:
            continue
        upd_text, _ = reports[room]
        rd = parse_short_date(upd_text, today)
        newest = newest_file_date(root, sources, today)
        if rd and newest and newest[0] > rd:
            problems.append(f"REPORTS {room}: updated {rd}, but {newest[1]} is newer; rewrite this room's report")

    n_lessons = new["lessons"]
    for room, (_, line) in reports.items():
        for n in re.findall(r"(\d+) shared lessons", line):
            if int(n) != n_lessons:
                problems.append(f"REPORTS {room}: says {n} shared lessons, lessons.md has {n_lessons}")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--write", metavar="FILE", help="update only the COUNTS line in this HTML file")
    ap.add_argument("--json", action="store_true", help="print one line of JSON")
    ap.add_argument("--page", default=str(ROOT / "station" / "index.html"),
                    help="page to compare against when printing (default station/index.html)")
    ap.add_argument("--check", action="store_true",
                    help="list what on the page is out of date (read only; exit 1 if anything is)")
    ap.add_argument("--today", metavar="YYYY-MM-DD", help="pretend today is this Central date (for --check tests)")
    a = ap.parse_args()

    if a.check:
        page = Path(a.page)
        if not page.is_file():
            sys.exit(f"No page at {page}")
        today = date.fromisoformat(a.today) if a.today else None
        problems = check(page.read_text(encoding="utf-8"), today=today)
        if not problems:
            print(f"Station page is current ({page.name}).")
            return
        print(f"{len(problems)} thing(s) on {page.name} to update before republishing:")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)

    new = count()
    if a.json:
        print(json.dumps(new))
    if a.write:
        old, merged = write(Path(a.write), new)
        changed = [f"{k} {old.get(k)} -> {merged[k]}" for k in merged if old.get(k) != merged[k]]
        print(f"Updated COUNTS in {a.write}: " + (", ".join(changed) if changed else "no change"))
        return
    if a.json:
        return
    page = Path(a.page)
    shown = read_page_counts(page.read_text(encoding="utf-8"))[1] if page.is_file() else None
    for k, v in new.items():
        note = ""
        if shown is not None and k in shown and shown[k] != v:
            note = f"   (page shows {shown[k]})"
        print(f"{k:12} {v}{note}")
    if shown is not None:
        diff = sum(1 for k, v in new.items() if k in shown and shown[k] != v)
        print(f"\n{diff} number(s) differ from {page.name}." if diff else f"\nAll match {page.name}.")


if __name__ == "__main__":
    main()
