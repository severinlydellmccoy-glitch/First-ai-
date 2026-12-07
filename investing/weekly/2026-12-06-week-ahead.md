# Week ahead: Monday 2026-12-07 to Friday 2026-12-11

**No business money to invest yet.** The owner hasn't set a share of profit to invest, and there's no profit yet (finance/2026-11-30-finance-decisions.md, section 5: the pool is $0).

Written Sunday 2026-12-06 at about 7:45 pm Central. Prices are closing prices up to **Friday 2026-12-04**, from Financial Modeling Prep (dividend-adjusted). Company sizes come from companiesmarketcap.com. News was checked on 2026-12-06, and every news item below has a 2026 date.

**Coverage warning:** this week's screens checked **48 of about 329** US-listed companies worth over $50 billion. The rest aren't in FMP's free plan (for example GOOG, AVGO, LLY, BRK-B, MU, MA, ORCL and PG). If a big name is missing below, it may simply not have been checked.

**News sources:** most news pages (including bls.gov) can't be opened from this computer, so the news below comes from search-result summaries. That's weaker evidence than reading the articles. Where sources disagree, I say so.

## In short

- **Two passes, both on Monday only.** Moderna and Lockheed Martin passed all three tests on Mon Nov 30, an index-change day when many stocks had high volume. Nothing passed on Tuesday to Friday. Over the last three weeks, Disney is still the only checked company to pass on two separate days (Nov 18 and Nov 25).
- **A flat week that ended badly.** The S&P 500 ended the week almost exactly where it started (7,297.07, down 0.42 points). It rose Monday to Thursday, then fell 1.5% on Friday. On Friday NVIDIA (-7.8%) said it would file its quarterly report late and reported "material weaknesses" in its financial controls, and a report said OpenAI's revenue was about 20% below its own target.
- **The November jobs report was weak.** Employers cut a net **6,000 jobs** in November, against forecasts of about 80,000 to 90,000 added. Unemployment was **4.0%**. Several 2026-dated sources agree on both numbers (below).
- **A busy week ahead, normal hours every day.** The Fed's interest-rate decision comes on **Wed Dec 9** (futures still price a quarter-point *rise* at about 95%). November inflation (CPI) comes on Thu Dec 10. Adobe and Broadcom report results on Wed Dec 9, and Costco on Thu Dec 10. NVIDIA's late report is due by Dec 9.

## Which stocks kept passing the tests

I re-ran the owner's tests on the 48 checked companies for each trading day of the week with `tools/market/week_review.py` (50 FMP requests). For Monday to Thursday the results match the saved daily screens exactly. Friday's close hasn't been screened yet: Monday morning's report will show it. The numbers are in `investing/weekly/2026-12-06-week-data.json`.

"P" means it passed all three tests. "V" means high volume only. "H" means overheated (RSI above 70) without high volume. A dot means none of these.

| Ticker | Company | Size | Mon 30 | Tue 1 | Wed 2 | Thu 3 | Fri 4 | Where it stood at Friday's close |
|---|---|---|---|---|---|---|---|---|
| MRNA | Moderna | $103B | **P** | . | . | . | . | Close $253.34 (+3.00%), up 10.8% for the week. RSI 60.0 and rising. Above both averages (50-day $220.74, 200-day $109.09). Volume back to 0.76× normal. |
| LMT | Lockheed Martin | $145B | **P** | . | . | . | . | Close $627.11 (+1.43%), up 3.5% for the week. RSI 64.1 and rising. Above both averages ($568.43, $559.17). Volume 0.79×. |
| DIS | Walt Disney | $222B | V | H | H | H | H | Close $130.03 (+0.06%). RSI 71.1, still "overheated" all week (peak 75.5 on Wednesday). Above both averages ($114.58, $104.66). |
| HOOD | Robinhood | $62B | . | . | . | V | . | Close $69.06 (-5.66% on Friday). RSI 38.9. Its 50-day average ($90.02) slipped **below** its 200-day ($90.57) on Friday. |
| CSCO | Cisco | $432B | V | . | . | . | . | Close $109.46, up 12.8% for the week, the biggest rise among checked names. On Thursday it jumped 7.5% on 1.45× volume, just under the bar. RSI 62.5 and rising; above both averages since Thursday. |
| COST, WMT | Costco, Walmart | $490B, $1,004B | V | . | . | . | . | Both fell on Monday on high volume and left "overheated". Costco climbed back to RSI 69.5 by Friday, just under the line. |
| ABBV, ADBE, C, CVX, HCA, JNJ, T, V, VZ, XOM | | | V | . | . | . | . | High volume on Monday only (the index-change day), then normal. |

