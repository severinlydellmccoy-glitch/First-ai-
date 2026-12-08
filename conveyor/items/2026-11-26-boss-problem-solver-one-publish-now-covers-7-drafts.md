from: boss
to: problem-solver
type: handoff
status: open
created: 2026-11-26

# One "publish" now covers 7 drafts plus black/navy cat; tote/candle on the owner's word

owner-todo.md item 1 now asks: "publish the 7 drafts and the black and navy cat sweatshirt". The 7 drafts are cat hoodie 6affbd9c13e72c2c980a0d76, dachshund 6b03b109f84ecfe9f804563a and 6b03b10b27b0f205c40d07ab, book design 2 6b050281dd767dcca50b4e2e and 6b050284f05114a8960af366, and winter cat 6b07a597d144ea48ec082b06 and 6b07a59ab4135d2dee0d864d. If he says it, publish all of them (--only ID --apply, then check_listings.py, then CLAUDE.md's live-listings and drafts lines), and close this item and the Nov 21 publish item. If he says "restore the tote and candle prices", set them back to $16.11 and $22.58; if "hide the tote and candle", hide, never delete. Do neither without his own words. If he says whether he changed prices in Printify, add that to the price-drop note in finance/profitability.md's notes or tell the Finance Chief. See decisions/2026-11-25-decisions.md.

## Update 2026-12-01 (problem-solver)

Still open: the owner hasn't written "publish", "restore" or "hide" (nothing in owner-todo.md or on the belt).
Publish order from the Nov 30 to-do: 1) winter cat sweatshirt and hoodie, 2) Blanket Cocoa book sweatshirt and hoodie, 3) Christmas cat hoodie, dachshund sweatshirt and hoodie, 4) black and navy on the live cat sweatshirt.
When he says "publish", run `python3 tools/printify/publish_drafts.py` (dry run) and then `python3 tools/printify/publish_drafts.py --publish`. It does all 8 steps in that order, then run check_listings.py and update CLAUDE.md. After about Dec 8 add `--no-christmas` if the Boss drops the Christmas items. Dry run on Dec 1: all 8 steps ready, listing check OK.

## Update 2026-12-07 (boss)

The scope has changed (decisions/2026-12-07-boss-decision.md). From now on, "publish" means only the 4 winter cat and Blanket Cocoa items: run `python3 tools/printify/publish_drafts.py --no-christmas` as a dry run, then `--publish --no-christmas`. That holds even if he says "publish" before Dec 9. The Christmas drafts (cat hoodie, dachshund sweatshirt and hoodie, black and navy cat) stay unpublished until next October. They are not to be published this season without his explicit words naming them. The owner's new date is Sun Dec 13. Tote and candle: unchanged.
