"""Build a batch file (markdown) from batch-NN.json. Usage: python3 make_batch.py 01"""
import json, sys
n = sys.argv[1]
d = json.load(open(f"batch-{n}.json", encoding="utf-8"))
SUBJECT = "Bestellingen overtypen bij {name}?"
BODY = """Goedendag,

Ik ben Salah Saad uit Leuven. Ik bouw een AI-toepassing die binnenkomende bestellingen (mail, pdf of Excel) leest en omzet in orderregels die u zo in uw eigen systeem kunt inlezen: Exact, Odoo, Business Central of gewoon Excel. Iemand van uw team kijkt elk voorstel na en keurt het goed, dus er gaat niets ongecontroleerd door.

{line} Is dat bij jullie ook zo?

Dan stel ik een gratis test voor: stuur me als antwoord op deze mail 3 tot 5 gewone bestellingen (pdf, Excel of doorgestuurde mail). Maak eerst alle gegevens van personen onleesbaar: namen, e-mailadressen en telefoonnummers. Binnen twee weken krijgt u ze terug als ingevulde orderlijst in Excel, zodat u zelf ziet of het werkt voor uw bestellingen. Na de test verwijder ik ze. U zit nergens aan vast.

Met vriendelijke groet,
Salah Saad
Leuven
atlasholding.hq@gmail.com

Liever geen mails meer van mij? Antwoord "stop" en ik mail u niet meer.
"""
out = [f"# Email batch {n}\n",
       f"{len(d)} emails, new contacts only, all to impersonal addresses of legal persons (NV/BV) from KBO Open Data (snapshot 27 Oct 2026). "
       "Sent from atlasholding.hq@gmail.com only after Salah replies \"send\" in the CEO run's chat. Never more than 15 new contacts per calendar day: check `sent_on` in log.csv first.\n",
       "| # | Company (KBO) | Town | To | Subject |", "|---|---|---|---|---|"]
for i, e in enumerate(d, 1):
    out.append(f"| {i} | {e['name']} {e['legal']} ({e['kbo']}) | {e['town']} | {e['to']} | {SUBJECT.format(**e)} |")
out.append("\n## Full texts\n")
for i, e in enumerate(d, 1):
    out.append(f"### {i}. {e['name']}\nTo: {e['to']}\nSubject: {SUBJECT.format(**e)}\n\n```text\n{BODY.format(**e)}```\n")
open(f"batch-{n}.md", "w", encoding="utf-8").write("\n".join(out))
for e in d:
    e["subject"] = SUBJECT.format(**e); e["body"] = BODY.format(**e)
json.dump(d, open(f"batch-{n}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(d))
