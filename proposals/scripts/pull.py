"""Pull helpers: GetLeads CSV export and Moltsets paged search (partitioned by state past the 10,000 cap)."""
import csv, io, json, time, os, re, requests
def li_slug(u):
    m = re.search(r"/in/([^/?#]+)", u or ""); return m.group(1).lower() if m else ""
from concurrent.futures import ThreadPoolExecutor
from apis import gl, ms

GL_COLS = ["first_name","last_name","full_name","current_title","seniority_level","company_name","current_employer","company_domain",
           "current_employer_website","company_industry","employee_count_range","linkedin_employee_count_exact","revenue_range",
           "contact_city","contact_state","contact_country","company_hq_city","linkedin_url","work_email","email_status","linkedin_headline"]
STATES = ["Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut","Delaware","District of Columbia","Florida","Georgia",
 "Hawaii","Idaho","Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan","Minnesota",
 "Mississippi","Missouri","Montana","Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota",
 "Ohio","Oklahoma","Oregon","Pennsylvania","Rhode Island","South Carolina","South Dakota","Tennessee","Texas","Utah","Vermont","Virginia",
 "Washington","West Virginia","Wisconsin","Wyoming"]

def gl_count(filters):
    s, d = gl("/api/v1/contacts/search/count", {"filters": filters})
    assert s == 200, (s, d); return d["total_matching"]

def gl_export(filters, tag, cache_dir="raw"):
    os.makedirs(cache_dir, exist_ok=True); path = f"{cache_dir}/gl_{tag}.json"
    if os.path.exists(path): return json.load(open(path))
    s, d = gl("/api/v1/contacts/search/export", {"filters": filters, "columns": GL_COLS, "max_rows": 50000})
    assert s in (200, 201, 202), (s, d); eid = d["export_id"]
    for _ in range(240):
        time.sleep(5); s, d = gl(f"/api/v1/contacts/search/export/{eid}")
        if d.get("job_status") in ("completed", "failed"): break
    assert d.get("job_status") == "completed", d
    rows = list(csv.DictReader(io.StringIO(requests.get(d["export_url"], timeout=300).text)))
    for r in rows: r["_src"] = "GetLeads"; r["_seg"] = tag
    json.dump(rows, open(path, "w")); print(f"  GL {tag}: {len(rows)} rows"); return rows

def _ms_page(body, off):
    s, d = ms("search_people", dict(body, limit=25, offset=off))
    if s != 200 or d.get("status") not in ("ok", "not_found"): return None, 0
    r = d.get("results") or {}; return r.get("results", []) or [], r.get("total", 0) or 0

def ms_pull(body, tag, cache_dir="raw", workers=6):
    os.makedirs(cache_dir, exist_ok=True); path = f"{cache_dir}/ms_{tag}.json"
    if os.path.exists(path): return json.load(open(path))
    first, total = _ms_page(body, 0)
    if first is None: raise RuntimeError(f"MS failed {tag}")
    out = []
    if total >= 10000 and "state" not in body:
        print(f"  MS {tag}: total>=10000, partitioning by state")
        for st in STATES: out += ms_pull(dict(body, state=st), f"{tag}__{st.replace(' ','_')}", cache_dir, workers)
    else:
        out = list(first); offs = list(range(25, min(total, 10000), 25))
        with ThreadPoolExecutor(workers) as ex:
            for rs, _ in ex.map(lambda o: _ms_page(body, o), offs):
                out += rs or []
        for r in out: r["_src"] = "Moltsets"; r["_seg"] = tag
        print(f"  MS {tag}: {len(out)} of {total}")
    json.dump(out, open(path, "w")); return out

def norm_gl(r):
    dom = (r.get("company_domain") or r.get("current_employer_website") or "").lower().replace("www.", "").strip("/")
    emp = r.get("linkedin_employee_count_exact") or ""
    return dict(first=r.get("first_name","").strip(), last=r.get("last_name","").strip(), title=r.get("current_title","").strip(),
                company=(r.get("company_name") or r.get("current_employer") or "").strip(), domain=dom,
                industry=r.get("company_industry",""), size=int(float(emp)) if str(emp).replace('.','',1).isdigit() else None,
                size_band=r.get("employee_count_range",""), revenue=r.get("revenue_range",""), city=r.get("contact_city",""),
                state=r.get("contact_state",""), country=r.get("contact_country",""), linkedin=li_slug(r.get("linkedin_url")),
                email=(r.get("work_email") or "").lower().strip(), email_status=r.get("email_status",""), src="GetLeads", seg=r.get("_seg"),
                seniority=r.get("seniority_level",""), headline=r.get("linkedin_headline",""))

def norm_ms(r):
    c = r.get("company") or {}
    li = r.get("linkedin_url") or (("https://www.linkedin.com/in/" + r["_id"]) if r.get("_id") else "")
    return dict(first=(r.get("first_name") or "").strip(), last=(r.get("last_name") or "").strip(), title=(r.get("title") or "").strip(),
                company=(c.get("name") or "").strip(), domain=(c.get("domain") or "").lower(), industry=" | ".join([c.get("industry") or ""] + list(c.get("linkedin_industry") or [])),
                size=int(c["size"]) if str(c.get("size") or "").isdigit() else None, size_band="", revenue=c.get("revenue") or "",
                city=r.get("city") or "", state=r.get("state") or "", country=r.get("country") or "", linkedin=li_slug(li),
                email=(r.get("business_email") or "").lower().strip(), email_status=r.get("business_email_risk_score") or "", src="Moltsets",
                seg=r.get("_seg"), seniority=r.get("seniority") or "", headline=r.get("headline") or "", full=r.get("full_name") or "")
