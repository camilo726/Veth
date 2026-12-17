"""Testing Partners market: leaders who own product compliance at US product makers, 20-5,000 employees."""
import sys, re, json, collections; sys.path.insert(0, "../scripts")
from common import *
rows = [r for r in load("zoe") if (r["country"] or "United States").lower() in ("united states", "us", "usa")]
people = dedupe(rows)
SEG = [("Medical devices", r"medical equipment|medical device"),
       ("Aerospace and defense", r"aviation and aerospace component|defense and space|aerospace"),
       ("Electronics and electrical", r"electrical|electronics|computer hardware|communications equipment|semiconductor|appliances|renewable energy (equipment|semi)"),
       ("Industrial equipment", r"industrial machinery|automation machinery|machinery manufacturing|mining machinery|fabricated metal|motor vehicle parts|motor vehicle manufacturing|railroad equipment|^manufacturing$"),
       ("Consumer products", r"personal care|sporting goods|furniture|household|apparel manufacturing|cutlery|toy|consumer goods|soap and cleaning|fashion accessories"),
       ("Chemicals and materials", r"chemical|plastics|paint|packaging and containers|textile|glass|rubber")]
GOOD_T = re.compile(r"product compliance|regulatory|compliance engineer|product safety|certification|quality|global compliance|\bcompliance\b", re.I)
LEVEL = re.compile(r"manager|director|head|vice president|\bvp\b|\bsvp\b|chief|officer|\blead\b|principal|senior compliance engineer|sr\.? compliance engineer|\bceo\b|president", re.I)
BAD_T = re.compile(r"trade|export|import|customs|financial|finance|hipaa|privacy|billing|coding|clinical|patient|nurs|pharmac|drug|food|software|\bit\b|information|cyber|data|"
                   r"supplier|vendor|procurement|tax|payroll|\bhr\b|human resources|ethics|legal|counsel|aml|bsa|risk analyst|assistant|associate|analyst|specialist|coordinator|"
                   r"intern|student|former|retired|technician|inspector|auditor|sales|account|marketing|environmental, health|\behs\b|ehs |health and safety|osha|construction|site", re.I)
BAD_CO = re.compile(r"\bul\b|underwriters lab|intertek|sgs|tuv|t[uü]v|bureau veritas|element materials|nemko|eurofins|csa group|dekra|testing|laborator|consult|"
                    r"university|college|hospital|health system|county|city of|state of|self.?employed|freelance|staffing|recruit", re.I)
def seg(p):
    li = " ".join([p["industry"]] + [r["industry"] for r in p["all"]])
    if re.search(r"pharma|biotech|food|beverage|tobacco|hospital|health care|software|insurance|bank|government", p["industry"], re.I): return ""
    for name, rx in SEG:
        if re.search(rx, li, re.I): return name
    return ""
def why(p):
    if not p["company"] or BAD_CO.search(p["company"]): return "unsuitable company"
    s = seg(p)
    if not s: return "other industry"
    if p["state"] and st2(p["state"]) not in US_ABBR.values(): return "not US"
    t = p["title"]
    if not GOOD_T.search(t) or not LEVEL.search(t) or BAD_T.search(t): return "title"
    return ""
drops = collections.Counter(); keep = []
for p in people:
    w = why(p)
    if w: drops[w] += 1
    else: p["seg"] = seg(p); keep.append(p)
print("rows", len(rows), "unique", len(people)); print(drops.most_common())
print("MARKET", len(keep), "companies", len({cokey(p) for p in keep}))
print(collections.Counter(p["seg"] for p in keep))
json.dump([{k: v for k, v in p.items() if k != "all"} for p in keep], open("zoe_market.json", "w"), default=str)
import random; random.seed(5)
for p in random.sample(keep, 40): print(" ", p["seg"], "|", p["title"], "|", p["company"], p["domain"], p["size"], "|", loc(p), "|", p["industry"][:40])
