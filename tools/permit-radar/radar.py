"""Bouwradar: made-for-one-firm overview of building permits that companies asked for nearby.
Data: Omgevingsloket open data (company applicants only) + KBO Open Data, both in DuckDB (see README).
Usage: python3 radar.py k.duckdb OUTDIR FONTDIR trade kbo [kbo ...]"""
import duckdb, os, sys, html, json, math, pathlib, re, datetime
from playwright.sync_api import sync_playwright
db, out, fonts, trade = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]).resolve(), sys.argv[4]
buyers = sys.argv[5:]; out.mkdir(parents=True, exist_ok=True); E = html.escape
con = duckdb.connect(db); F = lambda s, p=None: con.execute(s, p or []).fetchall()
con.execute("""CREATE OR REPLACE TEMP MACRO km(a,b,c,d) AS 6371*2*asin(sqrt(pow(sin(radians(d-b)/2),2)+cos(radians(b))*cos(radians(d))*pow(sin(radians(c-a)/2),2)))""")
JF = dict(F('SELECT kbo, jf FROM x WHERE kbo IN (SELECT unnest(kbos) FROM pj)'))
SKIP = r'maatschap|landmeter|architect|studiebureau' + (('|' + os.environ['RADAR_SKIP']) if os.environ.get('RADAR_SKIP') else '')  # RADAR_SKIP: names not to show, e.g. firms named after a person
SINCE = datetime.date.fromisoformat(os.environ.get('RADAR_SINCE', '2026-10-01')); END = F('SELECT max(d) FROM pj')[0][0]; SNAP = datetime.date.fromisoformat(os.environ.get('RADAR_DATE', '2026-12-25')); R = 30  # END: newest request in the data; SNAP: day the data was fetched
SLOOP = ['Slopen of verwijderen', 'Slopen van niet vrijstaande gebouwen of constructies', 'Verwijderen van vrijstaande gebouwen', 'Slopen of verwijderen van een complex']
NIEUW = ['Bouwen of herbouwen', 'Nieuwbouw of aanleggen', 'Nieuwbouw of aanleg van een complex']
TR = {'afbraak': dict(acts=SLOOP, head='nieuwe aanvragen met afbraak', noun='afbraak', must=['Verwijderen van vrijstaande gebouwen']),
      'grondwerken': dict(acts=SLOOP + NIEUW + ['Het reliëf van de bodem aanmerkelijk wijzigen'], head='nieuwe aanvragen met nieuwbouw, aanleg, afbraak of grondwerken', noun='grondwerk', must=['Het reliëf van de bodem aanmerkelijk wijzigen', 'Verwijderen van vrijstaande gebouwen'])}
MND = 'januari februari maart april mei juni juli augustus september oktober november december'.split()
dat = lambda d: f"{d.day} {MND[d.month-1]}"
def nice(n):
    if n.upper() == n and len(n) > 4: n = ' '.join(w if '.' in w or (len(w) <= 3 and w.isalpha() and w not in ('VAN', 'DE', 'DEN', 'DER', 'EN', 'TEN')) else '-'.join(q.capitalize() for q in w.split('-')) for w in n.split())
    if sum(w.isupper() and len(w) > 3 and w.isalpha() for w in n.split()) > 1: n = ' '.join(w.capitalize() if w.isupper() and len(w) > 3 and w.isalpha() else w for w in n.split())
    return re.sub(r'\s+', ' ', n).replace('Arcelormittal', 'ArcelorMittal').strip()
def werk(a):
    w = []
    if 'Verwijderen van vrijstaande gebouwen' in a: w.append('afbraak gebouw')
    elif any(x in a for x in SLOOP): w.append('sloopwerk')
    if 'Bouwen of herbouwen' in a: w.append('nieuwbouw')
    elif any(x in a for x in NIEUW): w.append('nieuwbouw/aanleg')
    if 'Het reliëf van de bodem aanmerkelijk wijzigen' in a: w.append('grondwerken')
    if any('woongelegenheden' in x and 'met wijz' in x for x in a): w.append('woningen')
    if any(x in a for x in ('Hoogstammige bomen vellen die geen deel uitmaken van een bos', 'Ontbossen')): w.append('bomen vellen')
    return ' + '.join(w)
