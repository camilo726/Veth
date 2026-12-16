import sys, re, json, collections; sys.path.insert(0, "../scripts")
from common import *
rows = [r for r in load("darren") if fold(r["country"]) in ("united states", "")]
DPM = re.compile(r"podiatr|\bdpm\b|d\.p\.m|foot (and|&) ankle surg|foot surgeon", re.I)
OWN = re.compile(r"\bowner\b|president|founder|\bpartner\b|\bceo\b|chief executive|managing|medical director|\bprincipal\b|proprietor", re.I)
NOT_OWN = re.compile(r"vice president|\bvp\b|assistant|associate|former|retired|student|resident|fellow|intern|candidate|marketing|billing|sales|consultant", re.I)
PODCO = re.compile(r"podiatr|foot|ankle|\bfeet\b|\bdpm\b", re.I)
BIG = re.compile(r"hospital|health ?system|healthcare system|medical center|university|college|school|\bva\b|veterans|kaiser|mayo|cleveland clinic|army|navy|air force|department of|county|state of|"
                 r"upperline|foot (&|and) ankle specialists of the mid.?atlantic|\bfasma\b|us foot (&|and) ankle specialists|\busfas\b|podiatry care partners|"
                 r"orthopa?edic|ortho\b|multispecialty|hanger|walmart|foot locker|good feet|the good feet store|dr\.? scholl|hoka|nike|brooks|aetna|unitedhealth|optum|cvs", re.I)
for r in rows:
    r["is_dpm"] = bool(DPM.search(r["title"]) or DPM.search(r["headline"] or ""))
people = dedupe(rows)
# doctors per practice (distinct DPMs seen at the practice, all sources)
docs = collections.defaultdict(set)
for p in people:
    if p["is_dpm"] or any(r["is_dpm"] for r in p["all"]):
        k = cokey(p)
        if k: docs[k].add(namekey(p))
def why_drop(p):
    k = cokey(p); t = p["title"]
    if not k: return "no company"
    if re.search(r"\.(uk|ca|au|in|nz|ie|za|de|fr|es|it|nl|ph|pk|ng|ae|sg|mx|br)$", p["domain"] or ""): return "foreign company"
    if BIG.search(p["company"]) or BIG.search(p["domain"]): return "hospital/PE/large org"
    if not (OWN.search(t)) or NOT_OWN.search(t): return "not owner title"
    if not (PODCO.search(p["company"]) or PODCO.search(p["domain"]) or (p["is_dpm"] or any(r["is_dpm"] for r in p["all"]))): return "not podiatry"
    if not (p["is_dpm"] or any(r["is_dpm"] for r in p["all"]) or re.search(r"podiatr|foot ?(&|and|n) ?ankle", p["company"] + " " + p["domain"], re.I)): return "not podiatry"
    n = len(docs.get(k, ()))
    if n > 5: return "more than 5 doctors"
    if p["size"] and p["size"] > 25: return "more than 25 employees"
    if p["size_band"] and re.match(r"(51|201|501|1001|5001|10001)", p["size_band"]): return "more than 25 employees"
    rev = p["revenue"]
    if isinstance(rev, (int, float)) and rev and rev < 480000: return "revenue under $40K/month"
    if isinstance(rev, str) and rev.isdigit() and 0 < int(rev) < 480000: return "revenue under $40K/month"
    return ""
drops = collections.Counter(); keep = []
for p in people:
    w = why_drop(p); p["doctors"] = len(docs.get(cokey(p), ())) or 1
    if w: drops[w] += 1
    else: keep.append(p)
print("raw rows", len(rows), "unique people", len(people)); print("drops", drops.most_common())
print("MARKET (unique matching people):", len(keep), "| unique practices:", len({cokey(p) for p in keep}))
print("by source:", collections.Counter(tuple(p["srcs"]) for p in keep))
json.dump([{k: v for k, v in p.items() if k != "all"} | {"src_rows": [{x: r[x] for x in ("src", "seg", "title", "email", "email_status")} for r in p["all"]]} for p in keep], open("darren_market.json", "w"), indent=0, default=str)
import random; random.seed(1)
for p in random.sample(keep, 0): print(" ", p["first"], p["last"], "|", p["title"], "|", p["company"], p["domain"], "|", p["doctors"], p["size"], p["size_band"], "|", loc(p), "|", p["emails"], p["srcs"])
