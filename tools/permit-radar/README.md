# Permit radar

Shows a building firm which companies near it asked for a building permit, and what for. Everything comes from official open data.

| Step | File | What it does |
|---|---|---|
| 1, 2 | `fetch.js` | In a browser tab on Salah's PC: all requests by organisations plus recently granted permits, with the nearest address |
| 1, 2 | `fetch.mjs` | The same without a browser. Tested on replayed data (4,153 of 4,156 records identical, the rest differ in a space or a rounded point). Not yet run live: Claude's workspace may not open the two sites until Salah allows them (below) |
| 3 | `build.py` | Joins them with the company register (KBO Open Data) in one DuckDB file, about 20 seconds |
| 4 | `radar.py` | One picture per firm (map and five projects) and `radar-<trade>.json` |
| 5 | `mails.py` | The emails (reads the json files) |
| 6 | `lijst.py` | The Excel list for a firm that said yes |

Fonts for step 4: `npm i @fontsource/ibm-plex-sans @fontsource/ibm-plex-sans-condensed`, then pass `node_modules/@fontsource`.

**Sources and licences**
- Omgevingsloket, layer "Stedenbouwkundige projecten - V2" of the Departement Omgeving: free reuse, also commercial, name the source. Updated daily (newest request on 25 Dec 2026: 24 Dec).
- Addresses: geolocation service of Digitaal Vlaanderen.
- KBO Open Data (FOD Economie): reuse allowed, but never personal data for direct marketing. So: legal persons only, role addresses only, never a person's name.
- Requests by private people show only "Natuurlijk perso(o)n(en)" in the source and are left out at step 1. Public bodies, social housing, church councils, universities and utilities are marked 'publiek' in `build.py` and left out, because they have to tender. Associations without legal personality (form 721), whose names are often people's names, are left out in `radar.py`.

**What the data does not say:** whether a contractor is already chosen, the exact house number (we show the nearest one), the size of the building (the zone on the plan is given). Flanders only. The official project page needs an eID login: never open it with an agent.

**Output never goes into this repo while it is public.** It goes to the Claude Project or to Salah's PC.

**To run it without the PC:** Salah allows two official addresses in his Claude settings (claude.ai in a browser, Settings, Capabilities, allowed domains): `www.mercator.vlaanderen.be` and `geo.api.vlaanderen.be`. Then a session can run `fetch.mjs` itself. Whether the scheduled runs follow the same setting has to be tested once. Do not look for another way around the block.
