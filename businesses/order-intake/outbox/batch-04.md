# Email batch 04

8 new contacts and 26 follow-ups. New contacts: impersonal addresses of legal persons only (source per row). Sent from atlasholding.hq@gmail.com only after Salah replies "send" in the CEO run's chat. Never more than 15 new contacts per calendar day: check `sent_on` in log.csv first. Follow-ups are replies in the thread of the first email (Gmail reply tool, `messageId` = `first_message_id`, `to` set explicitly) and are not new contacts. Before sending, the sending run re-reads each thread and drops every follow-up whose company has replied, bounced or said stop since the batch was written, and checks the Sent folder so that no email goes out twice.

**Replaces batch 03** (drafted 6 Dec, never sent: no "send" came in the 6 Dec run's chat). Same 7 new contacts and 26 first follow-ups, plus 1 new contact (Seru Resto Service, a published order address). A "send" counts only in the chat of the 10 Dec CEO run. **Sent on 10 Dec 2026 at about 11:57 Belgian time after Salah's go-ahead in the 10 Dec run's chat: all 34 accepted by Gmail (message ids in batch-04.json).**

## New contacts

| # | Company (KBO) | Town | To | Address source | Text | Subject |
|---|---|---|---|---|---|---|
| 1 | United Contractors Team (BV, 0849.506.303) | Aarschot | info@uct.eu | KBO register email (snapshot 27 Oct 2026) | v3 | T.a.v. de zaakvoerder: hoeveel bestellingen typt United Contractors Team nog over? |
| 2 | Drukkerij Atlanta (NV, 0413.916.717) | Diest | info@drukkerijatlanta.be | KBO register email (snapshot 27 Oct 2026) | v3 | T.a.v. de zaakvoerder: hoeveel bestellingen typt Drukkerij Atlanta nog over? |
| 3 | Casteels nv (NV, Jef Casteels & C°, 0457.067.364) | Aarschot | info@casteelsnv.be | KBO register email (snapshot 27 Oct 2026) | v3 | T.a.v. de zaakvoerder: hoeveel bestellingen typt Casteels nv nog over? |
| 4 | Seru Resto Service (BV, 0422.065.212) | Veurne | bestellingen@seru-restoservice.com | own website, contact page, labelled "Bestellingen:" (van-keuken-tot-tafel.be/van-vers-tot-diepvries/contact, read 10 Dec 2026); 16.5 FTE (busibee.be, year not shown); B2B only ("Wij doen geen particuliere verkoop") | v3 | T.a.v. de zaakvoerder: hoeveel bestellingen typt Seru Resto Service nog over? |
| 5 | B.B. Trans (BV, 0447.057.855) | Holsbeek | info@bbtrans.be | KBO register email (snapshot 27 Oct 2026) | v3t | T.a.v. de zaakvoerder: hoeveel transportopdrachten typt B.B. Trans nog over? |
| 6 | Transport De Smedt (NV, Algemeen Baanvervoer Fr. en G. De Smedt, 0400.667.111) | Meise | info@transdesmedt.be | KBO register email (snapshot 27 Oct 2026) | v3t | T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport De Smedt nog over? |
| 7 | Transport T.D.M (BV, 0883.235.577) | Dilbeek | info@transporttdm.be | KBO register email (snapshot 27 Oct 2026) | v3t | T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport T.D.M nog over? |
| 8 | Benelux Logistiek (BV, 0455.423.512) | Dilbeek | info@beneluxtrans.be | KBO register email (snapshot 27 Oct 2026); same address as Yaro (0474.018.610, same directors): mailed once | v3t | T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Benelux Logistiek nog over? |

## Follow-ups

| # | Company | To | First email | Text | Subject |
|---|---|---|---|---|---|
| F1 | Colosseum | info@colosseum.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij Colosseum? |
| F2 | Pardaen | info@pardaen.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij Pardaen? |
| F3 | Cibo | info@cibo.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij Cibo? |
| F4 | C.O.G.A.M. | info@cogam.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij C.O.G.A.M.? |
| F5 | Gebr. Hermans | info@gebr-hermans.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij Gebr. Hermans? |
| F6 | Knapen | info@gereedschappenknapen.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij Knapen? |
| F7 | C.R.V. Corthouts | info@belkorn.com | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij C.R.V. Corthouts? |
| F8 | Kartonnage Geyskens | info@kartonnage-geyskens.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij Kartonnage Geyskens? |
| F9 | D.D.G. | info@ddg.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij D.D.G.? |
| F10 | Mushroom City | info@mushroomcity.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij Mushroom City? |
| F11 | Biographic | info@biographic.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij Biographic? |
| F12 | Industrial Packaging Materials | info@i-p-m.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij Industrial Packaging Materials? |
| F13 | Meuleman Bouwmaterialen | info@meuleman-bouwmaterialen.be | dinsdag 1 december | fu1 | Re: Bestellingen overtypen bij Meuleman Bouwmaterialen? |
| F14 | Driesen | info@driesen.biz | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Driesen nog over? |
| F15 | Molens Dedobbeleer | info@dedobbeleermills.be | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Molens Dedobbeleer nog over? |
| F16 | Deldiche | info@deldiche.be | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Deldiche nog over? |
| F17 | Krautli | contact@krautli.be | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Krautli nog over? |
| F18 | Unil | info@unil.com | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Unil nog over? |
| F19 | Sico | info@sico-inks.com | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Sico nog over? |
| F20 | Derametal | info@derametal.be | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Derametal nog over? |
| F21 | Carveen | info@carveen.be | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Carveen nog over? |
| F22 | Bintz Technics | info@bintz.be | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Bintz Technics nog over? |
| F23 | Refacom | info@refacom.be | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Refacom nog over? |
| F24 | Bausch Datacom | info@bausch.be | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Bausch Datacom nog over? |
| F25 | Claessens Koffie | info@claessenskoffie.be | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Claessens Koffie nog over? |
| F26 | Zaden Van Diest | info@vandiest.be | donderdag 3 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Zaden Van Diest nog over? |

## Full texts

### 1. United Contractors Team (v3)
To: info@uct.eu
Subject: T.a.v. de zaakvoerder: hoeveel bestellingen typt United Contractors Team nog over?

```text
Goedendag,

Hoeveel bestellingen typt iemand bij United Contractors Team elke dag over uit een mail of pdf? Vijf? Vijftig? Telkens opnieuw productcodes, aantallen en leverdata intikken, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke bestellingen leest en klaarzet als orderregels voor uw eigen systeem: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone bestelling door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde orderregels in Excel. Daarna verwijder ik de bestelling, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 2. Drukkerij Atlanta (v3)
To: info@drukkerijatlanta.be
Subject: T.a.v. de zaakvoerder: hoeveel bestellingen typt Drukkerij Atlanta nog over?

```text
Goedendag,

Hoeveel bestellingen typt iemand bij Drukkerij Atlanta elke dag over uit een mail of pdf? Vijf? Vijftig? Telkens opnieuw productcodes, aantallen en leverdata intikken, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke bestellingen leest en klaarzet als orderregels voor uw eigen systeem: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone bestelling door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde orderregels in Excel. Daarna verwijder ik de bestelling, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 3. Casteels nv (v3)
To: info@casteelsnv.be
Subject: T.a.v. de zaakvoerder: hoeveel bestellingen typt Casteels nv nog over?

```text
Goedendag,

Hoeveel bestellingen typt iemand bij Casteels nv elke dag over uit een mail of pdf? Vijf? Vijftig? Telkens opnieuw productcodes, aantallen en leverdata intikken, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke bestellingen leest en klaarzet als orderregels voor uw eigen systeem: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone bestelling door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde orderregels in Excel. Daarna verwijder ik de bestelling, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 4. Seru Resto Service (v3)
To: bestellingen@seru-restoservice.com
Subject: T.a.v. de zaakvoerder: hoeveel bestellingen typt Seru Resto Service nog over?

```text
Goedendag,

Hoeveel bestellingen typt iemand bij Seru Resto Service elke dag over uit een mail of pdf? Vijf? Vijftig? Telkens opnieuw productcodes, aantallen en leverdata intikken, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke bestellingen leest en klaarzet als orderregels voor uw eigen systeem: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone bestelling door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde orderregels in Excel. Daarna verwijder ik de bestelling, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 5. B.B. Trans (v3t)
To: info@bbtrans.be
Subject: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt B.B. Trans nog over?

```text
Goedendag,

Hoeveel transportopdrachten typt iemand bij B.B. Trans elke dag over uit een mail of pdf? Laadadres, losadres, datum, aantal paletten, gewicht: telkens opnieuw intikken in de planning, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke opdrachten leest en klaarzet als regels voor uw planning: in Excel, of in een importbestand wanneer uw planningssoftware dat toelaat. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone transportopdracht door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde regels in Excel. Daarna verwijder ik de opdracht, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de planning doet.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 6. Transport De Smedt (v3t)
To: info@transdesmedt.be
Subject: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport De Smedt nog over?

```text
Goedendag,

Hoeveel transportopdrachten typt iemand bij Transport De Smedt elke dag over uit een mail of pdf? Laadadres, losadres, datum, aantal paletten, gewicht: telkens opnieuw intikken in de planning, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke opdrachten leest en klaarzet als regels voor uw planning: in Excel, of in een importbestand wanneer uw planningssoftware dat toelaat. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone transportopdracht door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde regels in Excel. Daarna verwijder ik de opdracht, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de planning doet.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 7. Transport T.D.M (v3t)
To: info@transporttdm.be
Subject: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport T.D.M nog over?

```text
Goedendag,

Hoeveel transportopdrachten typt iemand bij Transport T.D.M elke dag over uit een mail of pdf? Laadadres, losadres, datum, aantal paletten, gewicht: telkens opnieuw intikken in de planning, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke opdrachten leest en klaarzet als regels voor uw planning: in Excel, of in een importbestand wanneer uw planningssoftware dat toelaat. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone transportopdracht door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde regels in Excel. Daarna verwijder ik de opdracht, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de planning doet.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 8. Benelux Logistiek (v3t)
To: info@beneluxtrans.be
Subject: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Benelux Logistiek nog over?

```text
Goedendag,

Hoeveel transportopdrachten typt iemand bij Benelux Logistiek elke dag over uit een mail of pdf? Laadadres, losadres, datum, aantal paletten, gewicht: telkens opnieuw intikken in de planning, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke opdrachten leest en klaarzet als regels voor uw planning: in Excel, of in een importbestand wanneer uw planningssoftware dat toelaat. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone transportopdracht door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde regels in Excel. Daarna verwijder ik de opdracht, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de planning doet.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F1. Colosseum (fu1)
To: info@colosseum.be
Subject: Re: Bestellingen overtypen bij Colosseum?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij Colosseum bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F2. Pardaen (fu1)
To: info@pardaen.be
Subject: Re: Bestellingen overtypen bij Pardaen?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij Pardaen bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F3. Cibo (fu1)
To: info@cibo.be
Subject: Re: Bestellingen overtypen bij Cibo?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij Cibo bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F4. C.O.G.A.M. (fu1)
To: info@cogam.be
Subject: Re: Bestellingen overtypen bij C.O.G.A.M.?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij C.O.G.A.M. bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F5. Gebr. Hermans (fu1)
To: info@gebr-hermans.be
Subject: Re: Bestellingen overtypen bij Gebr. Hermans?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij Gebr. Hermans bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F6. Knapen (fu1)
To: info@gereedschappenknapen.be
Subject: Re: Bestellingen overtypen bij Knapen?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij Knapen bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F7. C.R.V. Corthouts (fu1)
To: info@belkorn.com
Subject: Re: Bestellingen overtypen bij C.R.V. Corthouts?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij C.R.V. Corthouts bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F8. Kartonnage Geyskens (fu1)
To: info@kartonnage-geyskens.be
Subject: Re: Bestellingen overtypen bij Kartonnage Geyskens?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij Kartonnage Geyskens bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F9. D.D.G. (fu1)
To: info@ddg.be
Subject: Re: Bestellingen overtypen bij D.D.G.?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij D.D.G. bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F10. Mushroom City (fu1)
To: info@mushroomcity.be
Subject: Re: Bestellingen overtypen bij Mushroom City?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij Mushroom City bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F11. Biographic (fu1)
To: info@biographic.be
Subject: Re: Bestellingen overtypen bij Biographic?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij Biographic bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F12. Industrial Packaging Materials (fu1)
To: info@i-p-m.be
Subject: Re: Bestellingen overtypen bij Industrial Packaging Materials?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij Industrial Packaging Materials bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F13. Meuleman Bouwmaterialen (fu1)
To: info@meuleman-bouwmaterialen.be
Subject: Re: Bestellingen overtypen bij Meuleman Bouwmaterialen?

```text
Goedendag,

Een korte opvolging van mijn mail van dinsdag 1 december: komen er bij Meuleman Bouwmaterialen bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F14. Driesen (fu1)
To: info@driesen.biz
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Driesen nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Driesen bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F15. Molens Dedobbeleer (fu1)
To: info@dedobbeleermills.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Molens Dedobbeleer nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Molens Dedobbeleer bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F16. Deldiche (fu1)
To: info@deldiche.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Deldiche nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Deldiche bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F17. Krautli (fu1)
To: contact@krautli.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Krautli nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Krautli bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F18. Unil (fu1)
To: info@unil.com
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Unil nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Unil bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F19. Sico (fu1)
To: info@sico-inks.com
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Sico nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Sico bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F20. Derametal (fu1)
To: info@derametal.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Derametal nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Derametal bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F21. Carveen (fu1)
To: info@carveen.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Carveen nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Carveen bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F22. Bintz Technics (fu1)
To: info@bintz.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Bintz Technics nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Bintz Technics bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F23. Refacom (fu1)
To: info@refacom.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Refacom nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Refacom bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F24. Bausch Datacom (fu1)
To: info@bausch.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Bausch Datacom nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Bausch Datacom bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F25. Claessens Koffie (fu1)
To: info@claessenskoffie.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Claessens Koffie nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Claessens Koffie bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F26. Zaden Van Diest (fu1)
To: info@vandiest.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Zaden Van Diest nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 3 december: komen er bij Zaden Van Diest bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```
