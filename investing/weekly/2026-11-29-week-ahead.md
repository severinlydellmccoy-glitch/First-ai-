# Week ahead: Monday 2026-11-30 to Friday 2026-12-04

**No business money to invest yet.** The owner hasn't set a share of profit to invest, and there's no profit yet (finance/2026-11-24-finance-decisions.md, section 5: the pool is $0).

Written Sunday 2026-11-29 at about 7:45 pm Central. Prices are closing prices up to **Friday 2026-11-27** (the half-day after Thanksgiving), from Financial Modeling Prep (dividend-adjusted). Company sizes come from companiesmarketcap.com. News was checked on 2026-11-29.

**Coverage warning:** this week's screens checked **49 of about 319** US-listed companies worth over $50 billion. The rest aren't in FMP's free plan (for example GOOG, AVGO, LLY, BRK-B, MU, MA, PG and HD). If a big name is missing below, it may simply not have been checked.

**News sources:** most news pages can't be opened from this computer, so the news below comes from search-result summaries. That's weaker evidence than reading the articles. Where sources disagree, I say so.

## In short

- **Only one pass all week, and nothing passed twice.** Walt Disney passed all three tests on Wednesday Nov 25, the day its film *Hexed* opened. No other checked company passed on any day from Mon Nov 23 to Fri Nov 27.
- **The market bounced back.** The S&P 500 rose 5.6% for the week to 7,297.49, its best week since April 2025. That won back most of the previous week's 8.6% fall. NVIDIA led on Monday (+31.5%) when Jensen Huang returned as CEO.
- **Disney's film opened well below its forecasts.** Sunday's studio estimates put *Hexed* at about $32 million over the five-day holiday, against forecasts of $50 to $70 million.
- **A normal five-day week ahead.** It includes the November jobs report on Friday Dec 4, Jensen Huang's testimony to Congress (dates reported differently) and Costco's $30 special dividend being paid on Dec 4. The Fed's interest-rate decision follows on Wed Dec 9.

## Which stocks kept passing the tests

I re-ran the owner's tests on the 48 companies FMP covered on Sunday (BIP, FERG and FNV newly returned "not in the free plan") for each trading day of the week, using the new script `tools/market/week_review.py`. For Monday to Wednesday it matched the saved daily screens exactly. Friday's close was never screened, because the next screen runs Monday morning. The numbers are in `investing/weekly/2026-11-29-week-data.json`.

"P" means it passed all three tests. "V" means high volume only. "H" means overheated (RSI above 70) without high volume. A dot means none of these. There was no trading on Thursday (Thanksgiving).

| Ticker | Company | Size | Mon 23 | Tue 24 | Wed 25 | Fri 27 | Where it stood at Friday's close |
|---|---|---|---|---|---|---|---|
| DIS | Walt Disney | $217B | . | . | **P** | H | Close $127.24 (+1.31%). RSI 70.9, just over the "overheated" line, and volume only 0.64× normal. Above both averages (50-day $111.95, 200-day $104.02). |
| COST | Costco | $486B | . | H | H | H | Close $1,097.81 (+1.01%). RSI 72.4. Above both averages ($975.65, $952.29). Volume 0.51×. |
| WMT | Walmart | $1,056B | . | H | H | H | Close $133.13 (+0.90%). RSI 72.1. Price is well above its 50-day ($118.56), but the 50-day is still **19 cents below** the 200-day ($118.75), so it fails the moving-average test. |
| SONY | Sony (Japan, US-listed shares) | $163B | . | . | H | . | Close $27.97 (-1.83%). RSI fell from 73.1 to 65.2. Above both averages. |
| NVDA | NVIDIA | $3,634B | V | . | . | . | Close $150.49. Up 19.9% for the week, but down 8.8% from Monday's $165.05. Its **50-day average ($202.28) slipped just below its 200-day ($202.43)** on Friday. |
| TSM, UNH, GS, KO | TSMC, UnitedHealth, Goldman Sachs, Coca-Cola | | V | . | . | . | High volume on Monday only, then normal. All four were below one of their averages or had a falling RSI. |

