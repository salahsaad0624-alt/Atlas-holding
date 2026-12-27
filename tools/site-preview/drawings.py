"""Line drawings per trade for the homepage previews (viewBox 650 x 490). Classes: k main line, t thin, a accent, h hides what is behind, d text/measure."""
import html, random
E = html.escape
W = lambda x, y, r: f'<circle class="h" cx="{x}" cy="{y}" r="{r}"/><circle cx="{x}" cy="{y}" r="{r*.56:.1f}"/><circle cx="{x}" cy="{y}" r="{r*.14:.1f}"/>'
def fit(t, w, mx=58, k=.47): return min(mx, w / (k * max(len(t), 1)))
def cab(dx=0): return f'<g transform="translate({dx} 0)"><path class="h" d="M446 352V182Q446 166 462 166H540Q553 166 558 178L590 262Q594 272 594 284V352Z"/><path d="M506 186H540L568 258H506ZM496 176V352M508 284h20M574 216h11v32h-9M448 166L474 138H518Q534 138 541 166M594 326H604V356H594M470 352V370H522V352"/></g>'
def route(town): return f'<g class="d"><path d="M66 82C190 22 300 116 430 62S560 66 584 82" stroke-dasharray="7 6"/><circle cx="66" cy="82" r="5"/><text x="66" y="110" text-anchor="middle">{E(town)}</text><text x="584" y="110" text-anchor="middle">uw adres</text></g><path class="a" d="M577 75l14 14M591 75l-14 14"/>'
def truck(f):
    n = f.get('mark', f['name']); z = fit(n, 320)
    ribs = ''.join(f'<path d="M{x} 134V176M{x} 270V320"/>' for x in range(62, 410, 25))
    return f'{route(f["town"])}<g class="k"><rect x="36" y="132" width="376" height="206" rx="3"/><path d="M36 322H412M56 338V351H470V338"/><path d="M344 351V390M334 390H354M14 401H636"/>{cab()}{W(96,375,26)}{W(152,375,26)}{W(208,375,26)}{W(438,375,26)}{W(556,375,26)}</g><g class="t">{ribs}<rect x="246" y="358" width="78" height="22"/></g><text class="nm" x="224" y="{223+z*.36:.0f}" text-anchor="middle" style="font-size:{z:.0f}px">{E(n)}</text><path class="a" d="M36 322H412M582 322h12"/>'
def tipper(f):
    return f'<g class="k"><path class="h" d="M134 332L446 228L418 142L106 246Z"/><path d="M118 290L432 185M190 313l-28 -86M250 293l-28 -86M310 273l-28 -86M370 253l-28 -86"/><path d="M110 336H470V350H110ZM14 401H636"/>{cab()}{W(186,375,26)}{W(244,375,26)}{W(556,375,26)}</g><path class="a" d="M352 338L372 256"/><g class="t"><path d="M24 401Q60 330 104 326Q128 356 150 401"/>{"".join(f"<circle cx='{x}' cy='{y}' r='2.2'/>" for x,y in ((60,372),(76,352),(92,340),(84,376),(104,362),(112,382),(48,388),(124,390),(70,390),(98,392)))}<path d="M104 250Q92 290 100 326"/></g>'
def low(f):
    straps = ''.join(f'<path d="M{x} 188V322"/>' for x in (206, 308))
    st = ''.join(f'<path d="M{44+i*13} 326l10 -26"/>' for i in range(4))
    return f'<g class="k"><path d="M36 326H372L412 262H470V276H424L384 340H36ZM14 401H636"/><rect class="h" x="146" y="190" width="222" height="134" rx="62"/>{cab()}{W(70,372,23)}{W(120,372,23)}{W(170,372,23)}{W(220,372,23)}{W(456,375,26)}{W(556,375,26)}<path class="h" d="M438 86H610V116H438Z"/><path d="M480 116V136M560 116V166"/></g><g class="a">{straps}</g><g class="t"><path d="M36 300H100V326M168 324v-14M340 324v-14"/>{st}</g><g class="d"><text x="524" y="106" text-anchor="middle">uitzonderlijk vervoer</text><path d="M146 168V176M368 168V176M146 172H368"/></g>'
