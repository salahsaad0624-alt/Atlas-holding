"""Step 3. Load the company register and the permits into one DuckDB file.
Usage: python3 -I build.py KBO_RAW_DIR zipcode-belgium.json meta.json permits.tsv OUT.duckdb
KBO_RAW_DIR: unzipped KBO Open Data full file. zipcode-belgium.json: github.com/jief/zipcode-belgium. permits.tsv: the slices of S glued together."""
import sys, json, re, duckdb
raw, zips, meta, tsv, db = sys.argv[1:6]
con = duckdb.connect(db); con.execute("PRAGMA threads=2"); q = con.execute
R = lambda f: f"read_csv('{raw}/{f}',all_varchar=true,header=true)"
ROLE = "(info|contact|sales|office|hello|hallo|admin|administratie|bestel|bestelling|bestellingen|order|orders|verkoop|receptie|onthaal|mail|welkom|secretariaat|boekhouding|support|service|post|team|shop|winkel|zaak|kantoor|algemeen|bureau|studio|planning|transport|aankoop|factuur|facturen|invoice|marketing|hr|jobs)"
q(f"CREATE OR REPLACE TEMP TABLE ent AS SELECT EnterpriseNumber kbo, TypeOfEnterprise te, JuridicalForm jf, JuridicalSituation js, strptime(StartDate,'%d-%m-%Y')::DATE start FROM {R('enterprise.csv')} WHERE Status='AC'")
q(f"CREATE OR REPLACE TEMP TABLE est AS SELECT EstablishmentNumber estno, EnterpriseNumber kbo FROM {R('establishment.csv')}")
q(f"CREATE OR REPLACE TEMP TABLE ct AS SELECT c.ContactType tp, lower(trim(c.Value)) v, CASE WHEN c.EntityContact='EST' THEN e.kbo ELSE c.EntityNumber END kbo FROM {R('contact.csv')} c LEFT JOIN est e ON c.EntityContact='EST' AND e.estno=c.EntityNumber")
q(f"CREATE OR REPLACE TEMP TABLE reg AS SELECT EntityNumber kbo, any_value(Zipcode) zip, any_value(MunicipalityNL) town, any_value(StreetNL) street, any_value(HouseNumber) nr FROM {R('address.csv')} WHERE TypeOfAddress='REGO' AND (CountryNL IS NULL OR CountryNL='') GROUP BY 1")
q(f"CREATE OR REPLACE TEMP TABLE m AS SELECT EntityNumber kbo, min(NaceCode) FILTER (NaceVersion='2025' AND ActivityGroup='001' AND Classification='MAIN') vat, min(NaceCode) FILTER (NaceVersion='2025' AND ActivityGroup='006' AND Classification='MAIN') rsz, bool_or(ActivityGroup='006') emp FROM {R('activity.csv')} WHERE NaceVersion='2025' OR ActivityGroup='006' GROUP BY 1")
q(f"CREATE OR REPLACE TEMP TABLE em AS SELECT kbo, min(v) FILTER (regexp_matches(v,'^{ROLE}[0-9]*@')) role_mail FROM ct WHERE tp='EMAIL' AND v LIKE '%@%.%' GROUP BY 1")
q("CREATE OR REPLACE TEMP TABLE web AS SELECT kbo, min(v) site FROM ct WHERE tp='WEB' GROUP BY 1"); q("CREATE OR REPLACE TEMP TABLE tel AS SELECT kbo, min(v) tel FROM ct WHERE tp='TEL' GROUP BY 1")
q(f"CREATE OR REPLACE TEMP TABLE nm AS SELECT EntityNumber kbo, coalesce(min(Denomination) FILTER (TypeOfDenomination='003' AND Language='2'),min(Denomination) FILTER (TypeOfDenomination='003'),min(Denomination) FILTER (TypeOfDenomination='001' AND Language='2'),min(Denomination) FILTER (TypeOfDenomination='001')) name FROM {R('denomination.csv')} GROUP BY 1")
q("""CREATE OR REPLACE TABLE x AS SELECT e.kbo,e.te,e.jf,e.js,e.start,r.zip,r.town,r.street,r.nr,m.vat,m.rsz,coalesce(m.emp,false) emp,em.role_mail,web.site,tel.tel,nm.name,
 CASE WHEN try_cast(r.zip AS INT) BETWEEN 1000 AND 1299 THEN 'BRU' WHEN try_cast(r.zip AS INT) BETWEEN 1500 AND 1999 OR try_cast(r.zip AS INT) BETWEEN 3000 AND 3499 THEN 'VBR' WHEN try_cast(r.zip AS INT) BETWEEN 2000 AND 2999 THEN 'ANT' WHEN try_cast(r.zip AS INT) BETWEEN 3500 AND 3999 THEN 'LIM' WHEN try_cast(r.zip AS INT) BETWEEN 8000 AND 8999 THEN 'WVL' WHEN try_cast(r.zip AS INT) BETWEEN 9000 AND 9999 THEN 'OVL' WHEN r.zip IS NULL THEN '?' ELSE 'WAL' END prov
 FROM ent e LEFT JOIN reg r USING(kbo) LEFT JOIN m USING(kbo) LEFT JOIN em USING(kbo) LEFT JOIN web USING(kbo) LEFT JOIN tel USING(kbo) LEFT JOIN nm USING(kbo)""")
