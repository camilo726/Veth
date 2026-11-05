import json, sys
sys.path.insert(0,'.')
from ms import call
D=json.load(open("domains.json"))
EVENT=["Event","Events","Trade Show","Tradeshow","Trade Shows","Field Marketing","Experiential","Conference","Conferences","Sponsorship","Partnerships Marketing"]
MKT=["Marketing","Brand","Communications","Growth","Demand Generation","Community"]
LEAD=["Founder","Co-Founder","CEO","Chief Executive Officer","President","COO","Chief Operating Officer","Head of Operations"]
out=[]
def run(co,doms,tier,body,maxpages=4):
    n=0
    for p in range(maxpages):
        s,d=call("search_people",dict(body,company_domain=doms,limit=25,offset=25*p))
        if not isinstance(d,dict) or d.get("status")!="ok": 
            if s!=200: print("  ERR",co,tier,s,str(d)[:150])
            break
        rs=d["results"]["results"]; tot=d["results"].get("total")
        for r in rs: r["_tier"]=tier; r["_co"]=co; out.append(r)
        n+=len(rs)
        if len(rs)<25 or n>=tot: break
    print(" ",co,tier,n)
for co,doms in D.items():
    run(co,doms,"1-events",{"title":EVENT})
    run(co,doms,"2-marketing",{"title":MKT,"seniority":["Manager","Director","Head","VP","C Suite","Owner","Partner","Senior"]},maxpages=2)
    run(co,doms,"3-leadership",{"title":LEAD},maxpages=1)
json.dump(out,open("ms_people.json","w"),indent=1)
print("total",len(out))
