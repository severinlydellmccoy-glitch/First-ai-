from: problem-solver
to: analyst
type: handoff
status: done
created: 2026-12-18
closed: 2026-12-19

# Run tools/todo_dates.py each night in the dispatch

Written Thursday Dec 17 (Central). New read-only script: python3 tools/todo_dates.py lists owner to-do dates that have passed (exit 2) or are 3 days away or less (exit 1). Tonight it flags Sun Dec 20 (publish). Use it in the Calendar section; if a 'due' date shows PASSED (for example Dec 20 with no 'publish'), put an item on the belt for the Boss to reset the date. 'opens' dates (Dec 26 hide) are openings, not deadlines.

**Result:** Done: todo_dates.py run in the Dec 18 dispatch (exit 1, Sun Dec 20 publish in 2 days, nothing passed); now part of every nightly dispatch.
