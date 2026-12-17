import sys; sys.path.insert(0, "../scripts")
from select_lib import *
random.seed(23)
pool = [prep(p) for p in json.load(open("robbie_market.json"))]
def score(p):
    return (2 * any(name_ok(e, p["first"], p["last"]) and domain_ok(e, p["domain"], p["company"]) for e in p["emails"])
            + 2 * bool(re.search(r"^(senior )?(property|community|building|general) manager$|managing broker", p["title"].strip(), re.I))
            + bool(p["size"] and p["size"] >= 10) + bool(p["domain"]))
picked = []
for (seg, metro), n in ((("High-rise property managers", "Chicago"), 100), (("High-rise property managers", "Nashville"), 60),
                        (("Managing brokers", "Chicago"), 35), (("Managing brokers", "Nashville"), 35)):
    vs = [p for p in one_per_company([p for p in pool if p["seg"] == seg and p["metro"] == metro], score) if p["domain"]]
    random.shuffle(vs); vs.sort(key=lambda p: -score(p)); picked += vs[:n]
print("picked", len(picked), collections.Counter((p["seg"][:9], p["metro"]) for p in picked))
find_emails(picked)
json.dump(picked, open("robbie_candidates.json", "w"), default=str, indent=0)
