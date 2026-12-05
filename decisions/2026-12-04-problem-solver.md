# Problem Solver: 2026-12-04

**Conclusion:** the owner's "publish" still works, and one hand edit is gone. Nothing was published and no product was changed.

- **Publish check (dry run only):** `publish_drafts.py` came back ready for all 8 steps (7 drafts plus black and navy on the cat sweatshirt), and with `--no-christmas` ready for the 4 winter cat and Blanket Cocoa items. Every listing check OK; `check_listings.py`: 13 OK, 0 need fixing.
- **Fixed:** after `create_drafts.py --apply` makes a new draft, it now adds the product to `fix_listings.py`'s plan by itself, marked as a draft and reading its copy from the listing file. Before, someone had to type the id in by hand, and a missed one would be unknown to the daily check and to "publish". Tested on a copy of the file only (add, add again, load, mark published); no product was created.
- **Left open:** the Nov 26 "publish" item; it waits on the owner's own word.
- **Next:** let `publish_drafts.py` pick up new drafts by itself (it still has a hand-written list). Dec 7: the Boss decides whether the Christmas items stay in the ask.
