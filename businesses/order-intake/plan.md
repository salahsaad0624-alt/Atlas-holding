# Business 1: AI order intake for B2B wholesalers (Vlaams-Brabant)

Slot 1, the one slot that may need Salah's calls. Started by the CEO on 1 Dec 2026 (founding run).
Background research: `research/order-intake-2026-10.md` (Salah's own, Oct 2026).

## What we sell, to whom, at what price
- **Product:** incoming customer orders (email, PDF, Excel) are read by AI and turned into order lines ready to import into the system the customer already uses (Exact Online, Odoo, Business Central or Excel). An employee checks and approves every proposal; unknown product codes or odd quantities go to a person. If the AI fails, the old way of working stays in place.
- **Customer:** wholesalers and small producers in Vlaams-Brabant with roughly 10 to 50 employees, where someone retypes orders every day.
- **Ladder** (CEO decision of 1 Dec, see `offer.md`; a price reaches a customer only inside an email batch Salah sends):
  1. Free test: the prospect sends 3 to 5 normal orders (all data of people removed); within two weeks we return them as a filled-in order list in Excel. No call needed.
  2. Pilot, one order stream: list price €1,500 excl. VAT; founding price €1,200 for the first 2 customers in exchange for a case study. 50% on signing (payable within 8 days), 50% on acceptance; deposit back if the acceptance test fails.
  3. Monthly running and support: €250 a month from go-live.
  4. Later: all order streams plus quotes, €5,000 (from the October plan).
- **Why these prices:** published entry offers of competitors (October 2026 check, sources in the research file): first AI workflow from €1,500 (Automatiseer met AI, NL), proof of concept €1,500 to €3,000 (Lunidev, BE). Re-check before the first written quote.

## The five tests (agents/ceo.md)
| Test | Verdict | Evidence |
|---|---|---|
| 1. Money before 22 Jan 2027? | **Possible, not likely.** One signed pilot with a 50% deposit (€600) clears the €500 goal. | Path below. Our estimate: roughly 1 in 10, at best 1 in 5. The chain: about 45 contacts by 13 Dec; if 2 to 5% send orders, 1 to 2 free tests; about half lead to a call; about 1 in 5 of those signs and pays by 22 Jan, given the Christmas weeks, a weekly "send" for every step and the 30-day rule. The deposit is refundable if the acceptance test fails (from February), so €600 received by 22 Jan can still be lost later. Worth it after the deadline anyway: €250 a month per customer and a €5,000 phase 2. |
| 2. Reachable without Salah's time? | **Partly.** Finding leads, emails, the free test and all drafts are done by the company. Each "send" takes Salah seconds (plus reading the batch if he wants to). A pilot needs 1 call per serious lead and his signature, so this business takes the one meetings slot. | `CLAUDE.md` sections 3 and 6. |
| 3. Uses an edge we have? | **Yes.** Dutch for local firms, AI building (Claude, n8n, local models on Salah's PC), a ready lead list of 2,973 firms. Pharma and medical wholesalers in the list get one more edge: Salah is a first-year pharmacy student (used in the Hospidex email). | `data/leads-*.csv` (KBO Open Data, 27 Oct 2026 snapshot). |
| 4. Starts at €0? | **Yes.** Free Gmail, free test done in CEO runs. Paid items (hosting, AI API, insurance, KBO registration) come only after a customer pays, within the 30%-of-income rule. | `CLAUDE.md` section 5. |
| 5. Legal and clean? | **Yes, with 4 conditions.** (a) Cold email only to impersonal addresses of legal persons (info@, sales@) and with an opt-out line in every email. (b) At most 15 new contacts a day. (c) Free-test orders: we ask the prospect to remove all data of people first, we keep them out of the repo, and we delete them in the run that sends the result. The free test runs on Claude (Anthropic), not on EU servers, so we never promise EU processing for it. (d) Before a pilot goes live: a processing agreement (GDPR art. 28) and an enterprise number for invoicing. | (a) Belgian rule for B2B email: no prior consent needed for "onpersoonlijke adressen van rechtspersonen (bv.: info@, sales@)" ([Claeys & Engels via legalnews.be](https://legalnews.be/handel-consument/toestemming-voor-elektronische-direct-marketing-claeys-engels/), 2 Apr 2019, read 1 Dec 2026). The opt-out line is our own rule (`CLAUDE.md` 4.4). (d) The EU Commission's standard clauses for controller-processor contracts (Implementing Decision (EU) 2021/915) can serve as the processing agreement. |

## How they find us
Cold email from `atlasholding.hq@gmail.com`, in Dutch, signed by Salah, one batch of at most 15 new contacts a week (`CLAUDE.md` 3 and 4.4, `agents/ceo.md` step 5). Batch 1: `outbox/batch-01.md`. Every contact is logged in `outbox/log.csv`; anyone who says stop goes on the do-not-contact list in that file. Never more than 15 new contacts per calendar day: check `sent_on` in `log.csv` first An unsent batch is listed again at the next run, never stacked: one batch never holds more than 15 new contacts, and no new contacts go out on a day that already has 15 in `sent_on`.

## Path to the first euro
| When | Step | Who |
|---|---|---|
| 1 to 3 Dec | Batch 1 (15 emails) goes out after Salah replies "send" | Salah (seconds), CEO sends |
| Every Thu and Sun run (01:38) | Read replies, run free tests, draft answers; batch 2 (Sun 6 Dec) and batch 3 (Sun 13 Dec), each only once the one before it is sent | CEO |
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
This business goes live the day batch 1 is sent. If 30 days later (31 Dec 2026 to 2 Jan 2027; checked at the first run on or after that day, at the latest Sun 3 Jan 2027) there is no paying customer and no signed pilot, the CEO shuts it down and frees the slot (`CLAUDE.md` 6). If a lead then has a call booked or a proposal open, the CEO asks Salah, as the one question in the final message of the Sun 27 Dec run, whether it may stay live until 22 Jan. Only his answer in that chat counts; no answer by the Sun 3 Jan run means it shuts down.

## Measures (checked every run)
Emails sent, replies, free tests done, calls held, pilots signed, euros received.
