import json,sys
sys.path.insert(0,'.')
from ms import call
Q={
"cre":[{"title":["Principal","Managing Principal","Partner"],"linkedin_industry":"Architecture and Planning","city":"New York","seniority":["Partner","Owner","C Suite","Head","VP","Director"]},
       {"title":["Director of Development","VP of Development","Head of Development","Managing Director"],"linkedin_industry":"Real Estate","city":"New York"},
       {"title":["Managing Director","Executive Vice President","Vice Chairman"],"linkedin_industry":"Commercial Real Estate","city":"New York"}],
"fac":[{"title":["Director of Facilities","Facilities Director","Head of Facilities","Facilities Manager"],"city":"New York","employee_range":["201-500","501-1000","1001-5000"]}],
"cio":[{"title":["Chief Information Officer","CIO","Chief Technology Officer","CTO"],"state":["New York","New Jersey","Connecticut"],"employee_range":["51-200","201-500","501-1000"],"seniority":["C Suite"]}],
"part":[{"title":["Channel Manager","Partner Manager","Channel Account Manager","Director of Channel Sales"],"linkedin_industry":"Telecommunications","state":["New York","New Jersey"]},
        {"title":["Owner","President","Founder","Principal"],"linkedin_industry":"Telecommunications","city":"New York","employee_range":["1-10","11-20","21-50"]}]}
out={}
for k,qs in Q.items():
  out[k]=[]
  for q in qs:
    s,d=call("search_people",dict(q,country="United States",limit=25))
    rs=d.get("results",{}).get("results",[]) if isinstance(d,dict) else []
    print(k,s,len(rs),d.get("results",{}).get("total") if isinstance(d,dict) else d)
    out[k]+=rs
json.dump(out,open("raw.json","w"),indent=1)
