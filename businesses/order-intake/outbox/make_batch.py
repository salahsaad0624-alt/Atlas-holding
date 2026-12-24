"""Build a batch file (markdown) from batch-NN.json. Usage: python3 make_batch.py 03

batch-01.json is a plain list of new contacts (text v1).
batch-02 was sent with text v2 (the text is kept in the Sent folder and in batch-02.md).
From batch-03 on, the JSON is an object {"new": [...], "followups": [...]} and every entry names
its template in "tpl":
  new contacts:  v3 (wholesale/production), v3t (transport firms), v4 (order intake, short text, from batch 06),
                 s1 (safety data sheet register, businesses/sds-register),
                 l1 (literature scan for device makers, businesses/literature-scan)
  follow-ups:    fu1 (first follow-up, about day 4), fu2 (second and last, about day 10);
                 fu1t / fu2t are the same for transport firms (text v3t);
                 fu2p = last follow-up that asks for a supplier price list instead (from 13 Dec);
                 fu1g = fu1 for Good Meat, sent to info@ because orders@ is a machine inbox
                 fu1v / fu1s / fu1l = fu1 after text v4 / s1 / l1 (from batch 07, 20 Dec 2026)
A follow-up is a reply in the thread of the first email (Gmail reply tool,
messageId = first_message_id, `to` set explicitly).
Fields: new = kbo, name, legal, town, to, source, tpl; follow-up = kbo, name, to, first_message_id,
first_subject, first_date (e.g. "1 december"), tpl. Extra fields: s1 = products; l1 = n, topic, title, journal, doi,
search_date (required from batch 08); fu1l = n, topic, search_date (the count and date of the first email).
s1, l1, fu1s and fu1l take an optional "holiday": true (from batch 08, 24 Dec 2026): one extra line that an answer early in January is fine.
From batch 08 there is no default search_date: l1 and fu1l entries must name it (batch 06 used "17 december").
From batch 06 one batch holds the new contacts of all live tests; "test" names the business.
"""
import json, sys

n = sys.argv[1]
raw = json.load(open(f"batch-{n}.json", encoding="utf-8"))
new = raw.get("new", [])
fups = raw.get("followups", [])

SIGN = """Vriendelijke groeten,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
"""

SUBJECTS = {
    "v3": "T.a.v. de zaakvoerder: hoeveel bestellingen typt {name} nog over?",
    "v3t": "T.a.v. de zaakvoerder: hoeveel transportopdrachten typt {name} nog over?",
    "v4": "Bestellingen per mail bij {name}: wie typt ze over?",
    "s1": "T.a.v. de zaakvoerder of preventieadviseur: de veiligheidsfiches van {name} in één lijst",
    "l1": "T.a.v. regulatory of kwaliteit: {n} PubMed-artikels uit 2026 die {topic_short} vermelden",
}