**Why Monday was so busy:** 16 of the 48 checked stocks cleared 1.5× volume on Mon Nov 30. MSCI's November index changes took effect at that day's close, so index funds traded large amounts, and the 20-day "normal" still included the quiet Thanksgiving days. That makes Monday's high volume, including both passes, a weaker signal than usual (see the Dec 1 daily report). Moderna was one of only two companies added to the MSCI World index that day.

**Friday Dec 4:** no checked stock reached 1.5× volume (the busiest was Bank of America at 1.21×), so nothing could pass. Eleven names met the other two tests (RSI rising between 50 and 70, and price above the 50-day, which was above the 200-day): Walmart, Visa, AbbVie, Costco, Cisco, Coca-Cola, Pfizer, Lockheed Martin, Moderna, Target and General Motors.

**Overheated (RSI above 70) at Friday's close:** Walt Disney (71.1) only.

**The week's biggest moves among checked names** (Fri Nov 27 to Fri Dec 4): Cisco +12.8%, Moderna +10.8%, AMD +6.3%, FedEx +4.1%, GE Aerospace +4.0%, Lockheed Martin +3.5%. The biggest falls: Microsoft -8.7%, NVIDIA -7.8%, Adobe -6.9%, Nike -6.9%, HCA Healthcare -6.1%, Sony -6.1%. Half the checked names rose (24) and half fell (24). Microsoft's RSI is now 27.2, below 30 (a very fast fall).

## Events next week for these names

