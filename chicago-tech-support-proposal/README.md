# Chicago Tech Support proposal (Veth Group)

This is a one-page proposal for Ray Young, President of Technology Support & Solutions, Inc. (Chicago Tech Support). It's for review on the follow-up call with Miles on Tue, Jan 19, 2027, 11:30 AM ET / 10:30 AM CT.

## Files

- `index.html`: the proposal page.
- `chicago-tech-support-sample-list.csv`: the 16-person sample list. It has no email addresses.
- `scripts/`: the page source and build files.
  - `template.html` and `rows.py` hold the page and list data.
  - `build.py` builds the page and the CSV (run it with `OUT=<folder>`).
  - `s.py` and `ms.py` are the MoltSets queries.
  - `shot.js` is the screenshot check.

## How the list was built

1. Candidates were pulled from MoltSets:
   - Chicago only.
   - Law firms and nonprofits with 11–200 employees.
   - Titles: operations, administrator, managing partner, executive director, finance and operations.
   - Quick Enrich was not used.
2. Personal injury firms, government bodies and legal-tech vendors were left out by hand.
3. Each person was checked by web search against a public page: their organization's own site, a press release, a news story or an industry profile. Anyone we couldn't confirm was left out, and so was anyone whose role had changed (for example, a retired executive director or a different title at the org). 16 people passed: 8 at law firms and 8 at nonprofits.
4. Employee counts are approximate ranges from MoltSets.

## Content rules followed

- The next meeting is called a "follow-up", never a "kickoff".
- The podcast is not mentioned anywhere on the page.
- There are no invented results, stats or client names, and no promised number of meetings.
- Pricing starts at $800/month, month to month, with no 6–12 month commitment. Gifts, meals and ad spend are separate.
- LinkedIn posts are offered as a one-line optional add-on.
