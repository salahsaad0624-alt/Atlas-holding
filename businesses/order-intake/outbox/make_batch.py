"""Build a batch file (markdown) from batch-NN.json. Usage: python3 make_batch.py 03

batch-01.json is a plain list of new contacts (text v1).
batch-02 was sent with text v2 (the text is kept in the Sent folder and in batch-02.md).
From batch-03 on, the JSON is an object {"new": [...], "followups": [...]} and every entry names
its template in "tpl":
  new contacts:  v3 (wholesale/production), v3t (transport firms)
  follow-ups:    fu1 (first follow-up, about day 4), fu2 (second and last, about day 10);
                 fu1t / fu2t are the same for transport firms (text v3t);
                 fu2p = last follow-up that asks for a supplier price list instead (from 13 Dec)
A follow-up is a reply in the thread of the first email (Gmail reply tool,
messageId = first_message_id, `to` set explicitly).
Fields: new = kbo, name, legal, town, to, source, tpl; follow-up = kbo, name, to, first_message_id,
first_subject, first_date (e.g. "1 december"), tpl.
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
    "fu1": """Goedendag,

Een korte opvolging van mijn mail van {first_date}: komen er bij {name} bestellingen binnen per mail of pdf die iemand daarna overtypt?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone bestelling door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde orderregels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

""" + SIGN,
    "fu1t": """Goedendag,

Een korte opvolging van mijn mail van {first_date}: komen er bij {name} transportopdrachten binnen per mail of pdf die iemand daarna overtypt in de planning?

Dan toon ik u graag gratis wat AI daarmee doet. Stuur me als antwoord één gewone transportopdracht door (maak namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar). Normaal krijgt u die binnen twee werkdagen terug als ingevulde regels in Excel. Liever eerst meer uitleg? Een kort "ja" volstaat.

Doet een collega de planning? Stuur deze mail dan gerust door. Is het niets voor jullie, dan is een "nee" ook prima.

""" + SIGN,
    "fu2t": """Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij {name} transportopdrachten over uit mail of pdf, dan zet ik er gratis één om in ingevulde regels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar).

Is het niets voor jullie, dan hoort u niets meer van mij, tenzij u zelf antwoordt.

""" + SIGN,
    "fu2": """Goedendag,

Dit is mijn laatste mail hierover. Typt iemand bij {name} bestellingen over uit mail of pdf, dan zet ik er gratis één om in ingevulde orderregels in Excel, normaal binnen twee werkdagen. Stuur er gewoon één als antwoord door (namen, e-mailadressen en telefoonnummers van personen eerst onleesbaar).

Is het niets voor jullie, dan hoort u niets meer van mij, tenzij u zelf antwoordt.

""" + SIGN,
    # fu2p = last follow-up with a different ask (CEO decision 13 Dec, doctrine 8 course change):
    # a supplier's new price list instead of an order. For contacts who did not answer the first email and fu1.
    "fu2p": """Goedendag,

Dit is mijn laatste mail, deze keer met een andere vraag. Krijgt {name} rond 1 januari nieuwe prijslijsten van leveranciers, als pdf of Excel? En moet iemand die prijzen dan overtypen in uw systeem?

Stuur me dan als antwoord één prijslijst van een leverancier door (tot 20 pagina's), een lijst die u mag delen, bijvoorbeeld een brutoprijslijst. Normaal krijgt u die binnen twee werkdagen gratis terug als Excel-bestand met één regel per artikel: code, omschrijving, eenheid en prijs. Wat niet zeker is, staat gemarkeerd als "te controleren". Daarna verwijder ik de prijslijst, en u zit nergens aan vast.

Is het niets voor jullie, dan hoort u niets meer van mij, tenzij u zelf antwoordt.

""" + SIGN,
}


def subject(e):
    if e["tpl"].startswith("fu"):
        s = e["first_subject"]
        return s if s.lower().startswith("re:") else "Re: " + s
    return SUBJECTS[e["tpl"]].format(**e)


def body(e):
    return BODIES[e["tpl"]].format(**e)


out = [f"# Email batch {n}\n",
       f"{len(new)} new contacts and {len(fups)} follow-ups. New contacts: impersonal addresses of legal persons only (source per row). "
       "Sent from atlasholding.hq@gmail.com only after Salah replies \"send\" in the CEO run's chat. Never more than 15 new contacts per calendar day: check `sent_on` in log.csv first. "
       "Follow-ups are replies in the thread of the first email (Gmail reply tool, `messageId` = `first_message_id`, `to` set explicitly) and are not new contacts. "
       "Before sending, the sending run re-reads each thread and drops every follow-up whose company has replied, bounced or said stop since the batch was written, and checks the Sent folder so that no email goes out twice.\n"]
if raw.get("note"):
    out.append(raw["note"] + "\n")
if new:
    out += ["## New contacts\n", "| # | Company (KBO) | Town | To | Address source | Text | Subject |", "|---|---|---|---|---|---|---|"]
    for i, e in enumerate(new, 1):
        out.append(f"| {i} | {e['name']} ({e['legal']}, {e['kbo']}) | {e['town']} | {e['to']} | {e.get('source', 'KBO register email (snapshot 27 Oct 2026)')} | {e['tpl']} | {subject(e)} |")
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
