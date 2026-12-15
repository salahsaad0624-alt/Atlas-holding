import duckdb, sys, time
raw, out = sys.argv[1], sys.argv[2]
t=time.time()
con = duckdb.connect(f"{out}/kbo.duckdb")
con.execute("PRAGMA threads=2")
def q(s): con.execute(s); print(round(time.time()-t), s.split('AS')[0][:60].strip(), flush=True)
R=lambda f: f"read_csv('{raw}/{f}', all_varchar=true, header=true)"
q(f"""CREATE OR REPLACE TABLE ent AS SELECT EnterpriseNumber kbo, JuridicalForm jf, StartDate start FROM {R('enterprise.csv')}
      WHERE Status='AC' AND TypeOfEnterprise='2' AND JuridicalForm IN ('014','015','610','612','706','011','012','013','016','008')""")
q(f"""CREATE OR REPLACE TABLE est AS SELECT EstablishmentNumber estno, EnterpriseNumber kbo FROM {R('establishment.csv')}""")
q(f"""CREATE OR REPLACE TABLE ct AS SELECT c.EntityNumber, c.EntityContact, c.ContactType, lower(trim(c.Value)) v,
      CASE WHEN c.EntityContact='EST' THEN e.kbo ELSE c.EntityNumber END kbo
      FROM {R('contact.csv')} c LEFT JOIN est e ON c.EntityContact='EST' AND e.estno=c.EntityNumber""")
q(f"""CREATE OR REPLACE TABLE addr AS SELECT EntityNumber kbo, Zipcode zip, MunicipalityNL town, StreetNL street, HouseNumber nr, Box box
      FROM {R('address.csv')} WHERE TypeOfAddress='REGO' AND (CountryNL IS NULL OR CountryNL='')""")
q(f"""CREATE OR REPLACE TABLE act AS SELECT EntityNumber kbo, ActivityGroup grp, NaceVersion ver, NaceCode nace, Classification cls
      FROM {R('activity.csv')} WHERE EntityNumber LIKE '0%' AND (Classification='MAIN' OR ActivityGroup='006')""")
q(f"""CREATE OR REPLACE TABLE den AS SELECT EntityNumber kbo, Language lang, TypeOfDenomination t, Denomination name
      FROM {R('denomination.csv')} WHERE TypeOfDenomination IN ('001','003') AND EntityNumber LIKE '0%'""")
q(f"""CREATE OR REPLACE TABLE codes AS SELECT Category cat, Code code, Description descr FROM {R('code.csv')} WHERE Language='NL'""")
print('done', round(time.time()-t))
