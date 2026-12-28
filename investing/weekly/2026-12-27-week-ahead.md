# Week ahead: Monday 2026-12-28 to Friday 2027-01-01 (New Year's week)

**No business money to invest yet.** The owner hasn't set a share of profit to invest, and there's no profit yet (`finance/2026-12-21-weekly-sales-report.md`, section 6: the pool is $0).

Written Sunday 2026-12-27, evening Central time. Prices are closing prices up to **Thursday 2026-12-24** (the Christmas Eve half day), from Financial Modeling Prep (dividend-adjusted). Company sizes come from companiesmarketcap.com. News was checked on 2026-12-27. Every news item below is dated December 2026 unless it says otherwise. Many search results were from the same week in **2025** (for example "S&P 500 record at 6,920 on Christmas Eve"); those were left out.

**Coverage warning:** this review checked **49 of the 323** US-listed companies worth over $50 billion, plus SPY (a fund that tracks the S&P 500). The rest aren't in FMP's free plan (for example GOOG, AVGO, LLY, BRK-B, MU, MA, SpaceX, Anthropic). A stock not named here may simply not have been checked.

**News sources:** news pages couldn't be opened from this computer today (spokesman.com, aa.com.tr, federalreserve.gov, investrade.com and tradingeconomics.com all failed), so all news below comes from search-result summaries, which is weaker evidence than reading the page. Where a figure could be checked against FMP's prices, it was.

## In short