def leads(lon, lat, T):
    rows = F("""SELECT nr,d,st,sd,names,kbos,acts,lon,lat,area,adr,atype,aname,akbo,atel,amail,asite,km(?,?,lon,lat) k FROM pr
      WHERE atype<>'publiek' AND st IN ('In behandeling (in eerste aanleg)','Vergunning') AND list_has_any(acts,?) AND km(?,?,lon,lat)<=? ORDER BY d DESC""", [lon, lat, T['acts'], lon, lat, R])
    k = 'nr d st sd names kbos acts lon lat area adr atype aname akbo atel amail asite km'.split()
    return [x for x in (dict(zip(k, r)) for r in rows) if JF.get(x['kbos'][0]) not in ('721', None)]
def top(L, T, own, n=5):
    c = [x for x in L if x['d'] >= SNAP - datetime.timedelta(days=40) and x['st'].startswith('In beh') and x['atype'] in ('eigen pand', 'vastgoed/holding') and all(any(m in x['acts'] for m in [q]) for q in T['must'][:1]) and x['area'] >= 500 and x['adr'] and ' 999,' not in x['adr'] and own not in x['kbos'] and JF.get(x['kbos'][0]) in ('610', '014', '015', '706', '008', '017') and not re.search(SKIP, x['names'][0], re.I)]
    age = lambda x: (SNAP - x['d']).days
    c.sort(key=lambda x: -(1.1 * min(math.log10(x['area']), 4.6) - x['km'] / 14 - age(x) / 22 + (0.35 if 'nieuwbouw' in werk(x['acts']) else 0)))
    seen, res = set(), []
    for x in c:
        if x['names'][0] in seen or any(q in seen for q in x['kbos']): continue
        seen.add(x['names'][0]); seen.update(x['kbos']); res.append(x)
        if len(res) == n: break
    return sorted(res, key=lambda x: x['km'])
