# Websites for small firms with a broken or old site

Test prepared on 25 Dec 2026 in a live chat with Salah. Not live yet: nothing has been sent.

## Offer
- We make the new homepage first and send a picture of it (computer and phone) with the firm's own name and facts.
- **€550 in total, once**, paid when the site is online and the customer is happy. Hosting and domain stay in the customer's own name.
- For that: one page with services, their own photos, contact details and a call button, plus two rounds of changes.

## Why
- **People already pay for it.** A basic business site in Belgium starts around €500 ([Lunidev, 2026](https://lunidev.com/nl/blog/website-kosten-2026-complete-prijsgids-belgie)); a Dutch freelancer asks about €800 to €3,000 ([Appy Pie, prices read 28 Oct 2026](https://www.appypie.com/nl/?p=2729541)).
- **The problem is visible.** On 25 Dec our audit tool opened 133 sites of Flemish joiners, metal firms, stone cutters and printers: 6 did not load, 8 had no phone version, 5 had no https. Checked by hand: one was a dead page and one a hosting advert.
- **One sale is €550 received**, €438.50 after the €111.50 KBO registration (approval item 1).

## Case against it
Many people sell websites by email, and a firm with a 2011 site has lived with it for years. The pool is thin: 6 good firms out of 133 checked so far, perhaps 15. Watch: interested replies per 30 previews. A "ja" after 5 January lands in Salah's exams (8 to 20 January), and going online or invoicing can need 15 to 30 minutes from him, so €550 by 22 January is possible but not likely. After the KBO fee it takes two sales to pass €500.

## How to make a batch
1. Take firms with a role address from the Project docs `claude/leads-flanders-*.md` or `data/leads-all.csv`. Best trades: joinery, kitchens, metalwork, stone, windows, building. No haram clients.
2. Look for: unreachable, 404 or parking page, no phone version, no https, copyright before 2020.
3. **Read the site.** Closing down, part of a group, or a new site elsewhere? Drop it. (dyla.be looked perfect and is closing after 100 years.) Take only facts that stand there or in the public register.
4. Add the firm to `tools/site-preview/firms.json` and run `make.py` (fonts: `npm i @fontsource/barlow-condensed @fontsource/barlow @fontsource/newsreader`). Look at every picture. Never copy the firm's photos.
5. Email under 90 words: what is wrong on the site (true, checked that day), the picture, the price, one word to answer. Same rules as every batch: reviewer, opt-out line, Salah's "send".

## When someone says yes
1. Draft an answer: ask for 3 to 6 photos and what must change. Salah's "send".
2. Build the page from the preview and send a new picture.
3. The customer or their web host uploads the files; agents never handle passwords. Salah may need 15 to 30 minutes if they want help (estimate).
4. Approval item 1 on issue #2 (registration, VAT status) comes before any invoice.

## Reviewer, 25 Dec 2026
Batch web-01: FAIL with 8 findings, fixed the same evening (invented tolerances and service texts removed, bolts redrawn, Deneef's phone number added, hosting cost named). Texts: Claude Project, `claude/web-batch-01.md`.

## Next firms to look at
Audit score 35 to 50, not looked at closely: deboekbinder.be, janssens-janssens.be, schrijnwerkgent.be, pamo-metaal.be, ramon.be, winkelinrichting.be, raesbornem.be, creato.be, vanhyfteramen.be. Did not load: laborex.be, mymp.be, precast-beton.be, grafwerken-vanuffelen.be.
