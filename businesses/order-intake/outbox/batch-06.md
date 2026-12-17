# Email batch 06

15 new contacts and 27 follow-ups. New contacts: impersonal addresses of legal persons only (source per row). Sent from atlasholding.hq@gmail.com only after Salah replies "send" in the CEO run's chat. Never more than 15 new contacts per calendar day: check `sent_on` in log.csv first. Follow-ups are replies in the thread of the first email (Gmail reply tool, `messageId` = `first_message_id`, `to` set explicitly) and are not new contacts. Before sending, the sending run re-reads each thread and drops every follow-up whose company has replied, bounced or said stop since the batch was written, and checks the Sent folder so that no email goes out twice.

**Three tests in one batch (from 17 Dec 2026):** 5 new contacts each for order intake (slot 1, text v4: shorter, and the first ask is a plain "ja" for an example), the safety data sheet register (slot 2, text s1, `businesses/sds-register/plan.md`) and the literature scan for medical device makers (slot 3, text l1, `businesses/literature-scan/plan.md`). No prices and no call times in any email.

**Follow-ups:** 24 last follow-ups with the price-list ask (fu2p) to batches 01 and 02 (their fu1 went out on 10 Dec, 7 days ago), and fu1 to batch 05's 3 contacts. Good Meat's fu1 goes to info@goodmeat.be (shown on its own site next to orders@, read 13 Dec), because orders@ is a machine inbox that answers every mail with an order confirmation.

**PubMed counts** in text l1 were run on 17 Dec 2026 through the PubMed connector; the exact query and PMID per firm are in `batch-06.json`. They count articles that mention the words in title or abstract, not articles about the device: by title, about 49 of 61 (CADskills), 3 of 14 (Gynetics), 9 of 20 (Orfit), 37 of 47 (CoMoveIT) and 15 of 22 (Gymna) are on topic (reviewer, 17 Dec). The email says that part of them touches the subject only sideways.

**At the send:** F25 (Good Meat) goes to info@goodmeat.be only; orders@goodmeat.be must be in neither To nor Cc. If the send falls on another day than 17 Dec, the PubMed sentence stays true (it names the date).

**Sent on Thu 17 Dec 2026, 08:39 to 08:41 Belgian time, after Salah's "send" in this run's chat: all 42 accepted by Gmail, recipients and subjects checked against this file (message ids in batch-06.json).** Gynetics answered automatically that info@gynetics.be is no longer monitored and points to NexpringHealth: closed, no follow-up.

## New contacts