def van(f):
    n = f.get('mark', f['name']); box = lambda x, y, w: f'<rect class="h" x="{x}" y="{y}" width="{w}" height="{w*.8:.0f}"/><path d="M{x+w*.38:.0f} {y}v{w*.24:.0f}h{w*.24:.0f}v-{w*.24:.0f}"/>'
    return f'<g class="k"><rect x="176" y="126" width="276" height="216" rx="3"/><path d="M176 342H470M176 338L54 401M14 401H636"/>{cab()}{W(236,375,26)}{W(556,375,26)}{box(66,346,46)}{box(24,341,74)}{box(34,283,72)}</g><text class="nm" x="314" y="{226+fit(n,230)*.3:.0f}" text-anchor="middle" style="font-size:{fit(n,230):.0f}px">{E(n)}</text><path class="a" d="M176 300H452"/><g class="t"><path d="M176 316H452M320 352h90v22h-90z"/></g>'
CAR = '<path class="h" d="M0 62Q2 40 26 36L64 30Q92 2 128 0H190Q226 2 250 32L288 40Q304 44 304 62V72Q304 80 294 80H10Q0 80 0 70Z"/><path d="M78 32Q98 12 130 11H154V34H78ZM166 11H188Q214 12 232 34H166ZM160 11V78M176 46h16"/>'
def lift2(f):
    return f'<g class="k"><path d="M112 60H140V430H112ZM510 60H538V430H510ZM90 430H162V442H90ZM488 430H560V442H488ZM126 60V44H524V60M14 442H636"/><path d="M140 262H226V274H140M510 262H424V274H510"/><g transform="translate(173 176)">{CAR}{W(60,80,25)}{W(244,80,25)}</g></g><path class="a" d="M226 258V274H424V258"/><g class="t"><path d="M112 100H140M112 140H140M112 180H140M112 220H140M510 100H538M510 140H538M510 180H538M510 220H538M280 442V360H372V442M280 384H372M280 408H372M308 372h36M308 396h36"/></g>'
def carrier(f):
    return f'<g class="k"><path d="M40 330H430L452 300M40 330V344H470V330M14 401H636M60 330L40 312"/>{cab()}<g transform="translate(78 226)">{CAR}{W(60,80,25)}{W(244,80,25)}</g>{W(150,375,26)}{W(208,375,26)}{W(556,375,26)}<path d="M404 330V206M390 330L404 262"/></g><path class="a" d="M40 330H430"/><g class="t"><path d="M40 344L16 398M64 212H400M260 358h110v18H260z"/></g>'
def bread(f):
    w = ''.join(f'<path d="M{x} {y}q14 -16 30 -10q-6 18 -30 10z"/><path d="M{x} {y}q-14 -16 -30 -10q6 18 30 10z"/>' for x, y in ((562, 330), (562, 304), (562, 278), (562, 252), (562, 226)))
    return f'<g class="k"><path d="M84 334C62 216 150 142 292 142S522 216 500 334Q498 356 474 356H110Q86 356 84 334Z"/><path d="M50 356H606V380H50ZM92 380V396M564 380V396"/></g><g class="a"><path d="M168 186C206 222 214 276 200 334M256 156C296 200 304 270 290 334M348 154C388 200 394 270 378 334M430 184C458 224 462 280 446 334"/></g><g class="t"><path d="M562 356V200M562 226V196"/>{w}<path d="M222 112q-14 -18 0 -36t0 -36M294 104q-14 -18 0 -36t0 -36M366 112q-14 -18 0 -36t0 -36"/></g>'
