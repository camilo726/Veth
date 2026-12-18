"""Content for the Integrin Enterprise Solutions proposal page. Run: python3 content.py -> index.html"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
MF = lambda s: f'<span class="mf">{{{{{s}}}}}</span>'
SIG = "Sakthivel Vellingiri\nCofounder, Integrin Enterprise Solutions\nPrinceton, NJ"

INVITE = {
 "t": "Guest invitation", "why": "Sent to one guest at a time, written for them. Most people say yes to a podcast who would never take a sales call.",
 "sub": "Would you be a guest on Regulated Intelligence?",
 "body": [f"{MF('First')},",
          f"I'm starting a podcast called Regulated Intelligence, about how quality, regulatory and data leaders at mid-sized pharma are bringing AI into regulated work without creating new risk.",
          f"Your perspective on {MF('Topic')} at {MF('Company')} is exactly what our listeners need to hear, and I'd love to have you as a guest.",
          "It's a relaxed 30-minute conversation, recorded remotely whenever suits you. No preparation and no sales pitch. You'll get the edited episode and short clips to share.",
          "Would you be open to it? If it's easier, just reply with a couple of times that work.",
          "P.S. If you'd rather not, no problem at all. Just let me know."]}

P = {
 "title": "Integrin Enterprise Solutions proposal, Veth Group",
 "prospect": "Sakthivel Vellingiri", "company": "Integrin Enterprise Solutions", "date": "December 18, 2026",
 "kick": "Proposal for Sakthivel Vellingiri, Cofounder, Integrin Enterprise Solutions",
 "h1": "Turn your buyers into podcast guests, not cold leads",
 "lede": "Three ways to start outbound without risking the trust Integrin has built: your own podcast with quality, regulatory and data leaders at mid-sized pharma; gift-for-meeting outreach to senior executives; and LinkedIn thought leadership aimed at your exact buyers. You approve every name, every message and every post.",
 "facts": [["$800", "a month for the podcast, month to month"],
           ["3", "options to choose from on the follow-up"],
           ["100%", "of lists, messages and posts approved by you"]],
 "tags": ["No blasts, ever", "Never sent from integrines.com", "You approve every word"],
 "cta": {"label": "Follow-up in early January", "href": "#next"},
 "heroMail": INVITE,
 "heardQuote": "In a niche regulatory market, trust comes first.",
 "heardSrc": "Our takeaway from the call with Sakthivel, December 2026",
 "heard": [
  "Integrin builds an AI platform for pharma and biotech regulatory and quality work, backed by an AWS product-development grant (a grant, not credits).",
  "Five products are in use with five development partners and will be market-ready by the end of 2026. Two more launch in Q1 2027, all brought together in one platform with a data intelligence layer.",
  "Your buyers are Heads of Quality, Heads of Regulatory Affairs and COOs, plus data leaders, at mid-sized pharma and biotech.",
  "All your growth so far has been inbound. You've never tried outbound, and you're talking to several agencies.",
  "Your biggest concern is trust: no blast emails, and nothing that hurts the brand.",
  "You've been a guest on podcasts like Trust Edge and like the idea of your own show, but you're not sure it works with C-levels at large companies.",
 ],
 "planIntro": "Start with the podcast, which builds relationships without asking for anything. Add gift outreach for the accounts you most want to meet, and thought leadership so every guest and prospect sees you on LinkedIn.",
 "flow": [
  ["Recommended", "Podcast", "Your own show", "Interview quality, regulatory and data leaders. Every guest is a relationship; every episode becomes content."],
  ["Add-on", "15 min", "Gifts for meetings", "A tasteful, high-value gift for a 15-minute call, sent only after a meeting is booked."],
  ["Add-on", "Weekly", "Thought leadership", "Posts, clips and graphics from interviews with you, boosted to your exact buyers."],
  ["Always", "You", "Approve everything", "Every list, invitation, message and post goes out only after you've read it."],
 ],
 "plan": [
  {"lab": "Option 1 · Recommended", "t": "Your own podcast",
   "d": ["Integrin hosts a show interviewing regulatory, quality and data leaders at mid-sized pharma about bringing AI into regulated processes",
         "We build the guest list, write and send the invitations, and follow up",
         "You record on Riverside (our recommendation) and book the guests who say yes",
         "We edit each episode, cut clips, post on LinkedIn and publish on Substack",
         "It works with senior leaders because it asks for their expertise, not their budget. Mid-sized companies are the sweet spot, and C-levels at larger ones often say yes too."],
   "pr": "$800/month, month to month, no contract."},
  {"lab": "Option 2 · Add-on", "t": "Gifts for meetings",
   "d": ["LinkedIn messages or cold email offering a high-value, tasteful gift for a 15-minute call",
         "A charity donation of the same value where a company's gift policy doesn't allow gifts",
         "Sent from separate, warmed inboxes, never your main domain",
         "Interested replies go straight to you; gifts ship only after a meeting is booked",
         "Small, hand-checked batches. No blasts."],
   "pr": "Podcast + gifting: about $1,200/month, depending on how many accounts. Gifts on top, only with your approval."},
  {"lab": "Option 3 · Add-on", "t": "Thought leadership on LinkedIn",
   "d": ["We interview you, then write and post in your voice",
         "Video clips, graphics and text posts",
         "Boosted with LinkedIn ads to Heads of Quality, Regulatory and Operations at your target companies",
         "Every post approved by you before it goes live"],
   "pr": "Priced on the follow-up. Ad spend on top, only with your approval."},
 ],
 "partLabel": "Who we'd reach",
 "whoH": "Example targeting.",
 "whoP": "Heads of Quality, Heads of Regulatory Affairs and COOs at mid-sized US pharma and biotech: drug developers, not CROs, CDMOs or pharmacies. You approve the list before anyone is contacted, as a podcast guest or otherwise.",
 "spec": [
  {"k": "Companies", "big": "100–3,000", "sub": "Employees. Mid-sized US pharma and biotech, from clinical-stage to commercial."},
  {"k": "Who we reach", "v": ["Head of Quality", "VP Quality Assurance", "Head of Regulatory Affairs", "Chief Regulatory Officer", "COO", "Data leaders"]},
  {"k": "Left out", "v": ["Big pharma", "CROs and CDMOs", "Pharmacies", "Your partners and customers", "Anyone you name"]},
  {"k": "Data sources", "v": ["Blitz", "MoltSets", "Findymail", "Icypeas", "MillionVerifier"]},
 ],
 "listH": "We made you a sample list!",
 "cols": ["Name", "Title", "Company", "Function", "Employees", "Location"],
 "tblNote": "Sample list: 81 leaders at mid-sized US pharma and biotech, one per company: 27 in quality, 30 in regulatory affairs and 24 COOs. Last names shortened for this page. Everyone is checked again, and approved by you, before any contact.",
 "sampIntro": "Written for your buyers and approved by you before anything goes out. Highlighted words fill in for each person.",
 "sender": {"name": "Sakthivel Vellingiri", "first": "Sakthivel", "init": "SV", "role": "Cofounder, Integrin Enterprise Solutions", "sig": SIG},
 "channels": [
  {"key": "show", "label": "Podcast: show and episodes", "type": "topic", "items": [
   {"t": "Show name ideas", "why": "Three working names. We'll pick one together on the follow-up.",
    "ep": "Show names", "h": "Regulated Intelligence · Validated · The Quality Signal",
    "p": "Each one says regulated industry and AI without sounding like an ad. Regulated Intelligence is our favorite: it names the exact tension your guests live with."},
   {"t": "Episode 1", "why": "With a Head of Quality.",
    "ep": "Sample episode", "h": "What \"validated AI\" means when the FDA walks in",
    "p": "How quality leaders decide which AI tools are safe to use in GxP work, and what they'd need to show an inspector.",
    "q": ["Where are you already using AI, and where do you refuse to?", "What does validation look like for a model that changes?", "What would make you trust a vendor's AI?"]},
   {"t": "Episode 2", "why": "With a Head of Regulatory Affairs.",
    "ep": "Sample episode", "h": "From 40 documents to one submission: AI in regulatory writing",
    "p": "Where AI saves real time in submissions and responses to health authorities, and where a human still has to own every word.",
    "q": ["Which part of a submission eats the most hours?", "How do you keep AI drafts traceable?", "What's changed in how agencies view AI-assisted work?"]},
   {"t": "Episode 3", "why": "With a COO or data leader.",
    "ep": "Sample episode", "h": "The data layer nobody budgets for",
    "p": "Why quality, regulatory and manufacturing data sit in separate systems, and what it takes to connect them without a five-year IT project.",
    "q": ["Where does your team still copy data by hand?", "Who owns data quality across functions?", "What would one source of truth change for you?"]},
  ]},
  {"key": "invite", "label": "Podcast: guest invitation", "type": "email", "items": [INVITE,
   {"t": "Follow-up (if no reply)", "why": "One gentle follow-up a week later, then we stop.",
    "sub": "Re: Would you be a guest on Regulated Intelligence?",
    "body": [f"{MF('First')},",
             "Following up once in case this got buried. We're recording the first episodes in the next few weeks, and I'd love your voice in one of them.",
             "30 minutes, remote, and no preparation needed. Happy to work around your schedule.",
             "If it's not for you, no worries at all."]}]},
  {"key": "gifts", "label": "Gifts for meetings", "type": "email", "items": [
   {"t": "LinkedIn message", "type": "dm",
    "why": "Sent from Sakthivel's profile after a connection request is accepted. For senior quality and regulatory leaders.",
    "body": "Hi {{First}}, thanks for connecting.\n\nI'm a cofounder of Integrin. We build AI for regulatory and quality teams, already in use with five pharma and biotech development partners.\n\nCould I have 15 minutes of your time? I'd value your view on where AI does and doesn't belong in GxP work. As a thank-you, I'd like to send you a gift: a pair of AirPods Max, or, if your company's policy doesn't allow gifts, a donation of the same value to a charity you choose.\n\nIf it's not relevant, just say so and I won't follow up.\n\nSakthivel",
    "meta": "Sent after you connect · one follow-up at most"},
   {"t": "Cold email", "why": "From a separate, warmed inbox under Sakthivel's name, never integrines.com. For COOs and data leaders.",
    "sub": f"15 minutes on regulated data at {MF('Company')}?",
    "body": [f"{MF('First')},",
             f"Quality, regulatory and manufacturing data usually live in different systems. At companies the size of {MF('Company')}, that tends to cost weeks every time an inspection or submission comes around.",
             "We built Integrin to bring that work into one AI platform with a data intelligence layer, and five pharma and biotech partners are already using it.",
             "Would you give me 15 minutes? To thank you for your time, I'd send a premium gift of your choice, or donate the same amount to a charity you pick if that's easier with your company's policy.",
             "P.S. If this isn't a priority, just tell me and I won't follow up."]},
  ]},
  {"key": "posts", "label": "Thought leadership posts", "type": "post", "items": [
   {"t": "Point of view", "why": "A short text post that states Integrin's view on AI in regulated work.",
    "body": "The FDA doesn't care how smart your AI is.\n\nIt cares whether you can show your work.\n\nEvery AI tool we build for quality and regulatory teams starts from one question: could you explain this output to an inspector, line by line?\n\nIf the answer is no, it doesn't ship.\n\nHere's what that rule has changed about how we build:"},
   {"t": "Behind the build", "why": "A video clip from our interview with Sakthivel, with captions. Builds credibility early.",
    "body": "We were awarded an AWS product-development grant. Not credits, a grant.\n\nHere's what we're building with it: one platform that brings five regulatory and quality products, and the data underneath them, into a single place.\n\nA short clip on why mid-sized pharma needs this more than big pharma does:"},
   {"t": "Lessons from partners", "why": "A graphic carousel. Concrete lessons, no client names without permission.",
    "body": "Five development partners. Five products. One pattern.\n\nEvery quality and regulatory team we've worked with asked for the same three things before they'd trust AI:\n\n1. Show me where the answer came from\n2. Let me control what it can touch\n3. Don't make me re-validate everything each time it changes\n\nHere's how we answered each one:"},
  ]},
 ],
 "checks": [
  ["You approve the list", "Every person, as a podcast guest, a prospect or an ad audience, is on a list you've seen and approved."],
  ["You approve every word", "Invitations, messages and posts go out only after you've read them. Change anything, any time."],
  ["Never your main domain", "Outreach goes from separate, warmed inboxes, so integrines.com is never put at risk."],
  ["Small batches, no blasts", "A few people a day, each checked by hand. Every message has a real signature and an easy way to say no."],
  ["Compliance-aware gifts", "Gifts are offered politely, with a charity donation instead where policy says no, and they ship only after a meeting is booked."],
 ],
 "qual": {"subj": "Re: 15 minutes on regulated data?",
  "body": ["<span class=\"mf\">{{First}}</span>,",
           "Thank you, I appreciate it! For your thank-you, <span class=\"mf\">would you like the gift, or should we make the donation to a charity you pick?</span> Whatever fits your company's policy.",
           "One quick question so I use your 15 minutes well: where does your team feel the most pressure today, in quality, regulatory submissions, or pulling the data together?",
           "And if this isn't a priority right now, that's completely fine. Just tell me straight."]},
 "advice": "Gifts ship only after a meeting is booked, and only where the person's company policy allows it. Otherwise we make the donation they choose. Every gift is approved by you.",
 "yourTeam": ["Miles", "Camilo", "Ally", "Chris", "Ren"],
 "priceIntro": "Start with the podcast. Add outreach when you're ready. Month to month, no contract.",
 "options": [
  {"name": "Podcast", "price": "$800", "rec": True,
   "inc": ["Guest list built and approved by you", "Invitations written, sent and followed up", "Episodes edited, clipped, posted on LinkedIn and published on Substack", "You record on Riverside and book the guests who say yes", "A strategy call every two weeks"]},
  {"name": "Podcast + gifting outreach", "price": "~$1,200",
   "inc": ["Everything in the podcast plan", "LinkedIn messages or cold email with a gift for a 15-minute call", "Separate, warmed inboxes; never your main domain", "Interested replies straight to you", "Final price depends on the number of accounts"]},
  {"name": "Thought leadership on LinkedIn", "price": "On the follow-up", "unit": "",
   "inc": ["Interviews with you, turned into posts, clips and graphics", "Boosted to your exact buyers", "Every post approved by you"]},
 ],
 "priceNote": "Gifts and LinkedIn ad spend are paid on top, at cost, and only with your approval. No contract: stop any month.",
 "cmp": [["Commitment", "Often 6 to 12 months", "Month to month, no contract"],
         ["Volume", "Thousands of emails a week", "Small batches, checked by hand"],
         ["Sending domain", "Often your main domain", "Separate warmed inboxes, never integrines.com"],
         ["Approval", "Templates you see once", "You approve every list, message and post"]],
 "steps": [
  ["Early January", "Follow-up call", "30 minutes with Miles and Camilo to choose the option, pick the show name, and agree on who's on the first list."],
  ["January", "Build and approve", "We build the guest and prospect lists, write the invitations and messages, and set up the separate inboxes. You approve everything."],
  ["February on", "Record and launch", "First invitations go out, you record your first episodes on Riverside, and clips and posts start appearing on LinkedIn."],
 ],
 "close": ["Talk in early January.", "A 30-minute follow-up with Miles and Camilo to choose the option that fits. Bring any questions about the podcast, and we'll leave with a plan you're comfortable putting your name on."],
}

FIX = {"David P. G.": "David G.", "Brian T D.": "Brian D."}
DROP = {"Blueprint Medicines", "Intra-Cellular Therapies"}
rows = [r for r in json.loads((HERE / "sample-list.json").read_text()) if r[2] not in DROP]
for r in rows:
    r[0] = FIX.get(r[0], r[0])
    r[2] = r[2].replace("Innoviva Specialty Therapeutics, Inc.", "Innoviva Specialty Therapeutics")
    r[5] = r[5].replace("Minneapolis, WI", "Minneapolis, MN").replace("Philadelphia area, NJ", "Philadelphia area")
    if r[1].startswith("Chief Regulatory Officer"): r[1] = "Chief Regulatory Officer & EVP"
from collections import Counter
c = Counter(r[3] for r in rows)
P["tblNote"] = (f"Sample list: {len(rows)} leaders at mid-sized US pharma and biotech, one per company: {c['Quality']} in quality, "
                f"{c['Regulatory affairs']} in regulatory affairs and {c['Operations (COO)']} COOs. Last names shortened for this page. "
                "Everyone is checked again, and approved by you, before any contact.")
tpl = (HERE / "template.html").read_text()
html = tpl.replace("__P__", json.dumps(P, ensure_ascii=False)).replace("__ROWS__", json.dumps(rows, ensure_ascii=False))
(HERE / "index.html").write_text(html)
print("wrote index.html", len(html), "bytes,", len(rows), "rows", c)
