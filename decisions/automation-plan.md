# Automation plan

How close the business is to running itself. Update this whenever something gets automated or a new manual step appears.

**Target:** one weekly autopilot run: Scout and Prospector → judges → Underboss → Boss → Artist → Producer → Seller publishes via Printify → Analyst reads orders and profits → Boss updates the to-do list, the station and a weekly report. Orders print and ship themselves through Printify.

## Automated now

- [x] Market research with judges (Scout, Prospector), run on request
- [x] Quality check and decisions (Underboss, Boss), run on request
- [x] Owner to-do list, kept current by the Boss
- [x] Designs drawn and rendered print-ready (Artist, `art/source/build.js`)
- [x] **Daily cycle (every 24 hours, 9:17 pm Central):** the Analyst (Observatory) decides each day which agents need to run (`decisions/YYYY-MM-DD-dispatch.md`), then the chosen ones run in order, with a phone notification. Replaced the 72-hour cycle on 2026-11-18 at the owner's request.
- [x] **Conveyor:** agents pass hand-offs, problems and lessons to each other through `conveyor/` every run
- [x] **Market Watcher:** daily stock report on market days at 7:45 am Central, plus a Sunday-night week-ahead report. FMP free key working since 2026-11-18, but the free plan covers only about 44 of 240 companies (problem raised with the Problem Solver 2026-11-19). The screen now also saves an overheated list, and since Nov 19 it remembers the free-plan gaps and skips them, so its daily allowance now reaches every company FMP's free plan covers (about 125 of 312, up from 44). Full coverage needs a second data source, which the owner has to choose (`decisions/owner-todo.md`).
- [x] **Weekly stock table (Nov 29):** `tools/market/week_review.py` re-runs the tests for every day of the week in one command (it replaces the hand-written re-run from Nov 22), so the Sunday week-ahead report only needs the news part done by hand.
- [x] **Market holidays (Nov 22):** `tools/market/market_calendar.py` holds the NYSE holidays and early closes through 2027. The Market Watcher checks it first; on a holiday it writes a two-line "market closed" note and makes no data requests (`daily_screen.py` also refuses to run). Needs the next year added each December.
- [x] **Dividend-adjusted prices (Nov 22):** the stock screen now uses FMP's dividend-adjusted prices (free plan, same request count), so a dividend such as Costco's $30 special one doesn't look like a price drop.
- [x] **Spread-out FMP re-checks (Dec 18):** `daily_screen.py` re-checks at most 40 not-in-free-plan tickers a run once their 30 days are up, oldest first, and leaves the rest for later runs, so a batch like the 185 due around Jan 17 takes about 6 days at 40 requests or fewer each instead of eating one day's allowance. `week_review.py` never re-checks them. `daily_screen.py --plan --today YYYY-MM-DD` shows a day's count without any requests.
- [x] **Problem Solving Division:** the Problem Solver automates one or two manual jobs per cycle, under the owner's standing permission (`rules/working-with-me.md`, rule 6)

## Still manual: next to automate

