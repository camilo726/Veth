import re, json, glob, unicodedata
from pull import norm_gl, norm_ms

def load(prefix):
    rows = []
    for f in sorted(glob.glob(f"raw/gl_{prefix}*.json")): rows += [norm_gl(r) for r in json.load(open(f))]
    for f in sorted(glob.glob(f"raw/ms_{prefix}*.json")): rows += [norm_ms(r) for r in json.load(open(f))]
    return rows

def fold(s): return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
SUFFIX = r"\b(inc|llc|pllc|pc|p\.c|pa|p\.a|ltd|corp|corporation|company|co|group|the|of|and|dba|lp|llp|ltd)\b"
def cokey(r):
    if r["domain"] and not re.search(r"(linkedin|facebook|gmail|yahoo|hotmail|outlook|aol|business\.site|wixsite|godaddysites|google)\.", r["domain"]):
        return "d:" + r["domain"]
    n = re.sub(SUFFIX, " ", fold(r["company"]).replace("&", " and ")); n = re.sub(r"[^a-z0-9]+", "", n)
    return "n:" + n if n else ""
def namekey(r): return re.sub(r"[^a-z]", "", fold(r["first"])) + "|" + re.sub(r"[^a-z]", "", fold(r["last"]).split(",")[0])

def dedupe(rows):
    """Merge duplicates: same email, then same name + company, then same LinkedIn profile. Returns list of merged people."""
    parent = list(range(len(rows)))
    def find(i):
        while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
        return i
    def union(a, b): parent[find(a)] = find(b)
    for keyf in (lambda r: r["email"], lambda r: (namekey(r) + "@" + cokey(r)) if cokey(r) and len(namekey(r)) > 3 else "", lambda r: r["linkedin"]):
        seen = {}
        for i, r in enumerate(rows):
            k = keyf(r)
            if k:
                if k in seen: union(i, seen[k])
                else: seen[k] = i
    groups = {}
    for i in range(len(rows)): groups.setdefault(find(i), []).append(rows[i])
    out = []
    for g in groups.values():
        g.sort(key=lambda r: (r["src"] != "Moltsets", not r["email"]))  # prefer a record that has an email
        m = dict(g[0]); m["srcs"] = sorted({r["src"] for r in g}); m["all"] = g
        for f in ("domain", "email", "city", "state", "company", "linkedin", "title", "revenue", "industry", "headline"):
            if not m.get(f): m[f] = next((r[f] for r in g if r.get(f)), "")
        m["size"] = max([r["size"] for r in g if r.get("size")] or [None]) if any(r.get("size") for r in g) else None
        m["size_band"] = next((r["size_band"] for r in g if r.get("size_band")), "")
        m["emails"] = sorted({r["email"] for r in g if r["email"]})
        out.append(m)
    return out

def mask(email):
    local, dom = email.split("@", 1)
    return local[0] + "•" * (len(local) - 1) + "@" + dom
def last_initial(last):
    l = re.sub(r"[^A-Za-z]", "", fold(last).split(",")[0].split()[0] if last.strip() else "")
    return (l[0].upper() + ".") if l else ""
def short_name(r): return f"{r['first'].strip().title() if r['first'].isupper() or r['first'].islower() else r['first'].strip()} {last_initial(r['last'])}"

US_ABBR = {"Alabama":"AL","Alaska":"AK","Arizona":"AZ","Arkansas":"AR","California":"CA","Colorado":"CO","Connecticut":"CT","Delaware":"DE","District of Columbia":"DC","Florida":"FL","Georgia":"GA","Hawaii":"HI","Idaho":"ID","Illinois":"IL","Indiana":"IN","Iowa":"IA","Kansas":"KS","Kentucky":"KY","Louisiana":"LA","Maine":"ME","Maryland":"MD","Massachusetts":"MA","Michigan":"MI","Minnesota":"MN","Mississippi":"MS","Missouri":"MO","Montana":"MT","Nebraska":"NE","Nevada":"NV","New Hampshire":"NH","New Jersey":"NJ","New Mexico":"NM","New York":"NY","North Carolina":"NC","North Dakota":"ND","Ohio":"OH","Oklahoma":"OK","Oregon":"OR","Pennsylvania":"PA","Rhode Island":"RI","South Carolina":"SC","South Dakota":"SD","Tennessee":"TN","Texas":"TX","Utah":"UT","Vermont":"VT","Virginia":"VA","Washington":"WA","West Virginia":"WV","Wisconsin":"WI","Wyoming":"WY"}
def st2(s): return US_ABBR.get((s or "").strip(), (s or "").strip().upper() if len((s or "").strip()) == 2 else (s or "").strip())
def loc(r): return ", ".join(x for x in [r["city"].strip(), st2(r["state"])] if x)

CRED = re.compile(r"\b(dpm|d\.p\.m\.?|md|m\.d\.?|do|cpa|c\.p\.a\.?|jd|j\.d\.?|esq\.?|phd|mba|facfas|faca?s|abpm|cfp|clu|chfc|cic|cpcu|aai|llm|pe|p\.e\.?|cpm|ccim|rpa|arm|mha|ms|ma|bs|ba|ii|iii|iv|jr\.?|sr\.?)\b\.?", re.I)
def clean_part(s):
    s = re.sub(r"\(.*?\)|\[.*?\]|\".*?\"", " ", s or ""); s = s.split(",")[0]
    s = CRED.sub(" ", s); s = re.sub(r"[^\w\s'\-\.]", " ", s, flags=re.U); s = re.sub(r"\s+", " ", s).strip(" .-")
    return s
def nice(s):
    s = re.sub(r"\s+", " ", (s or "").strip())
    if s.isupper() or s.islower():
        s = " ".join(w if re.fullmatch(r"(LLC|PLLC|PC|PA|HVAC|CPA|CPAS|USA|DFW|II|III|LLP|AC|A/C)", w.upper()) and w.isupper() == False and False else
                     (w.upper() if w.upper() in ("LLC", "PLLC", "PC", "P.C.", "PA", "P.A.", "HVAC", "CPA", "CPAS", "USA", "DFW", "II", "III", "LLP", "AC", "A/C", "DPM") else w.capitalize()) for w in s.split(" "))
    s = re.sub(r"\bLlc\b", "LLC", s); s = re.sub(r"\bPllc\b", "PLLC", s); s = re.sub(r"\bHvac\b", "HVAC", s); s = re.sub(r"\bCpa(s?)\b", r"CPA\1", s)
    s = re.sub(r"\bInc\b(?!\.)", "Inc.", s); s = re.sub(r"\bP\.c\b\.?", "P.C.", s); s = re.sub(r"\bLlp\b", "LLP", s); s = re.sub(r"\bDpm\b", "DPM", s)
    return s.replace("’", "'")
def nice_title(t):
    t = re.sub(r"\s+", " ", (t or "").strip()).strip(" ,|-")
    t = re.split(r"\s+(at|@)\s+|\s*[|;]\s*", t)[0].strip(" ,-")
    if t.isupper() or t.islower(): t = " ".join(w.upper() if w.upper() in ("CEO", "CFO", "COO", "DPM", "VP", "CPA", "HVAC", "GM", "LLC") else w.capitalize() for w in t.split())
    t = re.sub(r"\bCeo\b", "CEO", t); t = re.sub(r"\bCfo\b", "CFO", t); t = re.sub(r"\bDpm\b", "DPM", t); t = re.sub(r"\bVp\b", "VP", t)
    return t[:60]
