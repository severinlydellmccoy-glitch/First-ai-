# Profit per product

Real Printify costs, read 2026-11-30 (US Central). No price, cost or shipping change since the 2026-11-25 read; the only new rows are the winter cat sweatshirt and hoodie drafts (same blanks, same figures). No sales yet (ledger empty), so no real-profit-after-ads column. Typical size and color (median). Etsy fees: listing $0.20, 6.5% transaction, 3% + $0.25 payment processing.

**2026-12-07 (US Central), weekly re-read: no change.** `profitability.py` re-read Printify costs, prices and US Standard shipping; every row matches the 2026-11-30 table. Still 0 orders and no ad spend, so no real-profit-after-ads column.

**2026-12-14 (US Central), weekly re-read: no change.** `profitability.py` re-read Printify costs, prices and US Standard shipping (API, read only); every row matches the 2026-11-30 table (sweatshirts $37.67, hoodies $45.02, tote $12.08, candle $16.93). Still 0 orders and no ad spend, so no real-profit-after-ads column.

**2026-12-21 (US Central), weekly re-read: no change.** `profitability.py` re-read Printify costs, prices and US Standard shipping (API, read only); every row and live/draft status matches the 2026-11-30 table (sweatshirts $37.67, hoodies $45.02, tote $12.08, candle $16.93, sticker hidden). Still 0 orders and no ad spend, so no real-profit-after-ads column; safe ad limits stay $3.29 sweatshirt / $4.76 hoodie to Jan 17, 2027, then $3.49 / $4.96.

**2026-12-28 (US Central), weekly re-read: no change.** `profitability.py` re-read Printify costs, prices and US Standard shipping (API, read only); every row and live/draft status matches the 2026-11-30 table (sweatshirts $37.67, hoodies $45.02, tote $12.08, candle $16.93, sticker hidden). Still 0 orders and no ad spend, so no real-profit-after-ads column. Ad limits rechecked: (free-shipping profit $6.98 / $9.92 - unconfirmed $0.40) / 2 = $3.29 sweatshirt / $4.76 hoodie, still in force to Jan 17, 2027, then $3.49 / $4.96.

| Product | Live | Price | Printify cost | Printify US shipping (Standard) | Profit if buyer pays shipping | Profit with free shipping | Profit with Offsite Ads (buyer pays shipping) | Profit with Offsite Ads (free shipping) | Safe ad spend per sale | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Funny Winter Cat Hoodie | draft (not on Etsy) | $45.02 | $21.58 | $8.79 (Economy $7.39) | **$17.88** (40%) | $9.92 | $9.81 | $3.17 | $4.96 | ✅ strong |
| Book Lover Hoodie | draft (not on Etsy) | $45.02 | $21.58 | $8.79 (Economy $7.39) | **$17.88** (40%) | $9.92 | $9.81 | $3.17 | $4.96 | ✅ strong |
| Dachshund Christmas Hoodie | draft (not on Etsy) | $45.02 | $21.58 | $8.79 (Economy $7.39) | **$17.88** (40%) | $9.92 | $9.81 | $3.17 | $4.96 | ✅ strong |
| Funny Christmas Cat Hoodie | draft (not on Etsy) | $45.02 | $21.58 | $8.79 (Economy $7.39) | **$17.88** (40%) | $9.92 | $9.81 | $3.17 | $4.96 | ✅ strong |
| Snowed In With A Good Book Hoodie | yes | $45.02 | $21.58 | $8.79 (Economy $7.39) | **$17.88** (40%) | $9.92 | $9.81 | $3.17 | $4.96 | ✅ strong |
| Funny Winter Cat Sweatshirt | draft (not on Etsy) | $37.67 | $17.87 | $8.79 (Economy $7.39) | **$14.94** (40%) | $6.98 | $7.97 | $1.33 | $3.49 | ✅ strong |
| Book Lover Sweatshirt | draft (not on Etsy) | $37.67 | $17.87 | $8.79 (Economy $7.39) | **$14.94** (40%) | $6.98 | $7.97 | $1.33 | $3.49 | ✅ strong |
| Dachshund Christmas Sweatshirt | draft (not on Etsy) | $37.67 | $17.87 | $8.79 (Economy $7.39) | **$14.94** (40%) | $6.98 | $7.97 | $1.33 | $3.49 | ✅ strong |
| Snowed In With A Good Book Sweatshirt | yes | $37.67 | $17.87 | $8.79 (Economy $7.39) | **$14.94** (40%) | $6.98 | $7.97 | $1.33 | $3.49 | ✅ strong |
| Funny Christmas Cat Sweatshirt | yes | $37.67 | $17.87 | $8.79 (Economy $7.39) | **$14.94** (40%) | $6.98 | $7.97 | $1.33 | $3.49 | ✅ strong |
| Snowed In With A Good Book Scented Soy Candle | yes | $16.93 | $13.55 | $8.29 | **$0.53** (3%) | $-6.97 | $-3.25 | $-9.51 | $0.00 | ⚠️ thin; only works if the buyer pays shipping |
| Snowed In With A Good Book Tote Bag | yes | $12.08 | $9.67 | $4.95 (Economy $4.19) | **$0.34** (3%) | $-4.14 | $-2.21 | $-5.95 | $0.00 | ⚠️ thin; only works if the buyer pays shipping |
| Snowed In With A Good Book Sticker | hidden | $2.23 | $1.79 | $4.59 (Economy $4.29) | **$-0.65** (-29%) | $-4.81 | $-1.68 | $-5.14 | $0.00 | ❌ losing |

**Verdict tiers** (profit if buyer pays shipping): strong $12+, OK $6 to $12, thin under $6, losing $0 or less.

**Safe ad spend per sale** = half the profit in the worse shipping case, so a sale from an ad still clears profit even if the shop offers free shipping. The break-even ceiling is the full profit. $0 means no ads.

**Offsite Ads** (Etsy's 15% fee on sales that come from its ads on other sites) is 15% of the order total: price plus shipping when the buyer pays shipping, the price alone with free shipping. The two Offsite Ads columns already subtract it, so don't subtract it again.

**Shipping** is Printify's US Standard first-item rate, the one orders ship with by default. Economy (cheaper, slower) only applies if it is turned on in Printify's store settings; it adds back the difference per sale. Profit figures assume Standard.

Check the Etsy shipping settings: if the shop offers free shipping, use the free-shipping column. Etsy's US free-shipping guarantee usually applies to orders of $35 or more, so check it for the sweatshirts and hoodie too.

## Not in the figures yet (unconfirmed)

- **Printify $0.40 US holiday surcharge (reported Oct 15, 2026 to Jan 17, 2027): unconfirmed.** Seen only in search snippets of help.printify.com (Scout, 2026-11-24). Printify's API shipping rates (v1 and v2) show no surcharge, help.printify.com can't be opened from here, and there are no orders yet to check. If it applies, take $0.40 off every profit column. The safe ad spend per sale then becomes $3.29 for a sweatshirt and $4.76 for a hoodie ((free-shipping profit - $0.40) / 2). Those are the Finance Chief's ad stop limits until Jan 17, 2027; from Jan 18 the table's $3.49 / $4.96 apply (finance/2026-12-14-finance-decisions.md).
- **Etsy Share & Save (reported: full 6.5% transaction fee refunded through Jan 4, 2027, 9 am Eastern): unconfirmed.** Seen only in third-party news (Prospector, 2026-11-23); Etsy's help and fees pages can't be opened from here. It would only apply to buyers who arrive by the shop's own Share & Save link, and joining is an account setting (owner's OK). If confirmed, add 6.5% of the order total back to those sales.
