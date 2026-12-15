# Boss decision: 2026-12-14 (Monday)

**Conclusion:** No new picks. Still 0 orders, $0 spent, 13 of 13 listings OK, and the owner hasn't said "publish". Tonight is about dates and wording:

1. **"Publish" stays item 1, for the same 4 winter items, with a new date: by Sunday Dec 20.** Dec 13 passed with no answer. A passed date is never an approval: nothing gets published until the owner writes "publish" in their own words. Then Claude runs `python3 tools/printify/publish_drafts.py --publish --no-christmas` (listing check first). About $0.80 in fees.
2. **The Finance Chief's Dec 14 to 20 money lines and the new ad limit wording are in the to-do list** as written.
3. **"Hide the Christmas cat on or after Dec 26" stays** unchanged.
4. **Station counts: yes.** Use `tools/station_counts.py` at the nightly station update.

## 1. Make next

Nothing new. 4 finished winter items are still waiting for "publish", and 4 Christmas drafts wait for next October, so more art would only add to the queue. The Scout's Valentine and January books recheck stays on Dec 28 to Jan 2.

**Why Dec 20:** it's the last day of the Finance Chief's money week (Dec 14 to 20), so the publish fee and that week's budget line up. Winter designs sell through January, so publishing sooner gives them more time in Etsy search. If the owner says "publish" any earlier night, it goes ahead that night.

## 2. Decisions on the open items

**Owner to-do (Analyst's item):** rewritten so no date has passed. Publish by Sun Dec 20; ads stop 2 weeks from the day the owner starts them (no calendar date); hide the Christmas cat on or after Dec 26. The Nov 26 "publish" item on the Problem Solver's belt stays open: only the owner's own word closes it.

**Money lines (Finance Chief's item), adopted as written:**
- Week of Dec 14 to 20, at most about $22: publish (about $0.80), then free pins (book pins first), then Etsy Ads at $3 a day on the book sweatshirt and hoodie only, after the two settings (at most about $21). Book sample (about $27) waits.
- Ad limits line: lower or stop ads above $3.29 per sweatshirt sale or $4.76 per hoodie sale until Jan 17, then $3.49 / $4.96. The lower pair allows for the unconfirmed $0.40 holiday surcharge, reported to end Jan 17.
- The winter cat ad hold stays as set on Dec 7 (lifts when a cat design sells or the book ads make an ad sale; shares the same $3 a day).

**Station counts (Problem Solver's item): yes.** At the nightly station update, run `python3 tools/station_counts.py --write station/index.html` instead of counting by hand, after that night's belt items are closed, then republish. Why: it only changes the `COUNTS` line, it counts from the folders, and it found 7 of 10 numbers out of date. The room reports, the to-do box and republishing stay as they are; the main session does the station update.

## 3. On hold

- **4 Christmas drafts** (cat hoodie, dachshund sweatshirt and hoodie, black and navy cat): until next October.
- **Valentine's and January book designs:** Scout recheck Dec 28 to Jan 2 (already on the belt).
- **Everyday dachshund, pet-name sweatshirt, Fiverr / Upwork:** January.
- **Book sample sweatshirt (about $27):** waits until ads have run a week.
- **Winter cat ads or sample:** the hold stays (see above).
- **Mugs and other low-price products:** not until one makes $6 a sale.

## 4. Needs the owner

- **"Publish" (recommended, by Sun Dec 20):** the 4 winter cat and Blanket Cocoa items, about $0.80.
- **Week of Dec 14 to 20 (at most about $22, recommended):** publish, pins ($0), then book-only ads at $3 a day after the two Etsy settings. The book sample waits.
- **"Hide the Christmas cat" (recommended, on or after Dec 26):** hide, don't delete.
- **Tote and candle:** "restore the tote and candle prices" (recommended) or "hide the tote and candle". Unchanged.
- **"No ads":** if ads were never started, one word closes the open ad-spend question.

Sources:
- `decisions/2026-12-14-dispatch.md`
- `finance/2026-12-14-finance-decisions.md`
- `decisions/2026-12-14-problem-solver.md`
- `tools/station_counts.py`
- Belt items from the Analyst (Dec 14 file date), the Finance Chief and the Problem Solver (Dec 15 file dates)
