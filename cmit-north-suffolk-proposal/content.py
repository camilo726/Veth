"""Content for the CMIT Solutions of North Suffolk proposal page. Run: python3 content.py -> index.html"""
import json, pathlib
from collections import Counter

HERE = pathlib.Path(__file__).parent
BIZ = {"by": "CMIT Solutions of North Suffolk", "init": "CM", "role": "IT services and cybersecurity · Long Island"}

POSTS_LAW = [
 {"t": "Text post · slow IT", "why": "Personal page. Speaks straight to the pain you hear most from law firms.",
  "body": "What happens at a law firm when an IT ticket sits for three days?\n\nThree days of a paralegal working around a broken scanner. Three days of \"just use my login for now.\"\n\nIn a law firm, slow IT isn't an annoyance. It's billable hours, missed filings and shortcuts that turn into security problems.\n\nThree questions to ask your IT provider this week:\n\n1. How fast do you answer when we call?\n2. How fast do you actually fix it?\n3. Who picks up at 8pm the night before a filing?\n\nIf you don't like the answers, let's talk."},
 {"t": "Video clip · the \"tech-savvy employee\"", "why": "Personal page. A 45-second clip from the shoot, with captions.",
  "body": "Every small firm has one: the associate or office manager who's \"good with computers.\"\n\nThey set up the Wi-Fi. They reset passwords. They fix the printer between client calls.\n\nUntil the firm grows to 15 people, adds remote access and a client portal, and that person is spending half their week on IT instead of the job you hired them for.\n\nIn this clip: three signs your firm has outgrown its tech-savvy employee, and what to do next (without hurting anyone's feelings)."},
 {"t": "Cartoon · the 4:55pm filing", "why": "Business page. A simple illustrated panel; light, shareable, and easy to remember.", **BIZ,
  "body": "[Cartoon: a paralegal at 4:55pm staring at a frozen screen, a court filing due at 5:00. On the phone: \"Your call is important to us. Your estimated wait time is… Thursday.\"]\n\nFunny until it's your firm.\n\nLaw firms across Suffolk County trust us to pick up the phone and fix it. Fast."},
]
POSTS_CPA = [
 {"t": "Graphic carousel · tax season checklist", "why": "Business page. A 6-slide carousel CPA firms save and share.", **BIZ,
  "body": "Tax season starts in a few weeks. Is your firm's IT ready?\n\nA 5-point checklist for Long Island CPA firms:\n\n1. Backups tested (not just running)\n2. Multi-factor login on email and the client portal\n3. Remote access that works from home, safely\n4. Staff trained to spot fake \"IRS\" and client emails\n5. A number to call at 9pm on April 14 that someone actually answers\n\nSwipe for the details on each one."},
 {"t": "Text post · client data security", "why": "Personal page. Compliance in plain English, so it reads as advice, not a pitch.",
  "body": "Your clients send you their Social Security numbers, bank statements and W-2s.\n\nThe FTC Safeguards Rule says a firm that holds that data needs a written information security plan. The IRS asks for one too.\n\nPlenty of small firms either don't have one, or have one nobody has opened since it was written.\n\nIt doesn't need to be 80 pages. It needs to be real, current and followed.\n\nIf you're not sure where yours stands, I'm happy to take a look. No charge, no pressure."},
 {"t": "Video clip · 25 years on the fire department", "why": "Personal page. Your story from the shoot; it makes you the local, trusted name.",
  "body": "I've been a volunteer firefighter for 25 years.\n\nThe biggest lesson: the calls that go well are the ones you planned for before the alarm went off.\n\nIT is the same. When a ransomware email gets clicked or a server dies in the middle of tax season, the firms that recover fast are the ones that already knew who to call and what to do.\n\nIn this clip: how I think about incident response for law and CPA firms, from someone who's run toward a few real emergencies."},
]

