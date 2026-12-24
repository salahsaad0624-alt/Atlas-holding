# Email batch 08

15 new contacts and 25 follow-ups. New contacts: impersonal addresses of legal persons only (source per row). Sent from atlasholding.hq@gmail.com only after Salah replies "send" in the CEO run's chat. Never more than 15 new contacts per calendar day: check `sent_on` in log.csv first. Follow-ups are replies in the thread of the first email (Gmail reply tool, `messageId` = `first_message_id`, `to` set explicitly) and are not new contacts. Before sending, the sending run re-reads each thread and drops every follow-up whose company has replied, bounced or said stop since the batch was written, and checks the Sent folder so that no email goes out twice.

**Batch 08 (Thu 24 Dec 2026 run). Replaces batch 07**, which was never sent: no "send" came in the 20 Dec run's chat, and the Sent folder has no mail since 17 Dec 08:41 (read 24 Dec, about 01:45). A "send" in the 20 Dec chat no longer counts. Batch 08 = batch 07's 4 new contacts and 22 follow-ups, plus 11 new contacts screened on 24 Dec and the last follow-up to batch 05's 3 firms. No new order-intake contacts (slot 1 closes 31 Dec).

**New contacts (15, the daily maximum):** 12 for the safety data sheet register (text s1) and 3 for the literature scan (text l1). All carry one extra line because they land in the holiday weeks: "Druk rond de feestdagen? Een antwoord begin januari is ook goed." The 9 first follow-ups to the safety-sheet and literature contacts carry the same line. The 9 new SDS firms are food producers from the Flanders list in the Claude Project (KBO-registered role addresses), size read on companyweb.be or busibee.be on 24 Dec; the 2 new device makers publish their info@ address on their own pages.

**PubMed counts** run on 24 Dec 2026 through the PubMed connector (queries in batch-08.json, `pubmed_query`): Andocor 43, Minze Health 33. Trimedy keeps its 20 Dec count (61) and says so.

**Follow-ups (25):** fu1 to batch 06's 14 live contacts (first email 17 Dec); last follow-up (fu2, fu2t) to batch 04's 8 contacts (first email 10 Dec, fu1 14 Dec); last follow-up (fu2) to batch 05's 3 contacts (first email 14 Dec, fu1 17 Dec). Good Meat: reply in the thread of the fu1g message to info@goodmeat.be, never to orders@ (a machine inbox).

**At the send:** re-read every thread first and drop any follow-up whose company has replied, bounced or said stop; check the Sent folder so nothing goes out twice; at most 15 new contacts on the calendar day of the send.

## New contacts

