#!/usr/bin/env python3
"""One command for the owner's "publish": puts the waiting drafts on Etsy in the Boss's order (Nov 30 to-do).

ONLY run with --publish after the owner has written "publish" himself. Without --publish it is a dry run:
it reads Printify (no changes) and prints what would happen.

Order (decisions/2026-11-30-decisions.md, owner-todo item 1):
  1. winter cat snow complaint sweatshirt, then hoodie      (sell into January)
  2. Blanket Cocoa book sweatshirt, then hoodie             (sell into January)
  3. Christmas cat hoodie, dachshund sweatshirt and hoodie  (Christmas only, until about Dec 8)
  4. black and navy colors on the live Christmas cat sweatshirt (dark-shirts design, prices copied from the book sweatshirt)
  5. any other "draft": True product in fix_listings.py's PLAN (for example a new one added by create_drafts.py),
     in PLAN order: non-Christmas ones with step 1 and 2's group, Christmas ones after step 3.
     A draft counts as Christmas if its PLAN entry says "christmas": True, or if its design name or title has a
     Christmas word (christmas, xmas, holiday, santa, ornament, reindeer, gingerbread). "christmas": False overrides the guess.
     A draft with "hold": True on its PLAN line (a later-month design, e.g. the everyday book for February) is left
     out entirely and listed as "on hold"; remove that key when the Boss adds it to "publish".

Safety: a product is skipped if the listing check (check_listings.py) finds anything wrong with it, if it is
stuck publishing, or if it is already on Etsy. Prices of existing products are never changed. Nothing is deleted.
After each successful publish it sets "draft": False for that product in fix_listings.py, so the daily
listing check expects it on Etsy. Then run check_listings.py and update CLAUDE.md's live-listings line.

Usage:  python3 tools/printify/publish_drafts.py                    # dry run (read only)
        python3 tools/printify/publish_drafts.py --publish          # owner said "publish": do it, in order
        --no-christmas   leave out steps 3 and 4 (for after the last Christmas order date)
The Printify key is added by the network proxy.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from fix_listings import PLAN, SHOP, call, is_light
from check_listings import check

PUBLISH = "--publish" in sys.argv
NO_XMAS = "--no-christmas" in sys.argv
FIX_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fix_listings.py")

ORDER = [  # (product id, short name, Christmas-only?)
    ("6b07a597d144ea48ec082b06", "winter cat sweatshirt", False),
    ("6b07a59ab4135d2dee0d864d", "winter cat hoodie", False),
    ("6b050281dd767dcca50b4e2e", "Blanket Cocoa book sweatshirt", False),
    ("6b050284f05114a8960af366", "Blanket Cocoa book hoodie", False),
    ("6affbd9c13e72c2c980a0d76", "Christmas cat hoodie", True),
    ("6b03b109f84ecfe9f804563a", "dachshund sweatshirt", True),
    ("6b03b10b27b0f205c40d07ab", "dachshund hoodie", True),
]
CAT_SWEATSHIRT, PRICE_FROM, NEW_COLORS = "6afe724a0ef5a611d100eb27", "6afe7383e2d8ea21e80fa55f", ("Black", "Navy")
XMAS_WORDS = ("christmas", "xmas", "holiday", "santa", "ornament", "reindeer", "gingerbread")
PUBLISH_BODY = {"title": True, "description": True, "images": True, "variants": True, "tags": True, "keyFeatures": True, "shipping_template": True}


def is_christmas(cfg):
    """The PLAN entry's own "christmas" flag wins; otherwise guess from the design name and title."""
    if "christmas" in cfg: return bool(cfg["christmas"])
    text = (cfg.get("design", "") + " " + cfg.get("title", "")).lower()
    return any(w in text for w in XMAS_WORDS)


def full_order():
    """The Boss's named ORDER, plus every other "draft": True product in PLAN (non-Christmas with the first group,
    Christmas after the named Christmas ones), so a new draft from create_drafts.py needs no edit here."""
    named = {pid for pid, _, _ in ORDER}
    extra = [(pid, "new draft: " + (cfg.get("title") or cfg.get("design", pid))[:45], is_christmas(cfg))
             for pid, cfg in PLAN.items() if cfg.get("draft") and not cfg.get("hold") and pid not in named]
    first = [o for o in ORDER if not o[2]] + [o for o in extra if not o[2]]
    return first + [o for o in ORDER if o[2]] + [o for o in extra if o[2]]


def held_drafts():
    """Drafts with "hold": True on their PLAN line: made for a later month, left out of the owner's "publish"."""
    return [f"{(cfg.get('title') or cfg.get('design', pid))[:45]} ({pid})" for pid, cfg in PLAN.items() if cfg.get("draft") and cfg.get("hold")]


def mark_published(pid):
    """Flip "draft": True to False for this product in fix_listings.py (only on its own PLAN line)."""
    src = open(FIX_FILE).read()
    new = re.sub(r'(\n\s*"' + pid + r'": \{[^\n]*?"draft": )True', r"\1False", src, count=1)
    if new != src:
        open(FIX_FILE, "w").write(new); print("  fix_listings.py: marked as published (draft: False)")