BODIES = {
    # v3 = v2 with one change: the ask (one order or a plain "ja", result within 2 working days)
    "v3": """Goedendag,

Hoeveel bestellingen typt iemand bij {name} elke dag over uit een mail of pdf? Vijf? Vijftig? Telkens opnieuw productcodes, aantallen en leverdata intikken, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke bestellingen leest en klaarzet als orderregels voor uw eigen systeem: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone bestelling door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde orderregels in Excel. Daarna verwijder ik de bestelling, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de bestellingen verwerkt.

""" + SIGN,
    # v3t = v3 for transport firms (the segment test of batch 03)
    "v3t": """Goedendag,

Hoeveel transportopdrachten typt iemand bij {name} elke dag over uit een mail of pdf? Laadadres, losadres, datum, aantal paletten, gewicht: telkens opnieuw intikken in de planning, en hopen dat er geen tikfout tussen zit.

Dat wil ik sneller maken. Ik ben Salah uit Leuven en ik bouw een AI-toepassing die zulke opdrachten leest en klaarzet als regels voor uw planning: in Excel, of in een importbestand wanneer uw planningssoftware dat toelaat. Iemand van uw team keurt elk voorstel nog goed, dus er gaat niets ongezien door.

Eerst zien, dan geloven? Stuur me als antwoord één gewone transportopdracht door. Maak vooraf namen, e-mailadressen en telefoonnummers van personen onleesbaar. Normaal krijgt u die binnen twee werkdagen gratis terug als ingevulde regels in Excel. Daarna verwijder ik de opdracht, en u zit nergens aan vast. Liever eerst meer uitleg? Antwoord dan gewoon "ja".

Bent u niet de zaakvoerder? Stuur deze mail dan gerust door naar hem of haar, of naar wie bij jullie de planning doet.

""" + SIGN,
    # v4 = order intake in a short text; the first ask is a plain "ja" for an example (from batch 06)
    "v4": """Goedendag,

Komen er bij {name} bestellingen binnen per mail of pdf, die iemand daarna overtypt?

Ik ben Salah, student in Leuven. Ik bouw een AI-toepassing die zo'n bestelling omzet in orderregels voor Excel of voor uw eigen systeem. Iemand van uw team keurt alles nog goed.

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Liever meteen testen met één eigen bestelling? Stuur die als antwoord door, met namen, e-mailadressen en telefoonnummers van personen onleesbaar gemaakt. Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel. Daarna verwijder ik de bestelling.

Niet de juiste persoon? Stuur deze mail gerust door naar wie de bestellingen verwerkt.

""" + SIGN,
    # s1 = safety data sheets to one Excel register (test 2, businesses/sds-register)
    "s1": """Goedendag,

{products}: wie met zulke producten werkt, heeft al snel een map vol veiligheidsinformatiebladen. De Codex over het welzijn op het werk vraagt dat u nagaat welke gevaarlijke stoffen er op de werkvloer zijn, dat u daarbij rekening houdt met die bladen (art. VI.1-6) en dat uw mensen ze kunnen inkijken (art. VI.1-27). Met één overzichtelijke lijst gaat dat een stuk vlotter.

Ik ben Salah, student farmacie in Leuven. Ik zet zulke bladen met AI om in één Excel-lijst: product, leverancier, datum van het blad, gevaren (H-zinnen), pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Laat uw preventieadviseur het resultaat zeker nog nakijken.

Probeer het gratis: stuur me als antwoord één veiligheidsinformatieblad door als pdf. Normaal krijgt u binnen twee werkdagen de ingevulde lijn terug in Excel, en u zit nergens aan vast. Liever eerst een voorbeeld zien? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door.{holiday_line}

""" + SIGN,
    # l1 = literature scan for medical device makers (test 3, businesses/literature-scan)
    "l1": """Goedendag,

Op {search_date} vond ik in PubMed met één eenvoudige zoekopdracht {n} artikels uit 2026 die {topic} vermelden in de titel of de samenvatting. Een deel gaat er maar zijdelings over. Eén van de artikels: "{title}" ({journal}, https://doi.org/{doi}).

De MDR (bijlage III) vraagt dat uw plan voor post-market surveillance ook relevante vakliteratuur gebruikt. Wie haalt bij {name} de relevante artikels eruit?

Ik ben Salah, student farmacie in Leuven, met eerdere studies biomedische wetenschappen. Ik start met literatuurscans voor fabrikanten van medische hulpmiddelen: een Excel met elk artikel, door AI gescreend op titel en samenvatting (relevant of niet, waarom, en of er complicaties vermeld staan), met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Zal ik die {n} artikels gratis voor u screenen? Antwoord "ja", of noem een ander hulpmiddel. Normaal hebt u het bestand binnen twee werkdagen, en u zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt.{holiday_line}

""" + SIGN,
    "fu1g": """Goedendag,

Ik ben Salah, student in Leuven, en ik bouw een AI-toepassing die bestellingen uit mails en pdf's omzet in orderregels. Maandag 14 december mailde ik naar uw besteladres orders@goodmeat.be en ik kreeg automatisch "Bedankt voor uw bestelling" terug. Het was geen bestelling, dus daar hoeft u niets mee te doen. Er komen bij u dus bestellingen per mail binnen. Typt iemand die daarna nog over in uw systeem?

Dan toon ik u graag gratis wat AI daarmee doet. Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Of stuur meteen één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

""" + SIGN,
    "fu1": """Goedendag,

Een korte opvolging van mijn mail van {first_date}: komen er bij {name} bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

""" + SIGN,
    "fu1t": """Goedendag,

Een korte opvolging van mijn mail van {first_date}: komen er bij {name} transportopdrachten binnen per mail of pdf die iemand daarna overtypt in de planning?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone transportopdracht door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt). Normaal krijgt u die binnen twee werkdagen terug als ingevulde regels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Doet een collega de planning? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

""" + SIGN,
    "fu2t": """Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij {name} transportopdrachten over uit mail of pdf, dan zet ik er gratis één om in ingevulde regels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

""" + SIGN,
    "fu2": """Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij {name} bestellingen over uit mail of pdf, dan zet ik er gratis één om in ingevulde orderregels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt).

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

""" + SIGN,
    # fu2p = last follow-up with a different ask (CEO decision 13 Dec, doctrine 8 course change):
    # a supplier's new price list instead of an order. For contacts who did not answer the first email and fu1.
    "fu2p": """Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt {name} rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan mail ik u niet meer, tenzij u zelf antwoordt.

""" + SIGN,
    # fu1v / fu1s / fu1l = first follow-ups after v4, s1 and l1 (from batch 07, 20 Dec 2026)
    "fu1v": """Goedendag,

Een korte opvolging van mijn mail van {first_date}. Typt iemand bij {name} bestellingen over die per mail of pdf binnenkomen?

Antwoord "ja" en ik stuur u een voorbeeld: een bestelbon en de orderlijst die eruit komt. Of stuur meteen één eigen bestelling door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar gemaakt). Normaal krijgt u ze binnen twee werkdagen gratis terug als orderregels in Excel.

Is het niets voor jullie, dan is een "nee" ook prima.

""" + SIGN,
    "fu1s": """Goedendag,

Een korte opvolging van mijn mail van {first_date} over de veiligheidsinformatiebladen van {name}.

Stuur me als antwoord één blad door als pdf. Normaal krijgt u binnen twee werkdagen gratis de ingevulde lijn terug in Excel: product, leverancier, datum van het blad, H-zinnen, pictogrammen, bescherming en opslag, letterlijk overgenomen uit het blad. Liever eerst een voorbeeld? Antwoord dan gewoon "ja".

Volgt een collega of een externe preventieadviseur dit op? Stuur deze mail dan gerust door.{holiday_line} Is het niets voor jullie, dan is een "nee" ook prima.

""" + SIGN,
    "fu1l": """Goedendag,

Een korte opvolging van mijn mail van {first_date}. Ik bood aan om de {n} PubMed-artikels uit 2026 die {topic} vermelden (telling van {search_date}) gratis te screenen voor {name}: per artikel relevant of niet, waarom, en of de samenvatting complicaties vermeldt, met de DOI en de zoekopdracht erbij. Uw eigen team beoordeelt en beslist.

Antwoord "ja" en u krijgt het Excel-bestand normaal binnen twee werkdagen. U zit nergens aan vast.

Niet de juiste persoon? Stuur deze mail gerust door naar wie regulatory of kwaliteit opvolgt.{holiday_line} Is het niets voor jullie, dan is een "nee" ook prima.

""" + SIGN,
}


