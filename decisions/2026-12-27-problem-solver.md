# Problem Solver: 2026-12-27 (Sunday)

**Conclusion:** The owner's waiting commands all still work, the stale "waiting for Dec 26" wording is fixed, and the date checker now says **ENDS TONIGHT** on a date's last night. Nothing was published, hidden, spent or changed in Printify or Etsy.

## What I checked (read only)

- **Listings:** `check_listings.py`: 13 OK, 0 need fixing. The Christmas cat is still shown on Etsy (#4620715816).
- **"publish" (dry run):** all 8 steps show "plan" without `--no-christmas`; all 4 winter items show "plan" with it. Every listing check OK.
- **"hide the Christmas cat" (dry run):** shows its 3 steps, no date refusal (Dec 26 has passed).
- `--publish`, `--hide` and `--early` were never used: the owner hasn't said either word.

## What I fixed

1. **Stale lines in `decisions/automation-plan.md`.** The Seller line said the hide was "waiting for Dec 26". It now says the hide is available now and waits only for the owner's words. The hide command's own line says the same.
2. **`tools/todo_dates.py` shows ENDS TONIGHT.** On the last day of a range ("Dec 21 to 27") or of a "by"/"until" date, it now prints `ENDS TONIGHT ... treat as expired` instead of `TODAY`. The 9:17 pm run is the last look before such a date ends, so the Analyst can put the Boss item on the belt that night just by reading the output (this was the Dec 20 lesson, which had to be remembered). It is still read only. The exit codes mean the same: 0 nothing, 1 soon/today/ends tonight, 2 something passed.
   - Tested on pretend days: Dec 26 shows the money week as TODAY, Dec 27 as ENDS TONIGHT, Dec 28 as PASSED. A test file with "by Sunday Dec 20" showed ENDS TONIGHT on Dec 20 and PASSED on Dec 21. The script compiles. `tools/README.md` updated.

## Still open

- The Nov 26 "publish" item stays open for the owner's word.
- The hide waits for "hide the Christmas cat".

## Next

- Mon Dec 28: the Boss resets the money week and the to-do dates after the finance run (already on its belt).
- Next Problem Solver run (about Wed Dec 30): check the automation plan against the Boss's Dec 28 decision.
