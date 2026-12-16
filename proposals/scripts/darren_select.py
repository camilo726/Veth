import sys; sys.path.insert(0, "../scripts")
from select_lib import *
random.seed(11)
DPMRX = re.compile(r"podiatr|\bdpm\b|d\.p\.m|foot (and|&) ankle surg", re.I)
pool = [prep(p) for p in json.load(open("darren_market.json"))]
for p in pool: p["dpm"] = bool(DPMRX.search(p["title"] + " " + (p.get("headline") or "") + " " + p["last"])) or p.get("is_dpm")
def score(p):
    return (3 * bool(p["dpm"]) + 2 * any(name_ok(e, p["first"], p["last"]) and domain_ok(e, p["domain"], p["company"]) for e in p["emails"])
            + bool(p["domain"]) + bool(re.search(r"owner|president|founder|managing|medical director|ceo|principal", p["title"], re.I)) + (len(p["srcs"]) > 1))
cands = [p for p in one_per_company(pool, score) if p["dpm"] and st2(p["state"])]
by_state = collections.defaultdict(list)
for p in sorted(cands, key=lambda p: (-score(p), random.random())): by_state[st2(p["state"])].append(p)
picked = []
while len(picked) < 600 and any(by_state.values()):
    for st in sorted(by_state, key=lambda s: -len(by_state[s])):
        if by_state[st]: picked.append(by_state[st].pop(0))
print("candidates", len(cands), "picked", len(picked), "states", len({st2(p['state']) for p in picked}))
find_emails(picked)
json.dump(picked, open("darren_candidates.json", "w"), default=str, indent=0)