| # | Test | Company (KBO) | Town | To | Address source and checks | Text | Subject |
|---|---|---|---|---|---|---|---|
| 1 | order-intake | Vleeswaren L. Michielssen (BV, 0417.501.361) | Schoten | sales@lmj.be | sales@ shown on its own site lmj.be (site check 15 Dec 2026); meat wholesaler; 49.2 FTE in 2025 (companyweb.be, read 17 Dec 2026); group membership not shown there | v4 | Bestellingen per mail bij Vleeswaren L. Michielssen: wie typt ze over? |
| 2 | order-intake | D.V. Foods (NV, 0440.798.484) | Tielt | info@dvfoods.be | KBO register email (snapshot 27 Oct 2026); food wholesaler; 29.8 FTE in 2025 (companyweb.be, read 17 Dec 2026); group membership not shown there; order channel unverified | v4 | Bestellingen per mail bij D.V. Foods: wie typt ze over? |
| 3 | order-intake | Noyen (NV, 0435.893.452) | Evergem | info@noyen.be | KBO register email (snapshot 27 Oct 2026); meat products; 23.6 FTE in 2025 (companyweb.be, read 17 Dec 2026); group membership not shown there; order channel unverified | v4 | Bestellingen per mail bij Noyen: wie typt ze over? |
| 4 | order-intake | Vlaemynck (NV, 0628.962.648) | Veurne | info@nvvlaemynck.be | KBO register email (snapshot 27 Oct 2026); fruit and vegetable wholesaler; 49.1 FTE in 2025 (companyweb.be, read 17 Dec 2026); group membership not shown there; order channel unverified | v4 | Bestellingen per mail bij Vlaemynck: wie typt ze over? |
| 5 | order-intake | Horeca Messiaen (E.M. Discount NV, 0434.095.586) | Gent | info@horeca-messiaen.be | KBO register email (snapshot 27 Oct 2026); food and drink wholesaler (site domain horeca-messiaen.be); 17.5 FTE in 2025 (companyweb.be, read 17 Dec 2026); a Messiaen NV (0415.168.314) also exists in Gent, link not checked; order channel unverified | v4 | Bestellingen per mail bij Horeca Messiaen: wie typt ze over? |
| 6 | sds-register | Moeyersons (NV, 0413.830.605) | Londerzeel | info@moeyersons.be | KBO register email (snapshot 27 Oct 2026); truck bodies; 25.7 FTE in 2025, no group seen (companyweb.be, screened 6 Dec 2026); product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Moeyersons in één lijst |
| 7 | sds-register | M.I.B.A (BV, 0885.745.206) | Liedekerke | info@miba.be | KBO register email (snapshot 27 Oct 2026); metal doors and windows; 50.8 FTE in 2025 (companyweb.be, screened 6 Dec 2026); product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van M.I.B.A in één lijst |
| 8 | sds-register | MA Precision (NV, 0428.587.768) | Aarschot | info@metal-aarschot.be | KBO register email (snapshot 27 Oct 2026), other domain than its website, so a bounce is possible; machining; 7.1 FTE in 2025 (busibee/companyweb, screened 6 Dec 2026); product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van MA Precision in één lijst |
| 9 | sds-register | Metaplex (NV, 0446.273.937) | Antwerpen | info@metaplex.be | KBO register email (snapshot 27 Oct 2026); plastic sheets and profiles; 6.1 FTE in 2025 (companyweb.be, read 17 Dec 2026); product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Metaplex in één lijst |
| 10 | sds-register | A.M.T. (BV, Algemene Metaalwerken en Toeleveringen Gebroeders Soenen, 0420.100.169) | Hooglede | info@amt-soenen.be | KBO register email (snapshot 27 Oct 2026); metalworking; 6.8 FTE in 2025 (companyweb.be, read 17 Dec 2026); product use assumed from the trade | s1 | T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van A.M.T. in één lijst |
| 11 | literature-scan | CADskills (BVBA as listed by pharmchoices.com, KBO not looked up) | Gent | info@cadskills.eu | address on its member page at mtec-sc.org and in the pharmchoices.com list (both read 17 Dec 2026); makes patient-specific jaw implants; "small (1-50)" staff (mtec-sc.org) | l1 | T.a.v. regulatory of kwaliteit: 61 PubMed-artikels uit 2026 die subperiostale implantaten vermelden |
| 12 | literature-scan | Gynetics (Gynetics Medical Products NV, 0412.701.841) | Lommel | info@gynetics.be | KBO register email (snapshot 27 Oct 2026); named as company of embryo transfer catheters in the US device register (accessgudid.nlm.nih.gov, read 17 Dec 2026); FTE not checked | l1 | T.a.v. regulatory of kwaliteit: 14 PubMed-artikels uit 2026 die embryotransfer en katheters vermelden |
| 13 | literature-scan | Orfit (Orfit Industries NV, KBO not looked up) | Wijnegem | welcome@orfit.com | own contact page orfit.com/contact (read 17 Dec 2026); radiation oncology and splinting products; size and ownership not shown | l1 | T.a.v. regulatory of kwaliteit: 20 PubMed-artikels uit 2026 die thermoplastische maskers vermelden |
| 14 | literature-scan | CoMoveIT (NV, 0771.706.264) | Brugge | info@comoveit.com | address in the SIVA device portal (portale.siva.it) and the pharmchoices.com list (both read 17 Dec 2026); makes head and head-foot controls for power wheelchairs; NV and KBO number from companyweb.be (17 Dec 2026); size not shown | l1 | T.a.v. regulatory of kwaliteit: 47 PubMed-artikels uit 2026 die elektrische rolstoelen vermelden |
| 15 | literature-scan | Gymna (NV, KBO not looked up) | Bilzen | info@gymna.com | own contact page gymna.com/en/contact (read 17 Dec 2026; copyright line GymnaUniphy); "Gymna NV" is the title of its own page in its dealer list; listed as manufacturer with an ultrasound-guided galvanic electrolysis system (energy-xprt.com, read 17 Dec 2026); size and ownership not shown | l1 | T.a.v. regulatory of kwaliteit: 22 PubMed-artikels uit 2026 die percutane elektrolyse vermelden |

