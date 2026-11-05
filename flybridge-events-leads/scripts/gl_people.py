import json, sys, time
sys.path.insert(0,'.')
from gl import post
D=json.load(open("domains.json"))
cols=["first_name","last_name","current_title","company_name","company_domain","work_email","email_status","linkedin_url","contact_state","contact_country","seniority_level","linkedin_employee_count_exact"]
out=[]
for co,doms in D.items():
    for tier,f in [("1-events",{"job_titles":["Event","Events","Trade Show","Tradeshow","Field Marketing","Experiential","Conference","Sponsorship"]}),
                   ("2-marketing",{"job_titles":["Marketing","Brand","Communications","Growth","Demand Generation","Community"]})]:
        for a in range(6):
            s,d=post("/api/v1/contacts/search",{"filters":dict(f,domains=doms),"columns":cols,"limit":100})
            if s==503: time.sleep(4+a*2); continue
            break
        rs=d.get("contacts",[]) if isinstance(d,dict) else []
        for r in rs: r["_tier"]=tier; r["_co"]=co; out.append(r)
        print(" ",co,tier,s,len(rs), "" if s==200 else str(d)[:120])
        time.sleep(1)
json.dump(out,open("gl_people.json","w"),indent=1); print("total",len(out))