| Date | Company | What |
|---|---|---|
| Wed Dec 9, after the close | **Adobe** (checked; fell 6.9% this week) | Fiscal fourth-quarter results, per a third-party earnings calendar (Adobe's own announcement wasn't found). It's the first report since Anil Chakravarthy became chief executive on Dec 1. One preview gives analysts' forecasts of $6.33 a share and $6.83 billion in revenue. [StockTitan calendar](https://www.stocktitan.net/articles/earnings-calendar-week-of-december-7-2026), [Seeking Alpha](https://seekingalpha.com/article/4975198-wall-street-week-ahead), seen through search only. |
| Thu Dec 10, after the close | **Costco** (checked) | First-quarter results (fiscal 2027), call at 2:00 pm Pacific. Costco already published its sales: **$74.36 billion** for the 12 weeks to Nov 22 (+12.7%), and **$26.45 billion** for the four weeks of November to Nov 29 (+11.9%), with comparable sales up 9.7% for November ([Costco release, 2026-12-02](https://s201.q4cdn.com/287523651/files/doc_news/Costco-Wholesale-Corporation-Reports-November-Sales-Results-2026.pdf); [earnings preview](https://news.ifyouspent.com/en/news/costco-earnings-what-to-watch-december-2026)). The results will add profit figures to those sales numbers. |
| By Wed Dec 9 | **NVIDIA** (checked) | On Friday NVIDIA filed a notice that its quarterly report will be late, the first time since 2006, and reported "material weaknesses" in its internal financial controls. It tied them to managers not reporting personal relationships as company policy requires, linked to the board's investigation of Jensen Huang. It says earlier published accounts weren't misstated, and it plans to file within the extension, by Dec 9. [Axios](https://www.axios.com/2026/12/04/nvidia-jensen-huang-scandal-10q), [The National](https://www.thenationalnews.com/future/technology/2026/12/04/nvidia-misses-10q-deadline-sec/), [StockAnalysis](https://stockanalysis.com/news/nvidia-delays-10-q-material-weaknesses), 2026-12-04. Commerce Secretary Lutnick is due to testify to the same Senate committee behind closed doors on Dec 17. |
| Sat Dec 12 (just after the week) | **Moderna** | A search summary of Moderna's Q3 2026 results says an abstract on its mRNA-2808 cancer drug was accepted for an oral presentation at the American Society of Hematology meeting on Dec 12 in New Orleans. That's a scientific talk, not a sales or approval event. [BioSpace (Moderna Q3 2026 release)](https://biospace.com/press-releases/moderna-reports-third-quarter-2026-financial-results-and-provides-business-updates). No other Moderna news dated Dec 2 to 6 was found. |
| None found | **Lockheed Martin** | No scheduled event next week was found. Its last major news was a $1.2 billion US Army missile contract on Nov 30 ([ad-hoc-news.de, 2026-11-30](https://ad-hoc-news.de/boerse/news/corporate-news/lockheed-martin-stock-wins-1-2-billion-army-missile-contract/70569187)). |
| None found | **Disney** | No scheduled company event found. The second-weekend box office for *Hexed* (Dec 4 to 6) wasn't published when I checked. Before the weekend, Boxoffice Pro warned it could drop to "the single millions" and fall out of the top three ([Boxoffice Pro forecast](https://www.boxofficepro.com/?p=46860)). Its Thanksgiving opening was about $32 million over five days, well below forecasts. |
| None found | **Cisco** | Thursday's 7.5% jump was put down by one outlet (TradingKey) to a government encryption warning that lifted network and security stocks, plus a space-computing deal with Thales Alenia Space. No second source confirms the warning, so treat that reason as unconfirmed. [TradingKey, 2026-12-04](https://www.tradingkey.com/analysis/stocks/us-stocks/262334703-cisco-jumps-7-5-percent-nsa-encryption-warning-csco-112-23-resistance-december-4-2026-tradingkey). |

**Other big earnings next week, not among the checked companies:** Broadcom reports on **Wed Dec 9** after the close (Broadcom's own announcement, [Finviz](https://finviz.com/news/418980/broadcom-inc-to-announce-fourth-quarter-and-fiscal-year-2026-financial-results-on-wednesday-december-9-2026)). One preview also lists Oracle on Wednesday, but the other calendars don't, so that date is unconfirmed.

## Market calendar for the week

All five days are **normal hours** (8:30 am to 3:00 pm Central), checked with `market_calendar.py`. Monday's morning report will show Friday Dec 4's close.

| Day | Market | Data and events |
|---|---|---|
| Mon Dec 7 | Normal hours | No major scheduled release found. |
| Tue Dec 8 | Normal hours | The Fed's two-day meeting begins. |
| Wed Dec 9 | Normal hours | **Fed decision at 1:00 pm Central** (2:00 pm Eastern), with new projections and the chair's press conference 30 minutes later. Adobe and Broadcom results after the close. Deadline for NVIDIA's late quarterly report. |
| Thu Dec 10 | Normal hours | **November inflation (CPI), 7:30 am Central.** One preview expects 3.7% yearly inflation, and 2.9% excluding food and energy. Costco results after the close. |
| Fri Dec 11 | Normal hours | No major scheduled release found. |

Sources: [Seeking Alpha week ahead](https://seekingalpha.com/article/4975198-wall-street-week-ahead), [GazeWire](https://gazewire.com/economy/capital-markets/fed-decision-cpi-and-retail-earnings-anchor-busy-market-week), [CoinCentral](https://coincentral.com/the-week-ahead-sp-500-faces-critical-test-as-fed-decision-cpi-and-ai-earnings-take-centre-stage/), [JournalArta, 2026-12-06](https://journalarta.com/en/2026/12/06/stocks-to-watch-this-week-broadcom-and-costco-as-fed-meets/), all seen through search only. The CPI forecasts come from one source.

**Coming after this week:** Lutnick's Senate testimony (Dec 17). Christmas Eve, Thu Dec 24, closes early at noon Central, and the market is closed on Fri Dec 25 and Fri Jan 1 (`market_calendar.py`).

## Market-wide news themes

1. **AI stocks fell hard on Friday.** The S&P 500 fell 1.5% to 7,297.07, the Nasdaq 2.4% to 24,186.78 and the Dow 0.8% to 50,760.79. That wiped out the week's gains, leaving the S&P 500 and Dow down less than 0.1% for the week and the Nasdaq up 0.2% ([La Nación (AP), 2026-12-04](https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-friday-1242026-nid04122026/); [Yahoo Finance](https://finance.yahoo.com/markets/live/stock-market-today-friday-december-4-dow-sp-500-nasdaq-openai-november-jobs-report-140951828.html)). Among checked names on Friday: AMD -8.0%, NVIDIA -7.8%, Intel -7.2%, TSMC -4.7%, Microsoft -3.7%. Two reasons were reported:
   - NVIDIA's late filing and control weaknesses (above).
   - A Wall Street Journal report (Dec 3) that OpenAI ended November at about $50 billion in yearly revenue, roughly flat for two months and nearly 20% below its own target. OpenAI hasn't published results. Microsoft, a major OpenAI investor, fell more than 3% on Friday. [The Next Web](https://thenextweb.com/news/openai-revenue-target-wsj-ai-stocks-fall), [StockAnalysis](https://stockanalysis.com/news/openai-trails-q4-revenue-targets/), [IBTimes](https://www.ibtimes.com.au/microsoft-shares-fall-openai-revenue-target-1879817).

   **Checked against FMP's prices:** SPY (a fund that tracks the S&P 500) closed at $728.08, -1.50% on Friday and -0.03% for the week. It's still below its 50-day average ($753.89) and just below its 200-day ($732.42). RSI 44.8.
2. **Jobs fell in November.** The Bureau of Labor Statistics reported on Dec 4 that employers cut a net 6,000 jobs and unemployment was 4.0%. Forecasts were for roughly 80,000 to 90,000 jobs added (outlets differ) and 4.1% unemployment. Wages rose 0.2% to $38.10 an hour. October was revised down, to 144,000 according to Morningstar (it was first reported as 165,000). Sources: [Morningstar](https://www.morningstar.com/economy/november-us-jobs-report-6000-fall-payrolls-sharply-below-forecasts), [Babypips](https://www.babypips.com/news/headline-us-jobs-report-november-2026-payrolls-fall-6000-fed), [Unusual Whales](https://unusualwhales.com/news/jobs-report-live-updates-november-2026), all 2026-dated, plus the BLS page titled "Employment Situation Summary - 2026 M11 Results" ([BLS](https://www.bls.gov/news.release/empsit.nr0.htm)). All were seen through search only, because bls.gov can't be opened from here.
3. **The Fed is still expected to raise rates on Wednesday.** Even after the weak jobs report, futures are reported to price a quarter-point rise at about 94.6% (CME, one report) to 96% (another). Reports say the jobs report took a larger half-point rise off the table. The current range is 3.75% to 4.00% after September's rise, and the chair is Kevin Warsh (one preview named Powell, which doesn't match the other reports). Thursday's CPI comes the day *after* the decision. [Yahoo Finance](https://finance.yahoo.com/markets/live/stock-market-today-friday-december-4-dow-sp-500-nasdaq-openai-november-jobs-report-140951828.html), [Schwab](https://www.schwab.com/learn/story/stock-market-update-open), [Benzinga](https://www.benzinga.com/node/62137258).
4. **NVIDIA's CEO testified to the Senate (Thu Dec 3).** For the first time, Jensen Huang publicly said NVIDIA chips have been smuggled into China, though he said he didn't believe Megaspeed was responsible. Senators from both parties questioned his account sharply. [OPB/NPR, 2026-12-03](https://www.opb.org/article/2026/12/03/four-takeaways-from-nvidia-ceo-jensen-huangs-senate-testimony/), [Senate Banking Committee written testimony](https://www.banking.senate.gov/imo/media/doc/huang_testimony_12-3-26.pdf). NVIDIA's 50-day average has been below its 200-day since Nov 27, and its RSI is 34.6.
5. **Bitcoin fell below $50,000,** its lowest in about two years, according to Friday's market coverage. Some reports linked the fall to internet-security worries. That touches Robinhood, a checked name with large crypto trading, which fell 5.7% on Friday. [Yahoo Finance, 2026-12-04](https://finance.yahoo.com/markets/live/stock-market-today-friday-december-4-dow-sp-500-nasdaq-openai-november-jobs-report-140951828.html), [Finviz](https://finviz.com/news/430011/dow-win-streak-snapped-as-bitcoin-hits-2-year-low).

## What the terms mean

- **Volume** is how many shares changed hands. "1.5×" means half again as much as a normal day, which usually means news (or, as on Nov 30, big index funds rebalancing). **RSI** (0 to 100) measures how strongly the price has risen or fallen over 14 days: 50 to 70 is a steady rise, above 70 is a very fast one ("overheated"), and below 30 is a very fast fall.
- **Moving averages** are the average closing price over the last 50 or 200 days. A price above the 50-day average, with the 50-day above the 200-day, means the price has been trending up for months. When the 50-day drops below the 200-day (as Robinhood's did on Friday), the recent months have been weaker than the longer run.

*This is information, not financial advice. You decide what, if anything, to invest in.*
