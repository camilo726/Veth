"""Mighty Moving sample rows: verified (Findymail verifier) + name/domain checks + hand review, one per company, masked."""
import sys, json, re, collections; sys.path.insert(0, "../scripts")
from select_lib import *
from emails import name_ok, domain_ok
exec(open("../scripts/robbie_analyze.py").read().split("def why(p):")[0].split("people = dedupe(rows)")[1])  # RESI / COMM patterns
OUT = "/home/user/Veth/proposals/"
# Hand review: not residential buildings (associations, unclaimed property, manufactured-home parks, corporate housing), commercial brokers,
# an MLS company, a housing authority, a developer, and records whose email domain doesn't match the company
DROP = re.compile(r"dmainc|east\.org|acmpglobal|abta\.org|certifiedinterviewer|camsuccess|cambiomhc|zemanhomes|claytonhomes|havenpark|flagshipcommunities|"
                  r"acmedctr|hilcoglobal|loewenberg|lee-associates|condorpartners|eagle-apartments|expcommercial|svn\.com|midamericagrp|blatteisschnur|"
                  r"realtracs|nashville-mdha|southernland|saltynut|lifestylecommunities|homepartners", re.I)
c = json.load(open("robbie_candidates.json"))
good = []
for x in c:
    e = x.get("email_found")
    if not (e and x.get("verified") is True and name_ok(e, x["first"], x["last"]) and domain_ok(e, x["domain"], x["company"])): continue
    if DROP.search(e): continue
    if x["seg"].startswith("High") and (not RESI.search(x["company"] + " " + x["domain"]) or COMM.search(x["company"] + " " + x["domain"])): continue
    good.append(x)
seen_e, seen_n, one = set(), set(), {}
for x in good:
    nk = namekey(x) + "@" + cokey(x)
    if x["email_found"] in seen_e or nk in seen_n: continue
    seen_e.add(x["email_found"]); seen_n.add(nk); one.setdefault(cokey(x), x)
cn = {}
for x in one.values():
    k = re.sub(r"\W|chicagoland|tennessee|llc|inc|co$", "", x["company"].lower())
    cn.setdefault(k, x)
good = list(cn.values())
G = lambda x: (x["seg"], x["metro"])
print("verified + checked, one per company:", len(good), collections.Counter(G(x) for x in good))
Q = [(("Managing brokers", "Chicago"), 16), (("Managing brokers", "Nashville"), 15), (("High-rise property managers", "Nashville"), 27)]
picked = []
for g, n in Q: picked += [x for x in good if G(x) == g][:n]
picked += [x for x in good if G(x) == ("High-rise property managers", "Chicago")][:100 - len(picked)]
order = {("High-rise property managers", "Chicago"): 0, ("High-rise property managers", "Nashville"): 1, ("Managing brokers", "Chicago"): 2, ("Managing brokers", "Nashville"): 3}
picked.sort(key=lambda x: order[G(x)])
def ttl(x):
    t = re.split(r"\s*[|,]\s*(?=[A-Z])|\s+at\s+", re.sub(r"\s+", " ", x["title"]).strip())[0]
    t = nice_title(t); return re.sub(r"\b(Of|And)\b", lambda m: m.group(1).lower(), t)
def co(x):
    n = nice(x["company"]); n = re.sub(r",? (LLC|Inc\.?|L\.?)$", "", n).strip(" ,")
    return {"Prairie Shores Property Management Co. L": "Prairie Shores Property Management", "Maa": "MAA", "Twg": "TWG"}.get(n, n)
LAB = {"High-rise property managers": "Property manager", "Managing brokers": "Managing broker"}
rows = [[short_name(x), ttl(x), co(x), LAB[x["seg"]], x["metro"], mask(x["email_found"])] for x in picked]
json.dump(rows, open(OUT + "robbie_rows.json", "w"), ensure_ascii=False, indent=0)
write_full_csv(OUT + "robbie_list_full.csv", [[x["first"], x["last"], x["title"], x["company"], LAB[x["seg"]], x["metro"], x["domain"], x["email_found"],
    x["email_source"], "Findymail verifier", ("https://www.linkedin.com/in/" + x["linkedin"]) if x["linkedin"] else "", "+".join(x.get("srcs") or [x["src"]])] for x in picked],
    ["first_name", "last_name", "title", "company", "buyer", "metro", "domain", "email", "email_source", "verified_by", "linkedin", "data_sources"])
print("rows", len(rows), collections.Counter((r[3], r[4]) for r in rows))
for r in rows: print(" | ".join(r))
