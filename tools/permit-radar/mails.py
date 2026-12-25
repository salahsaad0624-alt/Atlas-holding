"""Emails from radar-<trade>.json (made by radar.py) in out/. Usage: python3 mails.py"""
import json, math, datetime, re, pathlib
MND='januari februari maart april mei juni juli augustus september oktober november december'.split()
SKIP=set()  # slugs to leave out
out=[]
def en(w):
    p=[x.replace('afbraak gebouw','afbraak').replace('nieuwbouw/aanleg','nieuwbouw of aanleg') for x in w.split(' + ')]
    if len(p)==2 and p[0]=='nieuwbouw of aanleg': return p[0]+', met '+p[1]
    return p[0] if len(p)==1 else ', '.join(p[:-1])+' en '+p[-1]
for t in ('afbraak','grondwerken'):
    for r in json.load(open(f'out/radar-{t}.json',encoding='utf-8')):
        if r['slug'] in SKIP: continue
        SNAP,a0,a1=(datetime.date.fromisoformat(r[k]) for k in ('snap','since','end')); per=f"Tussen {a0.day} {MND[a0.month-1]} en {a1.day} {MND[a1.month-1]}"
        best=max(r['five'],key=lambda x:1.1*min(math.log10(max(x['m2'],1)),4.6)-x['km']/9-(SNAP-datetime.date.fromisoformat(x['d'])).days/16)
        d=datetime.date.fromisoformat(best['d']); m=re.match(r'(.*?),\s*\d{4}\s+(.*)$',best['adr']); street,town=m.group(1),m.group(2); st=re.sub(r'\s+\d.*$','',street)
        n=r['new']
        zin=f"{n} aanvragen met afbraak in voor projecten" if t=='afbraak' else f"{n} aanvragen in met nieuwbouw, aanleg, afbraak of grondwerken, voor projecten"
        subj=f"Vergunningsaanvraag met {'afbraak' if t=='afbraak' else 'grondwerken'} in {town} ({st})"
        body=f"""Goedendag,

{best['who']} vroeg op {d.day} {MND[d.month-1]} een omgevingsvergunning aan voor {en(best['werk'])}. Het gaat om een terrein bij {street} in {town}.

{per} dienden bedrijven en organisaties {zin} binnen 30 km van {r['town']}. Hieronder ziet u ze op de kaart, met vijf recente voorbeelden erbij.

[kaart]

Wilt u ze allemaal? Antwoord "ja" en u krijgt de volledige lijst, met firma, adres en soort werk. Bevalt ze, dan betaalt u 149 euro, eenmalig, en krijgt u drie maanden lang elke maandag de nieuwe aanvragen. Het stopt vanzelf. Bevalt ze niet, dan betaalt u niets.

Vriendelijke groeten,
Salah Saad
Student in Leuven, ik maak deze lijsten met hulp van AI
atlasholding.hq@gmail.com

Bron: open data van het Omgevingsloket (Departement Omgeving, Vlaanderen).
Liever geen mails van mij? Antwoord "stop" en ik mail u niet meer."""
        out.append(dict(slug=r['slug'],name=r['name'],kbo=r['kbo'],town=r['town'],to=r['to'],trade=t,subject=subj,body=body,image=f"radar-{r['slug']}.jpg",new=n,granted=r['granted'],five=r['five']))
json.dump(out,open('out/radar-01.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(out),'mails; words of first:',len(out[0]['body'].split()))
for o in out[:3]+out[10:12]: print('\n=====',o['to'],'|',o['subject'],'\n'+o['body'][:620])
print('\nSUBJECTS'); [print(o['to'],'|',o['subject']) for o in out]
