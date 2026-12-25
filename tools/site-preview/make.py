"""Homepage previews for web-design prospects. Usage: python3 make.py firms.json OUTDIR FONTDIR [slug ...]
Only facts from the firm's own site or the public register go in firms.json. No photos: a workshop drawing in SVG."""
import json, sys, html, pathlib
from playwright.sync_api import sync_playwright
from drawings import KINDS
src, out, fonts = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]).resolve()
only = sys.argv[4:]; out.mkdir(parents=True, exist_ok=True)
E = html.escape
def ff(fam, pkg, wts, style='normal'):
    return ''.join(f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{style};src:url('file://{fonts}/{pkg}/files/{pkg}-latin-{w}-{style}.woff2')}}" for w in wts)
FF = ff('BC','barlow-condensed',(500,600,700))+ff('B','barlow',(400,500,600))+ff('N','newsreader',(400,500))
def dim(x1,y1,x2,y2,t):
    if y1==y2: return f'<path d="M{x1} {y1-8}v16M{x2} {y1-8}v16M{x1} {y1}H{x2}"/><text x="{(x1+x2)/2}" y="{y1-9}" text-anchor="middle">{t}</text>'
    m=(y1+y2)/2; return f'<path d="M{x1-8} {y1}h16M{x1-8} {y2}h16M{x1} {y1}V{y2}"/><text transform="translate({x1-9} {m}) rotate(-90)" text-anchor="middle">{t}</text>'
def draw(k):
    if k=='beam':
        bolts=''.join(f'<path d="M262 {y-5}H326V{y+5}H262zM252 {y-11}h10v22h-10zM326 {y-11}h9v22h-9z"/>' for y in (128,196,284,352))
        return f'<g class="k"><path d="M130 40V440M150 40V440M270 40V440M290 40V440"/><rect x="290" y="72" width="22" height="336"/><path d="M312 90H580V110H312M312 370H580V390H312M312 110H372L312 170M312 370H372L312 310"/>{bolts}</g><path class="a" d="M312 90V390"/><g class="t"><path d="M580 80q12 80 0 160t0 160"/></g><g class="d">{dim(130,466,290,466,"kolom")}{dim(312,430,580,430,"ligger")}</g>'
    if k=='window':
        g=''.join(f'<rect x="{x}" y="{y}" width="92" height="92"/>' for x in (160,264,368,472) for y in (60,164,268))
        return f'<g class="k"><rect x="148" y="48" width="428" height="390"/>{g}<path d="M160 372H564V426H160z"/><path d="M362 48V438" /></g><g class="t"><path d="M362 60L160 217L362 372M362 60L564 217L362 372"/></g><path class="a" d="M348 232v40M376 232v40"/><g class="d">{dim(148,474,576,474,"op maat")}{dim(118,48,118,438,"op maat")}</g>'
    if k=='hall':
        fr=''
        for i in range(5):
            dx,dy=i*52,-i*26; fr+=f'<path d="M{70+dx} {420+dy}V{230+dy}L{230+dx} {165+dy}L{390+dx} {230+dy}V{420+dy}" style="opacity:{1-i*.13}"/>'
        pur=''.join(f'<path d="M{x} {y}l208 -104"/>' for x,y in ((70,230),(110,214),(150,197),(190,181),(230,165),(270,181),(310,197),(350,214),(390,230),(390,325)))
        return f'<g class="t">{pur}</g><g class="k">{fr}<path d="M50 420H410L618 316"/></g><path class="a" d="M70 420V230L230 165L390 230V420"/><g class="d">{dim(70,452,390,452,"overspanning")}</g>'
    if k=='shaft':
        return f'<g class="k"><path d="M60 200H150V280H60zM150 170H260V310H150zM260 130H300V350H260zM300 185H470V295H300zM470 210H560V270H470z"/><path d="M60 200l-10 10v60l10 10M560 210l10 8v44l-10 8"/><rect x="340" y="222" width="90" height="36" rx="18"/><path d="M280 130V110M280 350V370" /></g><g class="t"><path d="M20 240H610" stroke-dasharray="26 6 4 6"/><path d="M150 170l14 14v112l-14 14"/></g><path class="a" d="M260 130H300V350H260z"/><g class="d">{dim(60,410,150,410,"90")}{dim(150,410,300,410,"150")}{dim(300,410,560,410,"260")}<text x="312" y="122">⌀ 220</text></g>'
    sh=''.join(f'<path d="M{x} {y}h112"/>' for x in (76,204,460) for y in (110,170,230))
    bk=''.join(f'<path d="M{x0+i*9} {y}v-{34+(i*7)%16}h7v{34+(i*7)%16}"/>' for x0,y,n in ((82,110,9),(212,170,7),(466,110,8),(90,230,6),(470,230,9)) for i in range(n))
    return f'<g class="k"><path d="M56 40H592V56H56zM64 56V440H584V56M196 56V440M324 56V440M452 56V440M64 290H584M64 424H584"/>{sh}<rect x="336" y="68" width="104" height="210"/><path d="M130 290V424M258 290V424M388 290V424M518 290V424"/></g><g class="t">{bk}<path d="M336 68L440 173L336 278"/></g><path class="a" d="M120 345v24M140 345v24M248 345v24M268 345v24M378 345v24M398 345v24M508 345v24M528 345v24"/><g class="d">{dim(64,470,584,470,"exact op maat van de ruimte")}</g>'
