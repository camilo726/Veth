import json,re,csv
S=json.load(open("verified.json"))
FIX_EMAIL={"Fred H.":"fhamilton@bhg-inc.com"}
for r in S:
  if r["full_name"].endswith("Deshawn Jackson"): r["_email"]="deshawn.jackson@sirionlabs.com"
  if r["full_name"] in FIX_EMAIL: r["_email"]=FIX_EMAIL[r["full_name"]]
NAMES={"Eddie G.":"Eddie Garcia","Robert S.":"Robert Swartzwelder","Jason":"Jason Eckler","David O.":"David O'Neil","Brad B.":"Brad Bailey","Fred H.":"Fred Hamilton","Oscar M.":"Oscar Mederos","Shyama R.":"Shyama Rose"}
CO={"guidewire.com":("Guidewire","Insurance software (SaaS)"),"symplr.com":("symplr","Healthcare software (SaaS)"),"agilysys.com":("Agilysys","Hospitality software (SaaS)"),"fico.com":("FICO","Fintech / analytics software"),"sirion.ai":("Sirion","Contract management software (SaaS)"),
"granicus.com":("Granicus","Govtech software (SaaS)"),"skillsoft.com":("Skillsoft","Edtech (SaaS)"),"notion.com":("Notion","Productivity software (SaaS)"),"valon.com":("Valon","Mortgage fintech"),"appfire.com":("Appfire","Software (SaaS)"),
"quorumsoftware.com":("Quorum Software","Energy software (SaaS)"),"flexera.com":("Flexera","IT management software (SaaS)"),"fullsteam.com":("Fullsteam","Payments software"),"nextgen.com":("NextGen Healthcare","Healthcare software (EHR)"),
"verint.com":("Verint","Customer engagement software"),"syniti.com":("Syniti","Data management software"),"stratadecision.com":("Strata Decision Technology","Healthcare software (SaaS)"),"planview.com":("Planview","Work management software (SaaS)"),
"gusto.com":("Gusto","HR and payroll software (SaaS)"),"hyland.com":("Hyland","Content management software"),"modmed.com":("ModMed","Healthcare software (SaaS)"),"hhaexchange.com":("HHAeXchange","Healthcare software (SaaS)"),
"meridianlink.com":("MeridianLink","Fintech software (SaaS)"),"arcadia.io":("Arcadia","Healthcare data platform"),"webflow.com":("Webflow","Web platform (SaaS)"),"blackline.com":("BlackLine","Finance software (SaaS)"),"couchbase.com":("Couchbase","Database software"),
"cccis.com":("CCC Intelligent Solutions","Insurance software (SaaS)"),"fivetran.com":("Fivetran","Data software (SaaS)"),"minitab.com":("Minitab","Analytics software"),"ancestry.com":("Ancestry","Consumer tech"),"quickbase.com":("Quickbase","Low-code software (SaaS)"),
"perplexity.ai":("Perplexity","AI software"),"enverus.com":("Enverus","Energy software (SaaS)"),"bazaarvoice.com":("Bazaarvoice","E-commerce software (SaaS)"),"filevine.com":("Filevine","Legal software (SaaS)"),"beeline.com":("Beeline","Workforce software (SaaS)"),
"mastercontrol.com":("MasterControl","Life sciences software (SaaS)"),"accela.com":("Accela","Govtech software (SaaS)"),"daxko.com":("Daxko","Software (SaaS)"),"reyrey.com":("Reynolds and Reynolds","Automotive software"),"origamirisk.com":("Origami Risk","Insurance software (SaaS)"),
"ellkay.com":("ELLKAY","Healthcare data software"),"samsara.com":("Samsara","IoT software (SaaS)"),"paylocity.com":("Paylocity","HR and payroll software (SaaS)"),"acvauctions.com":("ACV Auctions","Automotive marketplace"),"cart.com":("Cart.com","E-commerce software"),
"redis.com":("Redis","Database software"),"inhabit.com":("Inhabit","Property management software (SaaS)"),"coupa.com":("Coupa","Spend management software (SaaS)"),"powerfleet.com":("Powerfleet","IoT software (SaaS)"),"digitalocean.com":("DigitalOcean","Cloud platform"),
"cvent.com":("Cvent","Event software (SaaS)"),"precisely.com":("Precisely","Data software"),"project44.com":("project44","Supply chain software (SaaS)"),"kyriba.com":("Kyriba","Treasury fintech (SaaS)"),"insightsoftware.com":("insightsoftware","Finance software (SaaS)"),
"icims.com":("iCIMS","HR software (SaaS)"),"coxautoinc.com":("Cox Automotive","Automotive software and marketplaces"),"teradata.com":("Teradata","Data and analytics software"),"marketaxess.com":("MarketAxess","Fintech (trading platform)"),
"euronetworldwide.com":("Euronet Worldwide","Payments fintech"),"ascensus.com":("Ascensus","Financial services tech"),"broadridge.com":("Broadridge","Fintech"),"icapital.com":("iCapital","Wealth fintech"),"upstart.com":("Upstart","Lending fintech"),
"gemini.com":("Gemini","Crypto fintech"),"creditonebank.com":("Credit One Bank","Consumer finance"),"crossriver.com":("Cross River Bank","Fintech banking"),"finastra.com":("Finastra","Banking software"),"betanxt.com":("BetaNXT","Wealth fintech"),
"bhgfinancial.com":("BHG Financial","Lending fintech"),"movement.com":("Movement Mortgage","Mortgage lending"),"veteransunited.com":("Veterans United Home Loans","Mortgage lending"),"synchrony.com":("Synchrony","Consumer finance"),
"functionhealth.com":("Function Health","Healthtech"),"quantum-health.com":("Quantum Health","Healthtech (navigation)"),"medimpact.com":("MedImpact","Pharmacy benefits tech"),"sharecare.com":("Sharecare","Digital health"),"whoop.com":("WHOOP","Health wearables / consumer tech"),
"noom.com":("Noom","Digital health"),"omnicell.com":("Omnicell","Healthcare technology"),"whatnot.com":("Whatnot","E-commerce marketplace"),"bloomreach.com":("Bloomreach","E-commerce software (SaaS)"),"chewy.com":("Chewy","E-commerce"),
"stockx.com":("StockX","E-commerce marketplace"),"flutter.com":("Flutter Entertainment (FanDuel)","Online gaming"),"carvana.com":("Carvana","E-commerce (automotive)"),"bandh.com":("B&H Photo Video","E-commerce / retail"),
"thehartford.com":("The Hartford","Insurance"),"pacificlife.com":("Pacific Life","Insurance"),"godaddy.com":None}
def size(n):
  n=int(n or 0)
  for lo,hi,l in [(0,1000,"501–1,000"),(1001,5000,"1,001–5,000"),(5001,10000,"5,001–10,000"),(10001,10**9,"10,000+")]:
    if n<=hi: return l
