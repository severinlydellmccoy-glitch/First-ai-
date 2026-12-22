# Problem Solver: 2026-12-21 (Monday)

**Conclusion:** the owner's two one-word commands still work in dry run, the automation plan is up to date with the Boss's Dec 14 decision, and the market holiday list now runs through 2028. Nothing was published, hidden, bought or changed in Printify, Etsy or the station.

- **Listing check:** 13 OK, 0 need fixing.
- **"Publish" dry run (`publish_drafts.py --no-christmas`):** all 4 winter items ready (winter cat sweatshirt and hoodie, Blanket Cocoa sweatshirt and hoodie). Nothing published.
- **"Hide the Christmas cat" dry run (`hide_listing.py`):** ready (Etsy #4620715816, shown now); it waits until Dec 26 unless `--early`. Nothing hidden.
- **Owner dates (`todo_dates.py`, exit 2):** the "publish by Sun Dec 20" date and the Dec 14 to 20 money week have passed. Both are already on the Boss's belt for tonight; a passed date is not a yes.
- **Automation plan fixed:** the date check line now says the Analyst runs it nightly (it said "should"); the Seller line notes the Dec 20 date passed with no answer.
- **Fixed for good:** `tools/market/market_calendar.py` now has the 2028 US market holidays and early closes (no New Year's holiday in 2028 because Jan 1 is a Saturday; early closes Jul 3 and Nov 24). Source: NYSE Group's Dec 23, 2025 release, read through search quotes, since nyse.com and businesswire.com can't be opened here. Tested on 12 dates; 2029 dates correctly say "add the next year".
- **Left open:** the Nov 26 "publish" item (waits on the owner's own word).
- **Next:** Problem Solver's next every-3rd-day run is Thu Dec 24, or the night the owner says "publish" or "hide the Christmas cat" (Dec 26 or later).
