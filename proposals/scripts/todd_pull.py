import sys; sys.path.insert(0, "../scripts")
from pull import *
CITIES = ["Plano", "Garland", "Allen", "Rockwall"]
TITLES = ["Owner", "Co-Owner", "President", "Managing Partner", "Partner", "Founder", "Principal", "CEO", "Chief Executive Officer", "Managing Member",
          "Shareholder", "CFO", "Chief Financial Officer", "Managing Director", "Managing Attorney", "Broker", "Agency Owner", "Principal Agent"]
for c in CITIES:
    gl_export({"countries": ["United States"], "states": ["Texas"], "cities": [c], "job_titles": TITLES}, f"todd_{c}")
    ms_pull({"country": "United States", "state": "TX", "city": c, "seniority": ["Owner", "Partner", "C Suite"]}, f"todd_sen_{c}")
    ms_pull({"country": "United States", "state": "TX", "city": c, "title": ["CFO", "Chief Financial Officer", "Managing Partner", "Shareholder", "Principal", "Agency Owner"]}, f"todd_t_{c}")