CSS = """*{box-sizing:border-box;margin:0}body{font:400 18px/1.5 B;color:var(--ink);background:var(--bg)}a{color:inherit;text-decoration:none}
.w{max-width:1200px;margin:auto;padding:0 40px}header .w{display:flex;align-items:center;gap:32px;height:84px}.logo{font:700 30px/1 var(--hd);letter-spacing:var(--ls)}.logo small{display:block;font:500 13px/1.2 B;color:var(--mut);letter-spacing:0;margin-top:4px}
nav{margin-left:auto;display:flex;gap:28px;font-weight:500;font-size:16px}.btn{display:inline-block;background:var(--ac);color:#fff;font:600 17px/1 B;padding:16px 22px;border-radius:3px;white-space:nowrap;flex:none}
.hero{background:var(--hb);color:var(--hi)}.hero .w{display:grid;grid-template-columns:1.02fr 1fr;gap:48px;align-items:center;padding-top:64px;padding-bottom:64px}
h1{font:600 var(--h1)/1.02 var(--hd);letter-spacing:var(--ls);text-wrap:balance}.lead{font-size:21px;margin:22px 0 30px;max-width:30ch;color:var(--hm)}.cta{display:flex;gap:18px;align-items:center;flex-wrap:wrap}.soon{border:1.5px dashed;border-radius:3px;padding:12px 16px;font-size:16px;opacity:.8;white-space:nowrap}.cta a+a{font-weight:600;border-bottom:2px solid var(--ac);padding-bottom:3px}
svg{width:100%;height:auto;display:block}svg *{fill:none}.k{stroke:var(--ln);stroke-width:2.4}.t{stroke:var(--ln);stroke-width:1.1;opacity:.55}.a{stroke:var(--la);stroke-width:4}.d{stroke:var(--ln);stroke-width:1.1;opacity:.85}.d text,.nm{fill:var(--ln);stroke:none;font:500 15px B}.nm{font:700 40px var(--hd);letter-spacing:.01em}.h{fill:var(--hb)}
.facts{border-bottom:1px solid var(--rl)}.facts .w{display:flex;gap:64px;padding-top:26px;padding-bottom:26px;flex-wrap:wrap}.facts b{font:600 30px/1.1 var(--hd);display:block}.facts span{color:var(--mut);font-size:16px}
.sv{padding:72px 0}.sv h2,.ph h2{font:600 38px/1.1 var(--hd);letter-spacing:var(--ls);margin-bottom:28px}.sv ul{list-style:none;padding:0}.sv li{display:grid;grid-template-columns:1fr 1.4fr;gap:32px;padding:22px 0;border-top:1px solid var(--rl)}.sv li b{font:600 25px/1.2 var(--hd)}.sv li p{color:var(--mut);max-width:52ch}
.ph{padding:0 0 76px}.ph div div{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:16px}.ph i{font-style:normal;height:210px;border:1.5px dashed var(--ds);display:grid;place-items:center;text-align:center;color:var(--mut);font-size:16px;padding:12px;background:var(--pb)}
footer{background:var(--fb);color:#fff;padding:52px 0}footer .w{display:grid;grid-template-columns:1.4fr 1fr;gap:32px;align-items:center}footer h2{font:600 40px/1.08 var(--hd);letter-spacing:var(--ls)}footer p{opacity:.88}
.steel{--hd:BC;--ls:-.005em;--h1:72px;--ink:#1a2127;--bg:#fff;--mut:#56616b;--hb:#e6eaed;--hi:#1a2127;--hm:#3f4a53;--ln:#33414c;--la:var(--ac);--rl:#d3d9de;--ds:#a9b4bd;--pb:#f5f7f8;--fb:#1a2127}
.wood{--hd:N;--ls:-.015em;--h1:60px;--ink:#26221d;--bg:#fff;--mut:#665f55;--hb:var(--ac);--hi:#fff;--hm:#ffffffd9;--ln:#ffffff;--la:#f0c987;--rl:#ded8cf;--ds:#b8ae9f;--pb:#f8f6f2;--fb:#26221d}.wood .hero .btn{background:#fff;color:var(--ac)}.wood .cta a+a{border-color:#f0c987}.wood h1,.wood h2,.wood b{font-weight:500}
.road{--hd:BC;--ls:-.005em;--h1:72px;--ink:#171b1f;--bg:#fff;--mut:#5a636b;--hb:var(--ac);--hi:#fff;--hm:#ffffffe0;--ln:#fff;--la:var(--a2,#ffd23f);--rl:#dadfe3;--ds:#aab3bb;--pb:#f5f7f8;--fb:#171b1f}.road .hero .btn{background:#fff;color:var(--ac)}.road .cta a+a{border-color:var(--a2,#ffd23f)}
.sun{--hd:N;--ls:-.015em;--h1:62px;--ink:#2a1c10;--bg:#fff;--mut:#6b5c4c;--hb:var(--a2);--hi:#2a1c10;--hm:#2a1c10d9;--ln:#2a1c10;--la:var(--ac);--rl:#e5ddd2;--ds:#b9ab98;--pb:#faf8f4;--fb:#2a1c10}.sun h1,.sun h2,.sun b{font-weight:500}
@media(max-width:700px){.w{padding:0 22px}header .w{gap:14px}.logo.lg{font-size:20px!important;line-height:1.05}.logo.lg small{display:none}header .w{height:72px}nav{display:none}header .btn{margin-left:auto;padding:12px 14px;font-size:15px}.logo{font-size:25px}.logo small{font-size:12px;max-width:150px}.hero .w{grid-template-columns:1fr;gap:28px;padding-top:34px;padding-bottom:34px}h1{font-size:calc(var(--h1)*.64)}.lead{font-size:18px;margin:14px 0 22px}.facts .w{gap:28px;padding-top:20px;padding-bottom:20px}.facts b{font-size:24px}.sv{padding:40px 0}.sv li{grid-template-columns:1fr;gap:6px}.ph div div{grid-template-columns:1fr}.ph i{height:120px}footer .w{grid-template-columns:1fr}}"""
def page(f):
    tel=f['tel']; call=f'<a class="btn" href="tel:{tel.replace(" ","")}">Bel {E(tel)}</a>' if tel else f'<a class="btn" href="mailto:{f["mail"]}">{E(f.get("ask","Vraag een prijs"))}</a>'
    second=f'<a href="mailto:{f["mail"]}">{E(f.get("second","Mail een tekening of foto"))}</a>' if tel else '<span class="soon">Hier komt uw telefoonnummer</span>'
    return f"""<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(f['name'])} {E(f['sub'])}</title><style>{FF}{CSS}</style></head><body class="{f['style']}" style="--ac:{f['accent']}{(';--a2:'+f['a2']) if f.get('a2') else ''}">
<header><div class="w"><a class="logo{" lg" if len(f["name"])>14 else ""}">{E(f['name'])}<small>{E(f['sub'])}</small></a><nav><a>Diensten</a><a>{E(f.get('photos','Realisaties'))}</a><a>Contact</a></nav>{call}</div></header>
<section class="hero"><div class="w"><div><h1>{E(f['h1'])}</h1><p class="lead">{E(f['lead'])}</p><div class="cta">{call}{second}</div></div><svg viewBox="0 0 650 490" aria-hidden="true">{KINDS[f['draw']](f) if f['draw'] in KINDS else draw(f['draw'])}</svg></div></section>
<section class="facts"><div class="w">{''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a,b in f['facts'])}</div></section>
<section class="sv"><div class="w"><h2>{E(f.get('title','Wat we doen'))}</h2><ul>{''.join(f'<li><b>{E(a)}</b><p>{E(b)}</p></li>' for a,b in f['services'])}</ul></div></section>
<section class="ph"><div class="w"><h2>{E(f.get('photos','Realisaties'))}</h2><div><i>Hier komt een foto van uw eigen werk</i><i>Foto 2</i><i>Foto 3</i></div></div></section>
<footer><div class="w"><h2>{E(f.get('foot','Een vraag of een plan? Laat het weten.'))}</h2><p>{E(f['addr'])}<br>{(E(tel)+'<br>') if tel else ''}{E(f['mail'])}</p></div></footer></body></html>"""
MOCK="""<body style="margin:0;background:#cfd6db;width:1400px;height:980px;position:relative;overflow:hidden"><img src="{d}" style="position:absolute;left:36px;top:44px;width:1000px;height:936px;object-fit:cover;object-position:top;border-radius:8px 8px 0 0;box-shadow:0 10px 40px #0003"><div style="position:absolute;right:34px;top:120px;width:298px;height:646px;border:10px solid #15191c;border-radius:38px;overflow:hidden;background:#fff;box-shadow:0 14px 40px #0005"><img src="{m}" style="width:100%;height:100%;object-fit:cover;object-position:top"></div></body>"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for f in json.load(open(src,encoding='utf-8')):
        if only and f['slug'] not in only: continue
        h=out/f"{f['slug']}.html"; h.write_text(page(f),encoding='utf-8'); u='file://'+str(h.resolve())
        for n,w,hh,s in (('d',1280,1125,1),('m',390,845,2)):
            c=b.new_context(viewport={'width':w,'height':hh},device_scale_factor=s); g=c.new_page(); g.goto(u); g.wait_for_timeout(250)
            if n=='m': print(f['slug'],'mobile overflow',g.evaluate('document.documentElement.scrollWidth')-390)
            g.screenshot(path=str(out/f"{f['slug']}-{n}.png")); c.close()
        k=out/'mock.html'; k.write_text(MOCK.format(d=f"{f['slug']}-d.png",m=f"{f['slug']}-m.png")); g=b.new_page(viewport={'width':1400,'height':980}); g.goto('file://'+str(k.resolve())); g.wait_for_timeout(200); g.screenshot(path=str(out/f"voorstel-{f['slug']}.jpg"),type='jpeg',quality=84); g.close()
    b.close()
