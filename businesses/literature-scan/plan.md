# Test 3: literature scans for medical device makers

Slot 3. Started by the CEO on 17 Dec 2026 as a cheap test (Salah, 15 Dec: 3 tests at once). Live since 17 Dec 2026 (batch 06). Needs no calls from Salah.

## Offer
- **What:** a repeatable literature search for one device, for the maker's post-market surveillance (PMS) file. We return an Excel: every article with PMID, DOI, title, journal, date, relevant or not and why, complications or incidents mentioned in the abstract (yes/no, with the sentence), and whether the full text should be read. A second sheet gives the exact query, database, date and number of hits, so their team can repeat it.
- **Who:** small and mid-size Belgian firms that make their own medical device and have no big clinical team.
- **Free test:** the hits of one query with publication year 2026 (at most 100), screened on title and abstract, normally within two working days.
- **Price (CEO decision 17 Dec, reaches a lead only inside a batch Salah sends):** €600 fixed for one device and 12 months: PubMed plus ClinicalTrials.gov, up to 200 hits, agreed query, delivered within 5 working days after the query is agreed. Update every 3 months: €150. Invoice on delivery, payable within 8 days. No call needed.
- **What we do not do:** no clinical evaluation, no conclusion on safety or performance, no regulatory or medical advice, no full texts sent (copyright: our own words, title and DOI only; a quoted sentence from an abstract at most). The maker's own qualified people assess and sign.
- **Always say:** screened by AI on title and abstract, PubMed only in the free test, done by a pharmacy student, not by a certified clinical evaluator.

## The five tests
| Test | Verdict | Evidence |
|---|---|---|
| 1. Money before 22 Jan? | **Possible, not likely.** One sale gives €600, or €488.50 after the €111.50 KBO registration: just under €500 net. | An order must come by about 6 Jan (estimate). Regulated firms buy slowly and may need to approve a supplier first. |
| 2. Reachable without Salah? | **Yes.** Email only; PubMed and ClinicalTrials.gov work in unattended runs (checked 17 Dec for PubMed). | this run |
| 3. Our edge? | **Strong.** Salah's biomedical and pharmacy background, plus direct PubMed access for the agents. | owner context in `STATUS.md` |
| 4. Starts at €0? | **Yes.** | PubMed is free |
| 5. Legal and clean? | **Yes.** B2B, public literature, no personal or patient data, no advice. | below |