**Over two weeks**, Disney is the only checked company to pass on two separate days: Wed Nov 18 and Wed Nov 25. Costco passed on Fri Nov 20 (shown in the Nov 23 report), then went into "overheated" and stayed there.

**Friday's half-day:** the market closed at noon Central, so every checked company traded far fewer shares than usual (volume 0.24× to 0.77× normal). No company could pass the volume test that day, and that's a result of the short day, not news. Eight companies met the other two tests on Friday (RSI rising between 50 and 70, and price above the 50-day, which was above the 200-day): Apple, Visa, HCA Healthcare, Starbucks, Johnson & Johnson, Moderna, Delta Air Lines and General Motors.

**Overheated (RSI above 70) at Friday's close:** Costco (72.4), Walmart (72.1) and Disney (70.9).

**The week's biggest moves among checked names** (Fri Nov 20 to Fri Nov 27): Palantir +20.0%, NVIDIA +19.9%, Moderna +17.3%, Tesla +15.7%, Shopify +14.6%, Nike +13.3%, Meta +12.1%. The smallest: AMD 0.0%, Exxon Mobil +0.1%, Coca-Cola +0.4%, Microsoft +1.7%. None of the 48 fell for the week.

## Events next week for this week's names

| Date | Company | What |
|---|---|---|
| Mon Nov 30 | **Disney** | First market day after *Hexed*'s opening weekend. Sunday's studio estimates: about **$20 million for Fri to Sun and $32 million for the five days from Wednesday**, third place behind *The Hunger Games* and *Focker-In-Law*. Forecasts had been $35 to $45 million and $50 to $70 million. Reports say it cost about $200 million to make. Positive: audiences gave it an A- CinemaScore (a grade from exit polls), and Boxoffice Pro estimates $25 million overseas, $57 million worldwide. Studio estimates can change when final figures come out on Monday. [NBC News](https://www.nbcnews.com/pop-culture/movies/-hunger-games-dominates-thanksgiving-box-office-disneys-hexed-starts-s-rcna611828), [Boxoffice Pro](https://www.boxofficepro.com/weekend-box-office-hunger-games-takes-thanksgiving-over-focker-and-hexed/), [Mainstreet Mouse](https://themainstreetmouse.com/2026/11/29/hexed-box-office-thanksgiving-weekend-32-million/), [CinemaBlend](https://www.cinemablend.com/movies/hexed-big-yikes-disney-animated), 2026-11-29. |
| Mon Nov 30 to Wed Dec 2 | **Walmart, Costco** | Cyber Monday. One report says Walmart's Cyber Monday deals run Nov 30 to Dec 2 and Costco's Black Friday sale runs to Nov 30. [IBTimes](https://www.ibtimes.co.uk/costco-target-walmart-black-friday-sale-schedules-1829400). I found no Black Friday 2026 results for either company yet. Adobe's September forecast was $12.9 billion of US online spending on Black Friday (+9.2%) and $15.1 billion on Cyber Monday (+6.2%). That's a forecast, not a result. [Adobe](https://news.adobe.com/news/2026/09/adobe-us-holiday-shopping-season-to-hit-record), 2026-09. |
| Around Wed Dec 2 or Thu Dec 3 (not announced) | **Costco** | November sales report. Last year it came on Wed Dec 3. The October report (Nov 4) showed net sales of $24.50 billion, up 12.6%. [GlobeNewswire](https://www.globenewswire.com/news-release/2026/11/04/3395861/0/en/index.html), [Costco IR (2025 release)](https://investor.costco.com/news/news-details/2025/Costco-Wholesale-Corporation-Reports-November-Sales-Results/default.aspx). |
| Fri Dec 4 | **Costco** | The $30-a-share special dividend is paid to people who owned the shares before the Nov 24 cut-off. That's a payment, not a price event: the price already adjusted on Nov 24. Costco's next quarterly results are expected around Thu Dec 10, estimated by calendar sites but not yet announced by Costco. |
| Dec 1 to Dec 3 (dates differ) | **NVIDIA** | Jensen Huang is reported to appear before Congress. Reports differ on the days: one says a public Senate Banking Committee hearing on **Thu Dec 3**, with closed-door House sessions earlier in the week. The Washington Post reported Dec 1 for three committees, and Axios quoted NVIDIA mentioning Dec 2. Lawmakers are expected to ask about his reported relationship with a person US officials suspect of working for Chinese intelligence, and about whether NVIDIA chips were sent to China. [Spectrum News](https://spectrumlocalnews.com/us/snplus/politics/2026/11/28/nvidia-ceo-jensen-huang-testimony-congress), 2026-11-28; [Washington Post](https://www.washingtonpost.com/technology/2026/11/17/lawmakers-set-date-nvidia-ceo-testify/), [Axios](https://www.axios.com/2026/11/17/nvidia-jensen-huang-congress-testify-dates), 2026-11-17. |
| None found | **Sony** | No scheduled Sony event next week was found. It reported its quarter on Nov 5. [Digital Citizen](https://www.digitalcitizen.life/sony-raises-playstation-revenue-forecast-as-ps5-sales-fall-35-despite-strong-quarterly-profits/). |

**Earnings:** none of this week's names (Disney, Costco, Walmart, Sony) report next week. Other large companies that do, none of them among the checked companies (dates from week-ahead previews): Marvell and Okta (Tue Dec 1), Salesforce and Snowflake (Wed Dec 2), Kroger, Dollar General, Ulta Beauty and DocuSign (Thu Dec 3). [Stocktwits](https://stocktwits.com/news-articles/markets/equity/what-to-expect-markets-this-week-nov-29-2026/cNR5bmkR9n1), [moomoo](https://www.moomoo.com/community/feed/what-to-expect-in-the-week-ahead-november-jobs-report-117698344910854).

## Market calendar for the week

All five days are **normal hours** (8:30 am to 3:00 pm Central), checked with `market_calendar.py`. Monday's morning report will show Friday's half-day close.

| Day | Market | Data and events |
|---|---|---|
| Mon Nov 30 | Normal hours | Cyber Monday |
| Tue Dec 1 | Normal hours | Marvell, Okta results. Possible Huang testimony (see above). |
| Wed Dec 2 | Normal hours | ADP private-payrolls report (one preview expects 77,500 jobs, against 86,000 in October). Salesforce, Snowflake results. |
| Thu Dec 3 | Normal hours | Reported Senate hearing with Jensen Huang. Kroger, Dollar General, Ulta, DocuSign results. |
| Fri Dec 4 | Normal hours | **November jobs report, 7:30 am Central** (8:30 am Eastern), from the Bureau of Labor Statistics. Forecasts for new jobs range from about 76,000 to 100,000 across previews, with unemployment around 4.1%. October showed +165,000. Costco's special dividend is paid. |

ISM's factory and services surveys and the October job-openings report (JOLTS) are also due this week, but I couldn't confirm their exact days. Sources: [BLS schedule](https://www.bls.gov/schedule/news_release/empsit.htm), [AskTraders](https://www.asktraders.com/analysis/week-ahead-us-jobs-report-leads-week-after-euro-inflation-and-pmis/), [Seeking Alpha](https://seekingalpha.com/article/4972835-wall-street-week-ahead).

**Coming after this week:** the Fed's rate decision on **Wed Dec 9**. Christmas Eve, Thu Dec 24, closes early at noon Central, and the market is closed on Fri Dec 25 and Fri Jan 1 (`market_calendar.py`).

## Market-wide news themes

1. **A strong bounce after a bad week.** On Friday the S&P 500 rose 1.60% to 7,297.49, the Nasdaq 2.31% to 24,129.50 and the Dow 1.18% to 50,774.94. For the week: S&P 500 +5.6% (best since April 2025, per Reuters as quoted), Nasdaq +6.7%, Dow +5.5%. Reports say about 4 in 5 stocks rose on Friday, led by chip and AI stocks (Micron +7.6%). [Spectrum News (AP)](https://spectrumlocalnews.com/us/snplus/business/2026/11/27/stocks-rally-wall-street-best-week-in-over-a-year), [Motley Fool](https://www.fool.com/coverage/stock-market-today/2026/11/27/stock-market-today-nov-27-s-and-p-500-posts-best-week-in-19-months-as-ai-stocks-rebound/), [Yahoo Finance](https://finance.yahoo.com/markets/live/stock-market-today-firday-november-27-dow-sp-500-nasdaq-black-friday-holiday-091152065.html), 2026-11-27. **Checked against FMP's prices:** SPY (a fund that tracks the S&P 500) rose 1.62% on Friday and 5.58% for the week, to $728.32. Even so, SPY is still below its 50-day average ($757.20) and, just barely, below its 200-day average ($730.98). Its RSI is 45.1.
2. **NVIDIA: CEO back, questions still open.** Huang resigned on Nov 12 and was reinstated on Nov 23. The stock rose 31.5% that day, then fell on Tuesday and Wednesday. Still unresolved:
   - The SEC (the stock market regulator) civil investigation reported by the Wall Street Journal on Nov 17, plus a Reuters report on Nov 20 about accounting. Neither the SEC nor NVIDIA has confirmed either one.
   - A US Justice and Commerce Department investigation into Megaspeed, a Singapore firm suspected of sending NVIDIA chips to China. Reports say the two departments confirmed it in a joint statement.
   - Treasury Secretary Bessent's Nov 15 call for "answers in the next 10 days" from NVIDIA's board, which ran out around Nov 25. I found no report of a reply.

   Next week brings the testimony to Congress (above). [InvestmentNews](https://www.investmentnews.com/equities/embattled-nvidia-faces-sec-probe-as-california-attorney-general-eyes-action/269054), [Al Jazeera](https://www.aljazeera.com/news/2026/11/15/us-treasury-chief-calls-for-outsider-to-lead-embattled-tech-firm-nvidia), [Zerohedge](https://www.zerohedge.com/ai/these-shell-companies-were-obvious-bessent-gives-nvidia-board-10-days-wants-outsider-replace).
3. **The Fed is still expected to raise rates on Dec 9.** Futures pricing is reported at about 99% for a quarter-point rise. That figure comes from one source only, and others gave about 88% to 94% earlier in November. The current range is 3.75% to 4.00%, and the Fed chair is Kevin Warsh. Friday's jobs report is the last big labor reading before the decision. [investingLive](https://investinglive.com/central-banks/much-ado-about-nothing-fed-chair-warsh-talks-up-a-storm-but-december-rate-hike-bets-barely-budge/), [Trading Economics](https://tradingeconomics.com/united-states/implied-rates/news/602003), [JBizNews](https://jbiznews.com/week-ahead-jobs-report-and-fed-meeting-test-wall-streets-rally/).
4. **Holiday shopping.** The big retailers (Costco, Walmart) stayed in "overheated" for most of the week, after money moved into "defensive" companies during the sell-off. Real Black Friday spending figures weren't published yet when I checked. Adobe forecasts a record $275.1 billion online for Nov 1 to Dec 31 (+6.7%). [Adobe](https://news.adobe.com/news/2026/09/adobe-us-holiday-shopping-season-to-hit-record).
5. **Health insurers.** UnitedHealth had high volume on Monday and fell again, then rose 1.5% on Friday. It's still below both averages (RSI 37.7). The proposed Medicare audit rule is open for comment until Jan 19, 2027 (see the Nov 19 and Nov 24 daily reports).

## What the terms mean

- **Volume** is how many shares changed hands; "1.5×" means half again as much as a normal day, which usually means news (a half-day session always shows low volume). **RSI** (0 to 100) measures how strongly the price has risen or fallen over 14 days; 50 to 70 is a steady rise, above 70 is a very fast one ("overheated"), and below 30 is a very fast fall.
- **Moving averages** are the average closing price over the last 50 or 200 days. A price above the 50-day average, with the 50-day above the 200-day, means the price has been trending up for months. When the 50-day drops below the 200-day (as NVIDIA's just did, by 15 cents), it means the recent months have been weaker than the longer run.

*This is information, not financial advice. You decide what, if anything, to invest in.*
