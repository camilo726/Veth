import json,os,time,requests
from concurrent.futures import ThreadPoolExecutor
FH={"Authorization":"Bearer "+os.environ["FINDYMAIL_API_KEY"],"Content-Type":"application/json","Accept":"application/json"}
S=json.load(open("picked.json"))
def fm(path,body):
  for i in range(5):
    r=requests.post("https://app.findymail.com/api/"+path,headers=FH,json=body,timeout=120)
    if r.status_code==429: time.sleep(3+i*2);continue
    try: return r.status_code,r.json()
    except: return r.status_code,{}
  return r.status_code,{}
def go(r):
  li=r["linkedin_url"].replace("https://linkedin.com","https://www.linkedin.com")
  s,d=fm("search/linkedin",{"linkedin_url":li})
  e=(d.get("contact") or {}).get("email")
  r["_fm_li"]=e
  if not e:
    dom=(r.get("company") or {}).get("domain")
    if dom:
      s,d=fm("search/name",{"name":r["full_name"],"domain":dom})
      e=(d.get("contact") or {}).get("email"); r["_fm_name"]=e
  return r
with ThreadPoolExecutor(5) as ex: S=list(ex.map(go,S))
json.dump(S,open("picked.json","w"),indent=1)
print(sum(1 for r in S if r.get("_fm_li") or r.get("_fm_name")),"of",len(S))
