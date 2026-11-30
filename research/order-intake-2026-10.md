# AI order intake: research summary (October 2026)

Summary of Salah's own research from October 2026 (claude.ai project "Online Business"). Numbers are as found then; re-check before using them in an offer.

## The offer
"AI order intake for B2B wholesalers and small producers (10 to 50 employees), on top of the system they already have, with a person who approves."
- Pilot: €1,500 for one order stream (for example orders that arrive by email or PDF).
- Phase 2: €5,000 for all order streams plus quotes.
- Then €250 to €500 a month for running and support.

## Why this process
- Order intake belongs to the owner and sales, not to the accountant (invoices and bookkeeping are the accountant's and software vendor's ground).
- Vendor figures (not independent): 70% of B2B sales orders are still processed by hand (Conexiom 2025, via Workd); Lleverage counts 12 minutes per order and 5 to 8% errors.
- Example (estimate): 500 orders a month × 12 min = 100 hours a month of typing. At 70% automation that saves roughly €1,730 a month in gross wages; the €1,500 pilot pays back in about one month. Conservative case (6 min, 50%): about €620 a month saved, payback about 4 months.

## Where the old plan broke, and the fix
1. Do not sell an ERP switch (Odoo). Work on top of what the customer has: Exact Online (market leader in Flanders), Odoo, Business Central, Excel.
2. Funded competitors (Lleverage, €3M raised; Esker; Rail-flow) aim at bigger firms (5,000 orders a month). Aim below them: 10 to 50 employees, 200 to 2,000 orders a month, in Dutch, local, fixed price.
3. Sell the pilot only to firms big enough for the full path; the pilot price is credited in phase 2.
4. Support versus Salah's time: the AI proposes, an employee confirms. If it fails, everything falls back to the old way. Monitoring with alerts. At most 3 to 5 customers in year 1. **No go-live during exam periods.** Response time: next working day.
5. Liability and GDPR: orders contain personal data. Processing agreement (GDPR art. 28), processing in the EU, professional liability insurance, validation rules (unknown product code goes to a person), written acceptance criteria.
6. No references yet: 1 or 2 pilots at a discount in exchange for a case study with real before/after numbers.
7. Invoicing companies needs an enterprise and VAT number: Salah arranges this with his accountant before the first customer.

## First customer profile
A wholesaler or small producer in Vlaams-Brabant with 10 to 50 employees and 200 to 2,000 orders a month by email, PDF or Excel, where someone retypes orders into the ERP or Excel, and which already has a system.
Sector ranking: 1) wholesalers and distributors (NACE 46), 2) small producers with B2B delivery (NACE 10 to 33), 3) transport and logistics.

## Lead list (28 Oct 2026)
- Source: KBO Open Data (FOD Economie), snapshot 27 Oct 2026. Active companies with their seat in Vlaams-Brabant, registered as employers.
- Result: 2,973 companies (1,379 wholesalers, 917 transport and logistics, 677 producers); 492 score 4 or more; a Top 100 (60 wholesalers, 20 transport, 20 producers; 73 in the Leuven district).
- Contact data in the Top 100 (from KBO): 34 with phone, 47 with email, 30 with website.
- Excluded on purpose: meat, slaughtering, alcohol and drinks, tobacco.
- KBO has no headcount: check code 9087 (FTE) in the latest annual accounts at the NBB for each company (target 10 to 50 FTE). The NBB site showed anti-bot pages to automated requests; we do not get around those.
- The Excel file (`Leads orderautomatisering Vlaams-Brabant.xlsx`) is on Salah's PC. Ask him to copy it into `C:\Users\Gamer\Atlas-holding` if a run needs it.

## Price check (October 2026, competitors' published entry offers)
- Automatiseer met AI (NL): first AI workflow from €1,500; process scan from €500.
- Lunidev (BE): proof of concept €1,500 to €3,000.
- Bespoke Automation (NL): API link from €1,500.
- Codelines (BE): discovery sprint from €2,500.
So €1,500 sells, but only as a fixed price for one concrete problem with a measurable time saving.

## Lead list files (added 30 Nov 2026)
- `data/leads-vlaams-brabant-2026-10.xlsx`: Salah's original workbook (tabs Uitleg, Samenvatting, Top 100, Alle bedrijven).
- `data/leads-top100.csv` and `data/leads-all.csv`: the same rows as CSV, with the Score formula computed.
- Contact fields come from the KBO and are the companies' own published details. Use them only for B2B outreach under rulebook section 4.
