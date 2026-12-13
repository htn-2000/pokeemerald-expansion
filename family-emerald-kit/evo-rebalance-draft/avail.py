import re
import json
d=json.load(open('../wx/design.json')); dex=json.load(open('../wx/dex.json'))
first={}  # species -> (seg, minlvl, where)
for m,r in d.items():
    for k,p in r['pools'].items():
        for sp,a,b in p['slots']:
            key=(p['seg'],a)
            if sp not in first or key<first[sp][:2]: first[sp]=(p['seg'],a,r['name']+' '+k)
# parents
par={}
for sp,t,f in json.load(open('raw.json')):
    for to in re.findall(r'SPECIES_(\w+)',t):
        if to!=sp: par.setdefault(to,set()).add(sp)
def earliest(sp,seen=()):
    best=first.get(sp)
    for p in par.get(sp,()):
        if p in seen: continue
        e=earliest(p,seen+(sp,))
        if e and (not best or e[:2]<best[:2]): best=(e[0],e[1],e[2]+' (as '+p+')' if '(as' not in e[2] else e[2])
    return best
json.dump({sp:earliest(sp) for sp in dex},open('earliest.json','w'))