P = {
 "title": "CMIT Solutions of North Suffolk proposal, Veth Group",
 "prospect": "Dave Walters", "company": "CMIT Solutions of North Suffolk", "date": "December 18, 2026",
 "kick": "Proposal for Dave Walters, President, CMIT Solutions of North Suffolk",
 "h1": "Be the IT company Suffolk County's law and CPA firms already know",
 "lede": "A simple starter plan: two LinkedIn posts a week on your personal and business pages, built from one short video shoot with you. When a managing partner or office manager looks you up, they see an active, trusted local MSP who understands their world.",
 "facts": [["$500", "a month, month to month, no contract"],
           ["2", "posts a week on your personal and business pages"],
           ["~1,500", "law and CPA offices in Suffolk County"]],
 "tags": ["Written for Long Island", "Video, graphics, text and cartoons", "You approve every post"],
 "cta": {"label": "Follow-up in early January", "href": "#next"},
 "heroPost": POSTS_LAW[0],
 "heardQuote": "Law and CPA firms already get why IT matters. The question is why you.",
 "heardSrc": "Our takeaway from the call with Dave, December 2026",
 "heard": [
  "You opened CMIT Solutions of North Suffolk in March 2026. As an independent franchisee, you choose your own clients and focus.",
  "Your best clients are law firms and CPA firms. They already understand compliance and cybersecurity, so the sale is \"why me\", not \"why IT\".",
  "The biggest pain you hear from law firms is slow IT response and slow fixes.",
  "About two thirds of your leads come from referrals and networking; the rest from your website, Google and ChatGPT.",
  "You test channels and double down on what works: trade shows and ChatGPT ads stayed, Yelp went.",
  "You're active on LinkedIn, but you don't want to host a podcast.",
 ],
 "planIntro": "One short shoot with you turns into weeks of posts. We write, edit and publish; you approve. Outreach can come later, once the content is running.",
 "flow": [
  ["Once", "1 shoot", "Short video shoot", "We interview you on camera about the IT problems law and CPA firms bring you."],
  ["Every week", "Write", "Write and edit", "We turn the shoot into clips, graphics, text posts and cartoons, in your voice."],
  ["Every week", "2×", "Post", "Two posts a week across your personal and business pages, after you approve them."],
  ["Always", "Found", "Show up when searched", "Prospects and referrals who look you up see an active, trusted local MSP."],
 ],
 "plan": [
  {"lab": "The starter plan", "t": "LinkedIn content, done for you",
   "d": ["2 posts a week for your personal page and the CMIT Solutions of North Suffolk page",
         "A short video shoot with you; we handle the questions and the editing",
         "Formats: video clips, graphics, text posts and cartoons",
         "Topics built around law and CPA firm pains: slow IT, client data security, compliance, outgrowing the \"tech-savvy employee\"",
         "Every post approved by you before it goes live"],
   "pr": "$500/month, month to month, no contract."},
  {"lab": "Optional next step · not included", "t": "Outreach to law and CPA firms", "opt": True,
   "d": ["Once the content is running, reach managing partners and office managers directly",
         "Gift-for-meeting outreach, or short local interviews with firm leaders (podcast-style, without you hosting a show)",
         "Built from a list like the sample below, approved by you",
         "Only if and when you want it"],
   "pr": "Priced separately, when you're ready."},
 ],
 "whoH": "Who your posts are for.",
 "whoP": "Managing partners, managing attorneys and office managers at Suffolk County law and CPA firms: the people who feel slow IT first and choose who fixes it. We use this list to aim the content now, and for outreach later if you want it.",
 "spec": [
  {"k": "Market", "big": "~1,500", "sub": "About 1,000 law offices and 500 CPA offices in Suffolk County."},
  {"k": "Who", "v": ["Managing Partner", "Managing Attorney", "Office Manager", "Firm Administrator", "Owner / Principal"]},
  {"k": "Firm size", "v": ["1–10 employees", "11–50 employees", "51–150 employees"]},
  {"k": "Left out", "v": ["Your current clients", "Big national firms", "Anyone you name"]},
 ],
 "listH": "We made you a sample list!",
 "cols": ["Name", "Title", "Firm", "Type", "Employees", "Location", "Work email"],
 "sampIntro": "Six post ideas for your personal and business pages: three for law firms and three for CPA firms. Drafts to show the style; the real posts come from your shoot and your words.",
 "sender": {"name": "Dave Walters", "first": "Dave", "init": "DW", "role": "President, CMIT Solutions of North Suffolk", "sig": "Dave Walters\nPresident, CMIT Solutions of North Suffolk"},
 "channels": [
  {"key": "law", "label": "For law firms", "type": "post", "items": POSTS_LAW},
  {"key": "cpa", "label": "For CPA firms", "type": "post", "items": POSTS_CPA},
 ],
 "yourTeam": ["Miles", "Camilo", "Ally", "Chris", "Ren", "Xy"],
 "priceIntro": "One simple plan. Month to month, no contract: stop any month.",
 "options": [
  {"name": "Starter: LinkedIn content", "price": "$500", "rec": True,
   "inc": ["2 posts a week, personal and business pages", "Short video shoot with you", "Video clips, graphics, text posts and cartoons", "Written for law and CPA firms on Long Island", "Every post approved by you"]},
  {"name": "Outreach to law and CPA firms", "price": "When you're ready", "unit": "",
   "inc": ["Not included in the $500", "Gift-for-meeting outreach or local interviews", "Built on the content once it's running", "Priced on the follow-up if you want it"]},
 ],
 "priceNote": "No contract. Any LinkedIn ad boosts or gifts would be extra, and only with your approval.",
 "nextP": "Nothing goes live until you've approved it.",
 "steps": [
  ["Early January", "Optional follow-up", "A short call with Miles and Camilo to answer questions and pick the first topics. Only if it's useful to you."],
  ["January", "Video shoot", "A short session on camera with you. We bring the questions; you talk about what you see at law and CPA firms every day."],
  ["From then on", "Two posts a week", "Clips, graphics, text posts and cartoons go live on your personal and business pages, each one approved by you."],
 ],
 "cad": ["A monthly check-in", "Each month we share what was posted and what got the most attention from law and CPA firms, and agree on next month's topics with you."],
 "close": ["Talk in early January?", "An optional follow-up with Miles and Camilo. Bring your questions, and we'll leave with a first set of topics for your shoot."],
}

rows = json.loads((HERE / "sample-list-masked.json").read_text())
c = Counter(r[3] for r in rows)
P["tblNote"] = (f"Sample list: {len(rows)} people at Suffolk County firms, one per firm: {c['Law firm']} at law firms and "
                f"{c['CPA firm']} at CPA firms. Last names shortened and emails masked for this page; emails verified. "
                "Your current clients come out before any outreach.")
tpl = (HERE / "template.html").read_text()
html = tpl.replace("__P__", json.dumps(P, ensure_ascii=False)).replace("__ROWS__", json.dumps(rows, ensure_ascii=False))
(HERE / "index.html").write_text(html)
print("wrote index.html", len(html), "bytes,", len(rows), "rows", dict(c))