## Follow-ups

| # | Company | To | First email | Text | Subject |
|---|---|---|---|---|---|
| F1 | Colosseum | info@colosseum.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij Colosseum? |
| F2 | Pardaen | info@pardaen.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij Pardaen? |
| F3 | Cibo | info@cibo.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij Cibo? |
| F4 | C.O.G.A.M. | info@cogam.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij C.O.G.A.M.? |
| F5 | Gebr. Hermans | info@gebr-hermans.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij Gebr. Hermans? |
| F6 | Knapen | info@gereedschappenknapen.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij Knapen? |
| F7 | C.R.V. Corthouts | info@belkorn.com | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij C.R.V. Corthouts? |
| F8 | Kartonnage Geyskens | info@kartonnage-geyskens.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij Kartonnage Geyskens? |
| F9 | D.D.G. | info@ddg.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij D.D.G.? |
| F10 | Mushroom City | info@mushroomcity.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij Mushroom City? |
| F11 | Biographic | info@biographic.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij Biographic? |
| F12 | Industrial Packaging Materials | info@i-p-m.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij Industrial Packaging Materials? |
| F13 | Meuleman Bouwmaterialen | info@meuleman-bouwmaterialen.be | dinsdag 1 december | fu2p | Re: Bestellingen overtypen bij Meuleman Bouwmaterialen? |
| F14 | Molens Dedobbeleer | info@dedobbeleermills.be | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Molens Dedobbeleer nog over? |
| F15 | Deldiche | info@deldiche.be | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Deldiche nog over? |
| F16 | Krautli | contact@krautli.be | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Krautli nog over? |
| F17 | Unil | info@unil.com | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Unil nog over? |
| F18 | Sico | info@sico-inks.com | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Sico nog over? |
| F19 | Derametal | info@derametal.be | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Derametal nog over? |
| F20 | Carveen | info@carveen.be | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Carveen nog over? |
| F21 | Bintz Technics | info@bintz.be | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Bintz Technics nog over? |
| F22 | Refacom | info@refacom.be | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Refacom nog over? |
| F23 | Bausch Datacom | info@bausch.be | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Bausch Datacom nog over? |
| F24 | Zaden Van Diest | info@vandiest.be | donderdag 3 december | fu2p | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Zaden Van Diest nog over? |
| F25 | Good Meat | info@goodmeat.be | maandag 14 december | fu1g | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Good Meat nog over? |
| F26 | Dranken Van Eetvelde | bestel@drankenvaneetvelde.be | maandag 14 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Dranken Van Eetvelde nog over? |
| F27 | Good'n Food | info@goodnfood.be | maandag 14 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Good'n Food nog over? |

## Full texts

### 1. Vleeswaren L. Michielssen (v4)
To: sales@lmj.be
Subject: Bestellingen per mail bij Vleeswaren L. Michielssen: wie typt ze over?

