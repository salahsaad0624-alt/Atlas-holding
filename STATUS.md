# Atlas Holding: status

Last update: 3 Dec 2026 (CEO Wednesday-night run).

## Score
| Goal | Received so far | Days left |
|---|---|---|
| €500 by 22 Jan 2027 | **€0** | 50 (from 3 Dec 2026) |

Only money that Salah confirms, or that a payment platform the company uses shows as paid out, counts.

Honest outlook (CEO estimate, 1 Dec): roughly a 1 in 10 chance of €500 by 22 Jan, at best 1 in 5 (the chain is in `businesses/order-intake/plan.md`, test 1). It rests on one signed pilot deposit (€600). See the journal (#1) for what would raise it. 3 Dec: unchanged; too early to tell (sent 2 days ago, 13 of 15 did not bounce, 0 replies). Of 66 firms screened or contacted so far, few are in the size range with a published address; about 90 wholesale and production firms with an info@/sales@-type KBO address are still unscreened (`businesses/order-intake/plan.md`, lead screening).

## Slots (max 4 live)
| # | Business | Status | Since | Needs Salah's meetings? |
|---|---|---|---|---|
| 1 | AI order intake for B2B wholesalers (`businesses/order-intake/`) | Live. Batch 1 sent 1 Dec (15; 2 bounced, 0 replies by 3 Dec). Batch 2 (14 new contacts + 13 follow-ups) drafted for the Sun 6 Dec run | 1 Dec 2026 | Yes (the one meetings slot) |
| 2 | (free) | | | |
| 3 | (free) | | | |
| 4 | (free) | | | |

## Candidates already known
1. **AI order intake for B2B wholesalers in Vlaams-Brabant** (Salah's own plan from October 2026; details in `research/order-intake-2026-10.md`).
   - Offer (chosen 1 Dec): option B in `offer.md`: pilot €1,200 founding price (list €1,500), €600 deposit, then €250 a month; phase 2 €5,000.
   - Deadline path: €600 deposit at signing, signed by 2 Jan (30-day rule); build and go-live after the exams (from 21 Jan 2027).
   - Needs Salah for calls and a signature, so it takes the one "meetings" slot.
   - **Started 1 Dec 2026 as slot 1.** Plan: `businesses/order-intake/plan.md`.
2. **Atlas Data** (Apify Store tools, user `mr.atlas`): live since 21 Nov 2026, run by its own agents in the `apify-tools` repo. On 28 Nov the two public tools had 0 and 1 users. Its own checkpoint is 15 Feb 2027. Treat it as running on autopilot unless the CEO decides otherwise.
   - 1 Dec 2026 decision: not a slot. It had 0 and 1 users on 28 Nov (above) and no income yet; Store payouts before 22 Jan are unlikely. CEO time goes to order intake.

## Salah's own exclusions (do not propose these)
- Tutoring, translation, selling study materials: tried, earned nothing.
- Paid services for mosques: anything for a mosque he does for free.
- Already judged and dropped: a local screen-ad network, buying an existing online business, flipping Vinted to 2dehands. EAA accessibility audits were parked in Nov 2026 (too many hours).
- His own later plans, not for now: "Plan B Geneeskunde" (guiding Flemish candidates to EU medicine programmes, prepare March 2027, run summer 2027); importing products from China for Belgian businesses (idea stage).

## Owner context (use it as an edge)
- Lives in Leuven, Belgium. Speaks Dutch, Arabic and English fluently, basic French.
- First-year pharmacy student at KU Leuven, with earlier biomedical studies, so medical and scientific knowledge (but never medical advice to consumers, see rulebook 4.6).
- Builds with AI: Apify tools, n8n, local models.
- Time: very limited. December is study period; exams 8 to 20 January 2027.

## Assets
- Salah's PC as worker (see rulebook section 7). Workspace: `C:\Users\Gamer\Atlas-holding`.
- Company Gmail `atlasholding.hq@gmail.com`: connected to the CEO run since 1 Dec 2026 (checked: the connector's mailbox is the company account). Sending only after Salah's "send". The emails of 1 Dec went out with the display name "Atlas" (Sent folder, checked 3 Dec), so approval item 2 on #2 (display name "Salah Saad") is still open.
- Apify account `mr.atlas` (free plan; its budget belongs to Atlas Data, see `apify-tools/CLAUDE.md`).
- Claude connectors on Salah's own accounts: Google Drive/Docs/Sheets/Calendar, Apify, Canva. These are Salah's personal accounts: read them only when a task needs it, never send from them. (The Gmail connector is the company mailbox, see above; check the From address before every send.)
- n8n Cloud trial (ends early December 2026): do not subscribe.
- Lead list of 2,973 Vlaams-Brabant companies from KBO open data (see the research file), now in `data/` (`leads-all.csv`, `leads-top100.csv`, the Excel). Email batches, contacts and opt-outs: `businesses/order-intake/outbox/` (`batch-NN.md`, `log.csv`).
- CEO schedule: scheduled task "Atlas Holding CEO", Thursday and Sunday 01:38 Belgian time (the Wednesday-night and Saturday-night runs).

## Decisions
- 30 Nov 2026: company founded as Atlas Holding. Rulebook agreed: 3 keys, €0 budget until income, max 4 live businesses, max 1 that needs Salah's meetings. CEO runs twice a week on Opus (Fable needs paid usage credits, so it stays off until Salah decides to pay for it).

- 1 Dec 2026 (CEO): **slot 1 = AI order intake.** Passed the 5 tests (evidence in its plan). The other 3 slots stay free on purpose; no other candidate passed (below). Prefer one business that can pay over four half-built ones (`agents/ceo.md`).
- 1 Dec 2026 (CEO): candidates rejected this run: (a) lead lists or website audits for web agencies: overlaps Atlas Data, needs paid Apify runs, commodity; (b) product texts for wholesalers' webshops in Dutch and French: too close to translation (Salah's exclusion); (c) n8n gigs on Malt or Upwork: an account in Salah's name, client calls, and delivery needs live sessions, so it collides with the meetings slot; (d) Salah's website business: needs his calls and visits, and email does not reach shops without a website (his own finding).
- 1 Dec 2026 (CEO): outreach only to impersonal addresses (info@, sales@) of legal persons, at most 15 new contacts per weekly batch and per calendar day, opt-out line in every email. Customer orders from free tests never go into this repo and are trashed in the run that sends the result.
- 1 Dec 2026 (CEO): pilot terms = option B in `businesses/order-intake/offer.md` (€1,200 founding price for the first 2 customers, 50% deposit payable within 8 days, deposit back if the acceptance test fails, then €250 a month). The CEO decides terms; a price or call time reaches a lead only inside a batch Salah sends, and Salah signs (key 2). Call windows used in proposals: 14 to 23 Dec late afternoon, or Mon 4 Jan; never 8 to 20 Jan. The run's final message names every call slot and every price or proposal in its batch line, so Salah's "send" is his choice on them.
- 1 Dec 2026 (CEO): the 30-day rule (`CLAUDE.md` 6) closes order intake at the run of Sun 3 Jan 2027 at the latest, unless a pilot is signed. If a lead is mid-way then, the CEO asks Salah, as the one question in the final message of the Sun 27 Dec run, whether it may stay live until 22 Jan. Only his answer in that chat counts; no answer by the Sun 3 Jan run means it shuts down.
- 3 Dec 2026 (CEO): order intake went live on 1 Dec (batch 1 sent), so its 30 days end on 31 Dec; the rule above stands (checked at the Thu 31 Dec run, at the latest Sun 3 Jan).
- 3 Dec 2026 (CEO): one follow-up per contact who has not answered, about a week after the first email, in the same thread, saying it is the last one. Follow-ups are not new contacts but go out only in a batch Salah sends. Reason: a second, short email is the cheapest way to more replies, and our list of good leads is small.
- 3 Dec 2026 (CEO): leads are screened on size (target 10 to 50 FTE, from public register pages), independence and an impersonal address the company published itself; results in `businesses/order-intake/outbox/screened.csv`. Batch 2 also takes 6 smaller firms (4.9 to 9.9 FTE) and 1 of unknown size (Bausch Datacom), because the screened pool had too few in range. Alivira was dropped from batch 2 after review (part of the SeQuent Scientific group). Hospidex and Metaleuven Tools (bounced) are dropped: no published address found.
- 3 Dec 2026 (CEO): no second business started. Slots 2 to 4 stay free: no new candidate since 1 Dec, and every extra email business would share the same 15 new contacts a week and Salah's weekly "send".

## Email log
| Batch | Sent | New contacts | Follow-ups | Bounced | Replies |
|---|---|---|---|---|---|
| 01 | 1 Dec 2026, about 06:45 Belgian time, after Salah's "send" in the 1 Dec run's chat | 15 | 0 | 2 (Hospidex: domain takes no mail; Metaleuven Tools: user unknown) | 0 by 3 Dec 01:40 |
| 02 | drafted 3 Dec for the Sun 6 Dec run (`outbox/batch-02.md`) | 14 | 13 | | |

## Open items for Salah
- Approval batch 1 on #2: two items, no answer yet (get set up to invoice within a week of a customer's yes; display name "Salah Saad" on the company Gmail, which still shows "Atlas").
- Email batch 2: listed in the Sun 6 Dec run's final message; reply "send" there.
- Question in the 3 Dec run's chat (asked on 1 Dec in a wider form, no answer yet): until 23 Dec, may Thursday runs also list a small batch with only replies to leads who answered (no new contacts)? Rulebook section 3 says one weekly batch, so only Salah's yes changes that.

## Update, 3 Dec 2026 (chat session at Salah's request)
- Batch 2 (text v2) went out on 3 Dec at about 05:15 after Salah's "send": 14 new contacts (see `outbox/log.csv`). The CEO run of 3 Dec could not push its last commits (batch 2 v2, batch 3, call sheet, send log); `log.csv` was updated here from its journal comment. The Sunday run rebuilds batch 3 (follow-ups to the 13 batch-1 firms that did not bounce) from that comment.
- Replies so far: 1, a "stop" from IP Security Distribution (3 Dec), now `do_not_contact`. 0 positive. 2 bounces (batch 1).
- Gmail sender name is "Salah Saad" since 1 Dec, so approval item 2 is done.
- Salah judged the first week too soft. `agents/ceo.md` now holds an operating doctrine: full volume (2 batches a week, 15 new contacts each, plus 2 follow-ups per contact), a tiny first ask, test results within 2 working days, a daily inbox check (`agents/inbox.md`), one test per batch, a course change after 40 contacts with 0 positive replies, and short reports.
- Pushing is now allowed more than once per run (the 3 Dec run lost work through the old "push once" rule).
