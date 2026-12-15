import pandas as pd, re
d=pd.read_csv('out/flanders_ranked.csv',dtype=str)
a=pd.read_csv('out/flanders_all.csv',dtype=str)
# add the 3 firms whose KBO email is an order address, even if they failed a filter
extra=a[(a.best_tier=='A_order')&(~a.kbo.isin(d.kbo))]
d=pd.concat([extra,d],ignore_index=True)
crawl={ # site check 15 Dec 2026 via the Claude app's browser on Salah's PC (homepage + up to 3 contact/order pages)
 'www.tomoor.be':'site: sales@ shown','www.vanhelden.be':'site: verkoop@ shown','www.mdrinks.eu':'site: only named staff addresses, no role address',
 'www.flandersmilk.com':'site: info@ only','www.bevernagie.be':'site: info@ only','www.fribona.be':'site: info@ only','www.equinox.be':'site: no address shown',
 'www.vinalfood.com':'site: info@ only (brand Dell\'oro)','www.noordenzuid.be':'site: did not load','www.conway.be':'site: info@ only',
 'www.dezilvervis.be':'site: no address shown','www.lesrives.be':'site: part of Ringoot Groep (drop: group)','www.hadecoup.be':'site: redirects to Nic Belgium (drop: group)',
 'www.mokapi.be':'site: info@ only','www.lmj.be':'site: sales@lmj.be shown','www.decotra.eu':'site: no address shown (transport firm)',
 'www.divoclub.be':'site: info@ only','www.zuivelhoeve.be':'site: redirects to Eieren Peetermans (check: same owner or group)'}
d['site_check']=d.site.map(crawl).fillna('')
d['start_year']=d.start.str[-4:]
d['group_flag']=d.name.fillna('').str.contains(r'BELGIUM|BENELUX|EUROPE|\(EUROPE\)|INTERNATIONAL',case=False,regex=True).map({True:'name suggests a subsidiary: check group',False:''})
d['fte']='to check (not in KBO)'
cols=['kbo','name','cname','town','zip','province','sector','nace','nace_descr','emails','best_tier','site','est','start_year','group_flag','site_check','fte']
d=d[cols].rename(columns={'cname':'trade_name','est':'establishments','best_tier':'email_type'})
d['email_type']=d.email_type.map({'A_order':'order','B_sales':'sales','C_info':'info','D_purchase':'purchasing'})
d.insert(0,'rank',range(1,len(d)+1))
# safety: only role addresses
bad=d[~d.emails.str.split('; ').apply(lambda L: all(re.match(r'^(bestel|order|commande|orderdesk|bestelbon|verkoop|sales|vente|klantendienst|customer|service\.client|offerte|devis|aankoop|inkoop|purchas|achat|info|contact|office|kantoor|admin|administratie|secretariaat|onthaal|receptie|mail|hello|hallo|algemeen)',e) for e in L))]
print('non-role rows:',len(bad))
d.to_csv('out/leads-flanders-2026-12.csv',index=False)
print(len(d)); print(d.groupby(['sector']).size().sort_values(ascending=False).to_string()); print(d.groupby('province').size().to_string()); print(d.email_type.value_counts().to_string())
print((d.group_flag!='').sum(),'name-flagged')
