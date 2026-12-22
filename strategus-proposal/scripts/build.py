import json, html
exec(open('rows.py').read())
SEG={"ag":"Agency leaders","br":"Brand marketing leads","mb":"Media buyers"}
def e(s): return html.escape(s)
rows_html="".join(f'<tr data-s="{r[6]}"><td><b>{e(r[0])}</b></td><td>{e(r[1])}</td><td>{e(r[2])}</td><td>{e(r[3])}</td><td>{e(r[4])}</td><td><a href="{e(r[5])}" target="_blank" rel="noopener">Profile</a></td></tr>' for r in ROWS)
cnt={k:sum(1 for r in ROWS if r[6]==k) for k in SEG}
segbtn='<button type="button" data-s="all" aria-pressed="true">All (20)</button>'+"".join(f'<button type="button" data-s="{k}" aria-pressed="false">{v} ({cnt[k]})</button>' for k,v in SEG.items())
def mf(s): return e(s).replace("{{First}}",'<span class="mf">{{First}}</span>').replace("{{Company}}",'<span class="mf">{{Company}}</span>').replace("{{City}}",'<span class="mf">{{City}}</span>')
def mail(who,why,sub,body,gift):
    ps="".join(f"<p>{mf(b)}</p>" for b in body)
    return f'''<article class="camp"><h3>{e(who)}</h3><p class="why">{e(why)}</p><div class="mail"><div class="hd"><span class="av">AS</span><span>Aaron Seissiger &middot; to <span class="mf">{{{{First}}}}</span></span></div><div class="sub">{mf(sub)}</div>{ps}<div class="sig">Aaron Seissiger<br>Regional VP of Sales, Strategus</div></div><p class="gift"><b>Gift:</b> {e(gift)}</p></article>'''
m1=mail("(a) CMO or founder at an agency under 50 people","Mirrors the lunch-and-learn: a team lunch for a short intro call.",
 "Lunch for the {{Company}} team?",
 ["Hi {{First}}, when a client asks {{Company}} for streaming TV or audio, who runs the buy for you?",
  "I'm Aaron. I lead the West for Strategus, a managed-service programmatic team that has run CTV since 2015.",
  "If you're open to a 20-minute call, I'll send the team lunch on us afterward.",
  "P.S. Not a fit? Just say so and I won't follow up."],
 "a Grubhub team lunch card, about $150–$200")
m2=mail("(b) Media buyer at a brand","Mirrors the coffee drop-in: a local coffee card, sent instead of carried in.",
 "Coffee's on me, {{First}}",
 ["Hi {{First}}, our reps usually show up with coffee, so think of this as the email version.",
  "I'm Aaron with Strategus. We run CTV, streaming audio and display across The Trade Desk, Roku, Amazon and DV360, and report on site visits and foot traffic, not just impressions.",
  "Worth 20 minutes to compare notes? The coffee card is yours either way we meet.",
  "P.S. Wrong person? Point me the right way and I'll leave you be."],
 "a card for a local coffee shop in their city, about $50–$100, or a home-team item for their city")
# fix second email: gift ships after meeting
m2=m2.replace("The coffee card is yours either way we meet.","I'll send a gift card for a local coffee shop once we've talked.")
PAGE=open('template.html').read().replace('__ROWS__',rows_html).replace('__SEGS__',segbtn).replace('__M1__',m1).replace('__M2__',m2)
open('/home/user/Veth/strategus-proposal/index.html','w').write(PAGE)
import csv
with open('/home/user/Veth/strategus-proposal/strategus-sample-list.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(["Name","Title","Company","City","Company size (employees)","Segment","LinkedIn URL"])
    for r in ROWS: w.writerow(r[:5]+[SEG[r[6]],r[5]])
print("ok",len(PAGE))
