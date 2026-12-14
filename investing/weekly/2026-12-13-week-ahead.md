# Week ahead: Monday 2026-12-14 to Friday 2026-12-18

**No business money to invest yet.** The owner hasn't set a share of profit to invest, and there's no profit yet (finance/2026-12-07-finance-decisions.md, section 6: the pool is $0).

Written Sunday 2026-12-13, evening Central time. Prices are closing prices up to **Friday 2026-12-11**, from Financial Modeling Prep (dividend-adjusted). Company sizes come from companiesmarketcap.com. News was checked on 2026-12-13, and every news item below has a December 2026 date unless it says otherwise.

**Coverage warning:** this week's review checked **49 of about 318** US-listed companies worth over $50 billion. The rest aren't in FMP's free plan (for example GOOG, AVGO, LLY, BRK-B, MU, MA, ORCL and PG). Two of next week's biggest reports, **Oracle and Micron, are not checked** for that reason.

**News sources:** most news pages can't be opened from this computer (finviz.com, unusualwhales.com, stocktitan.net, bnnbloomberg.ca, tradingkey.com, ibtimes.com and lanacion.com.ar all failed today), so the news below comes from **search-result summaries only**. That's weaker evidence than reading the articles. Where sources disagree, I say so.

## In short

- **The worst week since early November.** The S&P 500 fell about **3.2%** to 7,066.17, its second losing week in a row. Thursday alone was -2.9%, the day after the Fed **raised** rates. Of the 48 checked companies with last week's prices, **37 fell and 11 rose**.
- **Three passes, all on Friday.** **Shopify, Meta and Delta Air Lines** passed all three tests at Friday's close, on a rebound day. Nothing passed Monday to Thursday. No stock passed on more than one day this week.
- **Tesla fell 15.0%** for the week after its merger talks with SpaceX ended on Monday, the biggest fall among checked names.
- **A busy week ahead, normal hours every day:** Oracle (Mon), producer prices (Tue), retail sales (Wed), Micron, Nike, Accenture and General Mills (Thu), and the quarterly "triple witching" options expiry (Fri). FedEx's date is **unconfirmed**.

## Which stocks kept passing the tests

I re-ran the owner's tests on the checked companies for each trading day with `tools/market/week_review.py` (51 FMP requests). For Monday to Thursday, the passes and the high-volume names match the saved daily screens, with one exception: Roblox (worth about $51 billion, right at the $50 billion line) was in the review on every day, but in the daily screens only on Wednesday. Friday's close hasn't had a daily screen yet; Monday morning's report will show it. The numbers are in `investing/weekly/2026-12-13-week-data.json`.

"P" means it passed all three tests. "V" means high volume only. "H" means overheated (RSI above 70) without high volume. A dot means none of these.

