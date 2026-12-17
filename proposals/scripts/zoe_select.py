import sys; sys.path.insert(0, "../scripts")
from select_lib import *
random.seed(17)
pool = [prep(p) for p in json.load(open("zoe_market.json"))]
def score(p):
    t = p["title"]
    return (3 * bool(re.search(r"product compliance|product safety|certification|compliance engineer|global compliance|regulatory compliance", t, re.I))
            + 2 * bool(re.search(r"director|vice president|\bvp\b|head|chief", t, re.I)) - 3 * bool(re.search(r"desired|seeking|open to|looking", t, re.I))
            + 2 * any(name_ok(e, p["first"], p["last"]) and domain_ok(e, p["domain"], p["company"]) for e in p["emails"])
            + bool(p["size"] and 50 <= p["size"] <= 2000))
cands = [p for p in one_per_company(pool, score) if p["domain"] and not re.search(r"desired|seeking|open to work", p["title"], re.I)]
picked = []
for s, n in (("Electronics and electrical", 45), ("Industrial equipment", 45), ("Medical devices", 35), ("Consumer products", 35),
             ("Aerospace and defense", 35), ("Chemicals and materials", 35)):
    vs = [p for p in cands if p["seg"] == s]; random.shuffle(vs); vs.sort(key=lambda p: -score(p)); picked += vs[:n]
print("candidates", len(cands), "picked", len(picked), collections.Counter(p["seg"] for p in picked))
find_emails(picked)
json.dump(picked, open("zoe_candidates.json", "w"), default=str, indent=0)
