# Problem Solver: 2026-12-17

**Conclusion:** the owner's "publish" and "hide the Christmas cat" commands both still work, and a new script now checks the owner's to-do dates so nobody has to read them by hand. Nothing was published, hidden or changed in Printify or Etsy.

- **Publish check (dry run only):** the listing check found 13 OK and 0 needing a fix. `publish_drafts.py --no-christmas` is ready for the same 4 items: the winter cat sweatshirt and hoodie and the Blanket Cocoa sweatshirt and hoodie.
- **Hide check (dry run only):** `hide_listing.py` found the Christmas cat on Etsy (#4620715816, shown) and says it waits until Dec 26, as planned.
- **Fixed a stale line:** the automation plan still said the station counter was "not switched on yet". It's now ticked: the Boss said yes on Dec 14 and the main session runs it at the nightly station update.
- **New:** `tools/todo_dates.py` reads the dates in the owner's to-do list and flags any that have passed or are 3 days away or less (US Central date). It changes nothing. Tonight it flags **Sun Dec 20 ("publish") as 3 days away** and the Dec 14 to 20 money week as running now. Tested on other days too: on Dec 27 it flags Dec 20 as passed and the Dec 26 "hide" step as open.
- **Left open:** the Nov 26 "publish" item. It waits on the owner's own word.
- **Next:** the Analyst runs `todo_dates.py` each night and, if Dec 20 passes with no "publish", puts an item on the belt for the Boss (item on the belt). Next Problem Solver run: Sun Dec 20.
