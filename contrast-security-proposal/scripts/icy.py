import json,os,time,requests
H={"Authorization":os.environ["ICYPEAS_API_KEY"],"Content-Type":"application/json"}
todo=[("David","Tennyson","inmar.com"),("Joel","Bork","doubleverify.com"),("Sara","Griffith","euronetworldwide.com"),("Shyama","Rose","affirm.com"),("Brent","Kennedy","pennymac.com"),("David","Hoid","earlywarning.com"),("Tyson","Hill","theknotww.com")]
ids={}
for f,l,d in todo:
  r=requests.post("https://app.icypeas.com/api/email-search",headers=H,json={"firstname":f,"lastname":l,"domainOrCompany":d}).json()
  ids[(f,l)]=r["item"]["_id"]
time.sleep(25)
out={}
for k,i in ids.items():
  for a in range(6):
    r=requests.post("https://app.icypeas.com/api/bulk-single-searchs/read",headers=H,json={"id":i}).json()
    it=(r.get("items") or [{}])[0]
    if it.get("status") not in ("NONE","SCHEDULED","IN_PROGRESS"): break
    time.sleep(10)
  em=[(e.get("email"),e.get("certainty")) for e in (it.get("results") or {}).get("emails",[])]
  out[" ".join(k)]=em; print(k,it.get("status"),em)
json.dump(out,open("icy.json","w"))
