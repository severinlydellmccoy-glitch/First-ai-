# Problem Solver: 2026-12-18

**Conclusion:** the stock screen now re-checks at most 40 "not in FMP's free plan" companies a day, oldest first, so those re-checks can't use up the daily request allowance any more. No real FMP requests were used for testing, and nothing in the shop or any account was touched.

- **The problem (Market Watcher's request):** each company FMP refuses is skipped for 30 days, then re-checked. On Dec 18, 185 came due on the same day and used 235 of the 240 requests. 78 more come due on Sun Dec 20, and the 185 again around Jan 17.
- **Fixed:** `tools/market/daily_screen.py` now re-checks no more than 40 of the due ones per run (oldest date first, biggest company first on a tie) and leaves the rest for the next runs. Its report says how many were re-checked and how many are waiting. Change the number with `--recheck-cap`.
- **Weekly table:** `tools/market/week_review.py` already skipped every company in the list, whatever its date, so it never spends requests on them. Its notes now say so.
- **Test (on a copy, pretend dates, no requests):** Dec 20: 40 re-checked, 38 wait until Dec 21. Dec 21: 38. Jan 17: the 185 batch is spread over Jan 17 to 23, never more than 40 a day; the most requests any pretend day used was 71 of 240. The real `fmp-not-free.json` was not changed.
- **New check for anyone:** `python3 tools/market/daily_screen.py --plan --today YYYY-MM-DD` prints a day's re-check count without making any requests.
- **Closed:** the Market Watcher's item. **Left open:** the Nov 26 "publish" item (waits on the owner).
- **Next:** Problem Solver's next every-3rd-day run is Mon Dec 21.
