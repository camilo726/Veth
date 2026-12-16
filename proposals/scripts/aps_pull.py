"""APS: claims, risk and workers' comp leaders at US employers (500+ employees), not insurers/finance/government."""
import sys; sys.path.insert(0, "../scripts")
from pull import *
T = ["Risk Manager","Director of Risk Management","Risk Management Director","Workers Compensation Manager","Workers Compensation","Director of Claims",
     "Claims Manager","Risk and Insurance","VP Risk Management","Vice President Risk Management","Risk Management Manager","Corporate Risk Manager",
     "Head of Risk Management","Risk and Safety Manager","Claims Director","Senior Risk Manager"]
EX = ["Insurance","Financial Services","Banking","Investment Management","Investment Banking","Capital Markets","Venture Capital & Private Equity",
      "Government Administration","Higher Education","Law Practice","Legal Services","Management Consulting","Accounting","Military",
      "Computer & Network Security","Information Technology & Services","Computer Software","Primary/Secondary Education","Education Management",
      "Public Policy","Government Relations","Defense & Space","Utilities","Oil & Energy","Real Estate"]
gl_export({"countries": ["United States"], "job_titles": T, "exclude_industries": EX, "employees_min": 500}, "aps_main")
for t in ["Director of Risk Management", "Workers Compensation Manager", "Corporate Risk Manager", "Risk and Insurance Manager",
          "Director of Risk and Insurance", "Vice President Risk Management", "Workers Compensation Claims Manager"]:
    ms_pull({"country": "United States", "title": [t]}, "aps_" + t.replace(" ", "_"))
