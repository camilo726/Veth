import sys, json, random, collections; sys.path.insert(0, "../scripts")
from concurrent.futures import ThreadPoolExecutor
from apis import ms
from pull import STATES, norm_ms
from common import dedupe, namekey, cokey, fold
from interval_rules import *
random.seed(7)
TITLES = ["Owner", "Co-Owner", "President", "General Manager", "CEO", "Founder", "Principal", "CFO", "Chief Financial Officer", "Controller",
          "VP Finance", "Director of Finance", "Customer Experience", "Customer Success", "Customer Care"]
CO = {"Pest control": ["Pest", "Termite", "Exterminating", "Exterminators", "Mosquito"], "Lawn care": ["Lawn", "Turf", "Lawncare"],
      "HVAC": ["HVAC", "Heating", "Air Conditioning", "Cooling"], "Plumbing": ["Plumbing", "Plumber", "Rooter", "Drain"]}
gl = json.load(open("interval_gl_market.json"))
gl_keys = set()
for p in gl:
    gl_keys |= {p["email"]} if p["email"] else set(); gl_keys.add("n:" + namekey(p) + "@" + cokey(p)); gl_keys.add("l:" + p["linkedin"]) if p["linkedin"] else None
def body(v, st): return {"company": CO[v], "title": TITLES, "country": "United States", "state": st}
def tot(args):
    v, st = args; s, d = ms("search_people", dict(body(v, st), limit=1)); return (v, st, (d.get("results") or {}).get("total", 0) if s == 200 else None)
res = {}
with ThreadPoolExecutor(6) as ex:
    for v, st, t in ex.map(tot, [(v, st) for v in CO for st in STATES]): res[(v, st)] = t
out = {}; samples = {}
for v in CO:
    T = {st: res[(v, st)] or 0 for st in STATES}; total = sum(T.values())
    # 20 random pages, states weighted by size
    picks = random.choices(STATES, weights=[T[s] for s in STATES], k=20)
    def page(st):
        off = random.randrange(0, max(1, min(T[st], 10000) - 25) + 1, 25) if T[st] > 25 else 0
        s, d = ms("search_people", dict(body(v, st), limit=25, offset=off)); return (d.get("results") or {}).get("results", []) if s == 200 else []
    with ThreadPoolExecutor(6) as ex: recs = [norm_ms(r) for rs in ex.map(page, picks) for r in rs]
    for r in recs: r["src"] = "Moltsets"
    passed = [r for r in recs if not why_drop(r) and vertical(r["company"]) == v]
    new = [r for r in passed if not ({r["email"]} & gl_keys or ("n:" + namekey(r) + "@" + cokey(r)) in gl_keys or ("l:" + r["linkedin"]) in gl_keys)]
    pr = len(passed) / max(1, len(recs)); nr = len(new) / max(1, len(passed))
    out[v] = dict(ms_total=total, sampled=len(recs), pass_rate=round(pr, 3), new_rate=round(nr, 3), ms_only_est=round(total * pr * nr))
    samples[v] = [dict(r) for r in new]
    print(v, out[v], "GL:", sum(1 for p in gl if p["vertical"] == v))
json.dump({"est": out, "state_totals": {f"{v}|{s}": t for (v, s), t in res.items()}}, open("interval_ms_estimate.json", "w"), indent=1)
json.dump(samples, open("interval_ms_new_samples.json", "w"), default=str)
