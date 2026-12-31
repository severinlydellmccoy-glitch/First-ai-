# Problem Solver: 2026-12-30 (Wednesday)

**Conclusion:** The everyday book design ("hold on, I'm at the good part") is now set up in Printify as an unpublished sweatshirt and hoodie, three weeks ahead of the ~Jan 20 aim. Both carry a new **hold**, so the owner's waiting "publish" still means only the 4 winter items. Nothing was published, hidden, priced or spent.

## What I did

1. **Drafts made (unpublished):** sweatshirt `6b35cacfbfd9e05e61029737` (29 sizes/colors, $37.67 to $51.52) and hoodie `6b35cad2e30de4906e0c4180` (33 sizes/colors, $45.02 to $53.20). Blank, printer and prices copied from the live book sweatshirt and hoodie (no new prices). Dark-shirts design on black and navy, light-shirts design on white, sand and sport grey. Copy read from the Producer's `media/final/book-lover-everyday-listing.md` and `-hoodie-listing.md` (titles 128 and 132 characters, 13 tags each). Dry run first, then `--apply`.
2. **Listing check:** `check_listings.py`: **15 OK, 0 need fixing** (both new ones shown as drafts).
3. **New "hold" for drafts made early.** `publish_drafts.py` used to add every new non-Christmas draft to "publish" by itself. Now:
   - `create_drafts.py`: a `"hold": True` on a draft entry is written into its line in `fix_listings.py`.
   - `publish_drafts.py`: held drafts are left out of every plan and shown on one line, "On hold, NOT in this publish".
   - Dry runs: without `--no-christmas`, the same 8 steps as before; with it, the same 4 winter items. The everyday drafts appear only on the hold line.
   - All the Printify scripts still compile.
4. **Records:** `decisions/automation-plan.md` (Seller line plus a new "hold" item and an open "lift the hold" item), the drafts list in `CLAUDE.md`, and `tools/README.md`.

## How it works now

When the Boss wants the everyday book in "publish" (February, or sooner), remove `"hold": True` from its two lines in `tools/printify/fix_listings.py`, dry-run `publish_drafts.py`, and update the owner's to-do ("publish" would then cover 6 items).

## Still open

- The Nov 26 "publish" item stays open until the owner says the word.
- `decisions/owner-todo.md` still says the everyday design is "being made". That's the Boss's file, so the change is on the Boss's belt.

## Next

- The Boss decides when the everyday book joins "publish". Pins wait until February (Producer).
- Next Problem Solver run: about Sat Jan 2.