def biscuit(f):
    R = random.Random(7); o = ''
    for cx, cy, r, n in ((222, 206, 146, 34), (430, 318, 112, 22)):
        o += f'<path class="h" d="M{cx+r} {cy}' + ''.join(f'A{r*.42:.0f} {r*.42:.0f} 0 0 1 {cx+r*C:.1f} {cy+r*S:.1f}' for C, S in ((.866, .5), (.5, .866), (0, 1), (-.5, .866), (-.866, .5), (-1, 0), (-.866, -.5), (-.5, -.866), (0, -1), (.5, -.866), (.866, -.5), (1, 0))) + 'Z"/>'
        P = []
        for _ in range(4000):
            x, y, q = R.uniform(-r, r), R.uniform(-r, r), R.uniform(4, 13)
            if x * x + y * y < (r - 18 - q) ** 2 and all((x - a) ** 2 + (y - b) ** 2 > (q + c + 7) ** 2 for a, b, c in P): P.append((x, y, q))
            if len(P) == n: break
        o += ''.join(f'<ellipse cx="{cx+x:.1f}" cy="{cy+y:.1f}" rx="{q:.1f}" ry="{q*.78:.1f}"/>' for x, y, q in P)
    st = ''.join(f'<path class="h" d="M464 {150-i*17}q0 13 66 13t66 -13q0 -11 -66 -11t-66 11z"/>' for i in range(6))
    return f'<g class="k">{o}{st}</g><path class="a" d="M464 65q0 13 66 13t66 -13q0 -11 -66 -11t-66 11z"/><g class="t"><path d="M40 446H610"/></g>'
def shaft2(f):
    fl = ''.join(f'<path d="M60 {y}H222M428 {y}H590"/><path d="M118 {y}V{y-92}H190V{y}M154 {y}V{y-92}M202 {y-50}v12"/>' for y in (152, 292, 432))
    return f'<g class="k"><path d="M222 34H428V452H222Z"/>{fl}<rect class="h" x="246" y="200" width="112" height="136"/><path d="M302 200V336M246 214H358"/><rect class="h" x="378" y="96" width="28" height="92"/><circle class="h" cx="346" cy="60" r="20"/><circle cx="346" cy="60" r="4"/></g><path class="a" d="M326 62L302 84V200M366 62L392 84V96"/><g class="t"><path d="M236 34V452M368 80V452M414 80V452M378 112H406M378 128H406M378 144H406M378 160H406M378 176H406"/></g><g class="d"><text x="94" y="142">2</text><text x="94" y="282">1</text><text x="94" y="422">0</text></g>'
def pump(f):
    keys = ''.join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x in (262, 284, 306) for y in (246, 268, 290))
    return f'<g class="k"><rect x="212" y="66" width="196" height="340" rx="10"/><rect x="236" y="92" width="148" height="88" rx="4"/><path d="M188 406H432V428H188ZM60 428H590"/><rect x="236" y="226" width="96" height="84" rx="4"/><path d="M344 236H384V300H344ZM352 268H376"/><path d="M212 340H408"/><path d="M430 206h34l10 14v18l-26 8 -8 62h-20l6 -74z"/></g><path class="a" d="M408 130C520 118 548 330 500 372S424 372 428 308"/><g class="t">{keys}<path d="M236 136H384M228 352H392M228 366H392M228 380H392M228 394H392"/></g><g class="d"><text x="372" y="126" text-anchor="end" style="font-size:24px">0,00 L</text><text x="372" y="168" text-anchor="end" style="font-size:20px">nr. 0001</text></g>'
def disc(f):
    import math
    h = ''.join(f'<circle cx="{250+72*math.cos(i*math.pi/4):.1f}" cy="{250+72*math.sin(i*math.pi/4):.1f}" r="9"/>' for i in range(8))
    v = ''.join(f'<circle cx="{250+r*math.cos(i*math.pi/12+o):.1f}" cy="{250+r*math.sin(i*math.pi/12+o):.1f}" r="4"/>' for i in range(24) for r, o in ((132, 0), (156, .13)))
    sp = 'M486 96' + ''.join(f'q46 {8} 92 0t0 26q-46 8 -92 0t0 {0 if i==9 else 8}' for i in range(0)) 
    coil = ''.join(f'<path d="M486 {104+i*30}C486 {90+i*30} 590 {110+i*30} 590 {124+i*30}M590 {124+i*30}C590 {138+i*30} 486 {120+i*30} 486 {134+i*30}"/>' for i in range(9))
    return f'<g class="k"><circle cx="250" cy="250" r="184"/><circle cx="250" cy="250" r="108"/><circle cx="250" cy="250" r="40"/>{h}{coil}<path d="M478 92H598V104H478ZM478 380H598V392H478Z"/></g><path class="a" d="M384 98C424 130 452 176 460 224L356 246C350 218 336 196 316 182Z"/><g class="t">{v}<path d="M392 140L340 206M430 206L356 226"/></g>'
