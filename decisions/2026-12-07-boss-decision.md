# Boss decision: 2026-12-07 (Monday)

**Conclusion:** No new picks again. Still 0 orders, 0 dollars spent, 13 of 13 listings OK, and the owner hasn't said "publish". The Christmas window closes about Dec 8, so tonight's changes are all about dates:

1. **The "publish" ask gets smaller and a new date.** From now on it covers only the 4 items that sell into January: the winter cat sweatshirt and hoodie, and the Blanket Cocoa book sweatshirt and hoodie. **New date: by Sunday Dec 13.** The owner still says just one word, "publish". Claude then runs `python3 tools/printify/publish_drafts.py --publish --no-christmas`. About $0.80 in fees.
2. **The 4 Christmas drafts wait until next year:** the cat hoodie, the dachshund sweatshirt and hoodie, and black and navy on the cat. They stay as unpublished drafts, which cost nothing.
3. **The live Christmas cat sweatshirt stays live until Christmas, then gets hidden (not deleted) on or after Dec 26.**
4. **The expired Dec 6 ad stop date is replaced by the Finance Chief's standing ad rule.** It has no calendar end date. The 2 weeks are counted from the day the owner starts ads.
5. **The winter cat "no ads until a cat sells" hold stays, with a second way to lift it** (see section 2).

## 1. Make next

Nothing new. 4 finished non-Christmas items are still waiting for "publish", so making more art would only add to the queue. The Scout's Valentine and January books recheck stays on Dec 28 to Jan 2.

**Item 1, why Dec 13:** that's the end of the Finance Chief's money week (Dec 7 to 13). The winter designs sell through January, so publishing earlier gives them more time in Etsy search. If the owner says "publish" before Dec 9, the Problem Solver still uses `--no-christmas`. A Christmas listing that goes up now can't arrive in time and would only cost fees.

## 2. Decisions on the open questions

**Live Christmas cat sweatshirt ("holiday cat ornament remover"): keep it live until Dec 25, then hide it on or after Dec 26.**
- Why keep it until then: it costs $0 to leave up. Late buyers can still find it (for example with faster shipping, or as a gift for themselves), and it never gets ads.
- Why hide it after: an ornament design in January makes the shop look out of season. Hiding it also stops a $0.20 renewal in about mid-March for a product that won't sell before next fall.
- Hide, never delete. Next October it comes back with its reviews and its link intact, along with the 4 Christmas drafts.
- This is a listing change, so it waits for the owner's word, **"hide the Christmas cat"**. The Problem Solver gets that command ready as a dry run, the same way the "publish" command works (`fix_listings.py` already has a "hide" setting, used for the sticker).

**Ads: the Finance Chief's standing rule, adopted as written (`finance/2026-12-07-finance-decisions.md`):**
- At most $3 a day in total.
- Only on the book sweatshirt and hoodie. The Blanket Cocoa book items can be added once they're published.
- Never on Christmas designs, the tote, the candle or the sticker.
- Stop if no ad sale comes within 2 weeks of the day ads start.
- Lower or stop ads above $3.29 per sweatshirt sale or $4.76 per hoodie sale.
- The owner tells Claude the start day.

**Winter cat ads: the hold stays, with a second way to lift it.**
- Before, the only way to lift it was a sale of a cat design.
- Now it lifts on **whichever comes first:** (a) any cat design sells, including the winter cat itself, or (b) the book ads make at least one ad sale within their 2 weeks, which shows that ads work for this shop.
- Even then, the winter cat shares the same $3 a day. No extra budget.
- No winter cat sample until a cat design sells (unchanged).
- Why not lift it now: nothing has sold yet, the winter cat's demand grade was only "medium leaning weak" (Nov 23), and the winter cat isn't even published. The first ad dollars go to the book design, which has the stronger evidence.

## 3. On hold

- **4 Christmas drafts** (cat hoodie, dachshund sweatshirt and hoodie, black and navy cat): until next October. They can't arrive by Christmas.
- **Valentine's and January book designs:** the Scout rechecks Dec 28 to Jan 2 (that item is already on the belt).
- **Everyday dachshund, pet-name sweatshirt, Fiverr / Upwork:** January.
- **Book sample sweatshirt (about $27):** waits, as the Finance Chief recommends. If ordered now it would arrive after Christmas. Look again after a week of ads.
- **Mugs and other low-price products:** not until one makes $6 a sale.

## 4. Needs the owner

- **"Publish" (recommended, by Sun Dec 13):** the 4 winter cat and Blanket Cocoa items, about $0.80.
- **Week of Dec 7 to 13 (at most about $22, recommended):** publish (about $0.80) and the pins ($0). Then, after the two Etsy settings, ads at $3 a day on the book sweatshirt and hoodie (at most about $21). The book sample waits.
- **"Hide the Christmas cat" (recommended, on or after Dec 26):** hide it, don't delete it.
- **Tote and candle:** still "restore the tote and candle prices" (recommended) or "hide the tote and candle". Unchanged.
- **"No ads":** if ads were never started, one word closes the open ad-spend question in the weekly report.

Sources:
- `decisions/2026-12-07-dispatch.md`
- `finance/2026-12-07-finance-decisions.md`
- `decisions/2026-12-07-problem-solver.md`
- Belt items from the Analyst (Dec 7 file date) and the Finance Chief (Dec 8 file date)
- `tools/printify/fix_listings.py` (PLAN: the live cat is `holiday-cat-ornament-remover`)
