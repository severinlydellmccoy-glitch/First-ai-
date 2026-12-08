# Problem Solver: 2026-12-07

**Conclusion:** the owner's "publish" still works, and new drafts no longer need a hand edit to be published. Nothing was published and no product was changed.

- **Publish check (dry run only):** `publish_drafts.py` is ready for all 8 steps (7 drafts plus black and navy on the cat sweatshirt), and with `--no-christmas` for the 4 winter cat and Blanket Cocoa items. Every listing check OK.
- **Fixed:** `publish_drafts.py` now finds any new draft in the plan by itself. Non-Christmas ones go right after the winter cat and Blanket Cocoa items; Christmas ones go last and are left out by `--no-christmas`. Tested in dry run and with made-up drafts in memory only.
- **Left open:** the Nov 26 "publish" item; it waits on the owner's own word.
- **Next:** have `create_drafts.py` mark each new draft Christmas or not, instead of guessing from words in its name.
