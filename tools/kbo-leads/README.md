# KBO lead filter

Builds the Flanders lead list from a KBO Open Data full zip (FOD Economie). Output stays out of this repo (the repo is public): the best rows go to the Claude Project doc `claude/leads-flanders-<date>.md`, the full CSV to Salah's PC (`C:\Users\Gamer\Atlas-holding\leads\`).

Run (paths as used on 15 Dec 2026; adjust):
1. Unzip enterprise, establishment, denomination, address, contact, activity, code csv files into `raw/`.
2. `python3 -I build.py raw out` loads them into DuckDB (about 10 s).
3. Put the KBO numbers already used (from `log.csv` and `screened.csv`) in `out/done.txt`, then `python3 -I cands.py out <repo>`.
4. `python3 -I rank.py`, then `python3 -I final.py`.

Filters: active legal person (NV, BV, CV, CommV, VOF), registered office in Flanders, main NACE in wholesale (not agents), food/drink production, printing, manufacturing or road freight, RSZ employer activity, 1 to 4 establishment units, started 2021 or earlier, a role address on the firm's own domain (consumer mail domains dropped, domain shared by at most 2 firms). KBO has no size: FTE and group membership are checked per firm.