def do_draft(pid, name):
    cfg = PLAN.get(pid)
    p = call("GET", f"/shops/{SHOP}/products/{pid}.json")
    problems, _, etsy_id = check(p)
    print(f"\n{name}  ({pid})\n  {p['title'][:80]}")
    if etsy_id:
        print(f"  already on Etsy (#{etsy_id}), nothing to do"); return "done"
    if p.get("is_locked"): print("  SKIP: stuck publishing (locked); check Printify > My products"); return "skip"
    if not cfg or not cfg.get("draft"): print("  SKIP: not an unpublished draft in fix_listings.py's plan"); return "skip"
    if problems:
        print("  SKIP: listing check found problems:"); [print("    - " + x) for x in problems]; return "skip"
    en = [v for v in p["variants"] if v["is_enabled"]]
    print(f"  listing check OK | {len(en)} sizes/colors | prices {sorted({f'${v['price']/100:.2f}' for v in en})}")
    if not PUBLISH: print("  would publish to Etsy (dry run)"); return "plan"
    call("POST", f"/shops/{SHOP}/products/{pid}/publish.json", PUBLISH_BODY)
    print("  SENT TO ETSY"); mark_published(pid); return "done"


def do_cat_colors():
    if PLAN.get(CAT_SWEATSHIRT, {}).get("hide"):
        print(f"\nblack and navy on the cat sweatshirt  ({CAT_SWEATSHIRT})\n  SKIP: it is hidden after Christmas (hide_listing.py); not republishing it"); return "done"
    p, src = call("GET", f"/shops/{SHOP}/products/{CAT_SWEATSHIRT}.json"), call("GET", f"/shops/{SHOP}/products/{PRICE_FROM}.json")
    print(f"\nblack and navy on the live cat sweatshirt  ({CAT_SWEATSHIRT})\n  {p['title'][:80]}")
    if p["blueprint_id"] != src["blueprint_id"] or p["print_provider_id"] != src["print_provider_id"]:
        print("  SKIP: the price source isn't the same blank and printer"); return "skip"
    if p.get("is_locked"): print("  SKIP: stuck publishing (locked)"); return "skip"
    copt = next(i for i, o in enumerate(p["options"]) if o["type"] == "color")
    vals = {v["id"]: v for v in p["options"][copt]["values"]}
    colour = lambda v: vals.get(next((o for o in v["options"] if o in vals), None), {})
    src_price = {v["id"]: v["price"] for v in src["variants"] if v["is_enabled"]}
    add = [v for v in p["variants"] if not v["is_enabled"] and colour(v).get("title") in NEW_COLORS and v["id"] in src_price]
    have = {colour(v).get("title") for v in p["variants"] if v["is_enabled"]}
    if not add:
        print(f"  {', '.join(c for c in NEW_COLORS if c in have) or 'nothing'} already on; nothing to add"); return "done"
    file_of = {vid: (next((ph for ph in a["placeholders"] if ph["position"] == "front"), {"images": [{}]})["images"] or [{}])[0].get("name", "")
               for a in p["print_areas"] for vid in a["variant_ids"]}
    wrong = [v for v in add if is_light(colour(v).get("colors")) or "-for-dark-shirts" not in file_of.get(v["id"], "")]
    if wrong:
        print(f"  SKIP: {len(wrong)} black/navy sizes don't have the dark-shirts design set yet; run fix_listings.py --only {CAT_SWEATSHIRT} first")
        return "skip"
    for c in NEW_COLORS:
        vs = [v for v in add if colour(v).get("title") == c]
        if vs: print(f"  {c}: switch on {len(vs)} sizes at {sorted({f'${src_price[v['id']]/100:.2f}' for v in vs})} (copied from the book sweatshirt), dark-shirts design")
    print("  existing colors and their prices stay as they are")
    if not PUBLISH: print("  would switch them on and republish (dry run)"); return "plan"
    ids = {v["id"] for v in add}
    body = {"variants": [{"id": v["id"], "price": src_price[v["id"]] if v["id"] in ids else v["price"],
                          "is_enabled": v["is_enabled"] or v["id"] in ids} for v in p["variants"]]}
    call("PUT", f"/shops/{SHOP}/products/{CAT_SWEATSHIRT}.json", body)
    call("POST", f"/shops/{SHOP}/products/{CAT_SWEATSHIRT}/publish.json", PUBLISH_BODY)
    print("  colors on, SENT TO ETSY"); return "done"


def main():
    print(("PUBLISHING (the owner said \"publish\")" if PUBLISH else "DRY RUN: nothing is changed. Add --publish only after the owner writes \"publish\".")
          + (" | Christmas items left out (--no-christmas)" if NO_XMAS else ""))
    results = []
    order = full_order()
    found = [n for pid, n, _ in order if pid not in {o[0] for o in ORDER}]
    if found: print(f"Found {len(found)} draft(s) in fix_listings.py beyond the Boss's named list: " + "; ".join(found))
    held = held_drafts()
    if held: print(f"On hold, NOT in this publish ({len(held)}; remove \"hold\": True in fix_listings.py when the Boss adds them): " + "; ".join(held))
    for pid, name, xmas in order:
        if xmas and NO_XMAS: continue
        results.append((name, do_draft(pid, name)))
    if not NO_XMAS: results.append(("black and navy cat", do_cat_colors()))
    print("\nSummary: " + "; ".join(f"{n}: {r}" for n, r in results))
    if PUBLISH:
        print("Next: python3 tools/printify/check_listings.py, then update CLAUDE.md's live-listings and drafts lines and close the conveyor item.")
    return 1 if any(r == "skip" for _, r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
