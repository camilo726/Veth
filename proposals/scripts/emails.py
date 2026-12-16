"""Email waterfall with cache: database email (if consistent) -> Findymail -> Icypeas. Blitz is out of records until Jan 3, 2027."""
import json, os, re, time
from concurrent.futures import ThreadPoolExecutor
from apis import findymail, icypeas
from common import fold
CACHE = "../work/email_cache.json"
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
GENERIC = re.compile(r"^(info|office|admin|contact|hello|help|support|sales|billing|frontdesk|front\.desk|reception|appointments?|scheduling|team|mail|service|customerservice|accounts?|ap|ar|hr|jobs|careers|marketing|accounting|payroll|noreply|no-reply|webmaster|manager|owner|staff)\d*$")
def tokens(s): return [t for t in re.split(r"[^a-z]+", fold(s)) if t]
def name_ok(email, first, last):
    loc = fold(email.split("@")[0]); f = "".join(tokens(first)[:1]); l = "".join(tokens(last.split(",")[0])[-1:]) if last.strip() else ""
    if GENERIC.match(loc) or not f: return False
    if len(f) >= 3 and f in loc: return True
    if l and len(l) >= 3 and l in loc: return True
    if l and (loc.startswith(f[0] + l[:3]) or loc.startswith(l[:3]) or loc == f[0] + l[0]): return True
    if f.startswith("dr") is False and loc.startswith("dr") and (l and l[:3] in loc or f[:3] in loc): return True
    return False
def domain_ok(email, domain, company):
    ed = email.split("@")[1].lower()
    if re.search(r"(gmail|yahoo|hotmail|outlook|aol|icloud|me|msn|live|comcast|att|sbcglobal|verizon|bellsouth|cox|charter|earthlink)\.", ed): return False
    if domain and (ed == domain or ed.endswith("." + domain) or domain.endswith("." + ed)): return True
    stem = re.sub(r"[^a-z]", "", ed.rsplit(".", 1)[0]); ct = [t for t in tokens(company) if len(t) >= 4 and t not in ("services", "service", "company", "group", "control", "associates", "center", "solutions", "pllc", "management", "insurance", "agency", "plumbing", "heating", "pest", "lawn", "care", "foot", "ankle", "podiatry", "firm", "law")]
    return bool(ct) and any(t in stem for t in ct)
def fm(first, last, dom_or_co):
    s, d = findymail("/api/search/name", {"name": f"{first} {last}", "domain": dom_or_co})
    return ((d or {}).get("contact") or {}).get("email") if s == 200 else None
def icy_submit(first, last, dom_or_co):
    s, d = icypeas("/email-search", {"firstname": first, "lastname": last, "domainOrCompany": dom_or_co})
    return (d.get("item") or {}).get("_id") if s == 200 else None
def icy_read(iid):
    for _ in range(40):
        time.sleep(3); s, r = icypeas("/bulk-single-searchs/read", {"id": iid})
        if not isinstance(r, dict): time.sleep(5); continue
        it = (r.get("items") or [{}])[0]
        if it.get("status") not in ("NONE", "SCHEDULED", "IN_PROGRESS", None):
            em = it.get("results", {}).get("emails") or []
            return em[0]["email"] if em and em[0].get("certainty") in ("ultra_sure", "sure", "probable", None) else (em[0]["email"] if em else None)
    return None
def find_emails(cands):
    """cands: list of dicts with first,last,domain,company,emails. Sets c['email_found'], c['email_source']."""
    def key(c): return f"{fold(c['first'])}|{fold(c['last'])}|{c['domain'] or fold(c['company'])}"
    todo = []
    for c in cands:
        db = [e for e in c.get("emails", []) if name_ok(e, c["first"], c["last"]) and domain_ok(e, c["domain"], c["company"])]
        if db: c["email_found"], c["email_source"] = db[0], c.get("db_src", "database"); continue
        k = key(c)
        if k in cache: c["email_found"], c["email_source"] = cache[k]; continue
        todo.append(c)
    print(f"  database emails used: {sum(1 for c in cands if c.get('email_source') not in (None, 'Findymail', 'Icypeas'))}, cached: {len(cands)-len(todo)}, to look up: {len(todo)}")
    def f1(c):
        e = fm(c["first"], c["last"], c["domain"] or c["company"]); return c, e
    with ThreadPoolExecutor(5) as ex:
        for c, e in ex.map(f1, todo):
            if e and name_ok(e, c["first"], c["last"]) and domain_ok(e, c["domain"], c["company"]): c["email_found"], c["email_source"] = e.lower(), "Findymail"
    for c in todo:
        if c.get("email_found"): cache[key(c)] = [c["email_found"], c["email_source"]]
    json.dump(cache, open(CACHE, "w"))
    rest = [c for c in todo if not c.get("email_found")]
    def sub(c):
        time.sleep(0.2); return (c, icy_submit(c["first"], c["last"], c["domain"] or c["company"]))
    ids = [sub(c) for c in rest]
    with ThreadPoolExecutor(4) as ex:
        for (c, _), e in zip(ids, ex.map(lambda x: icy_read(x[1]) if x[1] else None, ids)):
            if e and name_ok(e, c["first"], c["last"]) and domain_ok(e, c["domain"], c["company"]): c["email_found"], c["email_source"] = e.lower(), "Icypeas"
    for c in todo: cache[key(c)] = [c.get("email_found"), c.get("email_source")]
    json.dump(cache, open(CACHE, "w"))
    print(f"  found: {sum(1 for c in cands if c.get('email_found'))}/{len(cands)} ", {s: sum(1 for c in cands if c.get('email_source') == s) for s in {c.get('email_source') for c in cands}})
