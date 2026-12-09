#!/usr/bin/env python3
"""One command for the owner's "hide the Christmas cat" (owner-todo, Shop setup; Boss decision 2026-12-07).

ONLY run with --hide after the owner has written "hide the Christmas cat", on or after Dec 26.
Without --hide it is a dry run: it reads Printify (no changes) and prints what would happen.

With --hide it does three things, the same way the sticker was hidden:
  1. sets "hide": True on the product's PLAN line in fix_listings.py (so the daily check expects it hidden)
  2. runs  fix_listings.py --only ID --text-only --apply  (our title/tags/description, then visible: False and
     a republish, which takes the listing off Etsy; design files are left as they are)
  3. runs  check_listings.py  (the product should then show as OK [hidden])
Hide only: nothing is deleted, prices are never changed, and it can be undone by removing "hide": True from
the PLAN line and running fix_listings.py --only ID --text-only --apply again.

Usage:  python3 tools/printify/hide_listing.py                 # dry run for the live Christmas cat sweatshirt
        python3 tools/printify/hide_listing.py --hide          # owner said "hide the Christmas cat": do it
        --id ID     another product from fix_listings.py's PLAN (default: the Christmas cat 6afe724a0ef5a611d100eb27)
        --early     allow --hide before Dec 26, 2026 (only if the owner asked for an earlier date)
The Printify key is added by the network proxy.
"""
import datetime, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from fix_listings import PLAN, SHOP, call
from check_listings import check

CHRISTMAS_CAT = "6afe724a0ef5a611d100eb27"
HIDE = "--hide" in sys.argv
EARLY = "--early" in sys.argv
PID = next((sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == "--id" and i + 1 < len(sys.argv)), CHRISTMAS_CAT)
NOT_BEFORE = datetime.date(2026, 12, 26)  # Boss: the Christmas cat stays live until Dec 25
HERE = os.path.dirname(os.path.abspath(__file__))
FIX_FILE = os.path.join(HERE, "fix_listings.py")
LINE = re.compile(r'(\n[ \t]*"' + PID + r'": \{)([^\n]*)')


def central_today():
    # US Central (CST, UTC-6) in December; the cloud clock reads UTC (lesson 2026-12-06)
    return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=6)).date()


def plan_edit(src):
    """Return fix_listings.py's text with "hide": True added to this product's PLAN line (or None if not possible)."""
    m = LINE.search(src)
    if not m or '"hide"' in m.group(2): return None
    return src[:m.end(1)] + m.group(2).replace('"design": ', '"hide": True, "design": ', 1) + src[m.end(2):]


def main():
    print('HIDING (the owner said "hide the Christmas cat")' if HIDE else
          'DRY RUN: nothing is changed. Add --hide only after the owner writes "hide the Christmas cat".')
    cfg = PLAN.get(PID)
    if not cfg: raise SystemExit(f"{PID} is not in fix_listings.py's PLAN; nothing to do")
    if cfg.get("draft"): raise SystemExit(f"{PID} is an unpublished draft (not on Etsy); there is nothing to hide")
    p = call("GET", f"/shops/{SHOP}/products/{PID}.json")
    problems, _, etsy_id = check(p)
    print(f"\n{p['title'][:90]}\n  product {PID} | design {cfg['design']} | "
          + (f"on Etsy #{etsy_id}" if etsy_id else "no Etsy listing id") + " | " + ("shown" if p["visible"] else "hidden"))
    if cfg.get("hide") and not p["visible"]:
        print("  already hidden and planned hidden: nothing to do"); return 0
    if p.get("is_locked"):
        print("  STOP: stuck publishing (locked); check Printify > My products and try again later"); return 1
    other = [x for x in problems if "planned hidden" not in x and "hidden but planned shown" not in x]
    if other:
        print("  note: the listing check also found (fix_listings.py will reset title/tags/description):")
        for x in other: print("    - " + x)
    src = open(FIX_FILE).read()
    new = src if cfg.get("hide") else plan_edit(src)
    if new is None: raise SystemExit("  STOP: couldn't find this product's one-line PLAN entry in fix_listings.py; edit it by hand")
    fix_cmd = [sys.executable, os.path.join(HERE, "fix_listings.py"), "--only", PID, "--text-only"]
    chk_cmd = [sys.executable, os.path.join(HERE, "check_listings.py")]
    print('  step 1: fix_listings.py PLAN line gets "hide": True' + (" (already there)" if cfg.get("hide") else ""))
    print(f"  step 2: python3 tools/printify/fix_listings.py --only {PID} --text-only --apply   (visible: False, republish; designs and prices untouched)")
    print("  step 3: python3 tools/printify/check_listings.py   (expect OK [hidden])")
    today = central_today()
    if not HIDE:
        if today < NOT_BEFORE: print(f"\n  note: today is {today} (Central); --hide waits until {NOT_BEFORE} unless --early is added")
        print("\nPreview of step 2 (fix_listings.py dry run, read only; it says \"publish\" until step 1 runs, then \"HIDE from Etsy\"):")
        return subprocess.call(fix_cmd)
    if today < NOT_BEFORE and not EARLY:
        print(f"\n  STOP: today is {today} (Central); the Boss keeps it live until Dec 25. Add --early only if the owner asked."); return 1
    if new != src:
        open(FIX_FILE, "w").write(new); print('\n  fix_listings.py: "hide": True added')
    rc = subprocess.call(fix_cmd + ["--apply"])
    if rc: print("  fix_listings.py failed; the PLAN line still says hide, so rerun this command"); return rc
    print("\nListing check:")
    rc = subprocess.call(chk_cmd)
    print("\nNext: update CLAUDE.md's live-listings line (Christmas cat hidden) and close the conveyor item.")
    return rc


if __name__ == "__main__":
    sys.exit(main())
