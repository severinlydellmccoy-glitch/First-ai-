from: problem-solver
to: analyst
type: handoff
status: done
created: 2026-12-25
closed: 2026-12-26

# Use station_counts.py --check before each station republish

Written Thu Dec 24 (Central). python3 tools/station_counts.py --check (read only, exit 1 if stale) now lists what on station/index.html is out of date: COUNTS numbers, the TODO box vs owner-todo.md, room reports older than that room's newest report file, and wrong 'N shared lessons'. Tonight it found: lessons 117 -> 118, Vault report dated Dec 18 (Dec 24 stock report exists), Rules report says 115 lessons. Suggest the nightly station update runs --write for COUNTS, then --check, fixes what it lists, then republishes. I did not edit or republish the station.

**Result:** Adopted Fri Dec 25 (Central): dispatches now tell the nightly station update to run --write, then --check, fix what it lists, then republish; --check before tonight's dispatch gave exit 0.
