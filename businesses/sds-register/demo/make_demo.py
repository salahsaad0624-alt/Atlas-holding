"""Demo with FICTIONAL products: the Excel register we return for safety data sheets (SDS).
Shows the output format of the free test; it is not a measured AI result.
Usage: python3 make_demo.py  ->  voorbeeld-register.xlsx"""
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

HEAD = ["Product", "Leverancier", "Datum of herziening blad", "Versie", "Signaalwoord", "H-zinnen (rubriek 2)",
        "Pictogrammen", "Gevaarlijke bestanddelen met CAS-nummer (rubriek 3)", "Bescherming (rubriek 8)",
        "Opslag (rubriek 7)", "UN-nummer (rubriek 14)", "Bestand", "Te controleren"]
ROWS = [
    ["Voorbeeld-ontvetter A (fictief)", "Leverancier Demo NV (fictief)", "2025-03-12", "4.0", "Gevaar",
     "H225 Licht ontvlambare vloeistof en damp; H319 Veroorzaakt ernstige oogirritatie; H336 Kan slaperigheid of duizeligheid veroorzaken",
     "GHS02, GHS07", "propaan-2-ol, CAS 67-63-0, 60-100%", "Veiligheidsbril, handschoenen van nitrilrubber",
     "Koel en goed geventileerd, ver van ontstekingsbronnen", "UN1219", "ontvetter-a.pdf", ""],
    ["Voorbeeld-snijolie B (fictief)", "Leverancier Demo NV (fictief)", "2021-06-01", "2.1", "geen", "geen", "geen",
     "minerale olie, CAS niet vermeld op het blad", "Handschoenen (materiaal niet vermeld)", "Droog bewaren", "niet ingedeeld",
     "snijolie-b.pdf", "ja: CAS-nummer ontbreekt; blad dateert van 2021, vraag de leverancier naar de laatste versie"],
]
wb = Workbook(); ws = wb.active; ws.title = "Register"
ws.append(HEAD)
for r in ROWS:
    ws.append(r)
for cell in ws[1]:
    cell.font = Font(bold=True)
for row in ws.iter_rows():
    for cell in row:
        cell.alignment = Alignment(wrap_text=True, vertical="top")
for row in ws.iter_rows(min_row=2):
    if row[-1].value:
        for cell in row:
            cell.fill = PatternFill("solid", fgColor="FFF2CC")
for col, w in zip("ABCDEFGHIJKLM", [26, 24, 14, 8, 12, 40, 14, 34, 30, 30, 14, 18, 40]):
    ws.column_dimensions[col].width = w
ws.freeze_panes = "B2"
s = wb.create_sheet("Samenvatting")
for r in [("Bladen gelezen", len(ROWS)), ("Regels met 'te controleren'", sum(bool(r[-1]) for r in ROWS)),
          ("Let op", "Voorbeeld met fictieve producten, geen gemeten resultaat. De preventieadviseur controleert en beslist.")]:
    s.append(r)
s.column_dimensions["A"].width = 30; s.column_dimensions["B"].width = 90
wb.save("voorbeeld-register.xlsx")