seen = {}; [seen.setdefault(str(r['zip']), (float(r['lng']), float(r['lat']))) for r in json.load(open(zips))]
q("CREATE OR REPLACE TABLE zp(zip VARCHAR,lon DOUBLE,lat DOUBLE)"); con.executemany("INSERT INTO zp VALUES (?,?,?)", [(k, a, b) for k, (a, b) in seen.items()])
mt = json.load(open(meta)); AL, ST = mt['AL'], mt['STL']; out = []
for l in open(tsv, encoding='utf-8').read().split('\n'):
    r = l.split('\t')
    if len(r) != 11: print('skipped line', l[:80]); continue
    o = re.findall(r'([^;()]+?(?:\([^)0-9]*\))?[^;()]*?)\s*\((\d{10})\)', r[5])
    if o: out.append((r[0], '20' + r[1], ST[int(r[2])], '20' + r[3] if r[3] else None, [k[:4] + '.' + k[4:7] + '.' + k[7:] for n, k in o], [n.strip() for n, k in o], [AL[int(i)] for i in r[6].split(',') if i], float(r[7]), float(r[8]), int(r[9]), r[10]))
q("CREATE OR REPLACE TABLE pj(nr VARCHAR,d DATE,st VARCHAR,sd DATE,kbos VARCHAR[],names VARCHAR[],acts VARCHAR[],lon DOUBLE,lat DOUBLE,area BIGINT,adr VARCHAR)"); con.executemany("INSERT INTO pj VALUES (?,?,?,?,?,?,?,?,?,?,?)", out)
# Public bodies, churches, social housing (68202) and utilities have to tender: a project with any of them as applicant is marked 'publiek' and left out.
PUBJF = "('114','115','116','117','124','151','160','301','310','320','325','330','340','350','400','401','411','412','413','414','415','416','417','418','419','420','421','422')"
PUB = "fluvius|aquafin|farys|watergroep|elia |elia$|infrabel|tuc rail|de lijn|waterweg|pidpa|water-link|proximus|telenet|wyre|gemeente|stad |ocmw|provincie|agentschap|vlaamse overheid|werkvennootschap|regie der gebouwen|haven van|sociale huisvesting|woonmaatschappij|interleuven|igemo|intercommunale|kerkfabriek|spoorwegen|nmbs|universiteit|hogeschool|scholengroep"
q(f"""CREATE OR REPLACE TABLE pr AS WITH u AS (SELECT nr, unnest(kbos) kbo, unnest(range(len(kbos))) i FROM pj),
 j AS (SELECT u.nr,u.i,x.* EXCLUDE (nr), substr(coalesce(x.vat,x.rsz,''),1,2) IN ('35','36','37','84') OR '68202' IN (coalesce(x.vat,''),coalesce(x.rsz,'')) OR x.jf IN {PUBJF} OR regexp_matches(lower(coalesce(x.name,'')),'{PUB}') pub FROM u JOIN x USING(kbo)),
 pa AS (SELECT * FROM (SELECT *, row_number() OVER (PARTITION BY nr ORDER BY (CASE WHEN tel IS NOT NULL OR role_mail IS NOT NULL THEN 0 ELSE 1 END), i) rn, bool_or(pub) OVER (PARTITION BY nr) anypub FROM j) WHERE rn=1)
 SELECT pj.*, pa.kbo akbo, pa.name aname, pa.vat avat, pa.tel atel, pa.role_mail amail, pa.site asite,
 CASE WHEN pa.anypub THEN 'publiek' WHEN substr(coalesce(pa.vat,''),1,2) IN ('41','68') OR substr(coalesce(pa.vat,''),1,3) IN ('642','701') THEN 'vastgoed/holding'
 WHEN substr(coalesce(pa.vat,''),1,2) IN ('42','43') THEN 'bouwbedrijf' WHEN substr(coalesce(pa.vat,''),1,2)='71' THEN 'studiebureau' ELSE 'eigen pand' END atype FROM pj JOIN pa USING(nr)""")
print('firms', q("select count(*) from x").fetchone(), 'permits', q("select count(*),min(d),max(d) from pj").fetchone(), q("select atype,count(*) from pr group by 1 order by 2 desc").fetchall())
