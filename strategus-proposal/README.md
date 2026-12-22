# Strategus proposal (Veth Group)

One-page proposal for Aaron Seissiger, Regional VP of Sales, Strategus. It's for review on the follow-up call on Mon, Dec 28, 2:00 PM MT / 4:00 PM ET.

## Files

- `index.html`: the proposal page.
- `strategus-sample-list.csv`: the 20-person sample list. It has no email addresses.
- `scripts/`: how the page was built.
  - `template.html` is the page source.
  - `rows.py` holds the list rows.
  - `build.py` builds `index.html` and the CSV.
  - `s.py` and `ms.py` are the MoltSets queries.
  - `shot.js` takes the screenshot check.

## How the list was built

1. Blitz had no records available, so candidates were pulled from MoltSets. Quick Enrich was not used.
2. The search covered Western markets only: Denver, Phoenix, Dallas, Austin, LA, SF, Seattle, Salt Lake City and Minneapolis.
3. It looked for three groups:
   - agency leaders at companies with 11–50 people
   - brand marketing VPs
   - media directors and buyers
4. Each person was checked by web search against a public page: company site, press release, news story or industry profile. Anyone who couldn't be confirmed was left out.
5. No one in Seattle passed this check, so Seattle isn't on the list.
6. Company sizes are ranges, taken from MoltSets.

## Content rules followed

- The next meeting is called a "follow-up", never a "kickoff".
- Iris TV (CTV) and Scope Auctions are named as past gifting campaigns. No results or numbers are claimed for them.
- There are no Miles bio claims.
- There is one price ($800/month, month to month, gift costs separate) and no other packages.
- The page offers cold outreach only. A podcast gets one line as a possible later add-on.
