"""Testing Partners (Zoe) sample rows: verified (Findymail verifier) + name/domain checks + hand review, one per company, masked."""
import sys, json, re, collections; sys.path.insert(0, "../scripts")
from select_lib import *
from emails import name_ok, domain_ok
OUT = "/home/user/Veth/proposals/"
# Hand review: testing labs / CROs (competitors), drugs, supplements, food and feed, tissue banks, EHS or environmental titles,
# warranty insurance, nuclear/defense programs, firearms, and records whose name or size looks wrong
DROP = re.compile(r"namsa|squaretrade|sensor and antenna|third wave|alamo group|caes|magpul|hyland|nature's way|allosource|kalmbach|decopac|"
                  r"medtronic limited|michael\.levely|danimer", re.I)
MOVE = {"oakworks medical": "Medical devices"}
LABEL = {"Electronics and electrical": "Electronics", "Industrial equipment": "Industrial equipment", "Medical devices": "Medical devices",
         "Consumer products": "Consumer products", "Aerospace and defense": "Aerospace", "Chemicals and materials": "Chemicals and materials"}
TT = {"Eos": "Director of Global Codes, Standards and Product Compliance", "Southwire": "VP, Wire & Cable Technology and Product Compliance",
      "Carhartt": "Sr. Director, Regulatory Product Compliance", "Power Container": "Executive Director of Regulatory Compliance"}
def ttl(x):
    for k, v in TT.items():
        if x["company"].startswith(k): return v
    t = re.sub(r"\s+", " ", x["title"]).strip()
    parts = re.split(r"\s+[-–]\s+|- ", t)
    if len(parts) > 1 and len(parts[0]) <= 16: t = parts[0] + ", " + parts[1]   # "VP - Product Compliance" -> "VP, Product Compliance"
    elif len(parts) > 1: t = parts[0] + (" - " + parts[1] if re.search(r"safety|compliance", parts[1], re.I) and len(parts[0] + parts[1]) < 58 else "")
    t = t.replace("Emeal ", ", ").replace(" ,", ",")
    if len(t) > 60: t = re.sub(r"[\s,&]+(and|of|&)?$", "", t[:60].rsplit(" ", 1)[0])
    t = re.sub(r"\b(Of|And)\b", lambda m: m.group(1).lower(), t)
    return t
CO = {"Av": "AV", "Amvac U.s.": "AMVAC", "Noco": "NOCO", "Skims": "SKIMS"}
def co(x):
    n = nice(x["company"]).split(", Part of")[0]
    return CO.get(n, n)
def band(n):
    if not n: return ""
    return "Under 50" if n < 50 else "50-200" if n < 200 else "200-1K" if n < 1000 else "1K-5K"
c = json.load(open("zoe_candidates.json"))
good = []
for x in c:
    e = x.get("email_found")
    if not (e and x.get("verified") is True and name_ok(e, x["first"], x["last"]) and domain_ok(e, x["domain"], x["company"])): continue
    if DROP.search(x["company"] + " " + x["email_found"]): continue
    for k, s in MOVE.items():
        if k in x["company"].lower(): x["seg"] = s
    good.append(x)
seen_e, seen_n, one = set(), set(), {}
for x in good:
    nk = namekey(x) + "@" + cokey(x)
    if x["email_found"] in seen_e or nk in seen_n: continue
    seen_e.add(x["email_found"]); seen_n.add(nk); one.setdefault(cokey(x), x)
by_name = {}
for x in one.values(): by_name.setdefault(re.sub(r"[^a-z]", "", fold(x["company"])), x)
one = by_name
good = list(one.values())
print("verified + checked, one per company:", len(good), collections.Counter(x["seg"] for x in good))
Q = [("Electronics and electrical", 22), ("Industrial equipment", 20), ("Medical devices", 18), ("Consumer products", 14), ("Aerospace and defense", 12), ("Chemicals and materials", 14)]
picked = []
for s, n in Q: picked += [x for x in good if x["seg"] == s][:n]
picked = picked[:100]
rows = [[short_name(x).replace("Aj ", "AJ "), ttl(x), co(x), LABEL[x["seg"]], band(x["size"]), loc(x), mask(x["email_found"])] for x in picked]
json.dump(rows, open(OUT + "zoe_rows.json", "w"), ensure_ascii=False, indent=0)
write_full_csv(OUT + "zoe_list_full.csv", [[x["first"], x["last"], x["title"], x["company"], LABEL[x["seg"]], x["size"] or "", x["city"], st2(x["state"]), x["domain"],
    x["email_found"], x["email_source"], "Findymail verifier", ("https://www.linkedin.com/in/" + x["linkedin"]) if x["linkedin"] else "", "+".join(x.get("srcs") or [x["src"]])] for x in picked],
    ["first_name", "last_name", "title", "company", "industry", "employees", "city", "state", "domain", "email", "email_source", "verified_by", "linkedin", "data_sources"])
print("rows", len(rows), collections.Counter(r[3] for r in rows))
for r in rows: print(" | ".join(r))
