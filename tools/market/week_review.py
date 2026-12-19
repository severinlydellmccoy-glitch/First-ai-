#!/usr/bin/env python3
"""Week review for the Market Watcher's Sunday-night report (information only, never advice).

Re-runs the owner's tests (same math as daily_screen.py) on every company the daily screen can check,
for each trading day of one week, by cutting each company's price history off at that day.
Also adds SPY (a fund that tracks the S&P 500) for the week's market move.

Costs about 50 FMP requests (one per company, plus SPY). Every ticker in fmp-not-free.json is skipped,
however old its date: the 30-day re-checks belong to daily_screen.py only (capped there, 40 a run), so this
script never spends requests on them and never rewrites that file.

Usage:  python3 tools/market/week_review.py --start 2026-11-23 --end 2026-11-27 \
            --out investing/weekly/2026-11-29-week-data.json
"""
import argparse, datetime as dt, json, os, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daily_screen as ds  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", required=True)
    ap.add_argument("--end", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--min-cap", type=float, default=50e9)
    ap.add_argument("--budget", type=int, default=120)
    ap.add_argument("--skip-file", default="investing/daily/fmp-not-free.json")
    a = ap.parse_args()
    try: not_free = json.load(open(a.skip_file))
    except (OSError, ValueError): not_free = {}
    uni = ds.universe(a.min_cap) + [{"symbol": "SPY", "name": "SPDR S&P 500 fund (tracks the S&P 500)", "market_cap": 0, "country": ""}]
    out, errors = {}, []
    for c in uni:
        s = c["symbol"]
        if s in not_free and s != "SPY": continue  # any date: re-checks are daily_screen.py's job (capped)
        if ds.CALLS["fmp"] >= a.budget: errors.append(f"{s}: over budget"); continue
        try: bars = ds.history(s)
        except LookupError: errors.append(f"{s}: not in free plan"); continue
        except SystemExit: raise
        except Exception as e: errors.append(f"{s}: {type(e).__name__}"); continue
        days = {}
        for d, *_ in bars:
            if a.start <= d <= a.end:
                m = ds.analyse([b for b in bars if b[0] <= d])
                if m: days[d] = m
        if days: out[s] = {"name": c["name"], "cap": c["market_cap"], "days": days}
        time.sleep(0.25)
    json.dump({"note": f"Owner tests re-run on each trading day {a.start} to {a.end} (same math as daily_screen.py, "
                       f"prices cut off at each day). Made {dt.date.today()} by tools/market/week_review.py. Data, not advice.",
               "fmp_requests": ds.CALLS["fmp"], "errors": errors, "companies": out}, open(a.out, "w"), indent=1)
    dates = sorted({d for v in out.values() for d in v["days"]})
    print("ticker  " + "  ".join(d[5:] for d in dates) + "   (P=passed all, V=high volume only, H=overheated, .=none)")
    for s, v in sorted(out.items()):
        marks = []
        for d in dates:
            m = v["days"].get(d)
            marks.append("  -  " if not m else ("  P  " if m["passes_all"] else "  V  " if m["high_volume"] else "  H  " if m["rsi_overheated"] else "  .  "))
        if any(x.strip() in "PVH" and x.strip() for x in marks): print(f"{s:7} " + "".join(marks))
    print(f"FMP requests: {ds.CALLS['fmp']}. Errors: {errors[:10]}")


if __name__ == "__main__":
    main()
