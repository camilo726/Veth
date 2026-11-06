# Flybridge portfolio – event / trade show contacts (TigerPresentations)

**Request (Nov 3 inbox session):** Eric Miller (TigerPresentations) forwarded Flybridge's Fall '26 newsletter
and asked us to find who runs trade shows / events at the companies Flybridge supports, so we can market to them.

**Sources:** MoltSets (`search_people`, `search_companies`, `search_business_email_by_name`, `linkedin_to_business_email`)
and GetLeads (`/contacts/search`, `/enrich/from-linkedin`). No QuickEnrich (client-facing list).
Emails were checked with MillionVerifier; anything that bounced was removed.

## Method
1. Pulled every company named in the newsletter (exits, funding, partnerships, new investments).
2. Resolved domains: founder-name lookups in MoltSets for the new/seed companies, `search_companies` for the rest.
3. For each domain, pulled people in three tiers: (1) events, trade show, field or experiential marketing titles;
   (2) marketing, brand, comms or growth leaders; (3) founders and execs, used for small teams with no marketing hire.
4. Hand-screened the results: dropped contractors and AI-training gig workers who list micro1 as their employer,
   Aiera's "event verification" data roles (earnings-call events, not trade shows), interns, and stale records.
5. Filled in emails: MoltSets name+domain lookup → MoltSets LinkedIn→email → GetLeads enrich. Dropped emails
   whose domain doesn't belong to the company.

## Output
- `TigerPresentations - Flybridge Portfolio Event Contacts - Nov 2026.xlsx`: **Contacts** tab (42 people,
  17 companies, 28 with emails) and **Companies** tab (coverage, plus what was skipped and why).
- `contacts.csv`: same contacts as CSV.

Skipped: Alloy Enterprises, Portkey and TrojAI (acquired, now part of large enterprises). Not found: AACI, Cognitory, Taza, Tenor,
Morrow, Pitz, Tize, Milliray, Lumient, Lyra Space, Lumeria Labs (too new to show up in either database).

## Re-running
Scripts in `scripts/` read `MOLTSETS_API_KEY` / `GETLEADS_API_KEY` from the environment.
MoltSets search records share a 5-hour pool across the team account; check `get_account` first.

## Loaded into Woodpecker (Nov 6, 2026)
Miles confirmed these go into Tiger's existing campaign, even if they wait in the queue.
- Campaign: "Eric – Apple card tradeshow 4 – new mktg list (Oct 30)" (id 2498174), tag `#flybridge-nov2026`.
- Copy check: the copy only uses `{{FIRST_NAME}}` and makes no claim about the recipient (trade shows are
  phrased as "if you have trade shows coming up" / "other teams"), so it fits everyone on the list.
- Loaded 25. Not loaded: Sarah Josief (already in Tiger's account since Oct 30), Don Soffer (added the same day to
  campaign 2498111 by another fill, so he was removed from 2498174 to avoid a duplicate send), Anurag Choudhary
  (India; Tiger's list is US), and the 14 LinkedIn-only contacts.
