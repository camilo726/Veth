# Proposal sample lists: Darren McNutt, Interval, Todd Haness (Dec 16, 2026)

`python3 build.py` writes `darren.html`, `interval.html` and `todd.html` from `template.html`. Each page loads its
masked sample rows from `<client>_rows.json`. The full, unmasked lists (`<client>_list_full.csv`) are internal only.

| Client | Rows | Total market | How it was counted |
|---|---|---|---|
| Darren (independent podiatry owners, US) | 100 | 1,280 people (1,167 practices) | Full pull, Moltsets + GetLeads, duplicates removed |
| Interval (pest, lawn, HVAC, plumbing, US) | 100 | ~100,800 (estimate) | Full GetLeads pull + Moltsets sampled (500 records per vertical) |
| Todd (5 industries, Plano/Garland/Allen/Rockwall) | 92 | ~1,130 (estimate) | People in the 4 cities, adjusted by the share whose company HQ is in the territory |

Method: search Moltsets + GetLeads → rule filters (title, industry, size, not PE/hospital) → dedupe on email, then
name + company, then LinkedIn → one person per company → email waterfall (database email if it matches the name and
the company domain, then Findymail, then Icypeas) → Findymail verifier, keep `verified` only → hand review → mask.

Not used: Blitz (out of records until Jan 3, 2027), MillionVerifier (0 credits; Camilo approved Findymail's verifier
instead), Quick Enrich, Clay. Scripts are in `scripts/`; raw pulls and caches stay in `work/` (not committed).
