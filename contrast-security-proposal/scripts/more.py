import json,sys
sys.path.insert(0,'.')
from ms import call
R=json.load(open("raw.json")); seen={r["linkedin_url"] for r in R}; add=0
for ind,pages in [("Software Development",6),("Financial Services",4),("Technology, Information and Internet",3),("Hospitals and Health Care",2),("Insurance",2)]:
  for p in range(1,pages+1):
    s,d=call("search_people",{"title":["Chief Information Security Officer","CISO"],"seniority":["C Suite","VP","Head"],"country":"United States",
      "employee_range":["501-1000","1001-5000","5001+"],"linkedin_industry":ind,"limit":25,"offset":25*p})
    rs=d.get("results",{}).get("results",[])
    for r in rs:
      if r["linkedin_url"] not in seen: r["_ind"]=ind; R.append(r); seen.add(r["linkedin_url"]); add+=1
    print(ind,p,len(rs))
json.dump(R,open("raw.json","w"),indent=1); print("added",add,"total",len(R))