def ff(fam, pkg, wts): return ''.join(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file://{fonts}/{pkg}/files/{pkg}-latin-{w}-normal.woff2')}}" for w in wts)
CSS = ff('P', 'ibm-plex-sans', (400, 500, 600)) + ff('C', 'ibm-plex-sans-condensed', (600,)) + """*{box-sizing:border-box;margin:0}body{width:1240px;height:836px;background:#fff;color:#191919;font:400 18px/1.4 P;padding:38px 44px;position:relative}
h1{font:600 44px/1.08 C;letter-spacing:-.005em;text-wrap:balance}h1 b{color:#1757ac;font-weight:600}.s{color:#5a5a5a;font-size:18px;margin-top:8px}.g{display:grid;grid-template-columns:560px 1fr;gap:40px;margin-top:20px;align-items:center}
svg{display:block}ol{list-style:none;padding:0}li{display:grid;grid-template-columns:34px 1fr;gap:14px;padding:11px 0;border-top:1px solid #e2e2e2}li:first-child{border-top:0}li i{font:600 16px/28px P;font-style:normal;width:28px;height:28px;border-radius:50%;background:#1757ac;color:#fff;text-align:center;margin-top:1px}li b{font-weight:600;font-size:19px;display:block;line-height:1.25}li span{display:block;color:#3c3c3c;font-size:16px;line-height:1.36}li em{font-style:normal;color:#5a5a5a}
.f{position:absolute;left:44px;right:44px;bottom:18px;line-height:1.45;color:#666;font-size:13.5px}"""
def svg(b, L, five):
    S = 560; c = S / 2; sc = (c - 14) / R; X = lambda lo: c + (lo - b['lon']) * 111.32 * math.cos(math.radians(b['lat'])) * sc; Y = lambda la: c - (la - b['lat']) * 110.57 * sc
    s = ''.join(f'<circle cx="{c}" cy="{c}" r="{r*sc:.1f}" fill="{"#f6f8fa" if r==30 else "none"}" stroke="#d9dee3"/>' for r in (30, 20, 10))
    s += ''.join(f'<circle cx="{X(x["lon"]):.1f}" cy="{Y(x["lat"]):.1f}" r="4.6" fill="#84b9f3" stroke="#fff" stroke-width="1.2"/>' for x in L if x not in five)
    # towns: biggest municipalities first, no collisions
    placed = [(c, c, 44)] + [(c, c - r * sc, 24) for r in (10, 20, 30)] + [(X(x['lon']), Y(x['lat']), 22) for x in five]; tn = 0
    for t, lo, la, n in F("""SELECT x.town,avg(zp.lon),avg(zp.lat),count(*) FROM x JOIN zp USING(zip) WHERE x.te='2' AND x.prov IN ('VBR','ANT','LIM','WVL','OVL') AND km(?,?,zp.lon,zp.lat)<26 GROUP BY 1 ORDER BY 4 DESC LIMIT 40""", [b['lon'], b['lat']]):
        x, y = X(lo), Y(la); w = len(t) * 4.2 + 8
        if t == b['town'] or len(t) > 16 or any(abs(x - p) < w + q and abs(y - r) < 20 + q * .4 for p, r, q in placed): continue
        placed.append((x, y, w)); tn += 1
        s += f'<text x="{x:.0f}" y="{y+4:.0f}" text-anchor="middle" font-size="14" fill="#454545" stroke="#f6f8fa" stroke-width="4" paint-order="stroke">{E(t)}</text>'
        if tn == 9: break
    s += ''.join(f'<text x="{c}" y="{c-r*sc+4.5:.0f}" text-anchor="middle" fill="#6b6b6b" font-size="12.5" stroke="#fff" stroke-width="5" paint-order="stroke">{r} km</text>' for r in (10, 20, 30))
    pts = []
    for i, x in enumerate(five):
        px, py = X(x['lon']), Y(x['lat'])
        for _ in range(12):
            hit = [q for q in pts + [(c, c)] if math.hypot(px - q[0], py - q[1]) < 27]
            if not hit: break
            q = hit[0]; a = math.atan2(py - q[1], px - q[0]) if (px, py) != q else i; px, py = q[0] + 28 * math.cos(a), q[1] + 28 * math.sin(a)
        pts.append((px, py))
    w = len(b['town']) * 8.2  # name of the home town: first free side of the dot
    side = [('middle', c, c + 23, c - w / 2), ('middle', c, c - 13, c - w / 2), ('start', c + 13, c + 5, c + 13), ('end', c - 13, c + 5, c - 13 - w)]
    free = lambda z: all(not (z[3] - 15 < px < z[3] + w + 15 and z[2] - 5 - 21 < py < z[2] - 5 + 21) for px, py in pts)
    an, tx, ty, _ = next((z for z in side if free(z)), side[0])
    s += f'<circle cx="{c}" cy="{c}" r="6.5" fill="#191919" stroke="#fff" stroke-width="2"/><text x="{tx}" y="{ty}" text-anchor="{an}" font-size="15" font-weight="600" fill="#191919" stroke="#f6f8fa" stroke-width="4" paint-order="stroke">{E(b["town"])}</text>'
    s += ''.join(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="13" fill="#1757ac" stroke="#fff" stroke-width="2"/><text x="{px:.1f}" y="{py+5:.1f}" text-anchor="middle" font-size="14.5" font-weight="600" fill="#fff">{i+1}</text>' for i, (px, py) in enumerate(pts))
    return f'<svg width="{S}" height="{S}" viewBox="0 0 {S} {S}" font-family="P">{s}</svg>'
res = []
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={'width': 1240, 'height': 836}, device_scale_factor=1.5)
    for k in buyers:
        r = F("SELECT x.kbo,x.name,x.town,x.role_mail,zp.lon,zp.lat,x.zip FROM x JOIN zp USING(zip) WHERE x.kbo=?", [k])[0]
        b = dict(zip('kbo name town mail lon lat zip'.split(), r)); T = TR[trade]; b['town'] = re.sub(r'\s*\(.*', '', b['town'])
        L = leads(b['lon'], b['lat'], T); new = [x for x in L if x['d'] >= SINCE]; gr = [x for x in L if x['st'] == 'Vergunning' and x['sd'] and x['sd'] >= SNAP - datetime.timedelta(days=54)]
        five = top(L, T, k); dec = [x for x in new if x['d'] >= SNAP - datetime.timedelta(days=24)]
        m2 = lambda a: f"{round(a, -1 if a < 10000 else -2):,}".replace(',', '.')
        li = ''.join(f'<li><i>{i+1}</i><div><b>{E(nice(x["names"][0]))}</b><span>{E(x["adr"])} <em>({x["km"]:.0f} km)</em></span><span>{E(werk(x["acts"]))}</span><span><em>aangevraagd op {dat(x["d"])} · projectzone {m2(x["area"])} m²</em></span></div></li>' for i, x in enumerate(five))
        h = f"""<!doctype html><meta charset="utf-8"><style>{CSS}</style><h1><b>{len(new)}</b> {E(T['head'])} binnen 30 km van {E(b['town'])}</h1><p class="s">Ingediend door bedrijven en organisaties tussen {dat(SINCE)} en {dat(END)} {END.year}. Vijf recente voorbeelden:</p><div class="g">{svg(b, new, five)}<ol>{li}</ol></div><p class="f">Bron: open data van het Omgevingsloket (Departement Omgeving, Vlaanderen), stand {dat(SNAP)} {SNAP.year}. Alleen Vlaanderen.<br>Adres: het huisnummer dat het dichtst bij de projectzone ligt. Afstand: in vogelvlucht, vanaf het midden van postcode {b['zip']}.</p>"""
        slug = re.sub(r'[^a-z0-9]+', '-', nice(b['name']).lower()).strip('-'); (out / 'x.html').write_text(h, encoding='utf-8'); pg.goto('file://' + str((out / 'x.html').resolve())); pg.wait_for_timeout(150)
        gap = pg.evaluate("document.querySelector('.f').getBoundingClientRect().top-Math.max(document.querySelector('ol').getBoundingClientRect().bottom,document.querySelector('svg').getBoundingClientRect().bottom)"); wrap = pg.evaluate("[...document.querySelectorAll('li span, li b')].filter(e=>e.getBoundingClientRect().height>30).length")
        if gap < 6 or wrap: print('LAYOUT', slug, 'gap', round(gap), 'wrapped lines', wrap)
        pg.screenshot(path=str(out / f'radar-{slug}.jpg'), type='jpeg', quality=86)
        res.append(dict(slug=slug, kbo=k, name=b['name'], town=b['town'], zip=b['zip'], since=str(SINCE), end=str(END), snap=str(SNAP), to=b['mail'], trade=trade, new=len(new), dec=len(dec), granted=len(gr), five=[dict(nr=x['nr'], who=nice(x['names'][0]), kbo=x['kbos'][0], adr=x['adr'], km=round(x['km']), d=str(x['d']), werk=werk(x['acts']), m2=x['area']) for x in five]))
    br.close()
(out / f'radar-{trade}.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for r in res: print(r['slug'], r['town'], 'new', r['new'], 'dec', r['dec'], 'granted', r['granted'], [f"{x['who']} {x['adr']} {x['km']}km {x['d']} {x['werk']} {x['m2']}" for x in r['five']][:5])