| Ticker | Company | Size | Mon 7 | Tue 8 | Wed 9 | Thu 10 | Fri 11 | Where it stood at Friday's close |
|---|---|---|---|---|---|---|---|---|
| SHOP | Shopify | $207B | V | . | . | . | **P** | Close $161.28 (**+10.31%**) on **11.43×** its normal volume, the busiest of the week by far. RSI 50.6 → 61.0. Above both averages (50-day $154.23, 200-day $132.25). Up 13.8% for the week. |
| META | Meta Platforms | $1,757B | . | . | . | . | **P** | Close $687.34 (+5.85%) on 1.52× volume, just over the bar. RSI 54.0 → 62.5. Back above its 50-day ($654.50), which is above its 200-day ($626.85). Up 9.9% for the week. |
| DAL | Delta Air Lines | $56B | . | . | . | . | **P** | Close $85.58 (+6.76%) on 1.98× volume. RSI 43.6 → 54.6. Above both averages ($82.62, $78.60). Up 2.6% for the week, after falling on three of the first four days. |
| ADBE | Adobe | $81B | . | . | V | V | V | Three high-volume days around its results (3.33×, 3.58×, 1.83×). Friday +1.90%. RSI 35.1, below both averages. Down 4.9% for the week. |
| UBER | Uber | $123B | . | . | V | . | V | Friday -0.30% on 1.70×. RSI 28.5 (below 30, a very fast fall), below both averages. Down 6.5% for the week. |
| NFLX | Netflix | $254B | . | . | . | . | V | Friday +3.17% on 1.62×. RSI 52.5 and rising, but the price ($61.89) is below its 50-day ($63.80), and the 50-day is below the 200-day ($78.58). |
| RBLX | Roblox | $51B | V | V | H | H | H | "Overheated" since Wednesday. RSI 77.6 at Friday's close ($71.58, +2.76%). |
| DIS | Walt Disney | $225B | H | H | H | H | . | RSI dropped to 69.4 on Friday, just under 70, so it's off the overheated list after being on it every day from Dec 1 to Dec 10. Still above both averages. |
| BAC, FDX | Bank of America, FedEx | | . | V | V / . | . / V | . | Two high-volume days each (BAC Tue-Wed, FDX Tue and Thu). Both below their 50-day averages. |
| C, JPM, T | Citigroup, JPMorgan, AT&T | | . | V | . | . | . | Tuesday only (the bank conference day). |
| TSLA, SONY | Tesla, Sony | | V | . | . | . | . | Monday only. Tesla fell 10.36% on 2.3× that day. |
| CSCO | Cisco | $464B | . | . | H | . | . | Overheated on Wednesday only (RSI 72.5); 65.9 by Friday. |

**Friday Dec 11:** six names met the RSI and moving-average tests: Meta, Cisco, Shopify, HCA Healthcare, General Motors and Delta. Three of them (Shopify, Meta, Delta) also had high volume, so they passed. General Motors (1.35×) and Cisco (1.07×) fell short on volume.

**Overheated (RSI above 70) at Friday's close:** Roblox (77.6) only.

**The week's biggest moves among checked names** (Fri Dec 4 to Fri Dec 11): Shopify +13.8%, Meta +9.9%, Cisco +7.4%, Netflix +6.7%, General Electric +2.8%, Delta +2.6%. The biggest falls: Tesla -15.0%, FedEx -8.2%, NVIDIA -8.1%, TSMC -7.7%, Citigroup -7.6%, Moderna -7.2%, Target -7.1%. Four checked names closed with RSI below 30 (a very fast fall): Bank of America (26.6), Wells Fargo (28.1), Uber (28.5) and Citigroup (29.7).

**A correction to Friday's daily report (Dec 11):** it said Roblox left the overheated list because its RSI fell below 70. That's wrong. Roblox wasn't in that day's checked list at all, because it sits right at the $50 billion size line and moves in and out. Its RSI was 75.9 that day and it stayed overheated. A correction note has been added to that report.

### News for Friday's three passes (search only)

