import json,os,time,requests
from concurrent.futures import ThreadPoolExecutor
FH={"Authorization":"Bearer "+os.environ["FINDYMAIL_API_KEY"],"Content-Type":"application/json","Accept":"application/json"}
S=json.load(open("picked.json")); icy=json.load(open("icy.json"))
DROP={"Charles (Chuck) Miller","Michael Machado","Kevin Erickson, PhD","Suyesh Karki"}
OKDOM={"notion.com":["makenotion.com","notion.so"],"3eco.com":["3ecompany.com"],"creditonebank.com":["creditone.com"],"crossriver.com":["crossriverbank.com"],"pennymac.com":["pnmac.com"]}
def cands(r):
  d=(r.get("company") or {}).get("domain","").lower(); doms=[d]+OKDOM.get(d,[])
  c=[r.get("_fm_li"),r.get("_fm_name")]
  for k,v in icy.items():
    if k.split()[0]==r["first_name"] and k.split()[-1] in r["full_name"]: c+= [e for e,_ in v]
  c.append(r.get("business_email"))
  out=[]
  for e in c:
    if e and e.split("@")[1].lower() in doms and e.lower() not in out: out.append(e.lower())
  return out
def ver(e):
  for i in range(5):
    r=requests.post("https://app.findymail.com/api/verify",headers=FH,json={"email":e},timeout=90)
    if r.status_code==429: time.sleep(3+2*i);continue
    return r.json()
def go(r):
  r["_email"]=None;r["_tried"]=[]
  if r["full_name"] in DROP: return r
  for e in cands(r):
    v=ver(e); r["_tried"].append((e,v.get("verified") if v else None))
    if v and v.get("verified"): r["_email"]=e; break
  return r
with ThreadPoolExecutor(5) as ex: S=list(ex.map(go,S))
json.dump(S,open("verified.json","w"),indent=1)
print("verified",sum(1 for r in S if r["_email"]),"of",len(S))
for r in S:
  if not r["_email"]: print(" no:",r["full_name"],r["company"]["name"],r["_tried"])
