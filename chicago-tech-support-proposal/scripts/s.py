import json
from ms import call
out=[]
Q=[("law",["Law Practice","Legal Services"],["Office Manager","Office Administrator","Director of Operations","Operations Manager","Firm Administrator","Managing Partner","Chief Operating Officer"]),
   ("np",["Non-profit Organizations","Nonprofit Organizations","Non-profit Organization Management"],["Office Manager","Operations Manager","Director of Operations","Executive Director","Chief Financial Officer","Director of Finance and Operations"])]
for seg,inds,titles in Q:
  for ind in inds:
    for er in ["11-20","21-50","51-200"]:
      s,d=call('search_people',{'title':titles,'linkedin_industry':ind,'employee_range':er,'city':'Chicago','country':'United States','limit':25})
      for r in (d.get('results') or {}).get('results',[]) if isinstance(d,dict) else []:
        c=r.get('company') or {}
        out.append([seg,r.get('full_name'),r.get('title'),c.get('name'),c.get('size'),c.get('domain'),r.get('linkedin_url')])
      print(seg,ind,er,s,len(out))
json.dump(out,open('raw.json','w'))