- **Shopify (SHOP)**
  - **Positive:** JPMorgan named Shopify one of its three top internet picks on Friday, alongside Alphabet and Amazon. Coverage also cited Morningstar raising its "moat" rating to wide, Meta's Muse AI agent launching in Europe earlier in the week (it can complete checkouts on Shopify), and Shopify's Black Friday weekend merchant sales of $18.1 billion, up 24%. One report called it the biggest one-day gain since Aug 5, 2026. Those reports give a close of $161.28, the same as FMP's. [Motley Fool, 2026-12-11](https://www.fool.com/coverage/stock-market-today/2026/12/11/stock-market-today-dec-11-shopify-jumps-on-strong-holiday-sales-momentum-and-broadening-growth/); [Unusual Whales, 2026-12-11](https://unusualwhales.com/news/shopify-stock-jumps-nasdaq-rebound-sales-tax-2026-12-11); [MarketBeat, 2026-12-11](https://www.marketbeat.com/instant-alerts/price-shopify-nasdaq-shop-shares-climb-8-still-a-buy-2026-12-11/).
  - **Negative:** no major negative story dated in the last 48 hours was found. One less-established outlet reports that Shopify will stop filing sales tax for merchants after Dec 31, 2026, so merchants file it themselves; this isn't confirmed by a Shopify page and the date of the report isn't clear ([BriefGlance](https://briefglance.com/articles/shopify-exits-tax-filing-a-compliance-squeeze-and-the-race-for-retailers)). The shares fell on Nov 30 after Black Friday figures ([Motley Fool, 2026-11-30](https://www.fool.com/investing/2026/11/30/why-shopify-stock-is-down-today/)).
- **Meta Platforms (META)**
  - **Positive:** Meta rose with other tech stocks as buyers came back after Thursday's sell-off. Reports between +3.4% and +5.4% were taken during the day; FMP's close is +5.85% ([StockStory](https://stockstory.org/us/stocks/nasdaq/meta/news/why-up-down/why-are-meta-shares-soaring-today); [FinanceBuzz](https://financebuzz.com/news/meta-confronts-new-ai-threat)). Its Muse AI agent became available in the EU on Dec 7 ([Stocktwits](https://stocktwits.com/news-articles/markets/equity/meta-launches-muse-ai-agent-in-eu-bringing-task-automation-to-whats-app-and-connected-apps/cN5Wnw0R9MA)).
  - **Negative:** on Dec 10, the EU's top court rejected Meta's challenge to the European Commission's information requests in two competition investigations. The ruling is about the requests, not the outcome of the investigations ([Finviz, 2026-12-10](https://finviz.com/news/432107/eu-court-rejects-metas-challenge-to-information-requests-in-two-antitrust-investigations)).
- **Delta Air Lines (DAL)**
  - **Positive (the likely reason):** oil prices fell sharply on Friday, which cuts airlines' fuel costs. One airline report says Brent and WTI crude both fell more than 5%, and that US airlines rose 4% to 5% ([Finviz headline, US airline shares rise as Brent and WTI fall more than 5%](https://finviz.com/news/432722/us-airline-shares-rise-as-brent-and-wti-crude-prices-fall-more-than-5-amid-middle-east-developments)). **Sources disagree on why oil fell:** an AP market story names a new Israeli prime minister taking office and a lower International Energy Agency demand forecast ([AP via ADN, 2026-12-11](https://www.adn.com/business-economy/2026/12/11/stocks-hold-steadier-as-oil-prices-ease-and-ai-stocks-stop-selling-off-at-least-for-now/)); another report names a US House vote to limit the Iran war, but its date couldn't be confirmed ([investingLive](https://investinglive.com/commodities/oil-dips-as-us-house-votes-again-to-curb-iran-war-but-the-senate-is-the-real-test/)). Treat the reason as unconfirmed. Exxon (-5.26%) and Chevron (-5.53%) fell on the same day (FMP).
  - **Negative:** no Delta-specific story dated in the last 48 hours was found. Its RSI was below 50 for most of the week, so Friday's pass rests on one day's jump.

## Events next week for these names

| Date | Company | What |
|---|---|---|
| None found | **Shopify** | No scheduled company event found. |
| None found | **Meta** | No scheduled company event found. The UK competition regulator's inquiry into WhatsApp access for rival AI assistants is ongoing (search summary, no date for next steps). |
| None found | **Delta** | No scheduled event found. Its December-quarter results came in mid-January last year; the 2027 date wasn't found. Oil prices are the main outside factor reported. |
| Thu Dec 17, after the close | **Nike** (checked; $51B) | Fiscal second-quarter results at about 1:15 pm Pacific, call at 2:00 pm Pacific, per Nike's own announcement as seen in search. One outlet's forecast is 38 cents a share on $11.11 billion in revenue, against 53 cents a year earlier. One calendar (stockti.com) lists Wednesday instead; Nike's own date is Thursday. [Finviz (Nike release)](https://finviz.com/news/425890/nike-inc-announces-second-quarter-fiscal-2027-earnings-and-conference-call); [Benzinga](https://www.benzinga.com/node/63956189). |
| **Unconfirmed** (one aggregator says Wed Dec 16) | **FedEx** (checked; fell 8.2% this week) | Fiscal second-quarter results. Only one third-party site gives a date ([Bullstory](https://bullstory.io/en/stocks/fdx/earnings/2027-q2)); last year's came on Dec 18, 2025. No FedEx announcement was found. |
| Unclear (Dec 17 per one report) | **NVIDIA, AMD** (NVIDIA checked) | Commerce Secretary Lutnick is to testify to senators on chip sales to China. A Dec 10 report gives Dec 17; another article gives Dec 10, so the date is unresolved ([Business Today, 2026-12-10](https://businesstoday.in/world/story/ahead-of-senate-testimony-us-commerce-chief-howard-lutnick-blames-biden-era-memory-loopholes-for-chinese-ai-chip-gains-572257-2026-12-10); [IBTimes UK](https://www.ibtimes.co.uk/lutnick-senate-hearing-nvidia-amd-chips-china-1836269)). |

**Other big reports next week, not among the checked companies:** **Oracle** on Mon Dec 14 after the close, and **Micron** on Thu Dec 17 after the close (options imply about a 9.8% move either way, per one preview). Accenture, General Mills and Cintas report Thursday morning; Carnival and Darden Friday morning. [Finimize](https://finimize.com/content/next-weeks-earnings-calendar-is-heavy-on-big-names); [Unusual Whales, 2026-12-13](https://unusualwhales.com/news/week-ahead-november-ppi-retail-sales-fed-hike-odds-oracle-micron-2026-12-13); [StockTitan calendar](https://www.stocktitan.net/articles/earnings-calendar-week-of-december-14-2026). All search only.

## Market calendar for the week

All five days are **normal hours** (8:30 am to 3:00 pm Central), checked with `market_calendar.py`. Monday's morning report will show Friday Dec 11's close.

| Day | Market | Data and events |
|---|---|---|
| Mon Dec 14 | Normal hours | Oracle results after the close. |
| Tue Dec 15 | Normal hours | **November producer prices (PPI), 7:30 am Central.** Several calendars agree on the date ([Thrive Markets calendar](https://thriveinmarkets.com/ja/calendar/indicator/ppi/), [FinanceCalendar](https://www.financecalendar.com/event/us-producer-price-index-november-2026/)); the BLS page couldn't be opened. |
| Wed Dec 16 | Normal hours | **November retail sales**, plus industrial production (week-ahead previews). FedEx results possibly (unconfirmed). |
| Thu Dec 17 | Normal hours | Accenture, General Mills before the open. **Micron and Nike after the close.** Housing starts. Possibly Lutnick's testimony. |
| Fri Dec 18 | Normal hours | **"Triple witching":** stock options, index options and index futures all expire, usually one of the heaviest trading days of the quarter. One source says the S&P 500's quarterly rebalance takes effect at the same close. Final University of Michigan consumer sentiment. Carnival and Darden results. [ifyouspent.com](https://news.ifyouspent.com/en/news/quad-witching-december-2026-explained). |

The economic-release dates come from week-ahead previews seen through search ([FXEmpire](https://www.fxempire.com/forecasts/article/the-week-ahead-oracle-micron-earnings-and-retail-sales-test-stocks-1651899), [TipRanks, Dec 13](https://www.tipranks.com/news/the-week-that-was-the-week-ahead-macro-and-markets-december-13), [Unusual Whales](https://unusualwhales.com/news/week-ahead-november-ppi-retail-sales-fed-hike-odds-oracle-micron-2026-12-13)).

**Why Friday may be busy on the screen:** triple-witching and index-rebalance days push trading volume up across many stocks at once (as the Nov 30 index change did), so a 1.5× volume reading on Dec 18 is a weaker signal than usual.

**Coming after this week:** Christmas Eve, Thu Dec 24, closes early at noon Central, and the market is closed on Fri Dec 25 and Fri Jan 1 (`market_calendar.py`).

## Market-wide news themes

1. **A second losing week.** S&P 500 -3.2% to 7,066.17, Dow -3.5% to 48,993.88, Nasdaq -2.5% to 23,587.96. Friday was mixed: S&P +0.3%, Nasdaq +1.1%, Dow -0.3%. One summary calls it the second-worst week of 2026 ([La Nación (AP table), 2026-12-11](https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-friday-12112026-nid11122026/); [Nasdaq/Barchart](https://www.nasdaq.com/articles/stocks-finish-higher-price-pressures-ease)). **Checked against FMP:** SPY closed at $705.29, down 3.13% for the week, below both its 50-day ($748.92) and 200-day ($733.24) averages, RSI 36.8.
2. **The Fed raised rates and signalled more.** On Wed Dec 9 the Fed raised its rate by a quarter point to **4.00% to 4.25%**, unanimously. The median forecast shows two more rises in 2027 ([Central Banking](https://www.centralbanking.com/node/7978186); [Greenleaf Trust, 2026-12-09](https://greenleaftrust.com/news/fomc-update-unanimous-raise-two-hikes-signaled-for-2027/)). One prediction market now prices another rise at the Jan 27 meeting at 77%, up from 53% a week earlier (Unusual Whales preview, above; one source only).
3. **Inflation stayed at 3.7%.** November consumer prices fell 0.1% for the month and were up 3.7% over the year; core inflation (leaving out food and energy) was 2.9% (see the Dec 11 daily report for sources). Producer prices on Tuesday are the next reading.
4. **AI worries.** Thursday's drop came with Nscale, a data-center builder backed by NVIDIA, pausing a West Virginia campus meant for Anthropic while it looks for money. NVIDIA filed its late quarterly report on Wednesday saying its internal financial controls "were not effective" (Dec 10 and 11 daily reports). NVIDIA fell 8.1% for the week (RSI 32.6) and TSMC 7.7%. Friday's AP story describes "selling fatigue" and a technical bounce, helped by falling oil and the 10-year Treasury yield easing to 4.86% from 4.93% ([AP via ADN, 2026-12-11](https://www.adn.com/business-economy/2026/12/11/stocks-hold-steadier-as-oil-prices-ease-and-ai-stocks-stop-selling-off-at-least-for-now/)).
5. **Tesla and SpaceX called off merger talks** on Monday, after failing to agree on a price. Tesla fell 10.4% that day and 15.0% for the week (Dec 8 daily report; [CNBC, 2026-12-07](https://cnbc.com/2026/12/07/spacex-and-tesla-terminate-merger-talks.html)).
6. **Oil fell on Friday, with the reason disputed** (see Delta above). Oil company shares fell about 5% and airlines rose.
7. **Big banks under pressure.** Citigroup's finance chief forecast a 10% fall in investment-banking revenue at Tuesday's industry conference; four big banks closed the week with RSI near or below 30 (Dec 9 daily report).

## What the terms mean

- **Volume** is how many shares changed hands. "1.5×" means half again as much as a normal day, which usually means news (or, as on triple-witching days, a lot of contracts expiring at once). **RSI** (0 to 100) measures how strongly the price has risen or fallen over 14 days: 50 to 70 is a steady rise, above 70 is a very fast one ("overheated"), and below 30 is a very fast fall.
- **Moving averages** are the average closing price over the last 50 or 200 days. A price above the 50-day average, with the 50-day above the 200-day, means the price has been trending up for months. A single strong day (like Friday's passes) can tick all three boxes after a weak week, so a pass on one day says less than a pass that repeats.

*This is information, not financial advice. You decide what, if anything, to invest in.*
