import sys, json, collections; sys.path.insert(0, "../scripts")
from common import *
from interval_rules import *
rows = load("interval")
people = dedupe(rows)
drops = collections.Counter(); keep = []
for p in people:
    w = why_drop(p)
    if w: drops[w] += 1
    else: p["vertical"] = vertical(p["company"]); keep.append(p)
print("raw", len(rows), "unique", len(people)); print(drops.most_common())
print("kept", len(keep), collections.Counter(p["vertical"] for p in keep), "companies", len({cokey(p) for p in keep}))
print("large-co finance/CX:", collections.Counter(p["vertical"] for p in keep if big_company(p)))
json.dump([{k: v for k, v in p.items() if k != "all"} for p in keep], open("interval_gl_market.json", "w"), default=str)
import random; random.seed(3)
for p in random.sample(keep, 30): print(" ", p["vertical"], "|", p["title"], "|", p["company"], p["domain"], p["size"], p["size_band"], "|", loc(p), "|", p["emails"])
