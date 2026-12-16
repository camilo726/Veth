import sys; sys.path.insert(0, "../scripts")
from pull import *
from concurrent.futures import ThreadPoolExecutor
SMALL = ["Owner", "President", "General Manager", "CEO", "Founder", "Co-Founder", "Co-Owner", "Principal", "Managing Partner", "Chief Executive Officer"]
BIG = ["CFO", "Chief Financial Officer", "Controller", "VP Finance", "Vice President Finance", "Vice President of Finance", "Director of Finance",
       "Finance Director", "Customer Experience", "Customer Success", "Customer Care", "Client Experience", "Customer Service"]
KW = {"pest": ["Pest", "Termite", "Exterminating", "Exterminators", "Exterminator", "Mosquito"], "lawn": ["Lawn", "Turf", "Lawncare"],
      "hvac": ["HVAC", "Heating", "Air Conditioning", "Cooling"], "plumbing": ["Plumbing", "Plumber", "Plumbers", "Rooter", "Drain"]}
jobs = []
for v, kws in KW.items():
    for kw in kws:
        for lab, t in (("small", SMALL), ("big", BIG)):
            jobs.append((dict(countries=["United States"], company_name=kw, job_titles=t), f"interval_{v}_{kw.replace(' ', '_')}_{lab}"))
with ThreadPoolExecutor(4) as ex: res = list(ex.map(lambda j: gl_export(*j), jobs))
print("GL total rows", sum(len(r) for r in res))