- [x] **Printify connection** works (Nov 18). Agents can read and update products.
- [x] **Listing fixer:** `tools/printify/fix_listings.py` puts the right design on each color and our titles and tags, then publishes
- [ ] **Seller agent:** create products in Printify from `art/final/` and publish to Etsy, as drafts at first and full auto once trusted. *Half done (Nov 19):* `tools/printify/create_drafts.py` sets up a new product as an unpublished draft, copying blank, colors and prices from a live product, with the right design per color. First use: the cat hoodie. Nov 22: dachshund sweatshirt and hoodie drafts made the same way (copy read straight from the Producer's `media/final/` files). Nov 23: book design 2 ("Blanket. Cocoa. chapter twelve.") sweatshirt and hoodie drafts the same way, two days before the Nov 25 due date. Publishing still waits for the owner's yes.
- [x] **Producer agent** (`.claude/agents/producer.md`, Nov 19): listing text, Pinterest pins, short-video scripts and captions. The owner still posts pins and videos by hand.
- [x] **Listing check** (`tools/printify/check_listings.py`, Nov 19): the Analyst checks every product's title, tags and design-per-color each day, read only. Etsy itself can't be read from the cloud, so this checks what Printify sent to Etsy.
- [ ] **Pinterest posting:** Pinterest has an official API, but it needs an owner-created Pinterest business account and app approval. Until then the owner posts the Producer's pins.
- [x] **New listing defaults:** new products read title, tags and description from their `media/final/` listing file (Nov 22). *Done Dec 4:* `create_drafts.py --apply` now adds each new product id to `fix_listings.py`'s `PLAN` itself, with `"draft": True` and its listing file, so the daily check and `publish_drafts.py` know it with no hand edit. If a draft is already in Printify but missing from `PLAN`, `--apply` adds it too. Tested on a copy of the file only (no product created).
- [x] **Finance Operator agent** (Observatory): weekly sales report, profit breakdown, budget check and investment pool. It needs Printify access for orders and the owner's Etsy numbers.
- [x] **One-command publish (Dec 1):** `tools/printify/publish_drafts.py --publish` publishes the 7 drafts and switches on black and navy on the cat sweatshirt, in the Boss's order, when the owner says "publish". Dry run by default; skips anything the listing check flags; updates `fix_listings.py` so the daily check expects the new listings. Tested in dry run only (all 8 steps ready). Replaces 7 separate `fix_listings.py --only ID --apply` runs plus hand edits.
- [x] **Change one product at a time (Nov 20):** `fix_listings.py --only ID --text-only --apply` updates just that product's title, tags and description, with no design uploads and no republishing of the live listings. Used to put the Producer's hoodie copy on the cat hoodie draft.
- [ ] **Analyst agent:** read Printify orders and profits each week, compare them with ad spend, and feed the results to the Scout.
- [ ] **Weekly schedule:** one scheduled run that chains every agent, plus a report to the owner (phone notification).
- [ ] **Order fulfillment:** turn on "auto-approve orders" in Printify (an owner setting).
- [ ] **Station map:** update automatically at the end of each run. *Half done (Dec 14):* `python3 tools/station_counts.py` counts every `COUNTS` number from the repository (open belt items, lessons, research reports, judge votes, art and media files) and shows which ones differ from the page; `--write FILE` changes only the `COUNTS` line. Tested on a copy only. It found 7 of 10 numbers on the page were out of date (the media ones had been stuck since Nov 20). Still by hand: the room reports, `TODO`, and republishing to the station link.
- [x] **Use the counter in the nightly cycle (Dec 14):** the Boss said yes on Dec 14 (`decisions/2026-12-14-boss-decision.md`). At the nightly station update, the main session runs `python3 tools/station_counts.py --write station/index.html` after that night's belt items are closed, instead of counting by hand, then republishes. Only the `COUNTS` line changes; the room reports, the to-do box and republishing are still done by hand.
- [ ] **Stock data for the big names FMP's free plan leaves out** (GOOG, AVGO, LLY and about 185 more). No other price source is reachable from this cloud yet; it needs the owner to pick one (free or paid) and allow its web address in the cloud's network settings.
- [ ] **Printify shipping prices:** Printify's old shipping lookup now answers empty, so the profit sheet falls back to the newer one, which shows higher sweatshirt shipping ($8.79 vs $7.39). The Profit Analyst should confirm which is right.

- [x] **Add new drafts to `publish_drafts.py`'s order (Dec 7):** `publish_drafts.py` now also picks up every `"draft": True` product in `fix_listings.py`'s `PLAN` that isn't in the Boss's named list. Non-Christmas ones go right after the winter cat and Blanket Cocoa items; Christmas ones go after the named Christmas drafts and are left out by `--no-christmas`. "Christmas" comes from a `"christmas": True/False` key in the PLAN line if present, otherwise from Christmas words in the design name or title. So create_drafts.py → PLAN → "publish" now needs no hand edit at all. Tested in dry run (both ready, order unchanged) and with made-up drafts in memory only; no product touched.
- [x] **One-command "hide the Christmas cat" (Dec 8):** `python3 tools/printify/hide_listing.py --hide` does the owner's Dec 26 step in one line: adds `"hide": True` to the cat's PLAN line in `fix_listings.py`, runs `fix_listings.py --only 6afe724a0ef5a611d100eb27 --text-only --apply` (hidden, not deleted; designs and prices untouched), then `check_listings.py`. Dry run by default; refuses before Dec 26 Central unless `--early`; `--id ID` works for any other live PLAN product (for example "hide the tote and candle"). `publish_drafts.py` now skips the black/navy cat step once the cat is planned hidden, so a later "publish" can't bring it back. Tested in dry run only (ready: on Etsy #4620715816, shown); the PLAN edit was tested in memory; nothing changed in Printify or Etsy.
- [x] **Christmas flag for new drafts (Dec 11):** `create_drafts.py --apply` now writes `"christmas": True/False` into each new PLAN line in `fix_listings.py`, taken from a `"christmas"` key on each entry in its `DRAFTS` list (set from the Boss's decision; all 7 current entries now carry it). If an entry has no key, it writes the old word guess and says "GUESSED" in its output, so a missed flag is visible. `publish_drafts.py` already reads the flag first, so `--no-christmas` no longer depends on words in a title. Tested on a copy of `fix_listings.py` only (flag set, flag missing, flag False on a "holiday" name, copy-style entry; the "publish" flip still works); no product created or changed.
- [x] **Owner to-do date check (Dec 17):** `python3 tools/todo_dates.py` reads the dates in `decisions/owner-todo.md` (not the "Done" section) and lists any that have passed, fall on today, or are 3 days away or less (US Central date). Read only; exit code 2 if a date passed, 1 if one is soon. It replaces reading the to-do list by hand for the "deadline passed, put an item on the belt for the Boss" step (lessons of Nov 24 and Nov 29). Tested on Dec 17 (flags Sun Dec 20 as soon) and on pretend days Dec 10, Dec 26 and Dec 27. *Next:* the Analyst should run it each night (item on the belt).
- [ ] **Holiday list for 2028:** add the 2028 NYSE holidays to `tools/market/market_calendar.py` by December 2027 (the script warns when the list runs out).

## Needs a decision from the owner

- Auto-publish new designs, or save them as drafts for one-click approval?
- Day and time of the weekly run.
- How to get the weekly report: station and phone, and email too?

## Can't be automated (and why)

- **Etsy customer messages and Etsy Ads:** Etsy only gives this access to approved apps, so the owner handles them by email or in the app.
- **Spending money, accounts, investments:** the owner's rules keep these with the owner. Agents recommend.
- **Posting to TikTok and Instagram:** those apps limit posting by outside tools. The Producer makes posts, and the owner uploads them. Pinterest could be automated later.
