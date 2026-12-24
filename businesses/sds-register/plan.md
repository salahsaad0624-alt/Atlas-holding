# Test 2: safety data sheets in one Excel register (SDS register)

Slot 2. Started by the CEO on 17 Dec 2026 as a cheap test (Salah, 15 Dec: 3 tests at once). Live since 17 Dec 2026 (batch 06). Needs no calls from Salah.

## Offer
- **What:** the customer sends its safety data sheets (veiligheidsinformatiebladen, VIB/SDS, pdf). We return one Excel register: product, supplier, date and version of the sheet, signal word, H-statements, pictograms, hazardous components with CAS number, protection, storage, UN number, file name, and a "te controleren" column. Text is copied from the sheet, never guessed.
- **Who:** production and workshop firms of about 5 to 60 FTE that use paint, glue, oil, gas or cleaners, where the owner or one colleague does the prevention work on the side. They are not order-intake leads.
- **Free test:** one sheet, normally back within two working days. "Ja" = we send the example (`demo/voorbeeld-register.xlsx`, fictional products).
- **Price (CEO decision 17 Dec, reaches a lead only inside a batch Salah sends):** €295 fixed for up to 40 sheets, €5 per extra sheet, delivered within 5 working days after the sheets arrive, mistakes corrected free. Invoice on delivery, payable within 8 days. No call needed.
- **What we do not do:** no risk analysis, no safety or legal advice, no statement that the customer "complies". The customer's prevention adviser checks and decides.

