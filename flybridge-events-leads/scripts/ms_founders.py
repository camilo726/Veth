import json, sys
sys.path.insert(0,'.')
from ms import call
F=[("Freight Hero","Andre Martins Filho"),("Cortex","Vidhan Bhaiya"),("Cognitory","Yoav Segev"),("Cognitory","Yoav Anaki"),
("Taza","Pulkita Kini"),("Tenor","Subhrajit Chowdhury"),("Florence","Jialin Chen"),("Morrow","Yannis Melandinos"),
("ChurchAI","Iryll Roberto"),("Pitz","Natalia Salcedo"),("Riffle","Krithika Venkatesh"),("Numeral","Sam Ross"),
("Tize","David Burson"),("Milliray","Matthew Moore"),("Lumient","Jessie Zeng"),("Quadrant4","Becky Ann Hughes"),
("Lyra","Tanmayi Sai"),("Lumeria","Maryanne Alhallak"),("Andromeda","Grace Brown")]
out={}
for co,name in F:
    s,d=call("search_people",{"query":name,"company":co,"limit":3})
    rs=(d.get("results") or {}).get("results",[]) if isinstance(d,dict) and d.get("status")=="ok" else []
    if not rs:  # fallback: name only
        s,d=call("search_people",{"query":name+" "+co,"limit":5})
        rs=(d.get("results") or {}).get("results",[]) if isinstance(d,dict) and d.get("status")=="ok" else []
    out[co+"|"+name]=rs
    print("==",co,name,s, len(rs), "" if rs else str(d)[:200])
    for r in rs:
        c=r.get("company") or {}
        print("   ",r.get("full_name"),"|",r.get("title"),"|",c.get("name"),"|",c.get("domain"),"|",c.get("size"),"|",r.get("state"),r.get("country"),"|",r.get("business_email"))
json.dump(out,open("ms_founders.json","w"),indent=1)
