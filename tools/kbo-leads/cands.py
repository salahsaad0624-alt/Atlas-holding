import duckdb, sys
out, repo = sys.argv[1], sys.argv[2]
con = duckdb.connect(f"{out}/kbo.duckdb")
con.execute(f"CREATE OR REPLACE TABLE done AS SELECT kbo FROM read_csv('{out}/done.txt', all_varchar=true)")
con.execute(f"""CREATE OR REPLACE TABLE vb AS SELECT DISTINCT KBO kbo FROM read_csv('{repo}/data/leads-all.csv', all_varchar=true)""")
con.execute(r"""
CREATE OR REPLACE TABLE em AS
SELECT kbo, v email, split_part(v,'@',1) loc, split_part(v,'@',2) dom,
 CASE WHEN regexp_matches(split_part(v,'@',1), '^(bestel|order|commande|orderdesk|bestelbon)') THEN 'A_order'
      WHEN regexp_matches(split_part(v,'@',1), '^(verkoop|sales|vente|klantendienst|customerservice|customer\.service|customer-service|service\.client|offerte|devis)') THEN 'B_sales'
      WHEN regexp_matches(split_part(v,'@',1), '^(aankoop|inkoop|purchas|achat)') THEN 'D_purchase'
      WHEN regexp_matches(split_part(v,'@',1), '^(info|contact|office|kantoor|admin|administratie|secretariaat|onthaal|receptie|mail|hello|hallo|algemeen)([a-z]{0,3})$') THEN 'C_info'
      ELSE 'X_other' END tier
FROM ct WHERE ContactType='EMAIL' AND v LIKE '%@%.%'
""")
con.execute(r"""
CREATE OR REPLACE TABLE em2 AS SELECT * FROM em
WHERE tier<>'X_other' AND NOT regexp_matches(dom, '(gmail|hotmail|outlook|live|telenet|skynet|yahoo|proximus|icloud|msn|scarlet|pandora|me\.com|belgacom|base\.be|mail\.be|edpnet|online\.be|kpnmail|ziggo|orange|gmx|aol|voo|mac\.com)')
""")
con.execute("CREATE OR REPLACE TABLE domcount AS SELECT dom, count(DISTINCT kbo) n FROM em GROUP BY dom")
con.execute("""
CREATE OR REPLACE TABLE mainnace AS
SELECT kbo, nace, ver FROM (
  SELECT kbo, nace, ver, row_number() OVER (PARTITION BY kbo ORDER BY ver DESC, CASE grp WHEN '001' THEN 0 WHEN '006' THEN 1 ELSE 2 END, nace) r
  FROM act WHERE cls='MAIN') WHERE r=1""")
con.execute("CREATE OR REPLACE TABLE rsz AS SELECT DISTINCT kbo FROM act WHERE grp='006'")
con.execute("CREATE OR REPLACE TABLE estn AS SELECT kbo, count(*) n FROM est GROUP BY kbo")
con.execute("""
CREATE OR REPLACE TABLE nm AS SELECT kbo,
  first(CASE WHEN t='001' THEN name END ORDER BY CASE lang WHEN '2' THEN 0 WHEN '0' THEN 1 ELSE 2 END) FILTER (WHERE t='001') name,
  first(name ORDER BY CASE lang WHEN '2' THEN 0 ELSE 1 END) FILTER (WHERE t='003') cname
FROM den GROUP BY kbo""")
con.execute("CREATE OR REPLACE TABLE web AS SELECT kbo, first(v) web FROM ct WHERE ContactType='WEB' GROUP BY kbo")
con.execute(r"""
CREATE OR REPLACE TABLE cand AS
SELECT e.kbo, nm.name, nm.cname, jf.descr jform, e.start, a.zip, a.town, a.street||' '||coalesce(a.nr,'')||CASE WHEN coalesce(a.box,'')<>'' THEN ' bus '||a.box ELSE '' END address,
 CASE WHEN TRY_CAST(a.zip AS INT) BETWEEN 1500 AND 1999 OR TRY_CAST(a.zip AS INT) BETWEEN 3000 AND 3499 THEN 'Vlaams-Brabant'
      WHEN TRY_CAST(a.zip AS INT) BETWEEN 2000 AND 2999 THEN 'Antwerpen'
      WHEN TRY_CAST(a.zip AS INT) BETWEEN 3500 AND 3999 THEN 'Limburg'
      WHEN TRY_CAST(a.zip AS INT) BETWEEN 8000 AND 8999 THEN 'West-Vlaanderen'
      WHEN TRY_CAST(a.zip AS INT) BETWEEN 9000 AND 9999 THEN 'Oost-Vlaanderen' END province,
 m.nace, nc.descr nace_descr,
 CASE WHEN m.nace LIKE '461%' THEN 'agent'
      WHEN m.nace LIKE '463%' THEN 'wholesale food/drink'
      WHEN m.nace LIKE '46%' THEN 'wholesale other'
      WHEN m.nace LIKE '10%' OR m.nace LIKE '11%' THEN 'food/drink production'
      WHEN m.nace LIKE '18%' THEN 'printing'
      WHEN substr(m.nace,1,2) BETWEEN '13' AND '33' THEN 'manufacturing'
      WHEN m.nace LIKE '4941%' THEN 'road freight'
      ELSE 'other' END sector,
 em2.email, em2.tier, dc.n dom_shared, w.web, coalesce(es.n,0) establishments,
 (r.kbo IS NOT NULL) rsz_employer, (vb.kbo IS NOT NULL) in_vb_list
FROM ent e
JOIN em2 ON em2.kbo=e.kbo
JOIN addr a ON a.kbo=e.kbo
LEFT JOIN mainnace m ON m.kbo=e.kbo
LEFT JOIN codes nc ON nc.cat='Nace'||m.ver AND nc.code=m.nace
LEFT JOIN codes jf ON jf.cat='JuridicalForm' AND jf.code=e.jf
LEFT JOIN nm ON nm.kbo=e.kbo
LEFT JOIN web w ON w.kbo=e.kbo
LEFT JOIN estn es ON es.kbo=e.kbo
LEFT JOIN rsz r ON r.kbo=e.kbo
LEFT JOIN vb ON vb.kbo=e.kbo
LEFT JOIN domcount dc ON dc.dom=em2.dom
WHERE e.kbo NOT IN (SELECT kbo FROM done)
""")
print(con.execute("SELECT count(*), count(DISTINCT kbo) FROM cand").fetchall())
print(con.execute("""SELECT tier, sector, count(DISTINCT kbo) n FROM cand WHERE province IS NOT NULL AND sector NOT IN ('other','agent')
  GROUP BY ALL ORDER BY tier, n DESC""").fetchdf().to_string())
print(con.execute("""SELECT tier, count(DISTINCT kbo) all_n, count(DISTINCT kbo) FILTER (WHERE rsz_employer) employer,
  count(DISTINCT kbo) FILTER (WHERE rsz_employer AND dom_shared<=2) emp_owndomain
  FROM cand WHERE province IS NOT NULL AND sector NOT IN ('other','agent') GROUP BY ALL ORDER BY 1""").fetchdf().to_string())