| # | Test | Company (KBO) | Town | To | Address source and checks | Text | Subject |
|---|---|---|---|---|---|---|---|
| 1 | sds-register | Brouwerij The Musketeers (legal person in KBO, form not read, 0862.949.612) | Sint-Gillis-Waas | info@themusketeers.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 70); name says brewery, KBO main NACE 46349 (beverage wholesale), own brewing not checked; 17.5 FTE in 2025, 11 in 2024 (companyweb.be, read 20 Dec 2026); group not shown there; product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Brouwerij The Musketeers in één lijst |
| 2 | sds-register | Wobam (legal person in KBO, form not read, 0838.168.684) | Menen | info@brouwerij-eutropius.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 164; KBO website belgiancontractbrewery.com); brewery (Brouwerij Eutropius domain); 6 FTE in 2025 and 2024 (companyweb.be, stored copy 19 Oct 2026, read 20 Dec 2026); group not shown there; product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Wobam in één lijst |
| 3 | sds-register | Henka (legal person in KBO, form not read, 0461.350.905) | Temse | info@henka.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 142); meat processing; 5 FTE in 2025, 6.3 in 2024 (companyweb.be, read 20 Dec 2026), at the bottom of our range; group not shown there; product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Henka in één lijst |
| 4 | sds-register | Calibra (NV, 0414.807.038) | Roeselare | info@calibra.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 122); poultry processing (KBO NACE 10120); 27.2 FTE in 2025 (companyweb.be, read 24 Dec 2026); group not shown (two corporate directors, relation not stated, busibee.be); product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Calibra in één lijst |
| 5 | sds-register | Ernell (NV, 0419.704.944) | Temse | onthaal@ernell.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 124); meat products (KBO NACE 10130); 44.5 FTE in 2025 (companyweb.be, read 24 Dec 2026); group not shown; product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Ernell in één lijst |
| 6 | sds-register | BENS Deli (NV, 0456.684.809) | Wommelgem | info@bensdeli.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 137); meat products (KBO NACE 10130); 21.7 FTE in 2025 (companyweb.be, read 24 Dec 2026); group not shown; product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van BENS Deli in één lijst |
| 7 | sds-register | Food for Freedom (NV, 0429.499.568) | Maldegem | info@hobbit.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 130); food production (KBO NACE 10890, site hobbit.be); 46.2 FTE in 2025 (companyweb.be, stored copy 28 Sep 2026, read 24 Dec 2026); group not shown; own production likely, not confirmed on a page; product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Food for Freedom in één lijst |
| 8 | sds-register | Didess (BV, 0457.914.234) | Lille | info@didess.com | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 138); biscuits and pastry (KBO NACE 10720); 34.1 FTE in 2025 (companyweb.be, stored copy 22 Oct 2026, read 24 Dec 2026); group not shown; own production likely (own-brand products at resellers); product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Didess in één lijst |
| 9 | sds-register | Vermeiren Princeps (NV, 0400.787.667) | Bornem | info@vermeirenprinceps.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 113); speculoos and biscuits (KBO NACE 10720; VRT news 18 Feb 2021: extra production line, headline only); 26.7 FTE in 2025 (companyweb.be, read 24 Dec 2026); a Vermeiren Group (0887.199.216) came up in a search, link not checked; product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Vermeiren Princeps in één lijst |
| 10 | sds-register | Safa Company (BV, 0773.716.639) | Gent | info@safacompany.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 213); vegetable processing (KBO NACE 10391; building cleaning also among its registered activities); 39.3 FTE (busibee.be, accounts Jul 2024 to Dec 2025, read 24 Dec 2026); group not shown; own production not confirmed on a page; product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Safa Company in één lijst |
| 11 | sds-register | Kook (BV, 0477.843.279) | Pittem | info@lunchtime.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 146); prepared meals (KBO NACE 10850, site lunchtime.be); 15.3 FTE in 2025 (companyweb.be, read 24 Dec 2026); group not shown; product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Kook in één lijst |
| 12 | sds-register | Borlix (legal person in KBO, form not read, 0462.704.252) | Brugge | info@borlix.be | KBO register email (KBO Open Data snapshot 27 Oct 2026, Flanders list in the Claude Project, row 143); animal feed (KBO NACE 10910); 11.2 FTE in 2024, no 2025 figure (companyweb.be, read 24 Dec 2026); group not shown; product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Borlix in één lijst |
| 13 | literature-scan | Trimedy (BV, 1003.419.468) | Arendonk (KBO) / Gent (contact page) | info@trimedy.com | info@ and company number BE 1003.419.468 on its own contact page trimedy.com/contactus (read 20 Dec 2026, page returned by a search); custom subperiosteal frames (All-on-Frame) and custom 3D-printed facial implants (trimedy.com/products; flanders.bio member page: designed and manufactured to fit each patient); main NACE 32.500, manufacture of medical and dental instruments; 3 FTE (busibee.be, stored copy 11 Nov 2026); own manufacture not confirmed; same street address in Gent as Surgi-Tec NV, link not checked | l1 | T.a.v. regulatory of kwaliteit: 61 PubMed-artikels uit 2026 die subperiostale implantaten vermelden |
| 14 | literature-scan | Andocor (NV, 0458.952.035) | Hoogstraten | info@andocor.com | info@andocor.com on its own page andocor.com/about (read 24 Dec 2026, page returned by a search): "development and production of heart catheters and cannulas for open-heart surgeries", Kruisblok 9, Hoogstraten; NV and KBO number on busibee.be (read 24 Dec 2026); 38.1 FTE, year not labelled (accounts to Jun 2025, busibee.be); no parent seen, shareholders not shown | l1 | T.a.v. regulatory of kwaliteit: 43 PubMed-artikels uit 2026 die canules voor hartchirurgie of ECMO vermelden |
| 15 | literature-scan | Minze Health (NV (Minze NV), 0633.612.215) | Antwerpen | info@minzehealth.com | info@minzehealth.com on its own home page minzehealth.com (read 24 Dec 2026, page returned by a search): "Home based uroflowmetry with a bladder diary and IPSS", based in Antwerp, also a US office; CE classes Im, I and IIa on support.minzehealth.com (Regulatory page, read 24 Dec 2026); SA/NV, 13.4 FTE in 2025, Lange Gasthuisstraat 29/15 Antwerpen (companyweb.be, stored copy 24 Oct 2026), same street address as its site; venture-backed, no parent seen | l1 | T.a.v. regulatory of kwaliteit: 33 PubMed-artikels uit 2026 die uroflowmetrie thuis of digitale plasdagboeken vermelden |

