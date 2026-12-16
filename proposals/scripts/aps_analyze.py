"""APS market: risk / claims / workers' comp leaders at US employers with 500+ employees in workforce-heavy industries."""
import sys, re, json, collections; sys.path.insert(0, "../scripts")
from common import *
rows = [r for r in load("aps") if (r["country"] or "United States").lower() in ("united states", "us", "usa")]
people = dedupe(rows)
SEG = [("Grocery and retail", r"food and beverage retail|supermarket|grocery|\bretail\b(?! motor)|retail apparel|retail groceries|department store|convenience"),
       ("Hospitality and restaurants", r"hospitality|hotel|resort|restaurant|food and beverage services|casino|gambling|leisure|travel arrangements|entertainment providers"),
       ("Transportation and logistics", r"truck|transportation|logistics|freight|warehous|package|delivery|airline|aviation(?! and aerospace component)|maritime|ground passenger|courier|rail"),
       ("Manufacturing", r"manufactur|fabricated metal|packaging and containers|plastics|paper and forest|chemical"),
       ("Construction", r"construction|civil engineering|building"),
       ("Healthcare", r"hospitals and health care|hospital|health care|senior living|nursing|home health"),
       ("Staffing and services", r"staffing|facilities services|environmental services|waste|security and investigations|janitorial")]
BAD_IND = re.compile(r"insurance|investment|banking|financial|capital markets|government|public|education|school|universit|non-?profit|real estate|consult|accounting|"
                     r"law|legal|software|information technology|internet|computer|data|telecom|oil and gas|power|utilit|energy|defense|military|biotech|pharma", re.I)
BAD_CO = re.compile(r"insurance|assurance|mutual|underwrit|reinsur|\btpa\b|sedgwick|gallagher|crawford|broadspire|ccmsi|corvel|marsh|aon\b|willis|lockton|hub international|"
                    r"usi insurance|brown & brown|travelers|liberty|hartford|chubb|zurich|aig\b|berkley|amtrust|employers holdings|state fund|bank|credit union|"
                    r"county|city of|state of|department|university|college|school|self.?employed|consult|freelance|amazon web|deloitte|pwc|kpmg|ernst|genex|enlyte|mitchell|coventry|optum|beacon health|valueoptions|carelon|health plan|healthcare services|kaiser|humana|anthem|elevance|centene|molina|unitedhealth|cigna|aetna|blue cross|blue shield", re.I)
GOOD_T = re.compile(r"risk|workers.? ?comp|claims|casualty|insurance", re.I)
LEVEL = re.compile(r"manager|director|head|vice president|\bvp\b|\bsvp\b|\bavp\b|chief|officer|lead\b", re.I)
BAD_T = re.compile(r"credit|market risk|operational|operations risk|technology|\bit\b|information|cyber|security|enterprise risk|clinical|patient|quality|financial|"
                   r"model|fraud|compliance|third.?party|vendor|supplier|trade|treasury|counterparty|liquidity|privacy|project|construction risk analyst|"
                   r"assistant|associate|analyst|specialist|coordinator|examiner|adjuster|administrator|intern|former|retired|consultant|broker|account|sales|"
                   r"disability|life|health plan|benefits|medical claims|billing|revenue cycle|underwrit|recruit|student|data|microbiolog|food safety|product|environmental risk|legal|counsel|ethics|aml|lending|loan", re.I)
def seg(p):
    li = " ".join([p["industry"]] + [r["industry"] for r in p["all"]])
    if BAD_IND.search(li) and not re.search(r"retail|hospital|restaurant|hotel|truck|manufactur", li, re.I): return ""
    for name, rx in SEG:
        if re.search(rx, li, re.I): return name
    return ""
def why(p):
    if not p["company"] or BAD_CO.search(p["company"]): return "unsuitable company"
    s = seg(p)
    if not s: return "other industry"
    if p["size"] and p["size"] < 500: return "under 500 employees"
    if p["size_band"] and re.match(r"(1-|2-|11-|51-|201-)", p["size_band"]): return "under 500 employees"
    if not p["size"] and not p["size_band"]: return "size unknown"
    if p["state"] and st2(p["state"]) not in US_ABBR.values(): return "not US"
    t = p["title"]
    if not GOOD_T.search(t) or not LEVEL.search(t) or BAD_T.search(t): return "title"
    if s == "Healthcare" and not re.search(r"workers|claims|casualty|insurance|employee|corporate", t, re.I): return "healthcare: clinical risk"
    return ""
drops = collections.Counter(); keep = []
for p in people:
    w = why(p)
    if w: drops[w] += 1
    else: p["seg"] = seg(p); keep.append(p)
print("rows", len(rows), "unique", len(people)); print(drops.most_common())
print("MARKET", len(keep), "companies", len({cokey(p) for p in keep}))
print(collections.Counter(p["seg"] for p in keep))
print(collections.Counter(p["src"] for p in keep), collections.Counter(tuple(p["srcs"]) for p in keep))
json.dump([{k: v for k, v in p.items() if k != "all"} for p in keep], open("aps_market.json", "w"), default=str)
import random; random.seed(5)
for p in random.sample(keep, 40): print(" ", p["seg"], "|", p["title"], "|", p["company"], p["domain"], p["size"], p["size_band"], "|", loc(p), "|", p["industry"][:50])
