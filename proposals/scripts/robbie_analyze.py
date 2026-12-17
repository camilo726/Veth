"""Mighty Moving market: property/community/building managers at residential buildings and managing brokers, Chicago and Nashville."""
import sys, re, json, collections; sys.path.insert(0, "../scripts")
from common import *
rows = [r for r in load("robbie") if fold(r["city"]).strip() in ("chicago", "nashville")]
people = dedupe(rows)
RE_IND = re.compile(r"real estate|leasing|property management|residential", re.I)
RE_CO = re.compile(r"propert|apartment|residen|living|tower|lofts?\b|realty|real estate|management|condo|place|plaza|park|greystar|related|lincoln|firstservice|"
                    r"draper|waterton|bozzuto|habitat|kass|gables|hines|crescent|bell partners|cortland|maa\b|camden|willow bridge|fairfield|asset living|"
                    r"riverside|rmk|sudler|lieberman|wolin|associa|kinzie|cagan|morguard|village green|greystone|aimco|equity residential|avalonbay", re.I)
BAD_CO = re.compile(r"self.?employed|freelance|retired|hotel|restaurant|hospital|university|college|school|church|bank|starbucks|target|walmart|amazon|"
                    r"cvs|walgreens|chipotle|mcdonald|kroger|publix|apple\b|verizon|t-mobile|at&t|enterprise rent|hertz|ups\b|fedex|fitness|gym|salon|"
                    r"storage|public storage|cubesmart|extra space|movers|moving|two men|u-haul|westin|marriott|hilton|hyatt|lodging|inn\b|suites|cowork|regus|"
                    r"tanger|outlet|mall\b|cbre|jll|cushman|colliers|newmark|senior living|living center|nursing|assisted|memory care|church|ymca", re.I)
PM_T = re.compile(r"\b(property|community|building|association|residential property|portfolio|general)\s+manager\b|\bgeneral manager\b", re.I)
BR_T = re.compile(r"managing broker|designated (managing )?broker|principal broker|broker[ /-]*owner|owner[ /-]*broker|branch manager", re.I)
NEG = re.compile(r"assistant|assitant|asst|associate|leasing|intern|student|former|retired|trainee|regional|vice president|\bvp\b|marketing|sales manager|maintenance|"
                 r"facilities|assets? manager|project|construction|loan|mortgage|insurance|investment|hotel|restaurant|store|retail|food|bar\b|kitchen", re.I)
REALTY = re.compile(r"realty|real estate|realtors?|properties|homes|compass|coldwell|keller williams|re/?max|baird|warner|@properties|berkshire hathaway|sotheby|"
                    r"century 21|exp realty|redfin|jameson|koenig|dream town|fulton grace|vylla|parks|zeitlin|benchmark|pilkerton|crye|reliant|village|onward|"
                    r"fridrich|bradford|synergy|engel|douglas elliman|exit", re.I)
RESI = re.compile(r"residen|living|apartment|condo|lofts?\b|tower|flats\b|homes\b|communit|association|golub|habitat|draper|waterton|bozzuto|greystar|"
                  r"related|lincoln property|cortland|camden|\bmaa\b|morgan properties|asset living|connor group|rangewater|drucker|fore property|firemark|optima|"
                  r"cagan|lieberman|kass|wolin|sudler|firstservice|associa|vesta|foster|sheridan|wilcox|root realty|group fox|monument|prairie shores|schermerhorn|"
                  r"kairos|charles hawkins|twg|willow bridge|village green|bell partners|gables|cushman", re.I)
COMM = re.compile(r"regency|link logistics|\blba\b|tishman|hines|acadia|remedy|healthcare|health properties|anchor health|shorenstein|stream realty|gaedeke|wework|"
                  r"purestar|abm|kemper|arcis|canlan|warespace|scholl|westward|corporate housing|restoration|fidelis|farbman|hiffman|frontline|mccaffery|wilkow|"
                  r"feil|unico|boyle|schatten|realty trust|\bnts\b|key real estate|sun development|industrial|logistics|retail|office|medical|golf|sports|"
                  r"shopping|center|storage|hotel|hospitality|cowork|lease killers|locat", re.I)
def why(p):
    if not p["company"] or BAD_CO.search(p["company"]): return "unsuitable company"
    t, blob = p["title"], " ".join([p["industry"], p["company"]])
    if NEG.search(t): return "title"
    if BR_T.search(t):
        if not (REALTY.search(p["company"]) or re.search(r"real estate agents|real estate", p["industry"], re.I)): return "broker: not a realty office"
        return "BR"
    if PM_T.search(t):
        if re.search(r"general manager", t, re.I) and not re.search(r"real estate|leasing|residential|property management", p["industry"], re.I): return "GM outside real estate"
        if not (RE_IND.search(p["industry"]) or RE_CO.search(p["company"])): return "PM: not residential real estate"
        if re.search(r"commercial|industrial|retail|office|self storage|single.?family|student", p["company"] + " " + t, re.I) or COMM.search(p["company"] + " " + p["domain"]): return "PM: not residential high-rise"
        if not RESI.search(p["company"] + " " + p["domain"]): return "PM: no residential signal"
        return "PM"
    return "title"
drops = collections.Counter(); keep = []
for p in people:
    w = why(p)
    if w in ("PM", "BR"):
        p["seg"] = ("High-rise property managers" if w == "PM" else "Managing brokers"); p["metro"] = fold(p["city"]).strip().title(); keep.append(p)
    else: drops[w] += 1
print("rows", len(rows), "unique", len(people)); print(drops.most_common())
print("MARKET", len(keep), "companies", len({cokey(p) for p in keep}))
print(collections.Counter((p["seg"], p["metro"]) for p in keep))
json.dump([{k: v for k, v in p.items() if k != "all"} for p in keep], open("robbie_market.json", "w"), default=str)
import random; random.seed(3)
for p in random.sample(keep, 40): print(" ", p["seg"][:9], p["metro"], "|", p["title"], "|", p["company"], p["domain"], p["size"], "|", p["industry"][:30])