def subject(e):
    if e["tpl"].startswith("fu"):
        s = e["first_subject"]
        return s if s.lower().startswith("re:") else "Re: " + s
    return SUBJECTS[e["tpl"]].format(**e)


def holiday(e):
    # from batch 08 (24 Dec 2026): first emails sent in the holiday weeks carry one extra line
    return " Druk rond de feestdagen? Een antwoord begin januari is ook goed." if e.get("holiday") else ""


def body(e):
    return BODIES[e["tpl"]].format(**{**e, "holiday_line": holiday(e)})


out = [f"# Email batch {n}\n",
       f"{len(new)} new contacts and {len(fups)} follow-ups. New contacts: impersonal addresses of legal persons only (source per row). "
       "Sent from atlasholding.hq@gmail.com only after Salah replies \"send\" in the CEO run's chat. Never more than 15 new contacts per calendar day: check `sent_on` in log.csv first. "
       "Follow-ups are replies in the thread of the first email (Gmail reply tool, `messageId` = `first_message_id`, `to` set explicitly) and are not new contacts. "
       "Before sending, the sending run re-reads each thread and drops every follow-up whose company has replied, bounced or said stop since the batch was written, and checks the Sent folder so that no email goes out twice.\n"]
if raw.get("note"):
    out.append(raw["note"] + "\n")
if new:
    out += ["## New contacts\n", "| # | Test | Company (KBO) | Town | To | Address source and checks | Text | Subject |", "|---|---|---|---|---|---|---|---|"]
    for i, e in enumerate(new, 1):
        out.append(f"| {i} | {e.get('test', 'order-intake')} | {e['name']} ({e['legal']}, {e['kbo']}) | {e['town']} | {e['to']} | {e.get('source', 'KBO register email (snapshot 27 Oct 2026)')} | {e['tpl']} | {subject(e)} |")
if fups:
    out += ["\n## Follow-ups\n", "| # | Company | To | First email | Text | Subject |", "|---|---|---|---|---|---|"]
    for i, e in enumerate(fups, 1):
        out.append(f"| F{i} | {e['name']} | {e['to']} | {e['first_date']} | {e['tpl']} | {subject(e)} |")
out.append("\n## Full texts\n")
for i, e in enumerate(new, 1):
    out.append(f"### {i}. {e['name']} ({e['tpl']})\nTo: {e['to']}\nSubject: {subject(e)}\n\n```text\n{body(e)}```\n")
for i, e in enumerate(fups, 1):
    out.append(f"### F{i}. {e['name']} ({e['tpl']})\nTo: {e['to']}\nSubject: {subject(e)}\n\n```text\n{body(e)}```\n")
open(f"batch-{n}.md", "w", encoding="utf-8").write("\n".join(out))
for e in new + fups:
    e["subject"] = subject(e)
    e["body"] = body(e)
json.dump(raw, open(f"batch-{n}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(new), "new,", len(fups), "follow-ups")