```text
Goedendag,

Komen er bij Vleeswaren L. Michielssen bestellingen binnen per mail of pdf, die iemand daarna overtypt?

Ik ben Salah, student in Leuven. Ik bouw een AI-toepassing die zo'n bestelling omzet in orderregels voor Excel of voor uw eigen systeem. Iemand van uw team keurt alles nog goed.

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Liever meteen testen met één eigen bestelling? Stuur die als antwoord door, met namen, e-mailadressen en telefoonnummers van personen onleesbaar gemaakt. Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel. Daarna verwijder ik de bestelling.

Niet de juiste persoon? Stuur deze mail gerust door naar wie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 2. D.V. Foods (v4)
To: info@dvfoods.be
Subject: Bestellingen per mail bij D.V. Foods: wie typt ze over?

```text
Goedendag,

Komen er bij D.V. Foods bestellingen binnen per mail of pdf, die iemand daarna overtypt?

Ik ben Salah, student in Leuven. Ik bouw een AI-toepassing die zo'n bestelling omzet in orderregels voor Excel of voor uw eigen systeem. Iemand van uw team keurt alles nog goed.

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Liever meteen testen met één eigen bestelling? Stuur die als antwoord door, met namen, e-mailadressen en telefoonnummers van personen onleesbaar gemaakt. Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel. Daarna verwijder ik de bestelling.

Niet de juiste persoon? Stuur deze mail gerust door naar wie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 3. Noyen (v4)
To: info@noyen.be
Subject: Bestellingen per mail bij Noyen: wie typt ze over?

```text
Goedendag,

Komen er bij Noyen bestellingen binnen per mail of pdf, die iemand daarna overtypt?

Ik ben Salah, student in Leuven. Ik bouw een AI-toepassing die zo'n bestelling omzet in orderregels voor Excel of voor uw eigen systeem. Iemand van uw team keurt alles nog goed.

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Liever meteen testen met één eigen bestelling? Stuur die als antwoord door, met namen, e-mailadressen en telefoonnummers van personen onleesbaar gemaakt. Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel. Daarna verwijder ik de bestelling.

Niet de juiste persoon? Stuur deze mail gerust door naar wie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 4. Vlaemynck (v4)
To: info@nvvlaemynck.be
Subject: Bestellingen per mail bij Vlaemynck: wie typt ze over?

```text
Goedendag,

Komen er bij Vlaemynck bestellingen binnen per mail of pdf, die iemand daarna overtypt?

Ik ben Salah, student in Leuven. Ik bouw een AI-toepassing die zo'n bestelling omzet in orderregels voor Excel of voor uw eigen systeem. Iemand van uw team keurt alles nog goed.

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Liever meteen testen met één eigen bestelling? Stuur die als antwoord door, met namen, e-mailadressen en telefoonnummers van personen onleesbaar gemaakt. Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel. Daarna verwijder ik de bestelling.

Niet de juiste persoon? Stuur deze mail gerust door naar wie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 5. Horeca Messiaen (v4)
To: info@horeca-messiaen.be
Subject: Bestellingen per mail bij Horeca Messiaen: wie typt ze over?

```text
Goedendag,

Komen er bij Horeca Messiaen bestellingen binnen per mail of pdf, die iemand daarna overtypt?

Ik ben Salah, student in Leuven. Ik bouw een AI-toepassing die zo'n bestelling omzet in orderregels voor Excel of voor uw eigen systeem. Iemand van uw team keurt alles nog goed.

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Liever meteen testen met één eigen bestelling? Stuur die als antwoord door, met namen, e-mailadressen en telefoonnummers van personen onleesbaar gemaakt. Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel. Daarna verwijder ik de bestelling.

Niet de juiste persoon? Stuur deze mail gerust door naar wie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 6. Moeyersons (s1)
To: info@moeyersons.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Moeyersons in één lijst

```text
Goedendag,

Lak, lasgas, lijm, ontvetter: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 7. M.I.B.A (s1)
To: info@miba.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van M.I.B.A in één lijst