def pcb(f):
    pins = ''.join(f'<path d="M{250+i*20} 176V160M{250+i*20} 314V330"/>' for i in range(8)) + ''.join(f'<path d="M236 {192+i*18}H220M406 {192+i*18}H422"/>' for i in range(7))
    tr = 'M250 160V120L210 80H140M270 160V104H330L352 82H420M290 160V130H470L500 100V84M220 192H170L140 162V130M220 228H120M220 264H176L130 310V350M422 210H480L520 170H548M422 246H548M422 282H470L510 322V372M330 330V380L300 410H220M350 330V372H430L450 392H480M270 330V360L240 390H150'
    ac = 'M390 160V146H450L470 126M422 192H448L548 92M250 330V348L200 398H118M390 330V350L420 380H548'
    pads = ''.join(f'<circle class="h" cx="{x}" cy="{y}" r="6"/>' for x, y in ((140,80),(420,82),(500,84),(140,130),(120,228),(130,350),(548,170),(548,246),(510,372),(220,410),(480,392),(150,390),(470,126),(548,92),(118,398),(548,380)))
    return f'<g class="k"><rect x="84" y="52" width="490" height="386" rx="16"/><rect class="h" x="236" y="176" width="170" height="138" rx="4"/>{pins}</g><g class="t" style="opacity:.8"><path d="{tr}"/></g><path class="a" style="stroke-width:3" d="{ac}"/><g class="k">{pads}<circle cx="106" cy="74" r="8"/><circle cx="552" cy="74" r="0"/><circle cx="552" cy="416" r="8"/><circle cx="106" cy="416" r="8"/><circle cx="254" cy="194" r="4"/></g>'
def timber(f):
    o = ''; S = 92
    for r in range(3):
        for c in range(4 - (r == 2)):
            x, y = 56 + c * S + (S / 2 if r == 2 else 0), 330 - r * S; q = (c * 3 + r * 5) % 4; ax, ay = x + (0, S, 0, S)[q], y + (0, 0, S, S)[q]
            o += f'<rect class="h" x="{x}" y="{y}" width="{S}" height="{S}"/><clipPath id="c{r}{c}"><rect x="{x}" y="{y}" width="{S}" height="{S}"/></clipPath><g clip-path="url(#c{r}{c})" class="t">' + ''.join(f'<circle cx="{ax}" cy="{ay}" r="{k}"/>' for k in (22, 38, 52, 66, 80, 96, 112)) + '</g>'
    D = 'M102 146L262 66H538L378 146M378 146L538 66V158L378 238M424 238L584 158V342L424 422M378 238H424M538 158H584'
    g = ''.join(f'<path d="M{378} {146+i*23}L538 {66+i*23}"/>' for i in (1, 2, 3)) + ''.join(f'<path d="M424 {238+i*23}L584 {158+i*23}"/>' for i in range(1, 8)) + ''.join(f'<path d="M{102+i*92} 146l160 -80"/>' for i in (1, 2))
    return f'<g class="k">{o}<path d="{D}M20 422H630"/></g><g class="t">{g}</g><path class="a" d="M424 330L584 250M56 330H424"/>'
