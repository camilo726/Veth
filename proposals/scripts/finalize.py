import sys, json, re, collections, random, glob; sys.path.insert(0, "../scripts")
from select_lib import *
from emails import name_ok, domain_ok
random.seed(41)
OUT = "/home/user/Veth/proposals/"
DARREN_NOT_PRACTICE = re.compile(r"\blab\b|laborator|billing|billers|mastery|media|consult|surgical care|surgery center|community clinic|virtual|future tight|dallas direct", re.I)
HAND_DROP = re.compile(
    # Interval: not lawn-care / HVAC / plumbing service companies
    r"irrigation|ag & turf|memorial|cemeter|funeral|mortuar|park lawn|village of|lawn (&|and) garden|wesco turf|finch turf|advanced turf|smith turf|"
    r"advanced cooling tech|applied process cooling|eads cooling|plumbing parts|"
    # Todd: not in the five industries, or not an owner-type buyer
    r"rockwall marine|dealercloud|finclore|cultro|james management|bostick|tex ?zen|rubio digital|bancleasing|eagle leasing|msg leasing|property presto|"
    r"strategic recruiting|patriot claims|yellow dog|first national title|optima financial|sterling national|spy centre|realtime group|brady waters|"
    r"pacific technical|salvatori|lighting and power|cates control|sigma four|gdmi|maxdao|campat|g ci tech|chartered financial|peak profit|nex gen finance|2021 training|connect mga|alb insurance|delta t digital|sea breeze|amp ?think|provitas|rx ?edo|qin flow|arboleaf|global gourmet|fairtax|rental property u|bcbs|clearview pharma|rd management|kalahari|floway", re.I)
def ok(c):
    e = c.get("email_found")
    if HAND_DROP.search(c["company"]) or len(re.sub(r"[^A-Za-z]", "", c["first"])) < 2 or re.search(r"vice.?president|\bsvp\b", c["title"], re.I) and not re.search(r"financ|customer|client", c["title"], re.I): return False
    if c.get("grp") == "all" and DARREN_NOT_PRACTICE.search(c["company"] + " " + c["domain"]): return False
    return bool(e and c.get("verified") is True and name_ok(e, c["first"], c["last"]) and domain_ok(e, c["domain"], c["company"]) and c["first"] and c["last"])
def finish(key, cands, n_by_group, groupf, rowf, fullcols, fullf):
    good = [c for c in cands if ok(c)]
    seen_e, seen_n, uniq = set(), set(), []
    for c in good:                                   # dedupe: email, then name + company
        nk = namekey(c) + "@" + cokey(c)
        if c["email_found"] in seen_e or nk in seen_n: continue
        seen_e.add(c["email_found"]); seen_n.add(nk); uniq.append(c)
    one = {}
    for c in uniq: one.setdefault(cokey(c), c)       # one person per company
    good = list(one.values())
    picked = []
    for g, n in n_by_group:
        gs = [c for c in good if groupf(c) == g]; picked += gs[:n]
    rows = [rowf(c) for c in picked]
    json.dump(rows, open(OUT + f"{key}_rows.json", "w"), ensure_ascii=False, indent=0)
    write_full_csv(OUT + f"{key}_list_full.csv", [fullf(c) for c in picked], fullcols)
    print(key, "verified+checked:", len(good), "-> rows:", len(rows), collections.Counter(groupf(c) for c in picked))
    return picked
def srcs(c): return "+".join(c.get("srcs") or [c.get("src", "")])
# ---------- Darren
d = json.load(open("darren_candidates.json"))
for c in d: c["grp"] = "all"
dp = finish("darren", d, [("all", 100)], lambda c: c["grp"],
    lambda c: [short_name(c), nice_title(c["title"]), nice(c["company"]), str(c.get("doctors") or 1), loc(c), mask(c["email_found"])],
    ["first_name", "last_name", "title", "practice", "doctors_found", "city", "state", "domain", "email", "email_source", "verified_by", "linkedin", "data_sources"],
    lambda c: [c["first"], c["last"], c["title"], c["company"], c.get("doctors") or 1, c["city"], st2(c["state"]), c["domain"], c["email_found"], c["email_source"], "Findymail verifier", ("https://www.linkedin.com/in/" + c["linkedin"]) if c["linkedin"] else "", srcs(c)])
# ---------- Interval (pest first: large / PCT-type firms were ranked first at selection)
iv = json.load(open("interval_candidates.json"))
ip = finish("interval", iv, [("Pest control", 40), ("Lawn care", 20), ("HVAC", 20), ("Plumbing", 20)], lambda c: c["vertical"],
    lambda c: [short_name(c), nice_title(c["title"]), nice(c["company"]), c["vertical"], loc(c), mask(c["email_found"])],
    ["first_name", "last_name", "title", "company", "vertical", "employees", "city", "state", "domain", "email", "email_source", "verified_by", "linkedin", "data_sources"],
    lambda c: [c["first"], c["last"], c["title"], c["company"], c["vertical"], c.get("size") or c.get("size_band") or "", c["city"], st2(c["state"]), c["domain"], c["email_found"], c["email_source"], "Findymail verifier", ("https://www.linkedin.com/in/" + c["linkedin"]) if c["linkedin"] else "", srcs(c)])
# ---------- Todd
td = json.load(open("todd_candidates.json"))
tp = finish("todd", td, [("CPAs and accounting", 20), ("Law firms", 20), ("Property management", 20), ("Insurance agencies", 20), ("Manufacturing", 20)], lambda c: c["ind"],
    lambda c: [short_name(c), nice_title(c["title"]), nice(c["company"]), c["ind"], fold(c["city"]).title(), mask(c["email_found"])],
    ["first_name", "last_name", "title", "company", "industry", "city", "state", "company_hq_in_territory", "domain", "email", "email_source", "verified_by", "linkedin", "data_sources"],
    lambda c: [c["first"], c["last"], c["title"], c["company"], c["ind"], fold(c["city"]).title(), "TX", {True: "yes", None: "unknown"}.get(c.get("hq_in"), "no"), c["domain"], c["email_found"], c["email_source"], "Findymail verifier", ("https://www.linkedin.com/in/" + c["linkedin"]) if c["linkedin"] else "", srcs(c)])
for k, rows in (("darren", dp), ("interval", ip), ("todd", tp)):
    print("\n==", k)
    for c in rows: print(" ", " | ".join(str(x) for x in [c["first"], c["last"], c["title"], c["company"], c.get("doctors", c.get("vertical", c.get("ind"))), loc(c), c["email_found"], c.get("size")]))
