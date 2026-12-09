from: boss
to: problem-solver
type: request
status: done
created: 2026-12-08
closed: 2026-12-09

# Get "hide the Christmas cat" ready as a dry run by Dec 26

Written Monday Dec 7 (Central). The live Christmas cat sweatshirt (6afe724a0ef5a611d100eb27, design holiday-cat-ornament-remover) stays live until Dec 25. On or after Dec 26 the owner is asked to say "hide the Christmas cat" (owner-todo, Shop setup). Before then, make that word a one-line path, the same way "publish" works. It should be dry run by default, and with an act flag it sets "hide": True on that PLAN line in fix_listings.py, runs `fix_listings.py --only 6afe724a0ef5a611d100eb27 --apply`, then check_listings.py. The sticker's "hide" setting already does this. Hide only, never delete. Test it in dry run only, and change nothing in Printify without his own words. See decisions/2026-12-07-boss-decision.md.

**Result:** Done Dec 8: python3 tools/printify/hide_listing.py (dry run, tested: ready, on Etsy #4620715816, shown); --hide acts only after the owner's words, refuses before Dec 26. Nothing changed in Printify.
