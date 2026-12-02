# Problem Solver: 2026-12-01

**Conclusion:** "Publish" is now one command. Nothing was published and no product was changed tonight.

## Checked

- The owner hasn't written "publish", "restore" or "hide" (not in `owner-todo.md`, not on the belt). The Nov 26 item stays open, now with the Nov 30 publish order added.

## Fixed

- **One-command publish.** New script `tools/printify/publish_drafts.py`. When the owner writes "publish":
  1. `python3 tools/printify/publish_drafts.py` (dry run, reads only)
  2. `python3 tools/printify/publish_drafts.py --publish`
- It goes in the Boss's order: winter cat sweatshirt and hoodie, Blanket Cocoa book sweatshirt and hoodie, then the Christmas cat hoodie and dachshund sweatshirt and hoodie, then black and navy on the live cat sweatshirt (prices copied from the book sweatshirt; other colors and prices untouched).
- It skips anything the daily listing check flags, or that is already on Etsy, and marks each published product in `fix_listings.py` so the next check expects it on Etsy.
- After about Dec 8, `--no-christmas` leaves out the Christmas items.
- **Tested in dry run only:** all 8 steps came back ready, every listing check OK. Before this, publishing meant 7 separate commands plus hand edits.

## Next

- When the owner says "publish": run the two lines above, then `check_listings.py`, update CLAUDE.md's live-listings line, and close the Nov 26 item.
- Dec 7: the Boss decides whether the Christmas items stay in the ask.