## Follow-ups

| # | Company | To | First email | Text | Subject |
|---|---|---|---|---|---|
| F1 | Vleeswaren L. Michielssen | sales@lmj.be | donderdag 17 december | fu1v | Re: Bestellingen per mail bij Vleeswaren L. Michielssen: wie typt ze over? |
| F2 | D.V. Foods | info@dvfoods.be | donderdag 17 december | fu1v | Re: Bestellingen per mail bij D.V. Foods: wie typt ze over? |
| F3 | Noyen | info@noyen.be | donderdag 17 december | fu1v | Re: Bestellingen per mail bij Noyen: wie typt ze over? |
| F4 | Vlaemynck | info@nvvlaemynck.be | donderdag 17 december | fu1v | Re: Bestellingen per mail bij Vlaemynck: wie typt ze over? |
| F5 | Horeca Messiaen | info@horeca-messiaen.be | donderdag 17 december | fu1v | Re: Bestellingen per mail bij Horeca Messiaen: wie typt ze over? |
| F6 | Moeyersons | info@moeyersons.be | donderdag 17 december | fu1s | Re: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Moeyersons in één lijst |
| F7 | M.I.B.A | info@miba.be | donderdag 17 december | fu1s | Re: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van M.I.B.A in één lijst |
| F8 | MA Precision | info@metal-aarschot.be | donderdag 17 december | fu1s | Re: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van MA Precision in één lijst |
| F9 | Metaplex | info@metaplex.be | donderdag 17 december | fu1s | Re: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Metaplex in één lijst |
| F10 | A.M.T | info@amt-soenen.be | donderdag 17 december | fu1s | Re: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van A.M.T. in één lijst |
| F11 | CADskills | info@cadskills.eu | donderdag 17 december | fu1l | Re: T.a.v. regulatory of kwaliteit: 61 PubMed-artikels uit 2026 die subperiostale implantaten vermelden |
| F12 | Orfit | welcome@orfit.com | donderdag 17 december | fu1l | Re: T.a.v. regulatory of kwaliteit: 20 PubMed-artikels uit 2026 die thermoplastische maskers vermelden |
| F13 | CoMoveIT | info@comoveit.com | donderdag 17 december | fu1l | Re: T.a.v. regulatory of kwaliteit: 47 PubMed-artikels uit 2026 die elektrische rolstoelen vermelden |
| F14 | Gymna | info@gymna.com | donderdag 17 december | fu1l | Re: T.a.v. regulatory of kwaliteit: 22 PubMed-artikels uit 2026 die percutane elektrolyse vermelden |
| F15 | United Contractors Team | info@uct.eu | donderdag 10 december | fu2 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt United Contractors Team nog over? |
| F16 | Drukkerij Atlanta | info@drukkerijatlanta.be | donderdag 10 december | fu2 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Drukkerij Atlanta nog over? |
| F17 | Casteels nv | info@casteelsnv.be | donderdag 10 december | fu2 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Casteels nv nog over? |
| F18 | Seru Resto Service | bestellingen@seru-restoservice.com | donderdag 10 december | fu2 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Seru Resto Service nog over? |
| F19 | B.B. Trans | info@bbtrans.be | donderdag 10 december | fu2t | Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt B.B. Trans nog over? |
| F20 | Transport De Smedt | info@transdesmedt.be | donderdag 10 december | fu2t | Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport De Smedt nog over? |
| F21 | Transport T.D.M | info@transporttdm.be | donderdag 10 december | fu2t | Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport T.D.M nog over? |
| F22 | Benelux Logistiek | info@beneluxtrans.be | donderdag 10 december | fu2t | Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Benelux Logistiek nog over? |
| F23 | Good Meat | info@goodmeat.be | maandag 14 december | fu2 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Good Meat nog over? |
| F24 | Dranken Van Eetvelde | bestel@drankenvaneetvelde.be | maandag 14 december | fu2 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Dranken Van Eetvelde nog over? |
| F25 | Good'n Food | info@goodnfood.be | maandag 14 december | fu2 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Good'n Food nog over? |

