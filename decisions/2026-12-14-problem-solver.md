# Problem Solver: 2026-12-14

**Conclusion:** the owner's "publish" still works for the 4 winter items, and the station map's numbers can now be counted by a script instead of by hand. Nothing was published, hidden or changed in Printify, Etsy or the station page.

- **Publish check (dry run only):** the listing check found 13 OK and 0 needing a fix. `publish_drafts.py --no-christmas` is ready for the same 4 items: the winter cat sweatshirt and hoodie and the Blanket Cocoa sweatshirt and hoodie.
- **Fixed:** new `tools/station_counts.py` counts the map's numbers (open belt items, lessons, research reports, judge votes, prospect ideas, art and media files) straight from the folders. On its own it only prints them, with "page shows X" next to any that differ. `--write FILE` changes only the `COUNTS` line of that file. Tested on a copy in the scratchpad only.
- **What it found:** 7 of the 10 numbers on the map are out of date. The media counts have been stuck since Nov 20 (page 0 and 8, really 17 and 36 files). The judge totals left out the Nov 22 Scout report (page 14 approved and 40 denied, really 18 and 45), and "reports" was one too high (7, really 6). The belt and lessons are a night behind, which is normal.
- **Left open:** the Nov 26 "publish" item. It waits on the owner's own word.
- **Next:** the Boss decides whether to use the counter at its station update (item on the belt). The room reports, the to-do box and republishing are still done by hand. Next Problem Solver run: Thu Dec 17.
