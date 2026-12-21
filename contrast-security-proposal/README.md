# Contrast Security (Shay Mowlem): proposal + free CISO sample list

**Context:** Intro call Mon Dec 21, 2026 (Camilo; Miles invited). Wispr: "Veth Group + Contrast Security: Intro Call (Shay Mowlem)".
Shay came in through Miles's gifting email ("Stubborn Seed on us?", $200 restaurant card).

## Deliverables
- Proposal page (private artifact until shared from claude.ai): https://claude.ai/artifact/JesRyaMv9REuQS2TQjq6ug
  - Local copy: `index.html` (built from `scripts/template.html` + `scripts/content.py`).
  - Layout copied from our recent proposal template (Anansi Cyber page). The MonetizationOS page itself can't be opened outside Miles's account.
- Free sample list: `Contrast Security - CISO Sample List - Dec 2026.xlsx` (+ `contrast-ciso-sample-list.csv`).
  91 CISOs, one per company, US, mostly 500–10,000+ employees: 42 SaaS/software, 22 fintech/finance/insurance, 15 healthtech, 12 e-commerce/consumer.

## How the list was built
1. **Blitz could not be used:** the account is at 0 records until Jan 3, 2027 (fair-use limit reached).
2. Prospects from **MoltSets** `search_people`: CISO titles, US, 501+ employees, by LinkedIn industry. Hand-screened:
   dropped deputy/field/virtual/regional CISOs, security vendors and AST/AppSec competitors (Synopsys, Perforce, GitHub,
   Cisco, McAfee, Gen, Delinea, Keeper, Forcepoint, Veeam, Sumo Logic, Cribl, SolarWinds, identity vendors), MSP tools,
   mega-caps, and duplicates. One person per company.
3. Emails: **Findymail** (LinkedIn URL, then name + domain), **Icypeas** for misses. No Quick Enrich.
4. Verification: **MillionVerifier has 0 credits**, so every email was verified with **Findymail's verifier** instead
   (`verified: true` only). Re-run through MillionVerifier once credits are added if required.
5. Removed 4 people whose emails showed they'd moved (Blackbaud → Zscaler, RingCentral → Riscosity, Aledade → Zelda Security,
   National Debt Relief), and GoDaddy (full name not confirmable).
