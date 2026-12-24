# Business 1: AI order intake for B2B wholesalers (Vlaams-Brabant)

Slot 1, the one slot that may need Salah's calls. Started by the CEO on 1 Dec 2026 (founding run).
Background research: `research/order-intake-2026-10.md` (Salah's own, Oct 2026).

## What we sell, to whom, at what price
- **Product:** incoming customer orders (email, PDF, Excel) are read by AI and turned into order lines ready to import into the system the customer already uses (Exact Online, Odoo, Business Central or Excel). An employee checks and approves every proposal; unknown product codes or odd quantities go to a person. If the AI fails, the old way of working stays in place.
- **Customer:** wholesalers and small producers in Vlaams-Brabant with roughly 10 to 50 employees, where someone retypes orders every day.
- **Ladder** (CEO decision of 1 Dec, see `offer.md`; a price reaches a customer only inside an email batch Salah sends):
  1. Free test: the prospect sends one normal order (up to five; all data of people removed); normally within two working days we return it as filled-in order lines in Excel (since batch 03, 6 Dec; "normally" because the daily inbox check failed once on the usage limit, 4 Dec). No call needed.
  2. Pilot, one order stream: list price €1,500 excl. VAT; founding price €1,200 for the first 2 customers in exchange for a case study. 50% on signing (payable within 8 days), 50% on acceptance; deposit back if the acceptance test fails.
  3. Monthly running and support: €250 a month from go-live.
  4. Later: all order streams plus quotes, €5,000 (from the October plan).
- **Why these prices:** published entry offers of competitors (October 2026 check, sources in the research file): first AI workflow from €1,500 (Automatiseer met AI, NL), proof of concept €1,500 to €3,000 (Lunidev, BE). Re-check before the first written quote.

## The five tests (agents/ceo.md)
| Test | Verdict | Evidence |
|---|---|---|
| 1. Money before 22 Jan 2027? | **Possible, not likely.** One signed pilot with a 50% deposit (€600) clears the €500 goal. | Path below. Our estimate (13 Dec): about 1 in 30 (10 Dec: about 1 in 20; 1 Dec: roughly 1 in 10, at best 1 in 5). The chain (contacts updated 10 Dec): 27 reached after batch 2 (13 of 15 on 1 Dec, 14 on 3 Dec with 0 bounced), 35 after batch 04 (8 new; batch 03 was never sent), each with up to two follow-ups (none to IP Security Distribution, which said stop); if 2 to 5% send orders, 1 to 2 free tests; about half lead to a call; about 1 in 5 of those signs and pays by 22 Jan, given the Christmas weeks, a weekly "send" for every step and the 30-day rule. The deposit is refundable if the acceptance test fails (from February), so €600 received by 22 Jan can still be lost later. Worth it after the deadline anyway: €250 a month per customer and a €5,000 phase 2. |
| 2. Reachable without Salah's time? | **Partly.** Finding leads, emails, the free test and all drafts are done by the company. Each "send" takes Salah seconds (plus reading the batch if he wants to). A pilot needs 1 call per serious lead and his signature, so this business takes the one meetings slot. | `CLAUDE.md` sections 3 and 6. |
| 3. Uses an edge we have? | **Yes.** Dutch for local firms, AI building (Claude, n8n, local models on Salah's PC), a ready lead list of 2,973 firms. Pharma and medical wholesalers in the list get one more edge: Salah is a first-year pharmacy student (used in the Hospidex email). | `data/leads-*.csv` (KBO Open Data, 27 Oct 2026 snapshot). |
| 4. Starts at €0? | **Yes.** Free Gmail, free test done in CEO runs. Paid items (hosting, AI API, insurance, KBO registration) come only after a customer pays, within the 30%-of-income rule. | `CLAUDE.md` section 5. |
| 5. Legal and clean? | **Yes, with 4 conditions.** (a) Cold email only to impersonal addresses of legal persons (info@, sales@) and with an opt-out line in every email. (b) At most 15 new contacts a day. (c) Free-test orders: we ask the prospect to remove all data of people first, we keep them out of the repo, and we delete them in the run that sends the result. The free test runs on Claude (Anthropic), not on EU servers, so we never promise EU processing for it. (d) Before a pilot goes live: a processing agreement (GDPR art. 28) and an enterprise number for invoicing. | (a) Belgian rule for B2B email: no prior consent needed for "onpersoonlijke adressen van rechtspersonen (bv.: info@, sales@)" ([Claeys & Engels via legalnews.be](https://legalnews.be/handel-consument/toestemming-voor-elektronische-direct-marketing-claeys-engels/), 2 Apr 2019, read 1 Dec 2026). The opt-out line is our own rule (`CLAUDE.md` 4.4). (d) The EU Commission's standard clauses for controller-processor contracts (Implementing Decision (EU) 2021/915) can serve as the processing agreement. |

## How they find us
Cold email from `atlasholding.hq@gmail.com`, in Dutch, signed by Salah, two batches a week (Sunday and Thursday runs), each at most 15 new contacts (`CLAUDE.md` 3 and 4.4, `agents/ceo.md` doctrine 2 and step 5). Batch 1: `outbox/batch-01.md`. Every contact is logged in `outbox/log.csv`; anyone who says stop goes on the do-not-contact list in that file. Never more than 15 new contacts per calendar day: check `sent_on` in `log.csv` first. An unsent batch is listed again at the next run, never stacked: one batch never holds more than 15 new contacts, and no new contacts go out on a day that already has 15 in `sent_on`.

Follow-ups (doctrine of 3 Dec, applied from 6 Dec): every contact who has not answered gets two follow-ups as replies in the same thread, with the opt-out line: fu1 at about day 4 and at least 3 days after the first email, fu2 at about day 10 and at least 5 days after fu1 (10 Dec: batch 03's fu1 never went out, so fu1 goes with batch 04), and fu2 says it is the last. Stop at once on "stop", a bounce or any answer. Follow-ups are not new contacts, so they do not count toward the 15, but they go out only inside a batch Salah sends.

## Lead screening (from 3 Dec 2026)
- Target: 10 to 50 FTE, B2B wholesale or production, independent, an impersonal address the company published itself (KBO register or its own website). Batch 2 also takes 6 smaller firms (4.9 to 9.9 FTE) and 1 of unknown size, because the screened pool had too few in range. Results per company, picked or not and why, in `outbox/screened.csv` so no run checks a company twice; when a company has several rows, the newest row counts.
- From 10 Dec, leads may come from all of Flanders, not only the Vlaams-Brabant list; a published order address (bestellingen@, orders@) on the company's own site is the best sign that orders arrive by email (first one: Seru Resto Service, Veurne).
- How: the size and ownership check uses public register pages (busibee.be, companyweb.be; FTE as shown there, year often not labelled). In unattended runs the web tool only opens pages that a search returned, and searches rarely return small companies' own sites, so most addresses come from the KBO register. Expect some bounces: batch 1 had 2 of 15 (both KBO addresses).
- Finding (3 Dec): of 66 firms screened or contacted, few fit and have a published address. Still unscreened in `data/leads-all.csv`: about 90 wholesale and production firms with an info@/sales@-type KBO address (addresses starting with info, contact, mail, sales, verkoop, order(s), bestelling, office, admin, hello, hallo or post; 88 on 3 Dec, 40 of them with score 3.5 or more and no group flag, some known multinationals) and 31 transport firms. Batch 3: screen those first at the Sun 6 Dec run. Seven firms that fit but have no address found (Baert, Stals, Denayer, Beltracy, Vadigran, Grammet: own site not found by search; Carlens: site would not open) need a live session only if screening gives fewer than 15. Transport firms are untested: they would need their own email line and output format, which changes the target customer.

## Path to the first euro
| When | Step | Who |
|---|---|---|
| 1 Dec (done) | Batch 1 sent: 15 emails, 2 bounced, 13 did not bounce | Salah said "send", CEO sent |
| Every Thu and Sun run (01:38) | Read replies, draft answers; one batch per run (batch 2 went out 3 Dec; batch 03 drafted 6 Dec, never sent; batch 04 drafted 10 Dec: 8 new + 26 follow-ups), each only once the one before it is sent. Free tests: the daily inbox check, within two working days | CEO |
| 14 to 23 Dec (late afternoon), or Mon 4 Jan | 30-minute call with each lead whose free test worked: show the result, agree the pilot scope. Call times are proposed only inside an email batch. The run's final message names each call slot (company, day, time) and each price or proposal (company, amount, deposit refund) in its batch line, so Salah's "send" is his choice on them | Salah |
| By 2 Jan (30-day rule) | Pilot agreement signed, deposit invoice (€600, payable within 8 days) sent | Salah signs and invoices (needs an enterprise number: approval item 1 on #2) |
| By 22 Jan | Deposit paid | customer |
| From 21 Jan | Build and test; go-live no earlier than 1 Feb 2027 (never during exams) | company builds, Salah approves |

## What Salah must do
1. Reply "send" to each weekly email batch.
2. Read the batch if he wants to: prices and call times reach a lead only inside a batch he sends.
3. Take the calls (at most 30 minutes each) and sign.
4. When a customer says yes: get set up to invoice (enterprise number at an ondernemingsloket, a social insurance fund, VAT) with his accountant. KBO registration costs €111.50 per establishment unit ([BILLY](https://billy.tech/nl/gids/onderneming-starten/kosten/inschrijving-kbo-prijs/), page modified 16 Apr 2026).

## How we will deliver (once a pilot is signed)
- Order emails are forwarded to a dedicated mailbox. A workflow (n8n, self-hosted) sends each order to an AI model, checks every line against the customer's product list and writes an import file for their system, or a line in their Excel. An employee approves.
- Data stays in the EU: an EU-hosted server and an EU AI provider, or Salah's own PC for the test phase. Exact choice and its cost go to Salah as a key-1 item after the deposit is paid.
- Acceptance criteria are written into the pilot agreement before work starts (proposal: on 50 real orders, at least 90% of order lines correct without changes; every unknown product code flagged).
- Professional liability insurance before go-live (key 1, after income).

## Shutdown rule
This business went live on 1 Dec 2026, the day batch 1 was sent. If 30 days later (31 Dec 2026 to 2 Jan 2027; checked at the first run on or after that day, at the latest Sun 3 Jan 2027) there is no paying customer and no signed pilot, the CEO shuts it down and frees the slot (`CLAUDE.md` 6). If a lead then has a call booked or a proposal open, the CEO asks Salah, as the one question in the final message of the Sun 27 Dec run, whether it may stay live until 22 Jan. Only his answer in that chat counts; no answer by the Sun 3 Jan run means it shuts down.
- **After shutdown (24 Dec decision):** a free test asked for in reply to one of our emails up to 15 Jan 2027 is still delivered, as the emails promise. No new outreach.

## Measures (checked every run)
Emails sent, replies, free tests done, calls held, pilots signed, euros received.

| Date (run) | Emails sent | Bounced | Replies | Free tests | Calls | Pilots signed | € received |
|---|---|---|---|---|---|---|---|
| Thu 3 Dec | 15 (batch 1, 1 Dec) | 2 | 0 | 0 | 0 | 0 | 0 |
| Sun 6 Dec | 29 (batch 1 + batch 2 of 3 Dec, 14) | 2 | 1 ("stop") | 0 | 0 | 0 | 0 |
| Thu 10 Dec | 63 (29 first emails + batch 04 of 10 Dec: 8 new, 26 fu1; batch 03 never sent) | 2 | 1 ("stop") | 0 | 0 | 0 | 0 |
| Sun 13 Dec | 63 (37 first emails, 26 fu1; batch 05 drafted: 3 new, 8 fu1) | 2 | 3 (2 "stop", 1 no: "AI is already in our system") | 0 | 0 | 0 | 0 |
| Thu 17 Dec | 106 (45 first emails, 37 fu1, 24 fu2p; batch 06 sent: 5 new, 27 follow-ups) | 2 | 3 (the same; plus 1 automatic order confirmation from Good Meat) | 0 | 0 | 0 | 0 |
| Sun 20 Dec | 106 (no send since 17 Dec; batch 07 drafted: 0 new, 13 follow-ups for slot 1) | 2 | 5 (+2 on 17 Dec, both to fu2p: Industrial Packaging Materials "no more mails", Bausch Datacom "no interest") | 0 | 0 | 0 | 0 |

## Transport segment test (from 6 Dec 2026)
Same product and offer for road hauliers of 10 to 50 FTE: transport orders that customers send by mail or pdf (loading and unloading address, date, pallets, weight) become lines for their planning: in Excel, or in an import file where their planning software allows it. Text v3t in `outbox/make_batch.py`; free-test columns in `free-test.md`. Batch 04 (which replaced the unsent batch 03) mails 4 firms (B.B. Trans, Transport De Smedt, Transport T.D.M, Benelux Logistiek). Evidence is thin: no firm's own site could be read in the unattended run, so the order channel is unverified; the replies will tell. Kept if it gives a positive reply at a better rate than wholesale; dropped quietly otherwise.


## Course change (doctrine 8), Sun 13 Dec 2026
Numbers: 37 first emails (35 delivered), 26 first follow-ups, 0 positive replies, 3 negative (IP Security Distribution "stop" 3 Dec, Roomcentrale Driesen "STOP" 10 Dec, Claessens Koffie 11 Dec: "AI is already in our system"). Batch 05 takes us past the 40-contact trigger, so the course changes now, in two parts that touch different groups, so each result stays readable:
1. **Segment (new contacts):** only firms that publish an order address (bestellingen@, bestel@, orders@) or label an address for orders on their own site. Reason: it is the one visible proof that orders arrive by email (doctrine 6), and it reaches the person who handles orders instead of a general info@ box. Text v3 stays the same. Batch 05 has 3 such firms (screening of 13 Dec: 3 picks of about 25 food firms checked, 0 of 5 non-food firms checked).
2. **Ask (last follow-up to batches 01 and 02, 24 firms, Thu 17 Dec):** text fu2p asks for one supplier price list (PDF or Excel, up to 20 pages, one they may share) instead of an order, returned free as an Excel file with one line per article. Reason: suppliers announce new price lists for 1 January (Van Marcke's list of price changes, generated 7 Dec 2026, has 86 entries dated 1 Jan 2027: https://information.vanmarcke.com/PriceModifications.pdf), so the work lands in the next 3 weeks; the data is business data, not people's. Wholesaler pain is not proven (sources found only describe clumsy imports in general). Same offer ladder; a price for a price-list service is set only if someone replies.
- Kept: the free test, the pilot terms, the 15-a-day limit, the transport test (4 firms, fu1t in batch 05).
- Read at the Sun 20 Dec run: replies to batch 05's new contacts and to fu2p. If both still give 0 positive, the Sun 20 Dec run says so plainly and the Sun 27 Dec run prepares the shutdown of slot 1 under the 30-day rule.

## Change, Thu 17 Dec 2026
- **Segment:** firms with a published order address are too rare (3 of 1,095 in KBO, 0 of 17 sites on 15 Dec). New contacts now also come from sales addresses and from info@ of food wholesalers and producers of 10 to 50 FTE.
- **Text v4:** shorter than v3 (about 115 words instead of 159); the first ask is a plain "ja" for an example (template A2, fictional demo files), with "send one own order" as the second option.
- **Read:** 40 first emails with v1 to v3 gave 0 positive. If v4 plus the price-list ask (fu2p) also give 0 by the Sun 27 Dec run, that run prepares the shutdown of slot 1 as planned above.

## Change, Sun 20 Dec 2026
- **Read as planned on 13 Dec:** the price-list ask (fu2p, 24 firms, 17 Dec) gave 2 negative replies and 0 positive in 3 days; batch 05's 3 new contacts gave 0 human replies in 6 days; the 5 v4 emails gave 0 replies in 3 days (Thu afternoon, Fri and a weekend). Totals: 45 first emails, 61 follow-ups, 0 positive.
- **No new contacts from now on.** A firm mailed for the first time now would need a free test, a call and a signature before the 30-day limit (31 Dec to 3 Jan), across Christmas. Its 5 new contacts per batch go to the other tests.
- **Due follow-ups still go out:** fu1 to the 5 v4 contacts, the last follow-up to batch 04's 8 and to batch 05's 3, all in batch 08 (Thu 24 Dec run; batch 07 was never sent). The 5 v4 contacts get fu1 only: a last follow-up in the Sun 27 Dec run would come less than 5 days after it (24 Dec decision).
- The Sun 27 Dec run prepares the shutdown; the slot closes at the Thu 31 Dec run unless a lead is mid-way (then the 27 Dec question to Salah, as above).