## Full texts

### 1. Brouwerij The Musketeers (s1)
To: info@themusketeers.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Brouwerij The Musketeers in één lijst

```text
Goedendag,

Loog, zuur reinigingsmiddel, ontsmettingsmiddel, CO2: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 2. Wobam (s1)
To: info@brouwerij-eutropius.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Wobam in één lijst

```text
Goedendag,

Loog, zuur reinigingsmiddel, ontsmettingsmiddel, CO2: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 3. Henka (s1)
To: info@henka.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Henka in één lijst

```text
Goedendag,

Schuimreiniger, ontsmettingsmiddel, ontkalker, smeermiddel: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 4. Calibra (s1)
To: info@calibra.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Calibra in één lijst

```text
Goedendag,

Schuimreiniger, ontsmettingsmiddel, ontkalker, smeermiddel: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 5. Ernell (s1)
To: onthaal@ernell.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Ernell in één lijst

```text
Goedendag,

Schuimreiniger, ontsmettingsmiddel, ontkalker, smeermiddel: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 6. BENS Deli (s1)
To: info@bensdeli.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van BENS Deli in één lijst

```text
Goedendag,

Ovenreiniger, schuimreiniger, ontsmettingsmiddel, smeermiddel: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 7. Food for Freedom (s1)
To: info@hobbit.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Food for Freedom in één lijst

```text
Goedendag,

Reinigingsmiddel, ontkalker, ontsmettingsmiddel, smeermiddel: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 8. Didess (s1)
To: info@didess.com
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Didess in één lijst

```text
Goedendag,

Ovenreiniger, ontvetter, ontsmettingsmiddel, smeermiddel: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 9. Vermeiren Princeps (s1)
To: info@vermeirenprinceps.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Vermeiren Princeps in één lijst

```text
Goedendag,

Ovenreiniger, ontvetter, ontsmettingsmiddel, smeermiddel: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 10. Safa Company (s1)
To: info@safacompany.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Safa Company in één lijst

```text
Goedendag,

Schuimreiniger, ontkalker, ontsmettingsmiddel, smeermiddel: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 11. Kook (s1)
To: info@lunchtime.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Kook in één lijst

```text
Goedendag,

Ovenreiniger, vaatwasmiddel, ontsmettingsmiddel, ontkalker: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 12. Borlix (s1)
To: info@borlix.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Borlix in één lijst

```text
Goedendag,

Ontvetter, ontsmettingsmiddel, smeermiddel, middelen tegen ongedierte: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 13. Trimedy (l1)
To: info@trimedy.com
Subject: T.a.v. regulatory of kwaliteit: 61 PubMed-artikels uit 2026 die subperiostale implantaten vermelden