def clean_name(n):
  n=NAMES.get(n,n); n=re.sub(r'^[^\w]+\s*','',n); n=n.split(',')[0]; n=re.sub(r'\s+(CISSP|CISA|CFE|MBA|PhD|MSc).*$','',n); return n.strip()
def clean_title(t):
  t=re.sub(r'\bCiso\b','CISO',t); t=re.sub(r'\bVp\b','VP',t); t=re.sub(r'\bCio\b','CIO',t); t=t.replace('►','·').strip(' -'); return t
rows=[]
for r in S:
  d=(r.get("company") or {}).get("domain")
  if not r.get("_email") or not CO.get(d): continue
  rows.append({"Name":clean_name(r["full_name"]),"Title":clean_title(r["title"]),"Company":CO[d][0],"Company size (employees)":size((r.get("company") or {}).get("size")),
   "Industry":CO[d][1],"LinkedIn URL":r["linkedin_url"].replace("https://linkedin.com","https://www.linkedin.com"),"Verified work email":r["_email"]})
missing=[d for d in {(r.get('company') or {}).get('domain') for r in S if r.get('_email')} if d not in CO]
print("unmapped",missing)
rows.sort(key=lambda x:(x["Industry"].split()[0],x["Company"]))
json.dump(rows,open("final.json","w"),indent=1)
print(len(rows))
for x in rows: print(x["Name"],"|",x["Title"][:60],"|",x["Company"])
