"""Demo with FICTIONAL data: a sample order (PDF) and the order list we return (Excel).
Shows the output format of the free test. It is not a measured AI result.
Usage: python3 make_demo.py  ->  voorbeeld-bestelbon.pdf, voorbeeld-orderlijst.xlsx"""
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

ORDER = {"nr": "BB-2027-0142", "klant": "Bakkerij Voorbeeld BV (fictief)", "datum": "2027-02-03",
         "levering": "2027-02-05", "opmerking": "Levering voor 8u, achteringang"}
# code, description, qty as written, unit, price; the 5th line is deliberately unclear
LINES = [("BL-0250", "Bloem type 55, zak 25 kg", "4", "zak", "18.40"),
         ("SU-1000", "Kristalsuiker, zak 10 kg", "2", "zak", "11.95"),
         ("BO-0500", "Roomboter plaat, 500 g", "20", "stuk", "4.35"),
         ("GI-0100", "Gist vers, blok 500 g", "6", "stuk", ""),
         ("", "Bakpapier rollen zoals vorige keer", "1", "doos", ""),
         ("EI-0030", "Eieren, tray 30 stuks", "1O", "tray", "7.80")]

def pdf(path):
    c = canvas.Canvas(path, pagesize=A4); w, h = A4; y = h - 60
    c.setFont("Helvetica-Bold", 14); c.drawString(50, y, "BESTELBON  (VOORBEELD - FICTIEVE GEGEVENS)"); y -= 30
    c.setFont("Helvetica", 10)
    for t in [f"Van: {ORDER['klant']}", "Aan: Groothandel Demo NV (fictief)", f"Bestelnummer: {ORDER['nr']}",
              "Datum: 03/02/2027", "Gewenste levering: vrijdag 5 februari", f"Opmerking: {ORDER['opmerking']}"]:
        c.drawString(50, y, t); y -= 15
    y -= 10; c.setFont("Helvetica-Bold", 10)
    for x, t in [(50, "Code"), (130, "Omschrijving"), (390, "Aantal"), (440, "Eenheid"), (500, "Prijs")]:
        c.drawString(x, y, t)
    c.setFont("Helvetica", 10)
    for code, desc, q, u, p in LINES:
        y -= 16
        for x, t in [(50, code), (130, desc), (390, q), (440, u), (500, p)]:
            c.drawString(x, y, t)
    c.save()

def excel(path):
    wb = Workbook(); ws = wb.active; ws.title = "Orderregels"
    head = ["Bestelling", "Klant", "Besteldatum", "Gewenste leverdatum", "Leveradres", "Artikelcode", "Omschrijving",
            "Aantal", "Eenheid", "Prijs per eenheid", "Opmerking", "Te controleren"]
    ws.append(head)
    for cell in ws[1]: cell.font = Font(bold=True)
    flagged = 0
    for code, desc, q, u, p in LINES:
        reasons = []
        if not code: reasons.append("geen artikelcode")
        try: qty = float(q)
        except ValueError: qty = None; reasons.append(f"aantal onleesbaar ('{q}')")
        if not p: reasons.append("geen prijs op bestelling (prijslijst gebruiken)")
        check = "ja: " + ", ".join(reasons) if reasons and (not code or qty is None) else ""
        ws.append([ORDER["nr"], ORDER["klant"], ORDER["datum"], ORDER["levering"], "", code, desc, qty, u,
                   float(p) if p else None, ORDER["opmerking"], check])
        if check:
            flagged += 1
            for cell in ws[ws.max_row]: cell.fill = PatternFill("solid", fgColor="FFF2CC")
    for col, width in zip("ABCDEFGHIJKL", [14, 30, 12, 12, 12, 11, 36, 8, 8, 10, 30, 40]):
        ws.column_dimensions[col].width = width
    s = wb.create_sheet("Samenvatting")
    for row in [("Bestellingen gelezen", 1), ("Orderregels gevonden", len(LINES)), ("Te controleren", flagged),
                ("Let op", "Voorbeeld met fictieve gegevens, geen gemeten resultaat")]:
        s.append(row)
    s.column_dimensions["A"].width = 24; s.column_dimensions["B"].width = 55
    wb.save(path); return flagged

pdf("voorbeeld-bestelbon.pdf")
print("flagged lines:", excel("voorbeeld-orderlijst.xlsx"))
