# Email batch 02

14 new contacts and 13 follow-ups. New contacts: impersonal addresses of legal persons only (source per row). Sent from atlasholding.hq@gmail.com only after Salah replies "send" in the CEO run's chat. Never more than 15 new contacts per calendar day: check `sent_on` in log.csv first. Follow-ups are replies in the thread of the first email (Gmail reply tool, `messageId` = `first_message_id`, `to` set explicitly) and are not new contacts. Before sending, the sending run drops every follow-up whose company has replied, bounced or said stop since the batch was written.

## New contacts

| # | Company (KBO) | Town | To | Address source | Subject |
|---|---|---|---|---|---|
| 1 | Driesen (NV, Roomcentrale Driesen, 0435.594.732) | Begijnendijk | info@driesen.biz | own B2B webshop shop.driesen.biz (seen 3 Dec 2026) | Bestellingen overtypen bij Driesen? |
| 2 | Molens Dedobbeleer (NV, 0407.821.355) | Halle | info@dedobbeleermills.be | own site dedobbeleermills.be/bakkers (seen 3 Dec 2026) | Bestellingen overtypen bij Molens Dedobbeleer? |
| 3 | Deldiche (BV, Charling, 0894.044.149) | Asse | info@deldiche.be | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Deldiche? |
| 4 | Krautli (NV, 0403.451.605) | Dilbeek | contact@krautli.be | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Krautli? |
| 5 | Unil (NV, Unil Lubricants, 0400.000.977) | Sint-Pieters-Leeuw | info@unil.com | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Unil? |
| 6 | Sico (NV, 0438.082.583) | Merchtem | info@sico-inks.com | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Sico? |
| 7 | Derametal (BV, 0437.696.365) | Asse | info@derametal.be | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Derametal? |
| 8 | IP Security Distribution (NV, 0563.699.662) | Meise | info@ipsecuritydistribution.be | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij IP Security Distribution? |
| 9 | Carveen (BV, 0423.835.758) | Dilbeek | info@carveen.be | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Carveen? |
| 10 | Bintz Technics (NV, 0411.094.413) | Zaventem | info@bintz.be | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Bintz Technics? |
| 11 | Refacom (NV, 0446.021.836) | Beersel | info@refacom.be | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Refacom? |
| 12 | Bausch Datacom (NV, 0437.286.193) | Bierbeek | info@bausch.be | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Bausch Datacom? |
| 13 | Claessens Koffie (BV, 0784.231.340) | Diest | info@claessenskoffie.be | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Claessens Koffie? |
| 14 | Zaden Van Diest (NV, Julien Van Diest, 0439.874.610) | Beersel | info@vandiest.be | KBO register email (snapshot 27 Oct 2026) | Bestellingen overtypen bij Zaden Van Diest? |

## Follow-ups (replies to batch 01, sent 1 Dec)

| # | Company | To | Subject |
|---|---|---|---|
| F1 | Colosseum | info@colosseum.be | Re: Bestellingen overtypen bij Colosseum? |
| F2 | Pardaen | info@pardaen.be | Re: Bestellingen overtypen bij Pardaen? |
| F3 | Cibo | info@cibo.be | Re: Bestellingen overtypen bij Cibo? |
| F4 | C.O.G.A.M. | info@cogam.be | Re: Bestellingen overtypen bij C.O.G.A.M.? |
| F5 | Gebr. Hermans | info@gebr-hermans.be | Re: Bestellingen overtypen bij Gebr. Hermans? |
| F6 | Knapen | info@gereedschappenknapen.be | Re: Bestellingen overtypen bij Knapen? |
| F7 | C.R.V. Corthouts | info@belkorn.com | Re: Bestellingen overtypen bij C.R.V. Corthouts? |
| F8 | Kartonnage Geyskens | info@kartonnage-geyskens.be | Re: Bestellingen overtypen bij Kartonnage Geyskens? |
| F9 | D.D.G. | info@ddg.be | Re: Bestellingen overtypen bij D.D.G.? |
| F10 | Mushroom City | info@mushroomcity.be | Re: Bestellingen overtypen bij Mushroom City? |
| F11 | Biographic | info@biographic.be | Re: Bestellingen overtypen bij Biographic? |
| F12 | Industrial Packaging Materials | info@i-p-m.be | Re: Bestellingen overtypen bij Industrial Packaging Materials? |
| F13 | Meuleman Bouwmaterialen | info@meuleman-bouwmaterialen.be | Re: Bestellingen overtypen bij Meuleman Bouwmaterialen? |

## Full texts

