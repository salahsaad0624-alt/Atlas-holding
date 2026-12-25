// Step 1. Run in a browser tab on https://geo.api.vlaanderen.be/geolocation/v4/Location?latlon=50.8,4.4&c=1
// (both open APIs allow it from there). Official open data, no login. Took about 5 minutes for 4,156 projects on 25 Dec 2026.
// Only requests by organisations: private people appear in the data as "Natuurlijk perso(o)n(en)" and are left out here.
const SINCE = '2026-10-01', GRANTED_SINCE = '2026-11-01'; // change both; the other scripts take RADAR_SINCE and RADAR_DATE (day of fetching) from the environment
const M = 'https://www.mercator.vlaanderen.be/raadpleegdienstenmercatorpubliek/ogc/features/v1/collections/lu:';
const getAll = async (coll, f, max = 60000) => { const out = []; let s = 0; while (s < max) { const u = M + coll + '/items?f=application%2Fgeo%2Bjson&limit=1000&startIndex=' + s + '&filter-lang=cql2-text&filter=' + encodeURIComponent(f); const j = await (await fetch(u)).json(); out.push(...j.features); if (j.features.length < 1000) break; s += 1000 } return out };
const cen = g => { let a = [1e9, 1e9, -1e9, -1e9]; const w = c => { if (typeof c[0] === 'number') { a[0] = Math.min(a[0], c[0]); a[1] = Math.min(a[1], c[1]); a[2] = Math.max(a[2], c[0]); a[3] = Math.max(a[3], c[1]) } else c.forEach(w) }; if (g && g.coordinates) w(g.coordinates); return [(a[0] + a[2]) / 2, (a[1] + a[3]) / 2] };
const ar = g => { let s = 0; const ring = c => { let a = 0; for (let i = 0; i < c.length - 1; i++) a += c[i][0] * c[i + 1][1] - c[i + 1][0] * c[i][1]; return Math.abs(a / 2) }; const w = c => { if (typeof c[0][0] === 'number') s += ring(c); else c.forEach(w) }; try { w(g.coordinates) } catch (e) { } return s * 111320 * 111320 * Math.cos(51 * Math.PI / 180) };
window.job = (async () => {
  const a = await getAll('lu_omv_gd_v2', `datum_indiening >= '${SINCE}' AND NOT (aanvrager LIKE 'Natuurlijk%')`);
  const b = await getAll('lu_omv_gd_v2', `huidige_toestand = 'Vergunning' AND datum_huidige_toestand >= '${GRANTED_SINCE}' AND NOT (aanvrager LIKE 'Natuurlijk%')`);
  const m = new Map();
  for (const f of [...a, ...b]) { const p = f.properties, k = p.projectnummer, c = cen(f.geometry), q = ar(f.geometry), o = m.get(k); const acts = (p.handeling_omschrijving || '').split(';').map(x => x.trim()).filter(Boolean); if (o) { acts.forEach(x => o.acts.add(x)); if (q > o.area) { o.area = q; o.c = c } } else m.set(k, { nr: k, d: p.datum_indiening, st: p.huidige_toestand, sd: p.datum_huidige_toestand, auth: p.vvo_huidige_toestand, who: (p.aanvrager || '').replace(/;?\s*Natuurlijk perso\(o\)n\(en\)/g, '').trim(), acts: new Set(acts), c, area: q, adr: '' }) }
  window.pr = [...m.values()]; window.done = 0; let i = 0;
  await Promise.all([...Array(8)].map(async () => { while (i < pr.length) { const x = pr[i++]; for (let k = 0; k < 3; k++) { try { const j = await (await fetch('https://geo.api.vlaanderen.be/geolocation/v4/Location?latlon=' + x.c[1].toFixed(6) + ',' + x.c[0].toFixed(6) + '&c=1')).json(); x.adr = j.LocationResult && j.LocationResult[0] ? j.LocationResult[0].FormattedAddress : ''; break } catch (e) { await new Promise(r => setTimeout(r, 500)) } } window.done++ } }));
})();
// Step 2, when done === pr.length: read META first, then S in slices of 200,000 characters (longer answers get cut by the desktop link).
// window.AL=[...new Set(pr.flatMap(x=>[...x.acts]))]; window.STL=[...new Set(pr.map(x=>x.st))];
// window.S=pr.map(x=>[x.nr,x.d.slice(2),STL.indexOf(x.st),(x.sd||'').slice(2),x.auth,x.who,[...x.acts].map(a=>AL.indexOf(a)).join(','),x.c[0].toFixed(4),x.c[1].toFixed(4),Math.round(x.area),x.adr].map(v=>String(v==null?'':v).replace(/[\t\n"\\]/g,' ')).join('\t')).join('\n');
// JSON.stringify({AL,STL,len:S.length})   then   S.slice(0,200000)   S.slice(200000,400000)   ...
