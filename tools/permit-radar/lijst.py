"""Full list for a firm that said yes. Usage: python3 lijst.py k.duckdb OUTDIR trade kbo"""
import sys, re, datetime, pathlib, types
src = open(pathlib.Path(__file__).with_name('radar.py'), encoding='utf-8').read().split('def ff(')[0].replace('from playwright.sync_api import sync_playwright', '')
argv = sys.argv; sys.argv = ['radar.py', argv[1], argv[2], '.', argv[3], argv[4]]; exec(src); sys.argv = argv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
k = argv[4]; T = TR[trade]
r = F("SELECT x.kbo,x.name,x.town,zp.lon,zp.lat,x.zip FROM x JOIN zp USING(zip) WHERE x.kbo=?", [k])[0]
name, town, lon, lat = nice(r[1]), re.sub(r'\s*\(.*', '', r[2]), r[3], r[4]
L = [x for x in leads(lon, lat, T) if k not in x['kbos']]
new = [x for x in L if x['d'] >= SINCE and x['st'].startswith('In beh')]; gr = [x for x in L if x['st'] == 'Vergunning' and x['sd'] and x['sd'] >= SNAP - datetime.timedelta(days=54)]
SOORT = {'eigen pand': 'bouwt voor zichzelf', 'vastgoed/holding': 'vastgoed of holding', 'bouwbedrijf': 'bouwbedrijf', 'studiebureau': 'studiebureau'}
sc = lambda x: 1.1 * min(math.log10(max(x['area'], 1)), 4.6) - x['km'] / 14 - (SNAP - x['d']).days / 22 + (0.6 if 'Verwijderen van vrijstaande gebouwen' in x['acts'] else 0) - (3 if x['atype'] in ('bouwbedrijf', 'studiebureau') else 0)
wb = Workbook(); A = 'Arial'; ink = '191919'; H = PatternFill('solid', fgColor='1757AC'); thin = Side(style='thin', color='E2E2E2')
def sheet(ws, title, sub, rows, datecol):
    ws.sheet_view.showGridLines = False
    ws['A1'] = title; ws['A1'].font = Font(name=A, size=14, bold=True, color=ink); ws['A2'] = sub; ws['A2'].font = Font(name=A, size=10, color='5A5A5A')
    cols = [('Eerst bekijken', 9), (datecol, 12), ('Firma', 34), ('Adres van het project', 42), ('Afstand (km)', 9), ('Soort werk', 40), ('Projectzone (m²)', 12), ('Soort firma', 20), ('Telefoon firma', 17), ('E-mail firma', 30), ('Website firma', 26), ('Ondernemingsnummer', 17), ('Dossiernummer', 14)]
    for i, (c, w) in enumerate(cols, 1):
        q = ws.cell(4, i, c); q.font = Font(name=A, size=10, bold=True, color='FFFFFF'); q.fill = H; q.alignment = Alignment(wrap_text=True, vertical='center'); ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[4].height = 30; best = {x['nr'] for x in sorted(rows, key=lambda x: -sc(x))[:15]}
    for n, x in enumerate(rows, 5):
        site = (x['asite'] or '').replace('http://', '').replace('https://', '').rstrip('/')
        v = ['●' if x['nr'] in best else None, x['sd'] if datecol.startswith('Verg') else x['d'], ' + '.join(nice(z) for z in x['names'][:2]), x['adr'], round(x['km']), werk(x['acts']), int(round(x['area'], -1)), SOORT.get(x['atype'], ''), x['atel'], x['amail'], site or None, x['kbos'][0], x['nr']]
        for i, z in enumerate(v, 1):
            q = ws.cell(n, i, z); q.font = Font(name=A, size=10, color=ink); q.border = Border(bottom=thin); q.alignment = Alignment(vertical='top', wrap_text=i in (3, 4, 6), horizontal='center' if i == 1 else None)
        ws.cell(n, 1).font = Font(name=A, size=10, color='1757AC'); ws.cell(n, 2).number_format = 'dd/mm/yyyy'; ws.cell(n, 7).number_format = '#,##0'
        q = ws.cell(n, 12); q.hyperlink = 'https://kbopub.economie.fgov.be/kbopub/toonondernemingps.html?lang=nl&ondernemingsnummer=' + x['kbos'][0].replace('.', ''); q.font = Font(name=A, size=10, color='1757AC', underline='single')
    ws.freeze_panes = 'D5'; ws.auto_filter.ref = f'A4:M{4+len(rows)}'; ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.print_title_rows = '4:4'
sheet(wb.active, f'Nieuwe aanvragen met {T["noun"]}, 30 km rond {town}', f'{len(new)} dossiers van bedrijven en organisaties, ingediend tussen {dat(SINCE)} en {dat(END)} {END.year} en nog in behandeling. ● = 15 dossiers om eerst te bekijken (groot, dichtbij, recent).', new, 'Aangevraagd op'); wb.active.title = 'Nieuwe aanvragen'
g = wb.create_sheet('Net vergund'); sheet(g, f'Net vergund met {T["noun"]}, 30 km rond {town}', f'{len(gr)} dossiers van bedrijven en organisaties met een vergunning sinds {dat(SNAP - datetime.timedelta(days=54))} {SNAP.year}. ● = 15 om eerst te bekijken.', sorted(gr, key=lambda x: x['sd'], reverse=True), 'Vergund op')
u = wb.create_sheet('Uitleg'); u.sheet_view.showGridLines = False; u.column_dimensions['A'].width = 110
for i, t in enumerate(['Waar komt dit vandaan?', 'Omgevingsloket Vlaanderen, open data van het Departement Omgeving. Firmagegevens: Kruispuntbank van Ondernemingen (FOD Economie), stand 27 oktober 2026.', 'Alleen dossiers waar een firma of organisatie aanvrager is. Aanvragen van particulieren staan er niet in.', 'Overheden, sociale huisvesting, kerkfabrieken en nutsbedrijven zijn eruit gehaald, omdat zij met aanbestedingen werken. Vrije scholen en zorginstellingen staan er wel in: ook zij werken soms met aanbestedingen.', 'Alleen Vlaanderen.', 'Adres: het huisnummer dat het dichtst bij de projectzone ligt. Het kan een nummer naast het echte adres zijn.', 'Projectzone: de oppervlakte van de zone op het plan, niet van het gebouw.', f'Afstand: in vogelvlucht, vanaf het midden van postcode {r[5]}.', 'De lijst zegt niet of er al een aannemer gekozen is. Dat hoort u als u belt.', 'Vraag bij twijfel de details op bij de gemeente, met het dossiernummer.', 'Telefoon en e-mail staan er alleen bij als de firma ze zelf in de Kruispuntbank zette.'], 1):
    u.cell(i, 1, t).font = Font(name=A, size=12 if i == 1 else 10, bold=i == 1, color=ink); u.cell(i, 1).alignment = Alignment(wrap_text=True, vertical='top')
slug = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-'); p = out / f'lijst-{slug}.xlsx'; wb.save(p); print(p, len(new), len(gr), 'met telefoon/mail/site:', sum(1 for x in new if x['atel'] or x['amail'] or x['asite']))