- **A quiet, rising, four-day week.** The S&P 500 rose about **1.8%** to **7,430.93** (FMP agrees: SPY +1.8% for the week). **44 of the 49 checked companies rose.** SPY closed back **above both its 50-day and 200-day averages** ($740.23 vs $736.45 and $732.85), which it wasn't a week earlier.
- **Nothing passed all three tests on any day** (Dec 21 to 24). None of the ten companies that passed on Friday Dec 18 passed again. Only **Roblox** reached 1.5× volume (Monday and Wednesday), and it was overheated each time.
- **Thursday's half day had almost no volume.** No checked company reached even 1× its normal volume on Dec 24 (the highest was Robinhood at 0.83×). So **Monday morning's report (showing Dec 24's close) will have no passes**; that is the holiday, not a signal.
- **Six checked names are now overheated (RSI above 70):** Cisco 76.5, Roblox 73.2, Verizon 73.2, Disney 72.1, AT&T 71.9 and Shopify 70.4.
- **This week:** normal stock-market hours Monday to Thursday (no early close on New Year's Eve), **closed Friday Jan 1**. The main event is the **Fed's minutes on Wednesday Dec 30**. Earnings are almost nonexistent.

## Which stocks kept passing the tests

I re-ran the owner's tests on the checked companies for each trading day with `tools/market/week_review.py` (51 FMP requests). For Dec 21, 22 and 23 the results match the saved daily screens exactly (no passes; Roblox the only high-volume name; the same overheated lists). Dec 24 hasn't had a daily screen yet; Monday morning's will show it. The numbers are in `investing/weekly/2026-12-27-week-data.json`.

"P" means passed all three tests. "V" means high volume only. "H" means overheated (RSI above 70) without high volume. A dot means none of these.

| Ticker | Company | Size | Mon 21 | Tue 22 | Wed 23 | Thu 24 | Where it stood at Thursday's close |
|---|---|---|---|---|---|---|---|
| RBLX | Roblox | $56B | V | H | V | H | $77.61 (+1.12%), up 8.0% for the week. RSI 73.2. High volume Monday (1.72×, analyst upgrades) and Wednesday (1.64×, the day after the FTC lawsuit); see the Dec 22 and Dec 24 daily reports. |
| CSCO | Cisco | $525B | H | H | H | H | $133.23 (+1.63%). RSI **76.5**, the highest of the checked names; overheated every day since Dec 17. |
| VZ | Verizon | $213B | . | . | H | H | $51.29 (+0.85%). RSI 73.2. It passed on Dec 18; since then the rise has taken its RSI over 70. |
| DIS | Walt Disney | $233B | . | . | H | H | $136.27 (+0.99%). RSI 72.1. Up 5.5% for the week. Passed on Dec 18. |
| T | AT&T | $165B | . | . | . | H | $24.44 (+1.08%). RSI 71.9. Price is above its 50-day, but the 50-day ($22.45) is still below the 200-day ($23.83). |
| SHOP | Shopify | $232B | . | . | . | H | $179.99 (+0.85%). RSI 70.4. Up **8.6%** for the week, the biggest gain among checked names. |

**What happened to Friday Dec 18's ten passes** (Thursday Dec 24 close; RSI on Dec 23 → Dec 24):

| Ticker | Close | Week | RSI | Above 50-day and 50-day above 200-day? | Note |
|---|---|---|---|---|---|
| GM | $91.67 | +7.7% | 62.0 → 63.5 | Yes | Volume fell back (1.42× Monday, then lower) after its Nasdaq-100 entry. |
| VZ | $51.29 | +2.4% | 71.3 → 73.2 | Yes | Now overheated. |
| HCA | $515.47 | +5.1% | 63.7 → 65.9 | Yes | |
| PLTR | $208.16 | +1.9% | 68.6 → 68.7 | Yes | Just under 70. |
| LMT | $624.79 | +3.9% | 58.8 → 60.2 | Yes | |
| AMZN | $274.21 | +3.7% | 63.0 → 63.7 | Yes | |
| V | $447.41 | +4.5% | 62.8 → 66.7 | Yes | |
| TGT | $157.95 | **-5.3%** | 43.8 → 41.0 | **No** | Fell 4.58% on Monday Dec 21 (on 1.05× volume) and dropped below its 50-day ($162.06). No Dec 2026 news story explaining the fall was found. |
| DIS | $136.27 | +5.5% | 70.3 → 72.1 | Yes | Now overheated. |
| TSLA | $393.52 | 0.0% | 55.5 → 55.3 | Yes (just) | Flat week; RSI slipping. |

Moderna (passed Dec 17) ended at $250.86, up 4.2% for the week, RSI 57.5 and falling. Most of these still meet the RSI and moving-average tests; what they lacked all week was volume.

**Why volume was low all week:** two things stacked up. Christmas week is quiet, and the 20-day average still includes Friday Dec 18's huge index-fund trading day, which raises the bar until mid-January (lesson of Dec 22). On Dec 24 the whole market traded about **10.42 billion shares against an 18.6 billion average** over the prior 20 sessions ([Kalkine, Dec 2026](https://kalkine.com/news/general-news/why-did-only-1042-billion-shares-trade-on-christmas-eve-versus-an-186-billion-average); [Spokesman-Review, 2026-12-24](https://spokesman.com/stories/2026/dec/24/wall-street-ends-higher-on-christmas-eve-on-trade-)), and FMP shows SPY at 0.51× its normal volume.

**The week's biggest moves among checked names** (Fri Dec 18 to Thu Dec 24, FMP): Shopify +8.6%, Roblox +8.0%, GM +7.7%, Ford +7.5%, Netflix +6.6%, GE +6.1%, Disney +5.5%. The only falls: **AMD -6.2%**, **Target -5.3%**, Intel -2.9%, TSMC -2.0%, Goldman Sachs -0.5%.

## Market-wide news themes from last week

1. **Steady gains into Christmas.** On Thursday's half day the S&P 500 rose 0.71% to 7,430.93, the Dow 0.86% to 50,539.15 and the Nasdaq to 25,187.15. For the four-day week: S&P 500 +1.78%, Dow +1.95%, Nasdaq +1.2%. One report said all 11 S&P 500 sectors rose on Thursday ([investinglive, Dec 2026](https://investinglive.com/stocks/us-stocks-close-early-on-christmas-eve-but-not-without-a-few-gifts-for-the-bulls/); [Business Today, 2026-12-25](https://www.businesstoday.com.my/2026/12/25/wall-street-gets-a-christmas-boost-from-megacap-stocks/); [KTAR (AP), 2026-12-24](https://ktar.com/national-news/us-stocks-tick-higher-in-their-final-abbreviated-day-of-trading-for-the-week)). **FMP check:** SPY +0.79% on Thursday and +1.8% for the week. (Some outlets give the S&P 500 as 7,431.10; the difference is rounding between sources.)
2. **The "Santa Claus rally" window has started.** That's the name for the last five trading days of the year plus the first two of January (Dec 24 to Jan 5 this time), a period the S&P 500 has on average risen in, according to the Stock Trader's Almanac. It's a historical pattern, not a forecast.
3. **US-China trade truce extended** to **July 10, 2027**, announced Wednesday by Treasury Secretary Bessent and Trade Representative Greer (confirmed by several Dec 23 to 24, 2026 sources; see the Dec 24 daily report and the AP story above).
4. **Chip stocks swung on export rules.** The House passed the chip export-control bill 331-0 on Monday Dec 21, and it now awaits the President's signature; President Trump has said only "We'll see" about signing it. Chip stocks fell Tuesday ([Unusual Whales, 2026-12-22](https://unusualwhales.com/news/amd-stock-falls-premarket-house-chip-export-bill-2026-12-22); [TIKR, Dec 2026](https://www.tikr.com/blog/amd-sinks-8-as-chip-export-bill-clears-house-331-0-most-sweeping-export-control-legislation-in-history)). **FMP check:** AMD -5.80% to $475.64 and NVIDIA -4.60% on Tuesday, both partly recovering on Wednesday. Whether the bill gets signed is still open.
5. **Rates and inflation stay in the background.** The 10-year Treasury yield edged down to about **5.02%** on Thursday (AP via KTAR, above), after Wednesday's hotter-than-expected core PCE inflation (3.4% a year; see the Dec 24 daily report). The Fed raised rates at its Dec 8 to 9 meeting.

**Left out (not confirmed by a second 2026 source):** one search summary mentioned a US government shutdown starting Dec 12; no Dec 2026 source backed it up, and last week's government data came out on schedule. Also left out: a claim that the VIX hit a two-month low, and a report that Intel fell 5.9% on Tuesday (FMP shows -3.94%).

## Market calendar for the week

From `market_calendar.py`, which agrees with what search shows of **NYSE's own holiday calendar** and several 2026 guides: a normal session on Thursday Dec 31 and closed on Friday Jan 1, 2027 ([NYSE](https://www.nyse.com/trade/hours-calendars); [FinanceFeeds](https://financefeeds.com/stock-market-hours-new-year-2027/); [FinanceCalendar](https://www.financecalendar.com/event/nyse-nasdaq-new-years-day-2027/)). The NYSE page itself couldn't be opened from here. Times are Central.

| Day | Stock market | Economic data and events |
|---|---|---|
| Mon Dec 28 | Normal hours (8:30 am to 3:00 pm) | Morning report shows Thursday Dec 24's half-day close. Dallas Fed manufacturing survey is listed for the week (Trading Economics); **the day is unconfirmed**. |
| Tue Dec 29 | Normal hours | **Case-Shiller home prices (October), 8:00 am** (Investrade calendar; Trading Economics also lists it for the week). Wholesale inventories and the goods trade balance are listed for the week; **day unconfirmed**. |
| Wed Dec 30 | Normal hours | **Chicago PMI (a regional factory survey), 8:45 am** (Investrade). **Fed minutes from the Dec 8 to 9 meeting, 1:00 pm** (2:00 pm Eastern). The Fed's own December 2026 calendar lists them, as seen through search, and a Dec 2026 preview gives the same time ([Federal Reserve, Dec 2026 calendar](https://www.federalreserve.gov/newsevents/2026-december.htm); [Regards of Wall Street](https://www.regardsofwallstreet.com/news/fomc-minutes-december-30-2026-what-time-january-hike)). These are the notes from the meeting where the Fed raised rates, so they'll be read for hints about more increases in 2027. |
| Thu Dec 31 | **Normal hours** (no early close for stocks) | **Weekly jobless claims, 7:30 am**, moved up a day because of the holiday (Investrade; Newsquawk also lists them for Thursday) ([Investrade](https://investrade.com/weekly-event-calendar-12-27-2026-12-31-2026/); [Newsquawk](https://www.newsquawk.com/headlines/weekly-economic-calendar-28th---1st-january-2027)). **Bond market closes early at 1:00 pm** (2:00 pm Eastern), as SIFMA (the bond-trading industry group) recommended on Dec 11, 2026 ([SIFMA](https://www.sifma.org/news/press-releases/sifma-fixed-income-market-close-recommendations-in-the-u-s-the-u-k-and-japan-for-new-years-day-holiday-2026)). Last trading day of 2026. |
| **Fri Jan 1** | **Closed** (New Year's Day) | No prices. The morning run will write only the short "market closed" note. |

**Unconfirmed (no Dec 2026 source found for this week):** pending home sales. **Not this week:** consumer confidence, PCE and GDP all came out last week.

**What this means for the reports:** Monday's report shows Thursday Dec 24's half day. Thursday Dec 31's report shows Wednesday Dec 30's close. Friday is closed. **Monday Jan 4's report shows Thursday Dec 31's close**, the last day of 2026. Year-end days are often thin too, so few 1.5× volume readings are likely until the Dec 18 index day leaves the 20-day average in mid-January.

## Events next week for the names above

| Date | Company | What |
|---|---|---|
| Dec 28 to Jan 1 | **All checked names** | **No earnings found.** FMP's earnings calendar for Dec 28 to Jan 8 lists only Tilray (Jan 7), which isn't in the checked list (1 FMP request). Late December is normally empty for big-company results. |
| Sat Jan 2 or Mon Jan 4 (**unconfirmed**) | **Tesla** | Fourth-quarter 2026 delivery numbers. Tesla hasn't announced the date; one 2026 guide expects Jan 2, with Jan 4 the fallback, based on past years ([CM Elite Group](https://www.cmelitegroup.com/knowledge-hub/tesla-deliveries/); [Admiral Markets, Dec 2026](https://admiralmarkets.com/analytics/traders-blog/tesla-q4-2026-deliveries)). Analyst estimates differ by source, so none are quoted here. |
| Pending | **AMD, NVIDIA, Intel** (and Broadcom, Micron, not checked) | Whether the President signs the chip export bill (above). No date set. |
| None found | **Roblox** | No new court date found for the FTC lawsuit filed Dec 22. Next results expected early February. |
| None found | GM, Verizon, HCA, Palantir, Lockheed, Amazon, Visa, Target, Disney, Cisco, AT&T, Shopify | No scheduled company events found for Dec 28 to Jan 1. |

## What the terms mean

- **Volume** is how many shares changed hands; "1.5×" means half again as much as a normal day, which usually means news. Around holidays nearly every stock trades less, so a lack of high-volume days says little. **RSI** (0 to 100) measures how strongly the price has risen or fallen over 14 days: 50 to 70 is a steady rise, above 70 a very fast one ("overheated"), below 30 a very fast fall.
- **Moving averages** are the average closing price over the last 50 or 200 days. A price above the 50-day, with the 50-day above the 200-day, means the price has been trending up for months. A pass that repeats on several days says more than a single-day pass.

*This is information, not financial advice. You decide what, if anything, to invest in.*
