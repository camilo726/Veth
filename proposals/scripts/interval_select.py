import sys; sys.path.insert(0, "../scripts")
from select_lib import *
from interval_rules import why_drop, vertical, big_company
random.seed(21)
# Large pest control firms known from recent PCT Top 100 lists (approximate: the official 2026 list could not be downloaded)
PCT = re.compile(r"rollins|orkin|hometeam|northwest exterminating|clark pest|western pest|waltham|critter control|fox pest|aardwolf|rentokil|terminix|ehrlich|presto-x|"
                 r"anticimex|aptive|arrow exterminators|massey services|truly nolen|cook'?s pest|hawx|plunkett|senske|certus|environmental pest service|hoskins|viking pest|"
                 r"dodson|bulwark|abc home|hulett|turner pest|knockout pest|sprague|isotech|gregory pest|edge pest|native pest|home paramount|abell|catseye|wil-kil|"
                 r"rose pest|mccall|burns pest|lloyd pest|dewey pest|thomas pest|bug doctor|hughes exterminators|proforce|greenix|aruza|allgood|pointe pest|inspect-all|"
                 r"stern environmental|mchale|alterra|nader'?s|bullseye|aspen pest|moxie|united pest|pestmaster|mosquito joe|mosquito squad|mosquito authority|"
                 r"spidexx|okolona|dugas|waynes|j\.?c\.? ehrlich|black pest|guardian pest|copesan|good news pest|blue beetle|natran|ecoshield|smithereen|preventive pest|"
                 r"rottler|assured environments|bug busters|nozzle nolen|trugreen|pest pros|knox pest|haynes|ferguson pest|alder", re.I)
gl = [prep(p) for p in json.load(open("interval_gl_market.json"))]
msn = json.load(open("interval_ms_new_samples.json"))
ms_new = []
for v, rs in msn.items():
    for r in rs: r["srcs"] = ["Moltsets"]; r["emails"] = [r["email"]] if r["email"] else []; r["vertical"] = v; ms_new.append(prep(r))
pool = gl + ms_new
def score(p):
    return (5 * bool(p["vertical"] == "Pest control" and PCT.search(p["company"] + " " + p["domain"])) + 3 * big_company(p)
            + 2 * any(name_ok(e, p["first"], p["last"]) and domain_ok(e, p["domain"], p["company"]) for e in p["emails"]) + bool(p["domain"]) + (len(p["srcs"]) > 1))
cands = [p for p in one_per_company(pool, score) if p["domain"] and st2(p["state"]) and len(st2(p["state"])) == 2]
picked = []
for v, n in (("Pest control", 90), ("Lawn care", 55), ("HVAC", 55), ("Plumbing", 55)):
    vs = sorted([p for p in cands if p["vertical"] == v], key=lambda p: (-score(p), random.random()))
    top = [p for p in vs if score(p) >= 5][:40]                      # PCT-type and large companies first
    rest = [p for p in vs if p not in top]; random.shuffle(rest)
    rest.sort(key=lambda p: -score(p) // 2)
    picked += (top + rest)[:n]
print("candidates", len(cands), "picked", len(picked), collections.Counter(p["vertical"] for p in picked),
      "PCT-type", sum(1 for p in picked if PCT.search(p["company"] + " " + p["domain"])), "large", sum(1 for p in picked if big_company(p)))
find_emails(picked)
json.dump(picked, open("interval_candidates.json", "w"), default=str, indent=0)