## The five tests
| Test | Verdict | Evidence |
|---|---|---|
| 1. Money before 22 Jan? | **Possible, small.** Two sales give €590, or €478.50 after the €111.50 KBO registration; three clear €500 net. | An order must come by about 6 Jan to be delivered and paid by 22 Jan (estimate: 5 working days + 8 days to pay). The first sale also triggers the KBO registration of €111.50 (approval item 1 on #2), so one sale nets less than €185. |
| 2. Reachable without Salah? | **Yes.** Email only, delivery by the company, no calls. He replies "send" and, after a first yes, sets up invoicing once. | `CLAUDE.md` section 3 |
| 3. Our edge? | **Some.** AI and code for pdf extraction; Salah studies pharmacy, so CAS numbers and H-statements are familiar ground. | owner context in `STATUS.md` |
| 4. Starts at €0? | **Yes.** | Claude, free Gmail |
| 5. Legal and clean? | **Yes.** SDS hold product data, not people's data. The register copies; it gives no advice. | below |

## Evidence (read 17 Dec 2026)
- Codex over het welzijn op het werk, book VI, title 1: the employer checks "of er gevaarlijke chemische agentia op de arbeidsplaats aanwezig zijn of kunnen zijn" and takes the safety data sheet into account (art. VI.1-6); workers get "toegang tot elk veiligheidsinformatieblad" (art. VI.1-27) ([FOD Werk, pdf](https://employment.belgium.be/sites/default/files/content/documents/Welzijn%20op%20het%20werk/Regelgeving/Codex%20boek%20VI%20titel%201%20Chemische%20agentia.pdf)). Read in full only up to about art. VI.1-43.
- **No general duty to keep an inventory was found in the part we read.** Wolters Kluwer says every employer must make one ([page of 8 Oct 2025](https://www.wolterskluwer.com/nl-be/expert-insights/inventory-of-hazardous-substances)), without an article number, and it sells a tool for it. So our emails never say "a register is mandatory".
- Why now: new CLP hazard classes apply to all substances since 1 Nov 2026; mixtures already on the market have until 1 May 2028 ([msds-europe.com](https://www.msds-europe.com/clp-2026-may-1-new-hazard-classes-mixtures-sds-labelling/), a consultancy, not checked against the regulation). Suppliers will send new sheet versions. Not used in the email.
- Competitor: Wolters Kluwer senTRAL (subscription; price not shown on the page). No price found for a one-off register.
- **Unknown:** whether small firms feel this pain enough to pay. No buyer evidence found. That is what the test measures.

## Case against it
The external prevention service may already do this, and a small firm can ignore the problem for years. The price is low, so even a good reply rate earns little before 22 Jan. Watch: the share of "ja" or sheets sent back after 30 first emails. Anything below 1 positive ends it.

## Kill rule
0 positive replies after 30 first emails with their follow-ups, or 30 days live without a customer (`CLAUDE.md` section 6), whichever comes first.

## Free test, step by step (daily inbox check)
1. Sheet received: download to the scratchpad. If it is not an SDS, say so and ask for the right file.
2. Extract the text with code (pdftotext or pdfplumber); a scan that cannot be read reliably: say so the same day.
3. Fill the columns of `demo/make_demo.py`, copied from the named section of the sheet. H-statements and CAS numbers: compare each one with the pdf text in code. Empty or unclear: leave empty and write the reason under "Te controleren".
4. "Ja" without a sheet: template G1 with `demo/voorbeeld-register.xlsx`.
5. The answer goes out only after the reviewer and Salah's "send". Keep the customer's files out of the repo.

## Reply templates (Dutch)
**G1. "Ja" (wants an example)**

Goedendag,

Fijn. In bijlage vindt u een voorbeeld van de lijst, met verzonnen producten. Stuur gerust één eigen veiligheidsinformatieblad (pdf) terug als antwoord, dan krijgt u normaal binnen twee werkdagen de echte lijn voor dat product.

Met vriendelijke groet,
Salah Saad

**G2. Result of the free test**

Goedendag,

In bijlage vindt u de lijn voor [product], overgenomen uit het blad van [datum]. [X] velden staan op "te controleren": [korte reden]. Laat uw preventieadviseur het even nakijken.

Wilt u dit voor al uw producten? Dat kost €295 voor maximaal 40 bladen, vaste prijs (€5 per extra blad). U stuurt de pdf's door, ik lever de lijst binnen vijf werkdagen. Vergissingen verbeter ik gratis. Antwoord "ok" en stuur de bladen mee, dan begin ik eraan.

Met vriendelijke groet,
Salah Saad

(Before G2 goes out: check if VAT must be named, see approval item 1 on #2.)

## Numbers
| Date (run) | First emails | Follow-ups | Bounced | Replies | Positive | Sales | € |
|---|---|---|---|---|---|---|---|
| Thu 17 Dec | 5 (batch 06) | 0 | 0 | 0 | 0 | 0 | 0 |
| Sun 20 Dec | 5 sent; 3 more drafted in batch 07 (Brouwerij The Musketeers, Wobam, Henka) | 5 fu1 drafted (batch 07) | 0 | 0 | 0 | 0 | 0 |
| Thu 24 Dec | 5 sent; batch 07 never sent; 12 drafted in batch 08 (batch 07's 3 + Calibra, Ernell, BENS Deli, Food for Freedom, Didess, Vermeiren Princeps, Safa Company, Kook, Borlix) | 5 fu1 drafted (batch 08) | 0 | 0 | 0 | 0 | 0 |

## Leads, 20 Dec 2026
- Breweries and meat processors join the target group: they use caustic and acid cleaners, disinfectants and CO2 every day (assumed from the trade). The first three are in batch 07.
- Lead supply is the limit. The Vlaams-Brabant list has no unscreened production firm left with a role address, and the Flanders list in the Claude Project holds few manufacturers (the 410 manufacturing rows are only on Salah's PC). Of 14 firms checked on 20 Dec (13 on companyweb.be, 1 on busibee.be), 5 are 5 to 60 FTE: 3 picked, 2 spares (D.S. Plastics: group not checked; Flowstore: use of hazardous products unknown); 9 too small or too big.
- Brouwerij The Musketeers: the name says brewery, but its KBO main activity is beverage wholesale (NACE 46349); own brewing not checked.

## Leads, 24 Dec 2026
- 46 food and drink producers from the Flanders list in the Claude Project were checked on companyweb.be or busibee.be (2 sub-agents, pages returned by searches only): 13 in the 5 to 60 FTE range with own production likely, 9 of them in batch 08 (the batch was full at 15 new contacts), 4 kept as ready spares (Deschout Potatoes, Zuivelhoeve Keymeulen, City Roast, Donko's Koffie); details in `../order-intake/outbox/screened.csv`.
- Meat, poultry, vegetable and prepared-meal plants come first: they clean with foam cleaners, descalers and disinfectants every day (assumed from the trade). Coffee roasters and wineries are weaker (few hazardous products, often under 5 FTE).
- First emails in batch 08 carry one extra line: "Druk rond de feestdagen? Een antwoord begin januari is ook goed."
