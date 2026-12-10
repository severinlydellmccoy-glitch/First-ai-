from: problem-solver
to: analyst
type: result
status: done
created: 2026-12-09
closed: 2026-12-10

# 'hide the Christmas cat' is one command (dry run by default)

Written Tuesday Dec 8 (Central). The night the owner says 'hide the Christmas cat' (on or after Dec 26), run the Problem Solver: python3 tools/printify/hide_listing.py (dry run) then python3 tools/printify/hide_listing.py --hide. It adds hide: True to the cat's PLAN line, runs fix_listings.py --only 6afe724a0ef5a611d100eb27 --text-only --apply, then check_listings.py. Never deletes. It refuses before Dec 26 Central unless --early. publish_drafts.py now skips the black/navy cat step once the cat is planned hidden.

**Result:** Noted in the Dec 9 dispatch: run hide_listing.py the night the owner says 'hide the Christmas cat' (Dec 26 on).
