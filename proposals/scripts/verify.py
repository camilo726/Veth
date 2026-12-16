"""Verify every found email with Findymail's verifier (MillionVerifier had 0 credits; Camilo approved Findymail). Keeps verified=True only."""
import sys, json, os; sys.path.insert(0, "../scripts")
from concurrent.futures import ThreadPoolExecutor
from apis import findymail
C = "verify_cache.json"; cache = json.load(open(C)) if os.path.exists(C) else {}
def v(e):
    if e in cache: return e, cache[e]
    s, d = findymail("/api/verify", {"email": e})
    return e, (bool(d.get("verified")) if s == 200 and isinstance(d, dict) and "verified" in d else None)
for k in (sys.argv[1:] or ["darren", "interval", "todd"]):
    cands = json.load(open(f"{k}_candidates.json"))
    ems = sorted({c["email_found"] for c in cands if c.get("email_found")})
    with ThreadPoolExecutor(5) as ex:
        for e, r in ex.map(v, ems):
            if r is not None: cache[e] = r
    json.dump(cache, open(C, "w"))
    for c in cands: c["verified"] = cache.get(c.get("email_found"))
    json.dump(cands, open(f"{k}_candidates.json", "w"), default=str, indent=0)
    print(k, "emails", len(ems), "valid", sum(cache.get(e) is True for e in ems), "invalid", sum(cache.get(e) is False for e in ems), "error", sum(e not in cache for e in ems))