```text
Goedendag,

Op 20 december vond ik in PubMed met één eenvoudige zoekopdracht 61 artikels uit 2026 die subperiostale implantaten vermelden in de titel of de samenvatting. Een deel gaat er maar zijdelings over. Eén van de artikels: "CAD/CAM-assisted subperiosteal implant rehabilitation of a severely atrophic maxilla: A digital workflow case report" (Journal of Stomatology, Oral and Maxillofacial Surgery, https://doi.org/10.1016/j.jormas.2026.102762).

De MDR (bijlage III) vraagt dat uw plan voor post-market surveillance ook relevante vakliteratuur gebruikt. Wie haalt bij Trimedy de relevante artikels eruit?

Ik ben Salah, student farmacie in Leuven, met eerdere studies biomedische wetenschappen. Ik start met literatuurscans voor fabrikanten van medische hulpmiddelen: een Excel met elk artikel, door AI gescreend op titel en samenvatting (relevant of niet, waarom, en of er complicaties vermeld staan), met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Zal ik die 61 artikels gratis voor u screenen? Antwoord "ja", of noem een ander hulpmiddel. Normaal hebt u het bestand binnen twee werkdagen, en u zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 14. Andocor (l1)
To: info@andocor.com
Subject: T.a.v. regulatory of kwaliteit: 43 PubMed-artikels uit 2026 die canules voor hartchirurgie of ECMO vermelden

```text
Goedendag,

