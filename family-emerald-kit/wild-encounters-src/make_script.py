# Rebuilds the DATA block inside wild-encounters.py from design.json
import json,re
d=json.load(open('design.json')); data={}
for m,r in d.items():
    P=r['pools']; e={}
    if 'land' in P: e['land_mons']=P['land']['slots']
    if 'surf' in P: e['water_mons']=P['surf']['slots']
    if 'rock' in P: e['rock_smash_mons']=P['rock']['slots']
    if 'old' in P: e['fishing_mons']=P['old']['slots']+P['good']['slots']+P['super']['slots']
    data[m]=e
body=json.dumps(data,separators=(',',':')).replace(',"MAP_',',\n"MAP_')
s=open('wild-encounters.py').read()
a=s.index("DATA = json.loads(r'''\n")+len("DATA = json.loads(r'''\n"); b=s.index("\n''')",a)
open('wild-encounters.py','w').write(s[:a]+body+s[b:])
