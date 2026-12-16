"""Thin clients for the data APIs used to build the proposal sample lists. Keys come from the environment."""
import os, time, json, requests
UA = "veth-lists/1.0"
S = requests.Session()

def _req(method, url, retries=6, **kw):
    for i in range(retries):
        try:
            r = S.request(method, url, timeout=kw.pop("timeout", 90) if i == 0 else 90, **kw)
        except requests.RequestException as e:
            time.sleep(2 + 2 * i); last = (0, {"error": str(e)}); continue
        if r.status_code in (429, 500, 502, 503, 504):
            ra = r.headers.get("Retry-After", "")
            time.sleep(min(int(ra) if ra.isdigit() else 2 + 2 * i, 30)); last = (r.status_code, r.text[:300]); continue
        try: return r.status_code, r.json()
        except ValueError: return r.status_code, {"raw": r.text[:500]}
    return last

# ---- Moltsets
def ms(tool, body):
    return _req("POST", "https://api.moltsets.com/api/v1/tools/" + tool, json=body,
                headers={"Authorization": "Bearer " + os.environ["MOLTSETS_API_KEY"], "User-Agent": UA})

# ---- GetLeads
GLH = lambda: {"Authorization": "Bearer " + os.environ["GETLEADS_API_KEY"], "User-Agent": UA}
def gl(path, body=None, params=None):
    if body is None: return _req("GET", "https://app.getleads.io" + path, params=params, headers=GLH())
    return _req("POST", "https://app.getleads.io" + path, json=body, headers=GLH())

# ---- Blitz
def blitz(path, body=None):
    h = {"x-api-key": os.environ["BLITZ_API_KEY"], "User-Agent": UA}
    if body is None: return _req("GET", "https://api.blitz-api.ai" + path, headers=h)
    return _req("POST", "https://api.blitz-api.ai" + path, json=body, headers=h)

# ---- Findymail
def findymail(path, body=None):
    h = {"Authorization": "Bearer " + os.environ["FINDYMAIL_API_KEY"], "User-Agent": UA, "Accept": "application/json"}
    if body is None: return _req("GET", "https://app.findymail.com" + path, headers=h)
    return _req("POST", "https://app.findymail.com" + path, json=body, headers=h)

# ---- Icypeas (async: submit then poll)
def icypeas(path, body):
    return _req("POST", "https://app.icypeas.com/api" + path, json=body,
                headers={"Authorization": os.environ["ICYPEAS_API_KEY"], "User-Agent": UA})

# ---- MillionVerifier
def mv(email):
    return _req("GET", "https://api.millionverifier.com/api/v3/", params={"api": os.environ["MILLIONVERIFIER_API_KEY"], "email": email, "timeout": 20})
def mv_credits():
    return _req("GET", "https://api.millionverifier.com/api/v3/credits", params={"api": os.environ["MILLIONVERIFIER_API_KEY"]})