Op 24 december vond ik in PubMed met één eenvoudige zoekopdracht 43 artikels uit 2026 die arteriële, veneuze of cardioplegiecanules bij hartchirurgie of ECMO vermelden in de titel of de samenvatting. Een deel gaat er maar zijdelings over. Eén van de artikels: "Engineering Development of a Bi-directional Arterial Cannula with Peripheral Access for Cardiopulmonary Bypass" (Cardiovascular Engineering and Technology, https://doi.org/10.1007/s13239-026-00820-6).

De MDR (bijlage III) vraagt dat uw plan voor post-market surveillance ook relevante vakliteratuur gebruikt. Wie haalt bij Andocor de relevante artikels eruit?

Ik ben Salah, student farmacie in Leuven, met eerdere studies biomedische wetenschappen. Ik start met literatuurscans voor fabrikanten van medische hulpmiddelen: een Excel met elk artikel, door AI gescreend op titel en samenvatting (relevant of niet, waarom, en of er complicaties vermeld staan), met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Zal ik die 43 artikels gratis voor u screenen? Antwoord "ja", of noem een ander hulpmiddel. Normaal hebt u het bestand binnen twee werkdagen, en u zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 15. Minze Health (l1)
To: info@minzehealth.com
Subject: T.a.v. regulatory of kwaliteit: 33 PubMed-artikels uit 2026 die uroflowmetrie thuis of digitale plasdagboeken vermelden

```text
Goedendag,

Op 24 december vond ik in PubMed met één eenvoudige zoekopdracht 33 artikels uit 2026 die uroflowmetrie thuis of digitale plasdagboeken vermelden in de titel of de samenvatting. Een deel gaat er maar zijdelings over. Eén van de artikels: "Digital versus paper-based voiding diaries: a feasibility study of usability, data quality, patient satisfaction and adherence" (World Journal of Urology, https://doi.org/10.1007/s00345-026-06609-5).

De MDR (bijlage III) vraagt dat uw plan voor post-market surveillance ook relevante vakliteratuur gebruikt. Wie haalt bij Minze Health de relevante artikels eruit?

Ik ben Salah, student farmacie in Leuven, met eerdere studies biomedische wetenschappen. Ik start met literatuurscans voor fabrikanten van medische hulpmiddelen: een Excel met elk artikel, door AI gescreend op titel en samenvatting (relevant of niet, waarom, en of er complicaties vermeld staan), met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Zal ik die 33 artikels gratis voor u screenen? Antwoord "ja", of noem een ander hulpmiddel. Normaal hebt u het bestand binnen twee werkdagen, en u zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt. Druk rond de feestdagen? Een antwoord begin januari is ook goed.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F1. Vleeswaren L. Michielssen (fu1v)
To: sales@lmj.be
Subject: Re: Bestellingen per mail bij Vleeswaren L. Michielssen: wie typt ze over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december. Typt iemand bij Vleeswaren L. Michielssen bestellingen over die per mail of pdf binnenkomen?

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Of stuur meteen één eigen bestelling door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt). Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel.

Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F2. D.V. Foods (fu1v)
To: info@dvfoods.be
Subject: Re: Bestellingen per mail bij D.V. Foods: wie typt ze over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december. Typt iemand bij D.V. Foods bestellingen over die per mail of pdf binnenkomen?

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Of stuur meteen één eigen bestelling door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt). Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel.

Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F3. Noyen (fu1v)
To: info@noyen.be
Subject: Re: Bestellingen per mail bij Noyen: wie typt ze over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december. Typt iemand bij Noyen bestellingen over die per mail of pdf binnenkomen?

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Of stuur meteen één eigen bestelling door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt). Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel.

Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F4. Vlaemynck (fu1v)
To: info@nvvlaemynck.be
Subject: Re: Bestellingen per mail bij Vlaemynck: wie typt ze over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december. Typt iemand bij Vlaemynck bestellingen over die per mail of pdf binnenkomen?

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Of stuur meteen één eigen bestelling door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt). Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel.

Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F5. Horeca Messiaen (fu1v)
To: info@horeca-messiaen.be
Subject: Re: Bestellingen per mail bij Horeca Messiaen: wie typt ze over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december. Typt iemand bij Horeca Messiaen bestellingen over die per mail of pdf binnenkomen?

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Of stuur meteen één eigen bestelling door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt). Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel.

Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F6. Moeyersons (fu1s)
To: info@moeyersons.be
Subject: Re: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Moeyersons in één lijst

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december over de veiligheidsinformatiebladen van Moeyersons.

Stuur me als antwoord één blad door als pdf. Normaal krijgt u binnen twee werkdagen gratis de ingevulde lijn terug in Excel: product, leverancier, datum van het blad, H-zinnen, pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Liever eerst een voorbeeld? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F7. M.I.B.A (fu1s)
To: info@miba.be
Subject: Re: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van M.I.B.A in één lijst

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december over de veiligheidsinformatiebladen van M.I.B.A.

Stuur me als antwoord één blad door als pdf. Normaal krijgt u binnen twee werkdagen gratis de ingevulde lijn terug in Excel: product, leverancier, datum van het blad, H-zinnen, pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Liever eerst een voorbeeld? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F8. MA Precision (fu1s)
To: info@metal-aarschot.be
Subject: Re: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van MA Precision in één lijst

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december over de veiligheidsinformatiebladen van MA Precision.

Stuur me als antwoord één blad door als pdf. Normaal krijgt u binnen twee werkdagen gratis de ingevulde lijn terug in Excel: product, leverancier, datum van het blad, H-zinnen, pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Liever eerst een voorbeeld? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F9. Metaplex (fu1s)
To: info@metaplex.be
Subject: Re: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Metaplex in één lijst

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december over de veiligheidsinformatiebladen van Metaplex.

Stuur me als antwoord één blad door als pdf. Normaal krijgt u binnen twee werkdagen gratis de ingevulde lijn terug in Excel: product, leverancier, datum van het blad, H-zinnen, pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Liever eerst een voorbeeld? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F10. A.M.T (fu1s)
To: info@amt-soenen.be
Subject: Re: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van A.M.T. in één lijst

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december over de veiligheidsinformatiebladen van A.M.T.

Stuur me als antwoord één blad door als pdf. Normaal krijgt u binnen twee werkdagen gratis de ingevulde lijn terug in Excel: product, leverancier, datum van het blad, H-zinnen, pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Liever eerst een voorbeeld? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door. Druk rond de feestdagen? Een antwoord begin januari is ook goed. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F11. CADskills (fu1l)
To: info@cadskills.eu
Subject: Re: T.a.v. regulatory of kwaliteit: 61 PubMed-artikels uit 2026 die subperiostale implantaten vermelden

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december. Ik bood aan om de 61 PubMed-artikels uit 2026 die subperiostale implantaten vermelden (telling van 17 december) gratis te screenen voor CADskills: per artikel relevant of niet, waarom, en of de samenvatting complicaties vermeldt, met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Antwoord "ja" en u krijgt het Excel-bestand normaal binnen twee werkdagen. U zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt. Druk rond de feestdagen? Een antwoord begin januari is ook goed. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F12. Orfit (fu1l)
To: welcome@orfit.com
Subject: Re: T.a.v. regulatory of kwaliteit: 20 PubMed-artikels uit 2026 die thermoplastische maskers vermelden

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december. Ik bood aan om de 20 PubMed-artikels uit 2026 die thermoplastische maskers vermelden (telling van 17 december) gratis te screenen voor Orfit: per artikel relevant of niet, waarom, en of de samenvatting complicaties vermeldt, met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Antwoord "ja" en u krijgt het Excel-bestand normaal binnen twee werkdagen. U zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt. Druk rond de feestdagen? Een antwoord begin januari is ook goed. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F13. CoMoveIT (fu1l)
To: info@comoveit.com
Subject: Re: T.a.v. regulatory of kwaliteit: 47 PubMed-artikels uit 2026 die elektrische rolstoelen vermelden

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december. Ik bood aan om de 47 PubMed-artikels uit 2026 die elektrische rolstoelen vermelden (telling van 17 december) gratis te screenen voor CoMoveIT: per artikel relevant of niet, waarom, en of de samenvatting complicaties vermeldt, met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Antwoord "ja" en u krijgt het Excel-bestand normaal binnen twee werkdagen. U zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt. Druk rond de feestdagen? Een antwoord begin januari is ook goed. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F14. Gymna (fu1l)
To: info@gymna.com
Subject: Re: T.a.v. regulatory of kwaliteit: 22 PubMed-artikels uit 2026 die percutane elektrolyse vermelden

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 17 december. Ik bood aan om de 22 PubMed-artikels uit 2026 die percutane elektrolyse vermelden (telling van 17 december) gratis te screenen voor Gymna: per artikel relevant of niet, waarom, en of de samenvatting complicaties vermeldt, met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Antwoord "ja" en u krijgt het Excel-bestand normaal binnen twee werkdagen. U zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt. Druk rond de feestdagen? Een antwoord begin januari is ook goed. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F15. United Contractors Team (fu2)
To: info@uct.eu
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt United Contractors Team nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij United Contractors Team bestellingen over uit mail of pdf, dan zet ik er gratis één om in ingevulde orderregels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F16. Drukkerij Atlanta (fu2)
To: info@drukkerijatlanta.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Drukkerij Atlanta nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij Drukkerij Atlanta bestellingen over uit mail of pdf, dan zet ik er gratis één om in ingevulde orderregels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F17. Casteels nv (fu2)
To: info@casteelsnv.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Casteels nv nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij Casteels nv bestellingen over uit mail of pdf, dan zet ik er gratis één om in ingevulde orderregels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F18. Seru Resto Service (fu2)
To: bestellingen@seru-restoservice.com
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Seru Resto Service nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij Seru Resto Service bestellingen over uit mail of pdf, dan zet ik er gratis één om in ingevulde orderregels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F19. B.B. Trans (fu2t)
To: info@bbtrans.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt B.B. Trans nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij B.B. Trans transportopdrachten over uit mail of pdf, dan zet ik er gratis één om in ingevulde regels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F20. Transport De Smedt (fu2t)
To: info@transdesmedt.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport De Smedt nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij Transport De Smedt transportopdrachten over uit mail of pdf, dan zet ik er gratis één om in ingevulde regels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F21. Transport T.D.M (fu2t)
To: info@transporttdm.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport T.D.M nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij Transport T.D.M transportopdrachten over uit mail of pdf, dan zet ik er gratis één om in ingevulde regels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F22. Benelux Logistiek (fu2t)
To: info@beneluxtrans.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Benelux Logistiek nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij Benelux Logistiek transportopdrachten over uit mail of pdf, dan zet ik er gratis één om in ingevulde regels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F23. Good Meat (fu2)
To: info@goodmeat.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Good Meat nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij Good Meat bestellingen over uit mail of pdf, dan zet ik er gratis één om in ingevulde orderregels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F24. Dranken Van Eetvelde (fu2)
To: bestel@drankenvaneetvelde.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Dranken Van Eetvelde nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij Dranken Van Eetvelde bestellingen over uit mail of pdf, dan zet ik er gratis één om in ingevulde orderregels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F25. Good'n Food (fu2)
To: info@goodnfood.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Good'n Food nog over?

```text
Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij Good'n Food bestellingen over uit mail of pdf, dan zet ik er gratis één om in ingevulde orderregels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```