def panel(f):
    ws = [58, 44, 66, 50, 38, 62, 54, 48, 60]; x = 70; o = ''; e = ''
    for i, w in enumerate(ws):
        o += f'<path d="M{x} 300L{x+60} 90"/>'; m = x + w / 2; e += ''.join(f'<path d="M{x+3} {338-j*9 if i%2 else 306+j*9}Q{m} {326-j*9 if i%2 else 318+j*9} {x+w-3} {338-j*9 if i%2 else 306+j*9}"/>' for j in range(3))
        for j in range(3): o += f'<path class="t" d="M{x+w*(j+1)/4:.0f} 300L{x+w*(j+1)/4+60:.0f} 90"/>'
        x += w
    return f'<g class="k"><path d="M70 300L130 90H610L550 300ZM70 300V342H550V300M550 342L610 132V90"/>{o}</g><g class="t">{e}</g><path class="a" d="M70 300H550"/><g class="d"><path d="M70 372v16M550 372v16M70 380H550"/><text x="310" y="408" text-anchor="middle">verlijmde lamellen</text></g>'
def pipes(f):
    return f'<g class="k"><path d="M40 150H196V206H40M196 140H214V216H196ZM214 150H300V140H318V216H300V206H214M318 150H420Q506 150 506 236V262M318 206H410Q450 206 450 246V262M440 262H516V280H440ZM450 280V400M506 280V400M440 400H516V418H440Z"/><path d="M229 206V300M285 206V300M219 300H295V318H219ZM229 318V430M285 318V430"/><path d="M247 150V118H267V150M257 118V84"/><circle cx="257" cy="70" r="0"/><path d="M40 140V216M22 140H40V216H22Z"/></g><path class="a" d="M207 84H307M207 74V94M307 74V94"/><g class="t"><path d="M40 164H196M318 164H420M464 280V400M243 318V430M243 216V300M318 192H410"/><path d="M560 262a46 46 0 1 0 .1 0M560 280a28 28 0 1 0 .1 0M560 292a16 16 0 1 0 .1 0"/></g>'
def cabinet(f):
    sw = ''.join(f'<rect x="{112+i*34}" y="150" width="24" height="42" rx="2"/><path d="M{124+i*34} 160v12"/>' for i in range(5)); lm = ''.join(f'<circle cx="{128+i*40}" cy="96" r="9"/>' for i in range(4))
    return f'<g class="k"><rect x="84" y="56" width="222" height="330" rx="6"/><rect x="98" y="70" width="194" height="302" rx="3"/>{lm}{sw}<path d="M276 226v36M60 386H600"/><rect x="376" y="250" width="138" height="104" rx="10"/><path d="M514 276H546V328H514M546 292H586V312H546M392 354V386M498 354V386M376 386H514M400 250V228H470V250"/></g><path class="a" d="M306 118H350V200H435V228M195 192V214"/><g class="t"><path d="M112 226H262V350H112ZM112 257H262M112 288H262M112 319H262"/>{"".join(f"<path d='M{390+i*14} 262V342'/>" for i in range(9))}</g>'
def anvil(f):
    return f'<g class="k"><path d="M150 176H470Q560 176 600 206Q520 236 432 240Q396 262 400 300H440V336H210V300H250Q258 262 222 240Q160 236 150 176ZM232 336V356H418V336M206 356H444V430H206ZM60 430H610"/><path d="M196 176V146H262V176"/></g><path class="a" d="M150 176H470"/><g class="t"><path d="M206 392H444M250 356V430M400 356V430M300 176v-10h16v10"/><path d="M330 118L470 60M322 96l26 42 44 -20 -26 -42z"/></g>'
