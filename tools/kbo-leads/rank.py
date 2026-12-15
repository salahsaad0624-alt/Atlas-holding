import duckdb, pandas as pd, sys
con=duckdb.connect('/home/claude/kbo/out/kbo.duckdb')
df=con.execute(r"""
WITH c AS (
 SELECT kbo, any_value(name) name, any_value(cname) cname, any_value(jform) jform, any_value(start) start, any_value(zip) zip, any_value(town) town,
  any_value(address) address, any_value(province) province, any_value(nace) nace, any_value(nace_descr) nace_descr, any_value(sector) sector,
  string_agg(DISTINCT email, '; ') emails, min(tier) best_tier, max(dom_shared) dom_shared, any_value(web) web, any_value(establishments) est,
  bool_or(rsz_employer) rsz, bool_or(in_vb_list) in_vb, any_value(split_part(email,'@',2)) dom
 FROM cand WHERE province IS NOT NULL AND sector NOT IN ('other','agent') GROUP BY kbo)
SELECT *, CASE sector WHEN 'wholesale food/drink' THEN 1 WHEN 'food/drink production' THEN 2 WHEN 'wholesale other' THEN 3 WHEN 'printing' THEN 4 WHEN 'manufacturing' THEN 5 ELSE 6 END sprio,
 TRY_CAST(strptime(start,'%d-%m-%Y') AS DATE) sdate
FROM c""").fetchdf()
df['site']=[(w if isinstance(w,str) and w else 'www.'+d) for w,d in zip(df.web,df.dom)]
df['site']=df.site.str.replace(r'^https?://','',regex=True).str.rstrip('/')
df['sdate']=pd.to_datetime(df.sdate)
ok=df[(df.rsz)&(df.dom_shared<=2)&(~df.in_vb)&(df.est.between(1,4))&(df.jform.str.contains('Naamloze|Besloten|Coöperatieve|Commanditaire|firma',regex=True,na=False))&(df.sdate<='2021-12-31')]
ok=ok.sort_values(['best_tier','sprio','sdate']).reset_index(drop=True)
print(len(df), len(ok)); print(ok.groupby(['sprio','sector']).size().to_string())
ok.to_csv('out/flanders_ranked.csv',index=False); df.to_csv('out/flanders_all.csv',index=False)
print(ok[['kbo','name','town','sector','emails','site','est']].head(8).to_string())
