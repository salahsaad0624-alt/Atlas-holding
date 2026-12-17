# Reply templates (Dutch)

Drafts for answers to leads. Each answer goes out only inside an approved batch ("send" from Salah). Adapt to what the lead wrote; never promise more than these texts.

## A. Interested, no orders sent yet
Onderwerp: Re: [onderwerp]

Goedendag,

Fijn dat u interesse hebt. Stuur gerust één gewone bestelling door als antwoord op deze mail (pdf, Excel of een doorgestuurde mail; meer mag ook, tot vijf). Maak eerst namen, telefoonnummers en e-mailadressen van personen onleesbaar; bedrijfsnamen, productcodes en aantallen mogen blijven staan.

Normaal krijgt u binnen twee werkdagen een Excel-bestand terug met elke orderregel ingevuld. Wat de AI niet zeker weet, staat gemarkeerd als "te controleren". Na de test verwijder ik uw bestellingen.

Met vriendelijke groet,
Salah Saad

## A2. "Ja" on text v4 or fu1g (wants to see an example)
Onderwerp: Re: [onderwerp]

Goedendag,

Fijn. In bijlage vindt u een voorbeeld met verzonnen gegevens: een bestelbon (pdf) en de orderlijst in Excel die daaruit komt. Geel gemarkeerd staat wat iemand nog moet nakijken.

Wilt u het met een eigen bestelling zien? Stuur er één door als antwoord op deze mail (pdf, Excel of een doorgestuurde mail). Maak eerst namen, telefoonnummers en e-mailadressen van personen onleesbaar. Normaal krijgt u binnen twee werkdagen een Excel-bestand terug met elke orderregel ingevuld, en daarna verwijder ik de bestelling.

Met vriendelijke groet,
Salah Saad

(Attach `../demo/voorbeeld-bestelbon.pdf` and `../demo/voorbeeld-orderlijst.xlsx`. Both are fictional; never call them a customer's or a measured result.)

## B. Result of the free test
Onderwerp: Re: [onderwerp] – resultaat test

Goedendag,

In bijlage vindt u het resultaat: [X] bestellingen, [Y] orderregels, waarvan [Z] gemarkeerd als "te controleren" ([korte reden]).

Als dit bruikbaar lijkt, stel ik een kort gesprek van 30 minuten voor (telefoon of video). Dan bekijken we samen hoe dit in [systeem] kan landen en wat een pilot zou inhouden. Past [moment 1] of [moment 2]? Antwoord met het moment dat past en het nummer waarop ik u mag bellen; dan bel ik u op dat moment.

Uw bestellingen en het resultaat verwijder ik nu uit mijn mailbox; na 30 dagen zijn ze ook uit de prullenbak gewist.

Met vriendelijke groet,
Salah Saad

## C. Asks for the price
Goedendag,

Een pilot voor één orderstroom kost €1.500 excl. btw, vaste prijs. Voor de eerste twee klanten is dat €1.200, in ruil voor een korte case met de cijfers voor en na. Daarna €250 per maand voor beheer en ondersteuning, maandelijks opzegbaar. De gratis test is vrijblijvend.

Met vriendelijke groet,
Salah Saad

(Turnaround: "normaal binnen twee werkdagen" since batch 03 (6 Dec, `agents/ceo.md` doctrine 4). It holds only if the daily inbox check extracts the order the working day it arrives and Salah says "send" that day; if a result will be late, say so in a one-line reply the same day, never promise a new date we cannot keep. For transport firms (text v3t), use "transportopdracht" and "regels voor uw planning" instead of "bestelling" and "orderregels".)

(Prices from `offer.md`, CEO decision of 1 Dec. Like every reply, it goes out only inside a batch Salah sends. Call moments in template B: only in the proposed windows, 14 to 23 Dec late afternoon or Mon 4 Jan, never 8 to 20 Jan; the final message names every slot, so Salah's "send" is his choice.)

Call moments, more rules:
- Propose only moments that come after the next run following the send (batch sent on Sunday: moments from Friday on). The run that reads the lead's choice pushes Salah a notification and puts "Call: [company], [day time], [number]" as the first line of its final message.
- If Salah's "send" comes so late that a moment is less than 2 days away, send the rest of the batch and hold that one email for the next batch.
- The call number goes only into that chat message, never into log.csv or the repo (it is often a person's own number).

## D. Not now / not interested
Goedendag,

Bedankt voor uw antwoord, dan laat ik u verder met rust. Veel succes!

Met vriendelijke groet,
Salah Saad

## E. "Stop"
No reply. Set `do_not_contact` to `yes` in `log.csv` the same run. After template D, do the same. A plain "no" (no question in it) also gets no reply (CEO decision 13 Dec); template D only when the no asks for an answer.

## F. Interested in the price-list test (text fu2p), no list sent yet
Onderwerp: Re: [onderwerp]

Goedendag,

Fijn. Stuur gerust één prijslijst van een leverancier door als antwoord op deze mail (pdf of Excel, tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u binnen twee werkdagen een Excel-bestand terug met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Na de test verwijder ik de prijslijst.

Met vriendelijke groet,
Salah Saad

(The result email uses template B with "prijslijst" and "artikelen" instead of "bestellingen" and "orderregels". Output format: `free-test.md`, supplier price lists.)

If a price-list lead asks the price, do not use template C (that is the order pilot). Draft instead: "Een vaste prijs voor het omzetten van uw prijslijsten stel ik voor na de test; die hangt af van hoeveel lijsten u krijgt en hoe vaak. De test zelf is gratis en vrijblijvend." Flag it for the next CEO run, which sets the price.

## Other tests
Safety data sheets (text s1): templates G1 and G2 in `../../sds-register/plan.md`. Literature scans (text l1): templates H1 and H2 in `../../literature-scan/plan.md`. "Stop" and a plain "no" work the same for every test (E).
