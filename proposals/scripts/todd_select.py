import sys; sys.path.insert(0, "../scripts")
from select_lib import *
random.seed(31)
TERR = {"plano", "garland", "allen", "rockwall"}
mk = json.load(open("todd_market.json"))
# GetLeads gives the company's HQ city: prefer people whose company is also based in the territory
hq = {}
import glob
for f in glob.glob("raw/gl_todd_*.json"):
    for r in json.load(open(f)):
        d = (r.get("company_domain") or "").lower().replace("www.", "")
        if d: hq[d] = fold(r.get("company_hq_city") or "")
pool = [prep(p) for p in mk]
for p in pool: p["hq_in"] = any(c in hq.get(p["domain"], "") for c in TERR) if p["domain"] in hq else None
known = [p for p in pool if p["hq_in"] is not None]
print("people with known HQ city:", len(known), "share with HQ in territory:", round(sum(p["hq_in"] for p in known) / max(1, len(known)), 3))
def score(p):
    return (4 * (p["hq_in"] is True) - 4 * (p["hq_in"] is False) + 2 * any(name_ok(e, p["first"], p["last"]) and domain_ok(e, p["domain"], p["company"]) for e in p["emails"])
            + bool(p["domain"]) + (len(p["srcs"]) > 1) + 2 * bool(p["size"] and 3 <= p["size"] <= 200))
cands = [p for p in one_per_company(pool, score) if p["domain"] and p["hq_in"] is not False]
picked = []
for ind, n in (("CPAs and accounting", 45), ("Law firms", 45), ("Property management", 35), ("Insurance agencies", 45), ("Manufacturing", 45)):
    vs = [p for p in cands if p["ind"] == ind]; random.shuffle(vs); vs.sort(key=lambda p: -score(p)); picked += vs[:n]
print("candidates", len(cands), "picked", len(picked), collections.Counter(p["ind"] for p in picked))
find_emails(picked)
json.dump(picked, open("todd_candidates.json", "w"), default=str, indent=0)
