# Week ahead: Monday 2026-12-21 to Friday 2026-12-25 (Christmas week)

**No business money to invest yet.** The owner hasn't set a share of profit to invest, and there's no profit yet (finance/2026-12-14-finance-decisions.md: the pool is $0).

Written Sunday 2026-12-20, evening Central time. Prices are closing prices up to **Friday 2026-12-18**, from Financial Modeling Prep (dividend-adjusted). Company sizes come from companiesmarketcap.com. News was checked on 2026-12-20. Every news item below is dated December 2026 unless it says otherwise; results from December 2025 (there were many, because last year's Christmas week looked similar) were left out.

**Coverage warning:** this week's review checked **48 of about 316** US-listed companies worth over $50 billion, plus SPY (a fund that tracks the S&P 500). The rest aren't in FMP's free plan (for example GOOG, AVGO, LLY, BRK-B, MU, MA, ORCL). **Nike** dropped out of the checked list this week because its size is now under $50 billion on companiesmarketcap.com.

**News sources:** news pages couldn't be opened from this computer (nyse.com, kitco.com and tradingeconomics.com all failed today), so everything marked **(search only)** comes from search-result summaries, which is weaker evidence than reading the page.

## In short

- **A strong week after two weak ones.** The S&P 500 rose about **3.3%** to 7,301.33, with gains on Wednesday, Thursday and Friday; the Nasdaq rose about 5.5% (search only, matches FMP: SPY +3.5% for the week, dividend-adjusted). Of the 48 checked companies, **31 rose and 17 fell**.
- **Ten passes on Friday, but Friday is a weak signal.** Amazon, Disney, General Motors, HCA Healthcare, Lockheed Martin, Palantir, Target, Tesla, Visa and Verizon all passed at Friday's close. Friday was **triple witching** (a record of about $7.6 trillion in options expiring, per Citigroup), plus the **S&P 500 quarterly rebalance** and the **Nasdaq-100 yearly reshuffle**, which make index funds trade huge amounts at the close. Even SPY had 1.64× its normal volume. **No stock passed on more than one day this week.**
- **Moderna passed on Thursday** (cancer-vaccine trial news) and did not pass again on Friday.
- **Christmas week is short:** normal hours Monday to Wednesday, **Thursday Dec 24 closes early at 12:00 noon Central**, and **Friday Dec 25 is closed**. The main data is November's PCE inflation report, expected Wednesday Dec 23 (date not officially confirmed).

## Which stocks kept passing the tests

I re-ran the owner's tests on the checked companies for each trading day with `tools/market/week_review.py` (50 FMP requests). For Monday to Thursday the passes, high-volume names and overheated names match the saved daily screens exactly; the only difference is Nike on Thursday (in the daily screen, out of the review because its size fell under $50 billion). Friday's close hasn't had a daily screen yet; Monday morning's report will show it. The numbers are in `investing/weekly/2026-12-20-week-data.json`.

"P" means it passed all three tests. "V" means high volume only. "H" means overheated (RSI above 70) without high volume. A dot means none of these.

| Ticker | Company | Size | Mon 14 | Tue 15 | Wed 16 | Thu 17 | Fri 18 | Where it stood at Friday's close |
|---|---|---|---|---|---|---|---|---|
| GM | General Motors | $72B | V | V | V | . | **P** | $85.10 (+2.08%) on **11.35×** its normal volume, by far the week's biggest reading. RSI 50.2 → 54.2. The likely reason: GM joins the Nasdaq-100 before Monday's open, so index funds bought at Friday's close (search only, see below). |
| VZ | Verizon | $208B | . | . | . | . | **P** | $50.11 (+3.38%) on 3.46×. RSI 59.2 → 67.9, close to the overheated line. **Borderline on moving averages:** its 50-day and 200-day are both $46.08 (rounded), so the 50-day is above by less than a cent. |
| HCA | HCA Healthcare | $102B | . | . | . | . | **P** | $490.26 (+1.36%) on 2.43×. RSI 53.5 → 56.3. Above both averages ($476.84, $438.57). |
| PLTR | Palantir | $492B | . | . | . | . | **P** | $204.26 (+4.86%) on 2.08×. RSI 63.0 → 67.6, close to 70. Up **13.6%** for the week, the second-biggest gain among checked names. |
| LMT | Lockheed Martin | $139B | . | . | V | . | **P** | $601.16 (+3.18%) on 2.07×. RSI 43.6 → 51.7, just over 50. Down 1.5% for the week. |
| AMZN | Amazon | $2,859B | . | . | . | . | **P** | $264.38 (+1.91%) on 2.06×. RSI 53.3 → 57.1. Up 4.7% for the week. |
| V | Visa | $798B | . | . | . | . | **P** | $428.21 (+1.08%) on 2.06×. RSI 50.9 → 54.4. Down 0.3% for the week. |
| TGT | Target | $76B | . | . | . | . | **P** | $166.83 (+2.23%) on 2.03×. RSI 46.0 → 51.2, just over 50. |
| DIS | Walt Disney | $221B | H | . | V | . | **P** | $129.12 (+2.18%) on 1.82×. RSI 53.9 → 60.2. Overheated on Monday (70.2), then fell back. Down 1.2% for the week. |
| TSLA | Tesla | $1,555B | . | . | . | . | **P** | $393.33 (+4.60%) on 1.59×. RSI 49.4 → 55.3. Back above its 50-day ($381.61), which is just above its 200-day ($379.07). Up **12.6%** for the week, after falling 15% the week before. |
| MRNA | Moderna | $97B | . | . | . | **P** | V | Passed Thursday (+9.61% on 4.38×, trial news). Friday -0.53% on 2.19×, RSI slipped 54.3 → 53.7, so no pass. |
| CSCO | Cisco | $516B | . | . | . | V | V | Overheated: RSI 72.1 Thursday, **76.1** Friday ($130.97, +4.59% on 3.08×). Up 11.4% for the week. |
| SHOP | Shopify | $213B | . | . | V | V | V | Three high-volume days (about 2×) while the price slipped; RSI fell from 65.0 to 62.0, so it didn't pass. |
| WFC | Wells Fargo | $235B | V | V | V | V | V | High volume every day. RSI went from 24.7 (very fast fall) to 47.0; still below both averages. |
| GE, JPM, PFE, BA, PEP, FDX, UBER | | | | | | | | Two or more high-volume days each, but none met the RSI and moving-average tests. Pfizer fell **7.3%** for the week, the biggest fall among checked names, and ended with RSI 30.5. |
| RBLX | Roblox | $51B | H | H | . | H | H | Overheated on four of five days; RSI 72.0 at Friday's close. |

**Friday Dec 18, other high-volume names (27 more, none passed):** Apple (3.31×), Pepsi (3.13×), Cisco (3.08×), Walmart (2.80×), Pfizer (2.74×), Exxon (2.62×), Chevron (2.57×), Delta (2.47×), Microsoft (2.21×), Moderna, Netflix, Costco, Wells Fargo, Starbucks, AT&T, Coca-Cola, J&J, Bank of America, Adobe, Shopify, FedEx, GE, AbbVie, Citigroup, Boeing, JPMorgan and Goldman Sachs (1.58×). **37 of the 48 checked companies had 1.5× volume or more on Friday** (10 passes plus these 27), which shows how much of Friday's volume was mechanical (index and options trading), not company news.

**Last week's Friday passes (Dec 11):** none passed again. Shopify had high volume but a falling RSI; Meta (RSI 65.0, above both averages) had normal volume; Delta fell 4.6% for the week and dropped below its 50-day average.

**Overheated (RSI above 70) at Friday's close:** Cisco (76.1) and Roblox (72.0). Palantir (67.6) and Verizon (67.9) are close.

**The week's biggest moves among checked names** (Fri Dec 11 to Fri Dec 18, FMP): AMD +22.0%, Palantir +13.6%, Tesla +12.6%, Cisco +11.4%, NVIDIA +10.7%, Robinhood +9.0%, Intel +7.6%, TSMC +7.3%. The biggest falls: Pfizer -7.3%, Delta -4.6%, Alibaba -4.1%, Boeing -2.2%, AbbVie, GE and Walmart -1.9% each.

### Why Friday's volume was so high (search only)

- **Triple witching:** stock options, index options and index futures expired together. Citigroup estimated about $7.6 trillion in options expired, which it called the largest on record ([Finviz (AP), 2026-12-18](https://finviz.com/news/435352/dow-adds-600-points-as-stocks-secure-weekly-wins); [Coinpaper, Dec 2026](https://coinpaper.com/40733/stock-market-today-s-and-p-500-and-nasdaq-rise-ahead-of-7-6-trillion-triple-witching)).
- **S&P 500 quarterly rebalance:** Cheniere Energy and Roivant Sciences join the S&P 500 and Alexandria Real Estate and Mosaic leave, before Monday's open ([S&P Dow Jones Indices, 2026-12-04](https://press.spglobal.com/2026-12-04-cheniere-energy-and-roivant-sciences-set-to-join-s-p-500-others-to-join-s-p-midcap-400-and-s-p-smallcap-600)).
- **Nasdaq-100 yearly reshuffle:** General Motors (which moved its listing from the NYSE to Nasdaq in November), Hilton, Kimberly-Clark, Medline and Anthropic join before Monday's open; Alnylam, CoreWeave, DexCom, Microchip and Old Dominion leave. Nasdaq announced it on Dec 11 ([Finviz (Nasdaq release)](https://finviz.com/news/432908/nasdaq-announces-annual-reconstitution-of-the-nasdaq-100-index); [CEOWORLD, 2026-12-13](https://ceoworld.biz/2026/12/13/gm-hilton-kimberly-clark-and-medline-to-join-the-nasdaq-100-on-december-21/)). Funds that track the Nasdaq-100 have to buy GM at Friday's close, which fits its 11.35× volume.

### Company news for Friday's passes (search only)

Only a few company-specific stories dated Dec 2026 turned up; most moves look like part of the broad rally.

- **Palantir:** up about 5% during Friday; earlier in the week, the FAA said (Dec 16) it intends to sign a sole-source purchase agreement for Palantir's Foundry software, and on Dec 15 Palantir expanded a partnership with Zeta Global (search summaries; [StockStory](https://stockstory.org/us/stocks/nasdaq/pltr/news/why-up-down/palantir-technologies-shares-skyrocket-what-you-need-to-know); [Tikr](https://www.tikr.com/blog/palantir-soars-6-in-ai-rally-as-karp-says-sovereign-ai-copycats-products-will-never-work)). No negative story dated this week was found.
- **Tesla:** one outlet tied Friday's rise to delivery hopes and energy storage, without naming a specific event ([TradingKey, 2026-12-18](https://www.tradingkey.com/news/market-movers/262354697-market-movers-tsla-20261218)); others said Thursday's rise came with the tech rally and no Tesla news ([Gotrade, Dec 2026](https://www.heygotrade.com/en/news/tesla-tsla-stock-news-december-18-2026/)). EU member states reportedly voted Dec 15 in favor of Tesla's assisted-driving system (same Gotrade page, citing Motley Fool). Treat the reason for Friday's move as unclear.
- **Amazon, Verizon, Visa, Target, HCA, Lockheed, Disney:** no company-specific story dated Dec 17 or 18 was found. Searches for "Verizon Dec 18" mostly returned 2025 or earlier pages, which were left out.

## Events next week for these names

| Date | Company | What |
|---|---|---|
| Mon Dec 21, before the open | **General Motors** | Joins the Nasdaq-100 (search only, sources above). |
| None found | **Amazon, Disney, HCA, Lockheed, Palantir, Target, Tesla, Visa, Verizon, Moderna** | No earnings or scheduled company events found for Dec 21 to 25. None of them usually report results in late December. |

**Other company news to know (not in the checked list):**
- **Micron** (not in FMP's free plan) fell about 8% on Friday after its results on Thursday night. Revenue was a record, but investors focused on its outlook, rising costs and export-control risks; Wells Fargo cut its rating (search only; [Axios, 2026-12-18](https://axios.com/2026/12/18/micron-ai-stocks-buyback); [Motley Fool, 2026-12-18](https://www.fool.com/investing/2026/12/18/microns-record-quarter-wasn-t-enough/); [Finviz](https://finviz.com/news/435149/us-semiconductor-shares-decline-as-micron-revenue-outlook-overshadows-first-quarter-earnings-beat)). Sources give drops of between 5% and 9% at different times.
- **Earnings next week are very light.** One calendar lists Paychex (Tue Dec 22, before the open) and KB Home (Tue Dec 22, after the close), but that page's title is for a different week, so the dates are **unconfirmed** ([Earnings Whispers](https://earningswhispers.com/calweek/20261005)). Neither company is in the checked list.

## Market calendar for the week

From `market_calendar.py`, and confirmed by **NYSE's own Holidays & Trading Hours page as shown in search** ("each market will close early at 1:00 p.m. (1:15 p.m. for eligible options) on Thursday, December 24, 2026"; Christmas Day Friday Dec 25 closed) ([NYSE](https://www.nyse.com/trade/hours-calendars); [Kiplinger 2026 holiday list](https://www.kiplinger.com/investing/stock-market-holidays)). The NYSE page itself couldn't be opened from here.

| Day | Market | Data and events |
|---|---|---|
| Mon Dec 21 | Normal hours (8:30 am to 3:00 pm Central) | S&P 500 and Nasdaq-100 changes take effect before the open. The morning report shows Friday Dec 18's close. |
| Tue Dec 22 | Normal hours | Paychex and KB Home results (unconfirmed). |
| Wed Dec 23 | Normal hours | **November PCE inflation (the Fed's preferred inflation measure) and personal income and spending**, plus an updated estimate of third-quarter GDP, both listed for 7:30 am Central by one calendar ([FinanceCalendar](https://www.financecalendar.com/event/us-personal-income-and-outlays-pce-december-2026/); [Forexfundamentals](https://forexfundamentals.com/economic-calendar/us-pce/2026-12-23)). A Reuters week-ahead story (Dec 18, seen only as a headline and summary through search) also names Wednesday's PCE, consumer confidence and the GDP update; Trading Economics' week-ahead adds November new home sales and weekly jobless claims. **BEA's own schedule couldn't be checked, so the date is unconfirmed.** The dates for consumer confidence and jobless claims weren't found. |
| **Thu Dec 24** | **Early close at 12:00 noon Central** (1:00 pm Eastern) | Christmas Eve. Bond markets close at 1:00 pm Central (2:00 pm Eastern) per AARP (search only). |
| **Fri Dec 25** | **Closed** (Christmas Day) | No prices. |

**What this means for the reports:** Thursday's morning report shows Wednesday Dec 23's close. Friday is closed, so it gets only the short "market closed" note. **Monday Dec 28's report shows Thursday Dec 24's half-day close.** Half days usually have light trading, so few stocks will show 1.5× volume on Dec 24, and a high reading that day would stand out more than usual.

## Market-wide news themes

1. **A three-day rally to end the week.** S&P 500 +1.5% on Friday to 7,301.33, Dow +1.2% to 49,574.63, Nasdaq +1.9% to 24,888.18. For the week: S&P 500 +3.3%, Nasdaq +5.5%. For the year: S&P 500 +6.7% (search only; [La Nación (AP table), 2026-12-18](https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-friday-12182026-nid18122026/); [Finviz (AP), 2026-12-18](https://finviz.com/news/435352/dow-adds-600-points-as-stocks-secure-weekly-wins); [StockMarketWatch, 2026-12-18](https://stockmarketwatch.com/digest/2026-12-18)). **Checked against FMP:** SPY closed at $727.39, still a little **below both its 50-day ($739.63) and 200-day ($731.55) averages**, RSI 52.4 (it was 31.3 on Tuesday).
2. **Chipmakers swung hard.** Thursday's jump (S&P 500 +3.19%, NVIDIA +11.75%; see the Dec 18 daily report) was followed by Micron's fall on Friday. Among checked names, AMD rose 22.0% for the week and NVIDIA 10.7%, though NVIDIA is still below both of its moving averages.
3. **Better consumer mood.** Friday's University of Michigan consumer sentiment reading was reported at a 10-month high, and the VIX (a measure of expected market swings) had its lowest close since Oct 29 (search only, AP via Finviz above).
4. **Rates are still the background worry.** The Fed raised rates on Dec 9, and one headline has New York Fed President Williams saying "somewhat higher rates" are needed (search only; [TheStreet Pro](https://pro.thestreet.com/stock-market-today/williams-says-somewhat-higher-rates-needed-as-ai-delivers-the-demand-before-the-supply), the date couldn't be confirmed). Wednesday's PCE report is the week's main inflation reading.
5. **Index changes.** The S&P 500 and Nasdaq-100 changes take effect Monday (above). Friday's volume readings should be read with that in mind.

## What the terms mean

- **Volume** is how many shares changed hands; "1.5×" means half again as much as a normal day, which usually means news. On days like triple witching or index changes, big funds trade for mechanical reasons, so high volume says less. **RSI** (0 to 100) measures how strongly the price has risen or fallen over 14 days: 50 to 70 is a steady rise, above 70 a very fast one ("overheated"), below 30 a very fast fall.
- **Moving averages** are the average closing price over the last 50 or 200 days. A price above the 50-day, with the 50-day above the 200-day, means the price has been trending up for months. A pass that repeats on several days says more than a single-day pass.

*This is information, not financial advice. You decide what, if anything, to invest in.*
