import json, re, random, collections, csv
from common import *
from emails import find_emails, name_ok, domain_ok
def prep(p):
    p = dict(p); p["first"] = clean_part(p["first"]).split(" ")[0] if clean_part(p["first"]) else ""
    p["last"] = clean_part(p["last"]); p["db_src"] = "+".join(p.get("srcs", [])) or p["src"]
    if p["last"]: p["last"] = p["last"].split(" ")[-1] if len(p["last"].split(" ")) > 1 and len(p["last"].split(" ")[-1]) > 2 else p["last"]
    return p
def one_per_company(pool, score):
    best = {}
    for p in pool:
        k = cokey(p)
        if not k or not p["first"] or not p["last"]: continue
        if k not in best or score(p) > score(best[k]): best[k] = p
    return list(best.values())
def write_full_csv(path, rows, cols):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(cols); w.writerows(rows)
