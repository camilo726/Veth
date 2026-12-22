import json,sys
sys.path.insert(0,'.')
from ms import call
cities=["Denver","Phoenix","Dallas","Austin","Los Angeles","San Francisco","Seattle","Salt Lake City","Minneapolis"]
Q={"agency":[{"title":["CEO","Founder","President","Owner","Managing Partner","Chief Marketing Officer","Chief Executive Officer"],"linkedin_industry":"Advertising Services","city":c,"employee_range":["11-20","21-50"]} for c in cities],
   "brand":[{"title":["Chief Marketing Officer","CMO","VP of Marketing","Vice President of Marketing","Head of Marketing"],"city":c,"employee_range":["201-500","501-1000","1001-5000"]} for c in cities[:6]],
   "buyer":[{"title":["Media Buyer","Senior Media Buyer","Media Director","Director of Media","Head of Media"],"city":c} for c in cities]}
out={}
for k,qs in Q.items():
  out[k]=[]
  for q in qs:
    s,d=call("search_people",dict(q,country="United States",limit=15))
    rs=d.get("results",{}).get("results",[]) if isinstance(d,dict) else []
    print(k,q["city"],s,len(rs))
    for r in rs: r["_q"]=q["city"]
    out[k]+=rs
json.dump(out,open("raw.json","w"),indent=1)