### 1. Driesen
To: info@driesen.biz
Subject: Bestellingen overtypen bij Driesen?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een groothandel in zuivel, vers-, droog- en diepvriesproducten zoals Driesen komen naast de bestellingen via de webshop vaak nog orders binnen per mail of pdf, die iemand moet overtypen. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 2. Molens Dedobbeleer
To: info@dedobbeleermills.be
Subject: Bestellingen overtypen bij Molens Dedobbeleer?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een maalderij zoals Molens Dedobbeleer bestellen bakkers en verdelers vaak per mail of pdf, en typt iemand die orders over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 3. Deldiche
To: info@deldiche.be
Subject: Bestellingen overtypen bij Deldiche?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een producent van sauzen en kruiderijen zoals Deldiche komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 4. Krautli
To: contact@krautli.be
Subject: Bestellingen overtypen bij Krautli?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een groothandel in onderdelen en toebehoren voor voertuigen zoals Krautli komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 5. Unil
To: info@unil.com
Subject: Bestellingen overtypen bij Unil?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een producent van smeermiddelen zoals Unil komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 6. Sico
To: info@sico-inks.com
Subject: Bestellingen overtypen bij Sico?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een producent van drukinkten zoals Sico bestellen drukkerijen vaak per mail of pdf, en typt iemand die orders over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 7. Derametal
To: info@derametal.be
Subject: Bestellingen overtypen bij Derametal?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een groothandel in ijzerwaren zoals Derametal komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 8. IP Security Distribution
To: info@ipsecuritydistribution.be
Subject: Bestellingen overtypen bij IP Security Distribution?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een verdeler van beveiligingsmateriaal zoals IP Security Distribution komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 9. Carveen
To: info@carveen.be
Subject: Bestellingen overtypen bij Carveen?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een groothandel in machines en koeltechniek zoals Carveen komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 10. Bintz Technics
To: info@bintz.be
Subject: Bestellingen overtypen bij Bintz Technics?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een technische groothandel zoals Bintz Technics komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 11. Refacom
To: info@refacom.be
Subject: Bestellingen overtypen bij Refacom?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een groothandel in verpakkingsmachines en weegtoestellen zoals Refacom komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 12. Bausch Datacom
To: info@bausch.be
Subject: Bestellingen overtypen bij Bausch Datacom?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een groothandel in datacommunicatiemateriaal zoals Bausch Datacom komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 13. Claessens Koffie
To: info@claessenskoffie.be
Subject: Bestellingen overtypen bij Claessens Koffie?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een groothandel in koffie en thee zoals Claessens Koffie komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### 14. Zaden Van Diest
To: info@vandiest.be
Subject: Bestellingen overtypen bij Zaden Van Diest?

```text
Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

Bij een groothandel in zaden, veevoeders en landbouwproducten zoals Zaden Van Diest komen bestellingen van klanten vaak binnen per mail of pdf, en typt iemand die over. Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F1. Colosseum (follow-up)
To: info@colosseum.be
Subject: Re: Bestellingen overtypen bij Colosseum?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij Colosseum bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F2. Pardaen (follow-up)
To: info@pardaen.be
Subject: Re: Bestellingen overtypen bij Pardaen?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij Pardaen bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F3. Cibo (follow-up)
To: info@cibo.be
Subject: Re: Bestellingen overtypen bij Cibo?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij Cibo bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F4. C.O.G.A.M. (follow-up)
To: info@cogam.be
Subject: Re: Bestellingen overtypen bij C.O.G.A.M.?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij C.O.G.A.M. bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F5. Gebr. Hermans (follow-up)
To: info@gebr-hermans.be
Subject: Re: Bestellingen overtypen bij Gebr. Hermans?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij Gebr. Hermans bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F6. Knapen (follow-up)
To: info@gereedschappenknapen.be
Subject: Re: Bestellingen overtypen bij Knapen?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij Knapen bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F7. C.R.V. Corthouts (follow-up)
To: info@belkorn.com
Subject: Re: Bestellingen overtypen bij C.R.V. Corthouts?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij C.R.V. Corthouts bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F8. Kartonnage Geyskens (follow-up)
To: info@kartonnage-geyskens.be
Subject: Re: Bestellingen overtypen bij Kartonnage Geyskens?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij Kartonnage Geyskens bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F9. D.D.G. (follow-up)
To: info@ddg.be
Subject: Re: Bestellingen overtypen bij D.D.G.?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij D.D.G. bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F10. Mushroom City (follow-up)
To: info@mushroomcity.be
Subject: Re: Bestellingen overtypen bij Mushroom City?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij Mushroom City bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F11. Biographic (follow-up)
To: info@biographic.be
Subject: Re: Bestellingen overtypen bij Biographic?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij Biographic bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F12. Industrial Packaging Materials (follow-up)
To: info@i-p-m.be
Subject: Re: Bestellingen overtypen bij Industrial Packaging Materials?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij Industrial Packaging Materials bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```

### F13. Meuleman Bouwmaterialen (follow-up)
To: info@meuleman-bouwmaterialen.be
Subject: Re: Bestellingen overtypen bij Meuleman Bouwmaterialen?

```text
Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij Meuleman Bouwmaterialen bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
```