```text
Goedendag,

Lak, lijm, PUR-schuim, reiniger: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 8. MA Precision (s1)
To: info@metal-aarschot.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van MA Precision in één lijst

```text
Goedendag,

Snijolie, koelvloeistof, ontvetter: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 9. Metaplex (s1)
To: info@metaplex.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van Metaplex in één lijst

```text
Goedendag,

Lijm, oplosmiddel, reiniger: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 10. A.M.T. (s1)
To: info@amt-soenen.be
Subject: T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van A.M.T. in één lijst

```text
Goedendag,

Snijolie, lasgas, verf, ontvetter: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 11. CADskills (l1)
To: info@cadskills.eu
Subject: T.a.v. regulatory of kwaliteit: 61 PubMed-artikels uit 2026 die subperiostale implantaten vermelden

```text
Goedendag,

Op 17 december vond ik in PubMed met één eenvoudige zoekopdracht 61 artikels uit 2026 die subperiostale implantaten vermelden in de titel of de samenvatting. Een deel gaat er maar zijdelings over. Eén van de artikels: "Complications and management of modified custom-made subperiosteal implants in severely atrophic maxilla and mandible: a retrospective cohort of 211 implants" (International Journal of Oral and Maxillofacial Surgery, https://doi.org/10.1016/j.ijom.2026.09.018).

De MDR (bijlage III) vraagt dat uw plan voor post-market surveillance ook relevante vakliteratuur gebruikt. Wie haalt bij CADskills de relevante artikels eruit?

Ik ben Salah, student farmacie in Leuven, met eerdere studies biomedische wetenschappen. Ik start met literatuurscans voor fabrikanten van medische hulpmiddelen: een Excel met elk artikel, door AI gescreend op titel en samenvatting (relevant of niet, waarom, en of er complicaties vermeld staan), met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Zal ik die 61 artikels gratis voor u screenen? Antwoord "ja", of noem een ander hulpmiddel. Normaal hebt u het bestand binnen twee werkdagen, en u zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 12. Gynetics (l1)
To: info@gynetics.be
Subject: T.a.v. regulatory of kwaliteit: 14 PubMed-artikels uit 2026 die embryotransfer en katheters vermelden

```text
Goedendag,

