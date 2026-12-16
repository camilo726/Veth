"""APS sample rows: verified (Findymail verifier) + name/domain checks + hand review, one per company, masked."""
import sys, json, re, collections; sys.path.insert(0, "../scripts")
from select_lib import *
from emails import name_ok, domain_ok
OUT = "/home/user/Veth/proposals/"
# Hand review: not a fit (auction house, carmaker, sports team, public port/university, tech, government contractor, offshore oil,
# engineering consultancies, a provider that sells into workers' comp, staffing), plus two records whose name and email point to different people
DROP = re.compile(r"walden\.ada|taura\.rush|christie|ferrari|diamondbacks|port of long beach|aurora\.tech|vectrus|modec|respec|ecs limited|ucsf|physical therapy|staff zone", re.I)
MOVE = {"viejas": "Hospitality and restaurants", "regal": "Hospitality and restaurants", "brightview": "Construction", "u haul": "Transportation and logistics",
        "simmons foods": "Manufacturing", "royal farms": "Grocery and retail", "j&j snack": "Manufacturing", "voestalpine": "Manufacturing",
        "holman": "Transportation and logistics", "abarta": "Manufacturing", "electric boat": "Manufacturing", "mobile mini": "Construction"}
LABEL = {"Grocery and retail": "Grocery and retail", "Hospitality and restaurants": "Hospitality", "Transportation and logistics": "Transportation",
         "Manufacturing": "Manufacturing", "Construction": "Construction", "Healthcare": "Healthcare"}
def ttl(x):
    t = re.sub(r"\s+-\s+.*$", "", x["title"]); t = t.replace(x["company"], "").strip(" ,-")
    t = re.sub(r"\s+(Balfour Beatty Construction)$", "", t)
    t = nice_title(t); t = re.sub(r"\b(Of|And)\b", lambda m: m.group(1).lower(), t); t = re.sub(r"^Ehs\b", "EHS", t)
    return t
def band(n):
    if not n: return ""
    return "500-1K" if n < 1000 else "1K-5K" if n < 5000 else "5K-10K" if n < 10000 else "10K+"
c = json.load(open("aps_candidates.json"))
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
Q = [("Grocery and retail", 18), ("Hospitality and restaurants", 20), ("Transportation and logistics", 22), ("Manufacturing", 23), ("Construction", 13), ("Healthcare", 11)]
picked = []
for s, n in Q: picked += [x for x in good if x["seg"] == s][:n]
picked = picked[:100]
rows = [[short_name(x), ttl(x), nice(x["company"]).replace("Fti", "FTI"), LABEL[x["seg"]], band(x["size"]), loc(x), mask(x["email_found"])] for x in picked]
json.dump(rows, open(OUT + "aps_rows.json", "w"), ensure_ascii=False, indent=0)
write_full_csv(OUT + "aps_list_full.csv", [[x["first"], x["last"], x["title"], x["company"], LABEL[x["seg"]], x["size"] or "", x["city"], st2(x["state"]), x["domain"],
    x["email_found"], x["email_source"], "Findymail verifier", ("https://www.linkedin.com/in/" + x["linkedin"]) if x["linkedin"] else "", "+".join(x.get("srcs") or [x["src"]])] for x in picked],
    ["first_name", "last_name", "title", "company", "industry", "employees", "city", "state", "domain", "email", "email_source", "verified_by", "linkedin", "data_sources"])
print("rows", len(rows), collections.Counter(r[3] for r in rows))
for r in rows: print(" | ".join(r))
