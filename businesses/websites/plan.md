# Websites for small firms with a broken or old site

Test prepared on 25 Dec 2026 in a live chat with Salah. Not live yet: nothing has been sent. **48 mails are ready:** web-01 (6, approved for 5 January), web-02 (24, waits for Salah's "send" in the 25 Dec chat: 9 on 5 January, 15 on 6 January), web-03 (14, made 27 Dec, waits for his "send" in the 27 Dec CEO chat, for Tue 12 January) and web-04 (4, made 31 Dec, waits for his "send" in the 31 Dec CEO chat, for Wed 13 January). Texts: Claude Project, `claude/web-batch-01.md` to `claude/web-batch-04.md`. **The prospect list is used up after web-04** (31 Dec); new prospects need a new scan (approval item 3 on issue #2).

## Offer
- We make the new homepage first and send a picture of it (computer and phone) with the firm's own name and facts.
- **€625 in total, once** (€550 in batch web-01), paid when the site is online and the customer is happy. Reason: after the €111.50 registration one sale of €625 leaves €513.50, one of €550 leaves €438.50 (both with the VAT exemption for small firms; with VAT inside the price €625 leaves €405). Hosting and domain stay in the customer's own name.
- For that: one page with services, their own photos, contact details and a call button, plus two rounds of changes.

## Why
- **People already pay for it.** A basic business site in Belgium starts around €500 ([Lunidev, 2026](https://lunidev.com/nl/blog/website-kosten-2026-complete-prijsgids-belgie)); a Dutch freelancer asks about €800 to €3,000 ([Appy Pie, prices read 28 Oct 2026](https://www.appypie.com/nl/?p=2729541)).
- **The problem is visible.** On 25 Dec our audit tool opened 133 sites of Flemish joiners, metal firms, stone cutters and printers: 6 did not load, 8 had no phone version, 5 had no https. Checked by hand: one was a dead page and one a hosting advert.
- **One sale of €625 leaves €513.50** after the €111.50 KBO registration (approval item 1): enough for the January goal.

## Case against it
Many people sell websites by email, and a firm with a 2011 site has lived with it for years. The pool is thin per scan (63 of 861), but it can be scanned wider, see Scale. Watch: interested replies per 30 previews. A "ja" after 5 January lands in Salah's exams (8 to 20 January), and going online or invoicing can need 15 to 30 minutes from him, so a payment by 22 January is possible but not likely. A web-01 sale (€550) needs a second sale to pass €500 after registration.

## How to make a batch
1. Take firms from the Project doc `claude/website-prospects-2026-12.md`, from the top; skip those in web-01, web-02 and `log.csv`. Each row has every fact you may use, so a night run does not need to open a site.
2. Leave out: firms in a group, alcohol, gambling, meat that is not halal, firms far too big for a €625 page.
3. Write one entry per firm in a json file **outside this repo** (it is public) and run `python3 tools/site-preview/make.py firms.json OUTDIR FONTDIR` (fonts: `npm i @fontsource/barlow-condensed @fontsource/barlow @fontsource/newsreader`). Fields: see `tools/site-preview/firms.json`.
   - `draw`: truck (carries the firm's name), tipper, low, van, carrier, lift2 (garage), shaft2 (lift), bread, biscuit, timber, panel, pipes, cabinet (machines, electricity), pcb, pump, disc (car parts), anvil, brick (masonry), sacks (feed, grain), tray (instruments), boxes (neutral: products on shelves), beam, window, hall, shaft, cupboard (any other word). A drawing must not claim a product or service the row does not name (a pump means a filling station, dental tools mean dental products).
   - `style`: steel (light grey), road (full colour, needs `a2`), wood (dark, serif), sun (yellow, serif, needs `a2`).
4. **Only facts.** Nothing that is not in the row or on the firm's own site: no "own workshop", no "fresh every day", no pick-up address, no years that are not there (1 January 1968 is a filler date in the register). Another trade name in the branch column can mean a second, working website: skip the firm until somebody has checked. No phone number: the page shows "Hier komt uw telefoonnummer" by itself, and the mail must say it too. Transport firms get a "Chauffeurs" line marked as a proposal.
5. Look at every picture, computer and phone.
6. Email under 125 words: what a visitor sees on the site (true, checked again that day), the picture, the price, one word to answer. Same rules as every batch: reviewer, opt-out line, Salah's "send".

## Scale
861 sites scanned gave 63 good prospects (7.3%) for about $0.11 of free Apify credit. Flanders has 20,195 different company domains with a role address in KBO (own count). Scanning the rest would cost about $2.50 of the free credit and give roughly 1,400 prospects (estimate, same rate; our 861 were wholesale, production and transport firms). Needs Salah's yes, because the credit belongs to Atlas Data. Needed around 8 January: at 15 to 30 mails a day the list of 63 is used up within a week.

## When someone says yes
1. Send the ready answer (Claude Project, `claude/answers-ready-2026-12.md`): photos, changes, phone number, where the domain is. Salah's "send".
2. Build the page from the preview and send a new picture. The live page must also carry the legal name, legal form, seat and KBO number (reviewer note of 31 Dec: WVV art. 2:20; check before building).
3. The customer or their web host uploads the files; agents never handle passwords. Salah may need 15 to 30 minutes if they want help (estimate).
4. Approval item 1 on issue #2 (registration, VAT status) comes before any invoice.

## Reviewer, 25 Dec 2026
Batch web-01: FAIL with 8 findings, fixed the same evening (invented tolerances and service texts removed, bolts redrawn, Deneef's phone number added, hosting cost named). Texts: Claude Project, `claude/web-batch-01.md`.

## Reviewer, 26 Dec 2026
Batch web-02: FAIL in round 1 (a filler start year, a firm with a possible second website, missing bus numbers, missing phone numbers blamed on the old site, invented ordering by mail), all handled the same night; one firm replaced.

## Reviewer, 27 Dec 2026
Batch web-03 (14): FAIL in round 1 with 9 findings (send-day check, bounce week, "Prijsvraag", invented ordering, a dental drawing for a NACE label, conflicting data at Expedio, report and approval numbers), all fixed; PASS in round 2. Moved to Tue 12 January so a bounce does not count in the 5 to 11 January week. Texts: Claude Project, `claude/web-batch-03.md`.

## Reviewer, 31 Dec 2026
Batch web-04 (4): FAIL in round 1 with 10 findings (Depannage Europe built without reading its live site, so dropped; send-day check gaps; exam-time ping; what "send" covers; P&F, PDV-Deuren and Duo Consult texts; address labels; left-out list), all fixed except the ping, which stays as one ignorable notification; PASS in round 2. Texts: Claude Project, `claude/web-batch-04.md`.
