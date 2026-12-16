import sys, re, json, collections; sys.path.insert(0, "../scripts")
from common import *
CITIES = {"plano", "garland", "allen", "rockwall"}
rows = [r for r in load("todd") if fold(r["city"]).strip() in CITIES and st2(r["state"]) in ("TX",)]
people = dedupe(rows)
IND = [("CPAs and accounting", re.compile(r"\baccounting\b|\bcpas?\b|c\.p\.a|bookkeep|\btax\b|taxes|audit", re.I)),
       ("Law firms", re.compile(r"\blaw\b|legal|attorney|lawyer|law practice|law firm|\besq\b|pllc.*law", re.I)),
       ("Property management", re.compile(r"property management|properties management|property manager|propertymanag|leasing residential|management company.*(property|propert)", re.I)),
       ("Insurance agencies", re.compile(r"insurance agenc|insurance agencies|insurance and brokerage|insurance brokerage|\binsurance\b|state farm|farmers insurance|allstate|agency", re.I)),
       ("Manufacturing", re.compile(r"manufactur", re.I))]
BAD_CO = re.compile(r"self.?employed|freelance|retired|university|college|school|church|city of|county|state of|bank\b|credit union|hospital|health|"
                    r"toyota|j\.? ?c\.? ?penney|frito|pepsico|dr pepper|keurig|intuit|liberty mutual|state farm insurance companies|capital one|cigna|ericsson", re.I)
OWNER = re.compile(r"\bowner\b|co-?owner|\bpresident\b|managing partner|\bfounder\b|\bprincipal\b(?!.{0,3}(engineer|software|scientist|architect|designer|consultant|analyst|product|program|project|technical|data|solutions|systems|member|accountant|investigator|associate|specialist))|\bceo\b|chief executive|managing member|managing attorney|agency owner|proprietor|managing shareholder", re.I)
PARTNER = re.compile(r"^(equity |senior |founding |name )?partner\b|\bshareholder\b|\bpartner\b(?! (relations|manager|success|development|marketing|channel|account|program))", re.I)
CFO = re.compile(r"\bcfo\b|chief financial", re.I)
NEG = re.compile(r"vice president|\bvp\b|assistant|former|retired|intern|student|board|advisor|regional|district|branch|sales|marketing|human resources|\bhr\b|"
                 r"president of (the )?(association|club|board|chamber|pta|hoa)", re.I)
def industry(p):
    blob = " ".join([p["company"], p["industry"], " ".join(r["industry"] for r in p["all"])])
    li = " ".join(r["industry"] if r["src"] == "GetLeads" else " ".join(r["industry"].split("|")[1:]) for r in p["all"])
    if re.search(r"manufactur", li, re.I) and not re.search(r"construct|auto repair|real estate|retail", li + " " + p["company"], re.I): return "Manufacturing"
    if re.search(r"real estate|leasing", blob, re.I) and re.search(r"propert(y|ies)|management|leasing|rentals?|apartment", p["company"], re.I) and not re.search(r"mortgage|title|realty$", p["company"], re.I): return "Property management"
    for name, rx in IND:
        if name == "Manufacturing": continue
        if name == "Insurance agencies":
            if re.search(r"insurance", blob, re.I) and not re.search(r"carrier|underwrit|reinsur", blob, re.I): return name
            continue
        if rx.search(blob): return name
    return ""
def why(p):
    if not p["company"] or BAD_CO.search(p["company"]): return "no/unsuitable company"
    ind = industry(p)
    if not ind: return "other industry"
    if p["size"] and p["size"] > 500: return "over 500 employees"
    if p["size_band"] and re.match(r"(501|1001|5001|10001)", p["size_band"]): return "over 500 employees"
    t = p["title"]
    if NEG.search(t): return "title not a buyer"
    ok = OWNER.search(t) or (ind in ("CPAs and accounting", "Law firms") and PARTNER.search(t)) or (ind == "Manufacturing" and CFO.search(t))
    if not ok: return "title not owner/MP/president (or CFO in manufacturing)"
    return ""
drops = collections.Counter(); keep = []
for p in people:
    w = why(p)
    if w: drops[w] += 1
    else: p["ind"] = industry(p); keep.append(p)
print("rows", len(rows), "unique", len(people)); print(drops.most_common())
print("MARKET", len(keep), "companies", len({cokey(p) for p in keep}))
print(collections.Counter(p["ind"] for p in keep)); print(collections.Counter(fold(p["city"]).title() for p in keep))
print(collections.Counter((p["ind"], fold(p["city"]).title()) for p in keep))
json.dump([{k: v for k, v in p.items() if k != "all"} for p in keep], open("todd_market.json", "w"), default=str)
import random; random.seed(5)
for p in random.sample(keep, 30): print(" ", p["ind"], "|", p["title"], "|", p["company"], p["domain"], p["size"], "|", loc(p), "|", p["emails"], p["srcs"])
