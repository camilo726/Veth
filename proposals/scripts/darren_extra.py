import sys; sys.path.insert(0, "../scripts")
from select_lib import *
have = json.load(open("darren_candidates.json")); seen = {cokey(p) for p in have}
DPMRX = re.compile(r"podiatr|\bdpm\b|d\.p\.m|foot (and|&) ankle surg", re.I)
pool = [prep(p) for p in json.load(open("darren_market.json"))]
for p in pool: p["dpm"] = bool(DPMRX.search(p["title"] + " " + (p.get("headline") or "") + " " + p["last"])) or p.get("is_dpm")
extra = [p for p in one_per_company(pool, lambda p: (bool(p["dpm"]), bool(p["domain"]), len(p["emails"]))) if cokey(p) not in seen and st2(p["state"])]
print("extra candidates", len(extra))
find_emails(extra)
json.dump(have + extra, open("darren_candidates.json", "w"), default=str, indent=0)
