"""Testing Partners: people who own product compliance at US product companies (20-5,000 employees)."""
import sys; sys.path.insert(0, "../scripts")
from pull import *
A = ["Product Compliance","Compliance Engineer","Product Safety","Certification Manager","Product Certification","Regulatory Compliance Manager",
     "Director of Regulatory Compliance","Regulatory Compliance Director","Global Compliance"]
B = ["Director of Quality Assurance","Quality Assurance Director","VP Quality","Director of Quality","Regulatory Affairs Director",
     "Director of Regulatory Affairs","Regulatory Affairs Manager"]
gl_export({"countries": ["United States"], "job_titles": A, "employees_min": 20, "employees_max": 5000}, "zoe_a")
gl_export({"countries": ["United States"], "job_titles": B, "employees_min": 20, "employees_max": 5000}, "zoe_b")
