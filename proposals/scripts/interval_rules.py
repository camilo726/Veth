import re
VERT = [("Pest control", re.compile(r"\bpests?\b|termite|extermina|mosquito", re.I)),
        ("Lawn care", re.compile(r"\blawns?\b|lawncare|\bturf\b", re.I)),
        ("HVAC", re.compile(r"\bhvac\b|heating|air ?condition|\bcooling\b|heat(ing)? (&|and) air", re.I)),
        ("Plumbing", re.compile(r"plumb|\brooter\b|\bdrains?\b|drain cleaning|sewer", re.I))]
NOT_SERVICE = re.compile(r"suppl(y|ies)|distribut|manufactur|wholesale|association|\bassn\b|software|magazine|media|\bequipment|university|college|budapest|"
                         r"products|rental|synthetic|artificial|mower|tractor|garden center|golf|racing|sod\b|turf farm|seed|\bclub\b|cooling tower|data center|liquid cooling|thermal|"
                         r"propane|\bfuel|\boil\b|energy|solar|insurance|bank|capital|partners fund|consult|marketing|staffing|recruit|academy|school|institute|"
                         r"government|county|city of|state of|department|\bdept\b|district|authority|hospital|health|realty|real estate|foundation|ministr|church", re.I)
SMALL = re.compile(r"\bowner\b|co-?owner|\bpresident\b|general manager|\bceo\b|chief executive|founder|\bprincipal\b|managing partner|proprietor", re.I)
BIG = re.compile(r"\bcfo\b|chief financial|controller|comptroller|(vp|vice president|svp|evp|director|head|chief).{0,25}financ|financ.{0,10}(director|vp|vice president)|"
                 r"(vp|vice president|svp|evp|director|head|chief|leader).{0,25}(customer|client) (experience|success|care|service)|"
                 r"(customer|client) (experience|success|care|service).{0,15}(director|vp|vice president|head|leader)|chief customer|\bcxo\b", re.I)
NEG = re.compile(r"vice president(?!.{0,25}(financ|customer|client))|\bvp\b(?!.{0,25}(financ|customer|client))|assistant|former|\bpast\b|retired|intern|student|"
                 r"regional|district|\barea\b|branch|franchise (business|development)|sales|marketing|board member|advisor", re.I)
BIGCO = 50
def vertical(company):
    hits = [(m.start(), v) for v, rx in VERT for m in [rx.search(company)] if m]
    return min(hits)[1] if hits else ""
def big_company(p):
    if p.get("size"): return p["size"] > BIGCO
    b = p.get("size_band") or ""
    return bool(re.match(r"(51|201|501|1001|5001|10001)", b))
def why_drop(p):
    co = p["company"]
    if not co: return "no company"
    if p["country"] and p["country"].lower() not in ("united states", "us", "usa"): return "not US"
    v = vertical(co)
    if not v: return "company name not in vertical"
    if NOT_SERVICE.search(co): return "not a service company"
    t = p["title"]
    if NEG.search(t): return "title not a buyer"
    if big_company(p):
        if not BIG.search(t): return "large company, title not finance/CX"
    else:
        if not SMALL.search(t): return "small company, title not owner/president/GM"
    return ""
