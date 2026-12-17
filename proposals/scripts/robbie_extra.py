import sys; sys.path.insert(0, "../scripts")
from select_lib import *
random.seed(29)
have = json.load(open("robbie_candidates.json")); seen = {cokey(p) for p in have}
pool = [prep(p) for p in json.load(open("robbie_market.json"))]
def score(p):
    return (2 * any(name_ok(e, p["first"], p["last"]) and domain_ok(e, p["domain"], p["company"]) for e in p["emails"]) + bool(p["size"] and p["size"] >= 10))
extra = []
for metro, n in (("Chicago", 90), ("Nashville", 60)):
    vs = [p for p in one_per_company([p for p in pool if p["seg"] == "High-rise property managers" and p["metro"] == metro], score) if p["domain"] and cokey(p) not in seen]
    random.shuffle(vs); vs.sort(key=lambda p: -score(p)); extra += vs[:n]
print("extra", len(extra), collections.Counter(p["metro"] for p in extra))
find_emails(extra)
json.dump(have + extra, open("robbie_candidates.json", "w"), default=str, indent=0)
