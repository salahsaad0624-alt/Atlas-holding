"""Build a batch file (markdown) from batch-NN.json. Usage: python3 make_batch.py 02

batch-01.json is a plain list of new contacts.
From batch-02 on, the JSON is an object: {"new": [...], "followups": [...]}.
A follow-up is a reply in the thread of the first email (Gmail reply tool, messageId = first email's id).
"""
import json, sys
n = sys.argv[1]
raw = json.load(open(f"batch-{n}.json", encoding="utf-8"))
new = raw if isinstance(raw, list) else raw.get("new", [])
fups = [] if isinstance(raw, list) else raw.get("followups", [])

SIGN = """Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
"""
SUBJECT = "Bestellingen overtypen bij {name}?"
BODY = """Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

{line} Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

""" + SIGN
FUP_SUBJECT = "Re: Bestellingen overtypen bij {name}?"
FUP_BODY = """Goedendag,

Begin deze maand mailde ik u over het overtypen van bestellingen. Ik stuur mijn vraag nog één keer, voor het geval ze tussen andere mails is ondergesneeuwd.

Komen bij {name} bestellingen binnen per mail of pdf die iemand daarna overtypt? Stuur me dan als antwoord 3 tot 5 gewone bestellingen. Maak eerst namen, e-mailadressen en telefoonnummers van personen onleesbaar. Binnen twee weken krijgt u ze gratis terug als ingevulde orderlijst in Excel. Na de test verwijder ik ze.

Verwerkt een collega de bestellingen? Stuur deze mail dan gerust door. Is het niets voor jullie, dan volstaat een kort "nee". Na deze mail stuur ik u hierover niets meer, tenzij u antwoordt.

""" + SIGN

out = [f"# Email batch {n}\n",
       f"{len(new)} new contacts and {len(fups)} follow-ups. New contacts: impersonal addresses of legal persons only (source per row). "
       "Sent from atlasholding.hq@gmail.com only after Salah replies \"send\" in the CEO run's chat. Never more than 15 new contacts per calendar day: check `sent_on` in log.csv first. "
       "Follow-ups are replies in the thread of the first email (Gmail reply tool, `messageId` = `first_message_id`, `to` set explicitly) and are not new contacts. "
       "Before sending, the sending run drops every follow-up whose company has replied, bounced or said stop since the batch was written.\n"]
if new:
    out += ["## New contacts\n", "| # | Company (KBO) | Town | To | Address source | Subject |", "|---|---|---|---|---|---|"]
    for i, e in enumerate(new, 1):
        out.append(f"| {i} | {e['name']} ({e['legal']}, {e['kbo']}) | {e['town']} | {e['to']} | {e.get('source', 'KBO register email (snapshot 27 Oct 2026)')} | {SUBJECT.format(**e)} |")
if fups:
    out += ["\n## Follow-ups (replies to batch 01, sent 1 Dec)\n", "| # | Company | To | Subject |", "|---|---|---|---|"]
    for i, e in enumerate(fups, 1):
        out.append(f"| F{i} | {e['name']} | {e['to']} | {FUP_SUBJECT.format(**e)} |")
out.append("\n## Full texts\n")
for i, e in enumerate(new, 1):
    out.append(f"### {i}. {e['name']}\nTo: {e['to']}\nSubject: {SUBJECT.format(**e)}\n\n```text\n{BODY.format(**e)}```\n")
for i, e in enumerate(fups, 1):
    out.append(f"### F{i}. {e['name']} (follow-up)\nTo: {e['to']}\nSubject: {FUP_SUBJECT.format(**e)}\n\n```text\n{FUP_BODY.format(**e)}```\n")
open(f"batch-{n}.md", "w", encoding="utf-8").write("\n".join(out))
for e in new:
    e["subject"] = SUBJECT.format(**e); e["body"] = BODY.format(**e)
for e in fups:
    e["subject"] = FUP_SUBJECT.format(**e); e["body"] = FUP_BODY.format(**e)
json.dump(raw, open(f"batch-{n}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(new), "new,", len(fups), "follow-ups")
