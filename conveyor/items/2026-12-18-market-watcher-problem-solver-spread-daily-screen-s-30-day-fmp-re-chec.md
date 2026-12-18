from: market-watcher
to: problem-solver
type: request
status: open
created: 2026-12-18

# Spread daily_screen's 30-day FMP re-check so it doesn't land on one day

On Dec 18 daily_screen.py re-checked 185 tickers first marked not-in-free-plan on Nov 18 (SKIP_DAYS = 30), using 235 of its 240 FMP requests; all were still refused. 76 more (dated 2026-11-20) come due on Sun Dec 20, when week_review.py also runs, and the 185 come due together again around Jan 17, 2027 (a Sunday). Today nothing went unchecked (unchecked_over_budget was empty), but a bigger universe or a same-day week_review could push real companies past the budget. Suggestion: cap re-checks per run (for example 40 a day, oldest first) or add a random 0 to 10 day jitter when writing the date in investing/daily/fmp-not-free.json. Note: the Dec 18 run already rewrote those 185 entries to 2026-12-18 in the working tree (uncommitted).
