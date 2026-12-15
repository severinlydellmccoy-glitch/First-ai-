#!/usr/bin/env python3
"""Count the station map's COUNTS numbers from the repository.

Read only by default: prints each number, how it was counted, and (if the
station page is found) the number the page shows now, marking differences.

    python3 tools/station_counts.py                     # print the numbers
    python3 tools/station_counts.py --json              # one line of JSON
    python3 tools/station_counts.py --write FILE.html   # update only the COUNTS line in FILE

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
"""
import argparse
import json
import re
import sys
from pathlib import Path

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


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--write", metavar="FILE", help="update only the COUNTS line in this HTML file")
    ap.add_argument("--json", action="store_true", help="print one line of JSON")
    ap.add_argument("--page", default=str(ROOT / "station" / "index.html"),
                    help="page to compare against when printing (default station/index.html)")
    a = ap.parse_args()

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
