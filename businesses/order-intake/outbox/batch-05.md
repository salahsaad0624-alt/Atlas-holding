# Email batch 05

3 new contacts and 8 follow-ups. New contacts: impersonal addresses of legal persons only (source per row). Sent from atlasholding.hq@gmail.com only after Salah replies "send" in the CEO run's chat. Never more than 15 new contacts per calendar day: check `sent_on` in log.csv first. Follow-ups are replies in the thread of the first email (Gmail reply tool, `messageId` = `first_message_id`, `to` set explicitly) and are not new contacts. Before sending, the sending run re-reads each thread and drops every follow-up whose company has replied, bounced or said stop since the batch was written, and checks the Sent folder so that no email goes out twice.

**Course change (doctrine 8, 13 Dec):** new contacts come only from firms that publish an order address or label an address for orders on their own site (segment test; text v3 unchanged). Only 3 of about 25 food firms and 0 of 5 non-food firms checked on 13 Dec passed; the batch is short rather than padded. Follow-ups: fu1 to the 8 new contacts of batch 04 (first email Thu 10 Dec, so day 3 or later). fu2 to batches 01 and 02 is not in this batch: it goes at least 5 days after their fu1 of 10 Dec, so in the Thu 17 Dec run (text fu2p, the price-list ask). **Sent on Mon 14 Dec 2026 at about 13:41 Belgian time after Salah's "send" in the 13 Dec run's chat: all 11 accepted by Gmail (message ids in batch-05.json).**

## New contacts

| # | Company (KBO) | Town | To | Address source | Text | Subject |
|---|---|---|---|---|---|---|
| 1 | Good Meat (NV, 0421.252.588) | Aalter | orders@goodmeat.be | own website goodmeat.be/nl, footer contact block, orders@ next to info@ (read 13 Dec 2026); meat supplier to horeca, also sells to private buyers; 28.9 FTE (busibee.be, year not shown); family business, no parent seen | v3 | T.a.v. de zaakvoerder: hoeveel bestellingen typt Good Meat nog over? |
| 2 | Dranken Van Eetvelde (NV, 0470.585.404) | Lokeren | bestel@drankenvaneetvelde.be | own website drankenvaneetvelde.be/bestellen, under the heading BESTELLEN (pickups and deliveries) (read 13 Dec 2026); "voor jouw horecazaak, bedrijf of evenement", also party deliveries; 24.2 FTE (busibee.be, year not shown); family directors, sister company Drankgigant Lokeren (0884.278.526), no outside parent seen | v3 | T.a.v. de zaakvoerder: hoeveel bestellingen typt Dranken Van Eetvelde nog over? |
| 3 | Good'n Food (NV, Massafrit, 0439.282.217) | Mechelen | info@goodnfood.be | own website goodnfood.be/nl/over-ons: "Bestellen kan ook telefonisch ... of per e-mail via info@goodnfood.be" (read 13 Dec 2026); wholesale for horeca and fastfood only; 18.4 FTE (busibee.be, year not shown); family directors, no group seen | v3 | T.a.v. de zaakvoerder: hoeveel bestellingen typt Good'n Food nog over? |

## Follow-ups

| # | Company | To | First email | Text | Subject |
|---|---|---|---|---|---|
| F1 | United Contractors Team | info@uct.eu | donderdag 10 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt United Contractors Team nog over? |
| F2 | Drukkerij Atlanta | info@drukkerijatlanta.be | donderdag 10 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Drukkerij Atlanta nog over? |
| F3 | Casteels nv | info@casteelsnv.be | donderdag 10 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Casteels nv nog over? |
| F4 | Seru Resto Service | bestellingen@seru-restoservice.com | donderdag 10 december | fu1 | Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Seru Resto Service nog over? |
| F5 | B.B. Trans | info@bbtrans.be | donderdag 10 december | fu1t | Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt B.B. Trans nog over? |
| F6 | Transport De Smedt | info@transdesmedt.be | donderdag 10 december | fu1t | Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport De Smedt nog over? |
| F7 | Transport T.D.M | info@transporttdm.be | donderdag 10 december | fu1t | Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport T.D.M nog over? |
| F8 | Benelux Logistiek | info@beneluxtrans.be | donderdag 10 december | fu1t | Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Benelux Logistiek nog over? |

