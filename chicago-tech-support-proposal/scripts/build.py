import html, csv, os
D=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D,'rows.py')).read())
OUT=os.environ.get('OUT','/home/user/Veth/chicago-tech-support-proposal')
SEG={"law":"Law firms","np":"Nonprofits"}
e=html.escape
rows_html="".join(f'<tr data-s="{r[6]}"><td><b>{e(r[0])}</b></td><td>{e(r[1])}</td><td>{e(r[2])}</td><td>{e(r[3])}</td><td>{e(r[4])}</td><td><a href="{e(r[5])}" target="_blank" rel="noopener">Profile</a></td></tr>' for r in ROWS)
cnt={k:sum(r[6]==k for r in ROWS) for k in SEG}
segs=f'<button type="button" data-s="all" aria-pressed="true">All ({len(ROWS)})</button>'+"".join(f'<button type="button" data-s="{k}" aria-pressed="false">{v} ({cnt[k]})</button>' for k,v in SEG.items())
def mf(s):
    s=e(s)
    for k in ("First","Company"): s=s.replace("{{%s}}"%k,'<span class="mf">{{%s}}</span>'%k)
    return s
def mail(who,why,sub,body,gift):
    ps="".join(f"<p>{mf(b)}</p>" for b in body)
    return f'<article class="camp"><h3>{e(who)}</h3><p class="why">{e(why)}</p><div class="mail"><div class="hd"><span class="av">RY</span><span>Ray Young &middot; to <span class="mf">{{{{First}}}}</span></span></div><div class="sub">{mf(sub)}</div>{ps}<div class="sig">Ray Young<br>President, Chicago Tech Support</div></div><p class="gift"><b>Offer:</b> {e(gift)}</p></article>'
m1=mail("(a) Office manager at a corporate law firm","The office manager runs day-to-day IT, so the email speaks to that.",
 "Lunch on me, {{First}}?",
 ["Hi {{First}}, I'm Ray Young. My company has handled IT for Chicago offices from the Loop since 2004.",
  "Office managers usually end up as the go-between whenever the tech misbehaves, so I'd like to buy you lunch and hear how it's going at {{Company}}.",
  "No slides and no hard sell. Is there a day in the next few weeks that works near your office?",
  "P.S. If IT isn't on your plate, just tell me and I won't follow up."],
 "lunch with Ray near their office, or a lunch card if they'd rather talk by Zoom (about $50–$75, you set it)")
m2=mail("(b) Executive director at a nonprofit","Leads with the nonprofit technology programs Ray already helps with.",
 "Google, Microsoft and Amazon nonprofit programs",
 ["Hi {{First}}, Google, Microsoft and Amazon all run nonprofit programs with donated or discounted technology, and many organizations don't use all of what they qualify for.",
  "I'm Ray Young. My Chicago team helps nonprofits get set up with these programs as part of their ongoing IT support.",
  "Happy to look at what {{Company}} might qualify for over coffee, or on a quick call if that's easier.",
  "Worth 20 minutes?"],
 "coffee with Ray, or a 20-minute Zoom/Meet; a coffee card goes out after the call (you set the amount)")
p=open(os.path.join(D,'template.html')).read().replace('__ROWS__',rows_html).replace('__SEGS__',segs).replace('__M1__',m1).replace('__M2__',m2)
assert 'podcast' not in p.lower()
open(os.path.join(OUT,'index.html'),'w').write(p)
with open(os.path.join(OUT,'chicago-tech-support-sample-list.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(["Name","Title","Organization","Type","Approx. employees","LinkedIn URL"])
    for r in ROWS: w.writerow(r[:5]+[r[5]])
print('ok',len(p))
