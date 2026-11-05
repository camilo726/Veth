import os, json, time, requests
B="https://app.getleads.io"
H={"Authorization":"Bearer "+os.environ["GETLEADS_API_KEY"],"Content-Type":"application/json"}
def post(path, body):
    for i in range(5):
        r=requests.post(B+path,headers=H,json=body,timeout=60)
        if r.status_code==429: time.sleep(int(r.headers.get("Retry-After","5"))); continue
        return r.status_code, r.json()
def get(path, params):
    r=requests.get(B+path,headers=H,params=params,timeout=60); return r.status_code, r.json()
