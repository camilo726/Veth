import json,sys
sys.path.insert(0,'.')
from ms import call
INDS=["Software Development","Financial Services","Banking","Insurance","Hospitals and Health Care","Technology, Information and Internet","Retail","Internet Marketplace Platforms","Wellness and Fitness Services","Transportation, Logistics, Supply Chain and Storage","Entertainment Providers","Travel Arrangements","Real Estate","Pharmaceutical Manufacturing"]
out={}
for ind in INDS:
  for off in (0,50):
    s,d=call("search_people",{"title":["Chief Information Security Officer","CISO"],"seniority":["C Suite","VP","Head"],"country":"United States",
      "employee_range":["501-1000","1001-5000","5001+"],"linkedin_industry":ind,"limit":50,"offset":off})
    rs=d.get("results",{}).get("results",[]) if isinstance(d,dict) else []
    for r in rs: r["_ind"]=ind; out.setdefault(r["linkedin_url"],r)
    print(ind,off,s,len(rs),d.get("results",{}).get("total") if isinstance(d,dict) else d)
    if len(rs)<50: break
json.dump(list(out.values()),open("raw.json","w"),indent=1); print("unique",len(out))
