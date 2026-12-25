# Permit leads for building firms ("Bouwradar", working name, not used in mails)

Prepared on 25 and 26 Dec 2026 in the live chat with Salah. **Nothing sent. Waits for his "send".**

## Offer
- First mail: one real permit request near the firm, a map with all of them, five in detail.
- "Ja" gives the full list. If they like it they pay **€149 once** and get the new requests every Monday for three months. It stops by itself. If they do not like it they pay nothing.
- In our answer to a "ja" (not in the first mail) we also offer a full year for €490. After the €111.50 registration the first €149 sale leaves €37.50, a yearly one €378.50. Risk: 52 lists we must deliver, so only once the weekly fetch runs by itself.

## Why
- **It can bring the customer work, instead of only costing money.**
- **People already pay for this:** Bouwberichten from €800 a year (Netherlands and Flanders, [bouwberichten.nl](https://bouwberichten.nl/)), Vergunningsradar €59 a month (Netherlands, [vergunningsradar.nl](https://vergunningsradar.nl/)), PlanningIntel €35 a month for Flanders (search listing; the site was offline on 25 Dec: "suspended by its owner"). A Flemish security firm built its own version to find customers ([Varel](https://davidvdh1977.github.io/varel-vergunningsradar/)).
- **Volume:** 1,009, 875 and 1,086 requests by organisations in October, November and 1 to 24 December 2026. Demolition firm in Ranst: 168 requests with demolition within 30 km from 1 October to 24 December.
- **Early:** half of the permits granted since 1 November took 116 days or longer (our sum). For bigger buildings the demolition inventory goes in with the request and must exist before the demolition contractor is chosen ([Vlaanderen](https://www.vlaanderen.be/sloopopvolgingsplan), [OVAM guide](https://publicaties.vlaanderen.be/view-file/8674)).
- **Supply of customers:** 2,608 building, rental and security firms in Flanders with a role address in KBO. Definition: legal person, normal legal situation, seat in Flanders, main VAT activity (NACE 2025) 43.*, 25.110, 25.120, 71.122, 77.320, 77.394, 77.399, 80.010, 80.090 or 81.300. At 15 a day that is 174 working days.
- **Made by code:** 30 personal mails with pictures in a few minutes. No website has to be opened to make them, so it also works for night runs once the data can be fetched there.

## Case against it
Others sell the same open data, some of it free. The first list shows the value before they pay, so some will take it and not pay. We cannot give phone numbers for most applicants (23 of 164 in the Ranst list). At the same reply rate one mail earns less than a website mail: €149 against €625. So it fills the places websites leave empty; it does not replace them.

## Who else can buy (own count, 25 Dec 2026: main activity, role address in KBO, Flanders)
| Trade | Firms we can mail | Projects within 30 km since 1 Oct, median |
|---|---|---|
| Demolition | 23 | 142 |
| Earthworks | 86 | 292 |
| Tree care and gardens (requests with trees to fell) | 183 | 65 |
| Steel construction (new buildings by firms for themselves) | 101 | 97 |
| Security (new buildings and demolition) | 33 | 295 |
| Electricians | 506 | 326 |
| Heating, plumbing, roofing, joinery, finishing | 1,177 | 316 to 340 |

Start with the trades where the request itself names their work: demolition, earthworks, trees. For the others the list is long but vague.

## Sums (estimates: 2 to 6% interested, one in three pays)
30 mails: 0 to 1 sale. 150 mails: 1 to 3 sales, €149 to €447. The whole pool of 2,608 once: 17 to 52 customers.

## Batch radar-01 (30 firms: 8 demolition, 22 earthworks)
**After the website mails: 15 on 7 January (the 8 demolition firms and 7 earthworks firms), 15 on 8 January.** A website must be built and approved before it is paid, a list goes out the same day, so the websites get the first two mornings. The live chat sends them. The mails and pictures count up to 24 December and say so, so the batch goes out exactly as Salah approved it. On the morning itself: open each firm's site, check that the address is on it (no site: the mail domain must be alive), skip a firm that is closed, belongs to a group or does other work.

**This is a second test by mail** next to the websites. `agents/ceo.md` allows a second bet only through another channel, so it starts only if Salah says so with his "send".

Mails and pictures: with the live chat; texts in the Claude Project, `claude/radar-batch-01.md`.

## Checks done (26 Dec 2026)
Counts and all 150 example projects recounted from the raw data with a second method: 0 differences. Left out because they have to tender: public bodies, social housing, church councils, utilities, universities (by legal form and name). Private schools and hospitals stay in, and the list says so. Distances run from the middle of the firm's postcode, and the picture says so. Reviewer: FAIL with 11 findings in round 1, all handled. Not checked: whether the 30 mail addresses still work.

## Watch
- After 30 mails: interested replies. 0 is no verdict yet (at 3% that happens 40% of the time).
- After 100 mails with fewer than 2 interested: change the trade (steel halls, tree care, site rental) or the price before sending more.
- Of the firms that get a list: how many pay. Under 1 in 5: ask for payment first and show ten projects instead of all.

## When someone says "ja"
1. Make the list with `lijst.py`, add phone numbers for the 15 marked ones (public company pages), take the ready answer (Claude Project, `claude/answers-ready-2026-12.md`), Salah's "send".
2. Registration (approval item 1 on issue #2) before the first invoice.
3. Weekly list: needs fresh data every Monday and Salah's "send" for each list (key 3). Either the PC is on, or Salah allows the two official data sites in his Claude settings (`tools/permit-radar/README.md`); then no PC is needed and it costs nothing.