## Evidence (read 17 Dec 2026)
- EU MDR 2017/745, Annex III, 1.1(a): the PMS plan addresses the use of available information, in particular "relevant specialist or technical literature, databases and/or registers" ([legislation.gov.uk copy of 31 Jan 2020](https://legislation.gov.uk/eur/2017/745/annex/III/2020-01-31?view=plain)).
- Others sell this: CiteMed offers literature search with "Fixed Price. Firm Timeline (~2 Weeks)", price only after a call ([citemedical.com](https://citemedical.com/?p=5759)); NAMSA and Freyr list literature search as a service (search results, pages not read). So buyers exist; **no price found**, our €600 is an untested guess.
- PubMed counts for 2026 per device type: articles that mention it in title or abstract, not all are about it (17 Dec 2026, queries in `../order-intake/outbox/batch-06.json`): subperiosteal implants 61, embryo transfer catheters 14, thermoplastic masks 20, power wheelchairs 47, percutaneous electrolysis 22. By title, about 49, 3, 9, 37 and 15 of them are on topic (reviewer, 17 Dec).

## Case against it
Device makers often have a regulatory consultant or do this in-house, and "a student with AI" is a weak name in a regulated file. There are maybe a few dozen small Belgian makers (estimate), so 30 first emails nearly empties the pool; French-speaking makers and the Netherlands would need new checks. Watch: does anyone ask for the free screening? If replies say "we have this covered", the pain is real but taken, and the test ends early.

## Kill rule
0 positive replies after 30 first emails with their follow-ups, or 30 days live without a customer (`CLAUDE.md` section 6), whichever comes first.

## Free test, step by step (daily inbox check)
1. "Ja": run the query saved for that firm in `batch-06.json` or `batch-08.json` (Trimedy, Andocor, Minze Health) (`pubmed_query`) with the PubMed connector, all hits, and note the date and the count. If they name another device: write a query, at most 100 hits (the newest), and say which query was used.
2. Get the metadata of every hit. Judge title and abstract only. Columns: PMID, DOI (as link), Titel, Tijdschrift, Datum, Relevant (ja/nee/twijfel), Waarom (our own words, one line), Complicaties of incidenten vermeld in de samenvatting (ja/nee/geen samenvatting), Vindplaats (the sentence), Volledige tekst lezen (ja/nee).
3. Check in code: number of rows = number of hits, no double PMIDs, every DOI copied from the metadata.
4. Second sheet "Zoekopdracht": query, database, date, hits, how it was screened (AI, title and abstract), limits. Name PubMed as the source.
5. The answer goes out only after the reviewer and Salah's "send".

## Reply templates (Dutch)
**H1. Result of the free scan**

Goedendag,

In bijlage vindt u de scan: [n] artikels uit PubMed, waarvan [r] relevant, [t] twijfel en [c] met complicaties of incidenten in de samenvatting. De zoekopdracht staat op het tweede blad. De screening gebeurde met AI op titel en samenvatting, niet op de volledige tekst; uw eigen team beoordeelt en beslist.

Wilt u dit voor uw PMS-dossier? Voor één hulpmiddel en twaalf maanden (PubMed en ClinicalTrials.gov, tot 200 artikels) is dat €600, vaste prijs, geleverd binnen vijf werkdagen nadat we de zoekopdracht hebben vastgelegd. Een update om de drie maanden kost €150. Antwoord "ok" en noem het hulpmiddel, dan stuur ik u eerst de zoekopdracht ter goedkeuring.

Met vriendelijke groet,
Salah Saad

**H2. "Who are you, what are your qualifications?"**

Goedendag,

Terechte vraag. Ik ben eerstejaarsstudent farmacie in Leuven, met eerdere studies biomedische wetenschappen. Ik ben geen erkend klinisch evaluator en ik trek geen conclusies over veiligheid of werking. Ik lever de zoekopdracht en de screening, zodat uw eigen verantwoordelijke sneller kan beoordelen. Daarom begin ik met een gratis scan: dan ziet u zelf of de kwaliteit volstaat.

Met vriendelijke groet,
Salah Saad

(Before H1 goes out: check if VAT must be named, see approval item 1 on #2.)

## Numbers
| Date (run) | First emails | Follow-ups | Bounced | Replies | Positive | Sales | € |
|---|---|---|---|---|---|---|---|
| Thu 17 Dec | 5 (batch 06; Gynetics: dead mailbox) | 0 | 0 | 0 | 0 | 0 | 0 |
| Sun 20 Dec | 5 sent (1 dead mailbox); 1 more drafted in batch 07 (Trimedy) | 4 fu1 drafted (batch 07) | 0 | 1 automatic (Gymna: forwarded internally) | 0 | 0 | 0 |
| Thu 24 Dec | 5 sent; batch 07 never sent; 3 drafted in batch 08 (Trimedy, Andocor, Minze Health) | 4 fu1 drafted (batch 08) | 0 | 0 human | 0 | 0 | 0 |

## Leads, 20 Dec 2026
- Of the 10 spares from the pharmchoices.com list, none passed: 2 are distributors (Fysiomed, Haromed), 3 are in Wallonia or larger (Cefaly, Beldico, iSTAR Medical), Ninix was bought by the Dutch group ACE in 2023, fluidda and BeWell sell imaging or software, Surgi-Tec has no published impersonal address, Hephaestus Surgical could not be checked (own site did not open). One new pick: Trimedy (custom subperiosteal frames, 3 FTE).
- The pool of small Flemish makers we can verify without opening their own sites is close to empty. The 30-email kill rule will not be reached before the 30-day rule (16 Jan 2027); the test is judged on the replies of its 6 contacts and their follow-ups.

## Leads, 24 Dec 2026
- One sub-agent search (flanders.bio, made-in.be, directories, companyweb.be, busibee.be) found 2 that pass: **Andocor** (Hoogstraten, heart-surgery cannulas, own development and production, 38.1 FTE, info@ on its own about page) and **Minze Health** (Antwerp, home uroflowmetry and bladder diary, CE Im/I/IIa, 13.4 FTE in 2025, info@ on its own home page). Both checked again on their own pages on 24 Dec.
- PubMed on 24 Dec (queries in `../order-intake/outbox/batch-08.json`): Andocor 43 hits, Minze Health 33.
- Spares: Ergotrics (1.8 FTE), Mondomed (20.3 FTE, no address found), Laboratoria Bota (contact form only), Beltraum (size unknown). Not yet checked: Byteflies, Luxilon Medical, Arthro ID.
- After batch 08 the test has 8 live first emails (5 sent, 3 drafted; Gynetics dead). The 30-email kill rule will still not be reached before the 30-day rule (16 Jan 2027).