KINDS = dict(truck=truck, tipper=tipper, low=low, van=van, lift2=lift2, carrier=carrier, bread=bread, biscuit=biscuit, shaft2=shaft2, pump=pump, disc=disc, pcb=pcb, timber=timber, panel=panel, pipes=pipes, cabinet=cabinet, anvil=anvil)
def brick(f):
    o = ''
    for r in range(9):
        y = 404 - r * 34; off = 0 if r % 2 == 0 else 37; stop = 560 - max(0, r - 4) * 74
        if off: o += f'<rect class="h" x="58" y="{y}" width="33" height="30"/>'
        for c in range(9):
            x = 58 + off + c * 74
            if x + 70 > stop: break
            o += f'<rect class="h" x="{x}" y="{y}" width="70" height="30"/>'
    lvl = '<rect class="h" x="96" y="78" width="300" height="24" rx="3"/><rect x="226" y="83" width="40" height="14" rx="7"/><circle cx="246" cy="90" r="4"/>'
    trowel = '<path class="h" d="M470 150L604 112L586 196Z"/><path d="M470 150L586 196M526 166V120M526 120l-18 -46"/><rect class="h" x="496" y="52" width="22" height="46" rx="8" transform="rotate(-22 507 75)"/>'
    return f'<g class="k">{o}<path d="M30 438H620"/>{lvl}{trowel}</g><path class="a" d="M226 90H266"/><g class="t"><path d="M96 66V116M396 66V116"/></g>'
def sacks(f):
    sk = lambda x, y: f'<path class="h" d="M{x} {y}Q{x-6} {y+40} {x+4} {y+62}H{x+124}Q{x+134} {y+40} {x+128} {y}Q{x+64} {y-12} {x} {y}Z"/><path d="M{x+18} {y+8}Q{x+64} {y+2} {x+110} {y+8}"/>'
    s = ''.join(sk(x, y) for x, y in ((64, 318), (204, 318), (344, 318), (134, 250), (274, 250), (204, 182)))
    pal = '<path d="M50 386H496V400H50ZM50 400V420H86V400M250 400V420H296V400M460 400V420H496V400"/>'
    ear = lambda x: f'<path d="M{x} 420V180"/>' + ''.join(f'<path d="M{x} {y}q-16 -10 -18 -30q16 8 18 30zM{x} {y}q16 -10 18 -30q-16 8 -18 30z"/>' for y in (210, 238, 266, 294))
    return f'<g class="k">{pal}{s}<path d="M20 420H630"/></g><g class="t">{ear(556)}{ear(598)}</g><path class="a" d="M50 386H496"/>'
def tray(f):
    t = '<rect class="h" x="70" y="88" width="510" height="316" rx="22"/><rect x="92" y="110" width="466" height="272" rx="12"/>'
    grip = lambda y: ''.join(f'<path d="M{x} {y-5}v10"/>' for x in range(300, 420, 12))
    mirror = '<circle class="h" cx="160" cy="164" r="30"/><circle cx="160" cy="164" r="21"/><path d="M190 160H214V168H190M214 158H510V170H214Z"/>'
    probe = '<path d="M214 236H510V248H214ZM214 242H150Q128 242 126 226Q126 214 138 212M510 242H530Q546 242 546 258"/>'
    tw = '<path d="M150 312L510 300V310L150 318M150 324L510 336V326L150 318"/>'
    return f'<g class="k">{t}{mirror}{probe}{tw}</g><path class="a" d="M70 404H580"/><g class="t">{grip(164)}{grip(242)}<path d="M110 438H540"/></g>'
def boxes(f):
    rack = '<path d="M80 60V440M570 60V440M80 170H570M80 290H570M80 410H570M60 440H600"/>'
    bx = lambda x, y, w, h: f'<rect class="h" x="{x}" y="{y-h}" width="{w}" height="{h}"/><path d="M{x} {y-h+18}H{x+w}M{x+w/2-14:.0f} {y-h}v18h28v-18"/>'
    b = ''.join(bx(x, y, w, h) for x, y, w, h in ((100, 170, 120, 84), (234, 170, 96, 64), (344, 170, 136, 92), (100, 290, 150, 96), (264, 290, 110, 70), (388, 290, 160, 100), (110, 410, 100, 72), (224, 410, 170, 96), (408, 410, 140, 80)))
    return f'<g class="k">{rack}{b}</g><path class="a" d="M80 410H570"/><g class="t"><path d="M80 60H570"/></g>'
KINDS.update(brick=brick, sacks=sacks, tray=tray, boxes=boxes)
