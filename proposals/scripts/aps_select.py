import sys; sys.path.insert(0, "../scripts")
from select_lib import *
random.seed(77)
pool = [prep(p) for p in json.load(open("aps_market.json"))]
TOP = re.compile(r"director|vice president|\bvp\b|head|chief|workers.? ?comp", re.I)
def score(p):
    t = p["title"]
    return (3 * bool(TOP.search(t)) + 2 * bool(re.search(r"risk|workers", t, re.I)) - 2 * bool(re.search(r"regional|area|district|senior claims|claims manager -", t, re.I))
            + 2 * any(name_ok(e, p["first"], p["last"]) and domain_ok(e, p["domain"], p["company"]) for e in p["emails"])
            + 2 * bool(p["size"] and 500 <= p["size"] <= 20000) + bool(p["domain"]))
cands = [p for p in one_per_company(pool, score) if p["domain"]]
picked = []
for s, n in (("Grocery and retail", 45), ("Hospitality and restaurants", 35), ("Transportation and logistics", 45), ("Manufacturing", 45),
             ("Construction", 25), ("Healthcare", 35)):
    vs = [p for p in cands if p["seg"] == s]; random.shuffle(vs); vs.sort(key=lambda p: -score(p)); picked += vs[:n]
print("candidates", len(cands), "picked", len(picked), collections.Counter(p["seg"] for p in picked))
find_emails(picked)
json.dump(picked, open("aps_candidates.json", "w"), default=str, indent=0)
