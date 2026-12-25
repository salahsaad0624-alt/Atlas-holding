// Fetches the permits without a browser or PC (Node 20 or newer, no packages). Same data as fetch.js.
// node fetch.mjs --since 2026-10-01 --granted 2026-11-01 --out data [--max-geo 50]
// Writes meta.json and permits.tsv for build.py. Official open data, no login. Prints counts only.
import { writeFileSync, mkdirSync } from 'node:fs';
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d };
const day = n => new Date(Date.now() - n * 864e5).toISOString().slice(0, 10);
const since = arg('since', day(90)), granted = arg('granted', day(56)), out = arg('out', 'data'), maxGeo = +arg('max-geo', 1e9);
for (const d of [since, granted]) if (!/^\d{4}-\d\d-\d\d$/.test(d)) throw new Error('date must be YYYY-MM-DD: ' + d);
const M = 'https://www.mercator.vlaanderen.be/raadpleegdienstenmercatorpubliek/ogc/features/v1/collections/lu:lu_omv_gd_v2/items';
const G = 'https://geo.api.vlaanderen.be/geolocation/v4/Location';
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function json(u) { let e; for (let k = 0; k < 3; k++) { try { const r = await fetch(u, { signal: AbortSignal.timeout(60000) }); if (r.ok) return await r.json(); e = new Error('HTTP ' + r.status); if (r.status < 500 && r.status !== 429) break } catch (x) { e = x } await sleep(1000 * (k + 1)) } throw e }
async function all(f) { const o = []; for (let s = 0; s < 60000; s += 1000) { const j = await json(M + '?' + new URLSearchParams({ f: 'application/geo+json', limit: 1000, startIndex: s, 'filter-lang': 'cql2-text', filter: f })); o.push(...j.features); if (j.features.length < 1000) break } return o }
const pts = (g, f) => { const w = c => typeof c[0] === 'number' ? f(c) : c.forEach(w); if (g?.coordinates) w(g.coordinates) };
const centre = g => { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; pts(g, ([x, y]) => { a = Math.min(a, x); b = Math.min(b, y); c = Math.max(c, x); d = Math.max(d, y) }); return [(a + c) / 2, (b + d) / 2] };
const area = g => { let s = 0; const w = c => { if (typeof c?.[0]?.[0] === 'number') { let a = 0; for (let i = 0; i < c.length - 1; i++) a += c[i][0] * c[i + 1][1] - c[i + 1][0] * c[i][1]; s += Math.abs(a / 2) } else if (Array.isArray(c?.[0])) c.forEach(w) }; w(g?.coordinates); return s * 111320 ** 2 * Math.cos(51 * Math.PI / 180) };
const org = "AND NOT (aanvrager LIKE 'Natuurlijk%')", t0 = Date.now();
const a = await all(`datum_indiening >= '${since}' ${org}`), b = await all(`huidige_toestand = 'Vergunning' AND datum_huidige_toestand >= '${granted}' ${org}`);
const m = new Map();
for (const f of [...a, ...b]) {
  const p = f.properties, c = centre(f.geometry), q = area(f.geometry), acts = (p.handeling_omschrijving || '').split(';').map(x => x.trim()).filter(Boolean);
  let o = m.get(p.projectnummer);
  if (!o) m.set(p.projectnummer, o = { nr: p.projectnummer, d: p.datum_indiening || '', st: p.huidige_toestand || '', sd: p.datum_huidige_toestand || '', auth: p.vvo_huidige_toestand, who: (p.aanvrager || '').replace(/;?\s*Natuurlijk perso\(o\)n\(en\)/g, '').trim(), acts: new Set(), c, area: q, adr: '' });
  acts.forEach(x => o.acts.add(x)); if (q > o.area) { o.area = q; o.c = c }
}
const pr = [...m.values()]; let i = 0, ok = 0; const n = Math.min(pr.length, maxGeo);
await Promise.all(Array.from({ length: 8 }, async () => { while (i < n) { const x = pr[i++]; try { const j = await json(`${G}?latlon=${x.c[1].toFixed(6)},${x.c[0].toFixed(6)}&c=1`); x.adr = j.LocationResult?.[0]?.FormattedAddress || ''; if (x.adr) ok++ } catch { } } }));
const AL = [...new Set(pr.flatMap(x => [...x.acts]))], STL = [...new Set(pr.map(x => x.st))];
const row = x => [x.nr, x.d.slice(2, 10), STL.indexOf(x.st), x.sd.slice(2, 10), x.auth, x.who, [...x.acts].map(y => AL.indexOf(y)).join(','), x.c[0].toFixed(4), x.c[1].toFixed(4), Math.round(x.area), x.adr].map(v => String(v ?? '').replace(/[\t\r\n"\\]/g, ' ')).join('\t');
mkdirSync(out, { recursive: true });
writeFileSync(out + '/permits.tsv', pr.map(row).join('\n')); writeFileSync(out + '/meta.json', JSON.stringify({ AL, STL, since, granted, made: new Date().toISOString() }));
console.log(JSON.stringify({ since, granted, rowsRequested: a.length, rowsGranted: b.length, projects: pr.length, newest: pr.reduce((z, x) => x.d > z ? x.d : z, ''), addressesAsked: n, addressesFound: ok, seconds: Math.round((Date.now() - t0) / 1000) }));
