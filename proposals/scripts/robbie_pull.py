"""Mighty Moving: high-rise property managers and managing brokers in Chicago and Nashville."""
import sys; sys.path.insert(0, "../scripts")
from pull import *
PM = ["Property Manager","Community Manager","Building Manager","General Manager","Senior Property Manager","Residential Property Manager",
      "Association Manager","Community Association Manager"]
BR = ["Managing Broker","Designated Managing Broker","Principal Broker","Broker Owner","Managing Partner"]
for city, st in (("Chicago", "Illinois"), ("Nashville", "Tennessee")):
    gl_export({"countries": ["United States"], "states": [st], "cities": [city], "job_titles": PM}, f"robbie_pm_{city}")
    gl_export({"countries": ["United States"], "states": [st], "cities": [city], "job_titles": BR}, f"robbie_br_{city}")