## Full texts

### 1. Good Meat (v3)
To: orders@goodmeat.be
Subject: T.a.v. de zaakvoerder: hoeveel bestellingen typt Good Meat nog over?

```text
Goedendag,

Hoeveel bestellingen typt iemand bij Good Meat elke dag over uit een mail of pdf? Vijf? Vijftig? Telkens opnieuw productcodes, aantallen en leverdata intikken, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke bestellingen leest en klaarzet als orderregels voor uw eigen systeem: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone bestelling door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde orderregels in Excel. Daarna verwijder ik de bestelling, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 2. Dranken Van Eetvelde (v3)
To: bestel@drankenvaneetvelde.be
Subject: T.a.v. de zaakvoerder: hoeveel bestellingen typt Dranken Van Eetvelde nog over?

```text
Goedendag,

Hoeveel bestellingen typt iemand bij Dranken Van Eetvelde elke dag over uit een mail of pdf? Vijf? Vijftig? Telkens opnieuw productcodes, aantallen en leverdata intikken, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke bestellingen leest en klaarzet als orderregels voor uw eigen systeem: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone bestelling door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde orderregels in Excel. Daarna verwijder ik de bestelling, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 3. Good'n Food (v3)
To: info@goodnfood.be
Subject: T.a.v. de zaakvoerder: hoeveel bestellingen typt Good'n Food nog over?

```text
Goedendag,

Hoeveel bestellingen typt iemand bij Good'n Food elke dag over uit een mail of pdf? Vijf? Vijftig? Telkens opnieuw productcodes, aantallen en leverdata intikken, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke bestellingen leest en klaarzet als orderregels voor uw eigen systeem: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone bestelling door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde orderregels in Excel. Daarna verwijder ik de bestelling, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de bestellingen verwerkt.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F1. United Contractors Team (fu1)
To: info@uct.eu
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt United Contractors Team nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 10 december: komen er bij United Contractors Team bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F2. Drukkerij Atlanta (fu1)
To: info@drukkerijatlanta.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Drukkerij Atlanta nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 10 december: komen er bij Drukkerij Atlanta bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F3. Casteels nv (fu1)
To: info@casteelsnv.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Casteels nv nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 10 december: komen er bij Casteels nv bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F4. Seru Resto Service (fu1)
To: bestellingen@seru-restoservice.com
Subject: Re: T.a.v. de zaakvoerder: hoeveel bestellingen typt Seru Resto Service nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 10 december: komen er bij Seru Resto Service bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F5. B.B. Trans (fu1t)
To: info@bbtrans.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt B.B. Trans nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 10 december: komen er bij B.B. Trans transportopdrachten binnen per mail of pdf die iemand daarna overtypt in de planning?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone transportopdracht door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde regels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Doet een collega de planning? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F6. Transport De Smedt (fu1t)
To: info@transdesmedt.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport De Smedt nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 10 december: komen er bij Transport De Smedt transportopdrachten binnen per mail of pdf die iemand daarna overtypt in de planning?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone transportopdracht door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde regels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Doet een collega de planning? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F7. Transport T.D.M (fu1t)
To: info@transporttdm.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Transport T.D.M nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 10 december: komen er bij Transport T.D.M transportopdrachten binnen per mail of pdf die iemand daarna overtypt in de planning?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone transportopdracht door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde regels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Doet een collega de planning? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F8. Benelux Logistiek (fu1t)
To: info@beneluxtrans.be
Subject: Re: T.a.v. de zaakvoerder: hoeveel transportopdrachten typt Benelux Logistiek nog over?

```text
Goedendag,

Een korte opvolging van mijn mail van donderdag 10 december: komen er bij Benelux Logistiek transportopdrachten binnen per mail of pdf die iemand daarna overtypt in de planning?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone transportopdracht door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde regels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Doet een collega de planning? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```
