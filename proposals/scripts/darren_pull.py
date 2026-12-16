import sys; sys.path.insert(0, "../scripts")
from pull import *
US = {"countries": ["United States"]}
POD_T = ["Podiatrist", "Podiatric", "DPM", "Podiatry"]
OWN_T = ["Owner", "President", "Founder", "Co-Founder", "Partner", "CEO", "Managing", "Medical Director", "Principal", "Chief"]
gl_rows = gl_export(dict(US, job_titles=POD_T), "darren_podtitles")
for kw in ["Podiatry", "Podiatric", "Foot & Ankle", "Foot and Ankle", "Foot Care", "Foot Specialists", "Foot Center", "Foot Clinic", "Foot Doctor"]:
    gl_rows += gl_export(dict(US, company_name=kw, job_titles=OWN_T), "darren_co_" + kw.replace(" ", "_").replace("&", "and"))
ms_rows = []
for t in ["podiatrist", "podiatric", "DPM", "podiatry"]:
    ms_rows += ms_pull({"title": [t], "country": "United States"}, "darren_t_" + t)
for kw in ["Podiatry", "Podiatric", "Foot Ankle", "Foot Care", "Foot Specialists", "Foot Center", "Foot Clinic"]:
    ms_rows += ms_pull({"company": kw, "country": "United States", "seniority": ["Owner", "Partner", "C Suite"]}, "darren_co_" + kw.replace(" ", "_"))
print("GL", len(gl_rows), "MS", len(ms_rows))