Op 17 december vond ik in PubMed met één eenvoudige zoekopdracht 14 artikels uit 2026 die embryotransfer en een katheter vermelden in de titel of de samenvatting. Een deel gaat er maar zijdelings over. Eén van de artikels: "Catheter contamination during embryo transfer: impact on outcomes of in vitro fertilization" (F&S Reports, https://doi.org/10.1016/j.xfre.2026.03.003).

De MDR (bijlage III) vraagt dat uw plan voor post-market surveillance ook relevante vakliteratuur gebruikt. Wie haalt bij Gynetics de relevante artikels eruit?

Ik ben Salah, student farmacie in Leuven, met eerdere studies biomedische wetenschappen. Ik start met literatuurscans voor fabrikanten van medische hulpmiddelen: een Excel met elk artikel, door AI gescreend op titel en samenvatting (relevant of niet, waarom, en of er complicaties vermeld staan), met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Zal ik die 14 artikels gratis voor u screenen? Antwoord "ja", of noem een ander hulpmiddel. Normaal hebt u het bestand binnen twee werkdagen, en u zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 13. Orfit (l1)
To: welcome@orfit.com
Subject: T.a.v. regulatory of kwaliteit: 20 PubMed-artikels uit 2026 die thermoplastische maskers vermelden

```text
Goedendag,

Op 17 december vond ik in PubMed met één eenvoudige zoekopdracht 20 artikels uit 2026 die thermoplastische maskers vermelden in de titel of de samenvatting. Een deel gaat er maar zijdelings over. Eén van de artikels: "Optimising electron beam 6 MeV radiotherapy: field-size-dependent dosimetric impact of perforated thermoplastic immobilisation masks" (Reports of Practical Oncology and Radiotherapy, https://doi.org/10.5603/rpor.113327).

De MDR (bijlage III) vraagt dat uw plan voor post-market surveillance ook relevante vakliteratuur gebruikt. Wie haalt bij Orfit de relevante artikels eruit?

Ik ben Salah, student farmacie in Leuven, met eerdere studies biomedische wetenschappen. Ik start met literatuurscans voor fabrikanten van medische hulpmiddelen: een Excel met elk artikel, door AI gescreend op titel en samenvatting (relevant of niet, waarom, en of er complicaties vermeld staan), met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Zal ik die 20 artikels gratis voor u screenen? Antwoord "ja", of noem een ander hulpmiddel. Normaal hebt u het bestand binnen twee werkdagen, en u zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 14. CoMoveIT (l1)
To: info@comoveit.com
Subject: T.a.v. regulatory of kwaliteit: 47 PubMed-artikels uit 2026 die elektrische rolstoelen vermelden

```text
Goedendag,

Op 17 december vond ik in PubMed met één eenvoudige zoekopdracht 47 artikels uit 2026 die elektrische rolstoelen vermelden in de titel of de samenvatting. Een deel gaat er maar zijdelings over. Eén van de artikels: "Cross-domain safety standards for semi-autonomous powered wheelchairs: a comparative analysis and harmonisation framework" (Disability and Rehabilitation: Assistive Technology, https://doi.org/10.1080/17483107.2026.2755704).

De MDR (bijlage III) vraagt dat uw plan voor post-market surveillance ook relevante vakliteratuur gebruikt. Wie haalt bij CoMoveIT de relevante artikels eruit?

Ik ben Salah, student farmacie in Leuven, met eerdere studies biomedische wetenschappen. Ik start met literatuurscans voor fabrikanten van medische hulpmiddelen: een Excel met elk artikel, door AI gescreend op titel en samenvatting (relevant of niet, waarom, en of er complicaties vermeld staan), met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Zal ik die 47 artikels gratis voor u screenen? Antwoord "ja", of noem een ander hulpmiddel. Normaal hebt u het bestand binnen twee werkdagen, en u zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 15. Gymna (l1)
To: info@gymna.com
Subject: T.a.v. regulatory of kwaliteit: 22 PubMed-artikels uit 2026 die percutane elektrolyse vermelden

```text
Goedendag,

Op 17 december vond ik in PubMed met één eenvoudige zoekopdracht 22 artikels uit 2026 die percutane elektrolyse vermelden in de titel of de samenvatting. Een deel gaat er maar zijdelings over. Eén van de artikels: "Percutaneous Electrolysis for the Management of Musculoskeletal Disorders. A Systematic Review With Meta-Analysis" (Physiotherapy Research International, https://doi.org/10.1002/pri.70352).

De MDR (bijlage III) vraagt dat uw plan voor post-market surveillance ook relevante vakliteratuur gebruikt. Wie haalt bij Gymna de relevante artikels eruit?

Ik ben Salah, student farmacie in Leuven, met eerdere studies biomedische wetenschappen. Ik start met literatuurscans voor fabrikanten van medische hulpmiddelen: een Excel met elk artikel, door AI gescreend op titel en samenvatting (relevant of niet, waarom, en of er complicaties vermeld staan), met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Zal ik die 22 artikels gratis voor u screenen? Antwoord "ja", of noem een ander hulpmiddel. Normaal hebt u het bestand binnen twee werkdagen, en u zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F1. Colosseum (fu2p)
To: info@colosseum.be
Subject: Re: Bestellingen overtypen bij Colosseum?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Colosseum rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F2. Pardaen (fu2p)
To: info@pardaen.be
Subject: Re: Bestellingen overtypen bij Pardaen?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Pardaen rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F3. Cibo (fu2p)
To: info@cibo.be
Subject: Re: Bestellingen overtypen bij Cibo?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Cibo rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F4. C.O.G.A.M. (fu2p)
To: info@cogam.be
Subject: Re: Bestellingen overtypen bij C.O.G.A.M.?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt C.O.G.A.M. rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F5. Gebr. Hermans (fu2p)
To: info@gebr-hermans.be
Subject: Re: Bestellingen overtypen bij Gebr. Hermans?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Gebr. Hermans rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F6. Knapen (fu2p)
To: info@gereedschappenknapen.be
Subject: Re: Bestellingen overtypen bij Knapen?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Knapen rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F7. C.R.V. Corthouts (fu2p)
To: info@belkorn.com
Subject: Re: Bestellingen overtypen bij C.R.V. Corthouts?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt C.R.V. Corthouts rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F8. Kartonnage Geyskens (fu2p)
To: info@kartonnage-geyskens.be
Subject: Re: Bestellingen overtypen bij Kartonnage Geyskens?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Kartonnage Geyskens rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F9. D.D.G. (fu2p)
To: info@ddg.be
Subject: Re: Bestellingen overtypen bij D.D.G.?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt D.D.G. rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F10. Mushroom City (fu2p)
To: info@mushroomcity.be
Subject: Re: Bestellingen overtypen bij Mushroom City?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Mushroom City rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F11. Biographic (fu2p)
To: info@biographic.be
Subject: Re: Bestellingen overtypen bij Biographic?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Biographic rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F12. Industrial Packaging Materials (fu2p)
To: info@i-p-m.be
Subject: Re: Bestellingen overtypen bij Industrial Packaging Materials?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Industrial Packaging Materials rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F13. Meuleman Bouwmaterialen (fu2p)
To: info@meuleman-bouwmaterialen.be
Subject: Re: Bestellingen overtypen bij Meuleman Bouwmaterialen?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Meuleman Bouwmaterialen rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F14. Molens Dedobbeleer (fu2p)
To: info@dedobbeleermills.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Molens Dedobbeleer nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Molens Dedobbeleer rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F15. Deldiche (fu2p)
To: info@deldiche.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Deldiche nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Deldiche rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F16. Krautli (fu2p)
To: contact@krautli.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Krautli nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Krautli rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F17. Unil (fu2p)
To: info@unil.com
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Unil nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Unil rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F18. Sico (fu2p)
To: info@sico-inks.com
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Sico nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Sico rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F19. Derametal (fu2p)
To: info@derametal.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Derametal nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Derametal rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F20. Carveen (fu2p)
To: info@carveen.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Carveen nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Carveen rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F21. Bintz Technics (fu2p)
To: info@bintz.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Bintz Technics nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Bintz Technics rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F22. Refacom (fu2p)
To: info@refacom.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Refacom nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Refacom rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F23. Bausch Datacom (fu2p)
To: info@bausch.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Bausch Datacom nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Bausch Datacom rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F24. Zaden Van Diest (fu2p)
To: info@vandiest.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Zaden Van Diest nog over?

```text
Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt Zaden Van Diest rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F25. Good Meat (fu1g)
To: info@goodmeat.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Good Meat nog over?

```text
Goedendag,

Ik ben Salah, student in Leuven, en ik bouw een AI-toepassing die bestellingen uit mails en pdf's omzet in orderregels. Maandag 14 december mailde ik naar uw besteladres orders@goodmeat.be en ik kreeg automatisch "Bedankt voor uw bestelling" terug. Het was geen bestelling, dus daar hoeft u niets mee te doen. Er komen bij u dus bestellingen per mail binnen. Typt iemand die daarna nog over in uw systeem?

Dan toon ik u graag gratis wat AI daarmee doet. Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Of stuur meteen één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F26. Dranken Van Eetvelde (fu1)
To: bestel@drankenvaneetvelde.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Dranken Van Eetvelde nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van maandag 14 december: komen er bij Dranken Van Eetvelde bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F27. Good'n Food (fu1)
To: info@goodnfood.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Good'n Food nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van maandag 14 december: komen er bij Good'n Food bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```
