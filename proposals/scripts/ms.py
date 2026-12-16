import os, time, requests
B="https://api.moltsets.com/api/v1/tools/"
H={"Authorization":"Bearer "+os.environ["MOLTSETS_API_KEY"],"User-Agent":"veth-lists/1.0","Content-Type":"application/json"}
def call(tool, body):
    for i in range(6):
        r=requests.post(B+tool,headers=H,json=body,timeout=90)
        if r.status_code in (429,500,502,503): time.sleep(int(r.headers.get("Retry-After","3"))+i); continue
        return r.status_code, r.json()
    return r.status_code, r.json()
