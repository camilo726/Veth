import sys, glob; sys.path.insert(0, "../scripts")
from select_lib import *
random.seed(32)
TERR = {"plano", "garland", "allen", "rockwall"}
have = json.load(open("todd_candidates.json")); seen = {cokey(p) for p in have}
hq = {}
for f in glob.glob("raw/gl_todd_*.json"):
    for r in json.load(open(f)):
        d = (r.get("company_domain") or "").lower().replace("www.", "")
        if d: hq[d] = fold(r.get("company_hq_city") or "")
pool = [prep(p) for p in json.load(open("todd_market.json"))]
for p in pool: p["hq_in"] = any(c in hq.get(p["domain"], "") for c in TERR) if p["domain"] in hq else None
cands = [p for p in one_per_company(pool, lambda p: (p["hq_in"] is True, len(p["emails"]))) if p["domain"] and p["hq_in"] is not False and cokey(p) not in seen]
extra = []
for ind, n in (("Manufacturing", 70), ("Insurance agencies", 40), ("Property management", 40)):
    vs = [p for p in cands if p["ind"] == ind]; random.shuffle(vs); vs.sort(key=lambda p: -(p["hq_in"] is True)); extra += vs[:n]
print("extra", len(extra), collections.Counter(p["ind"] for p in extra))
find_emails(extra)
json.dump(have + extra, open("todd_candidates.json", "w"), default=str, indent=0)
