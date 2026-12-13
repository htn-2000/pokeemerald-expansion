import world as W, re, json, collections, sys
R=W.R
party=open(R+'/src/data/trainers.party').read()
TP={}
for m in re.finditer(r'^=== (TRAINER_\w+) ===\n(.*?)(?=^=== |\Z)',party,re.M|re.S):
    b=m.group(2); lv=[int(x) for x in re.findall(r'^Level: (\d+)',b,re.M)]
    nm=re.findall(r'^Name: (.*)',b,re.M); cl=re.findall(r'^Class: (.*)',b,re.M)
    TP[m.group(1)]=(nm[0] if nm else '?',cl[0] if cl else '?',lv)
STARTS=[0,19,27,34,39,48,53,68,74]
def seg(l): return max(i for i,s in enumerate(STARTS) if s<=l)+1
def w0(n,i=0):
    w=W.MAPS[n].warps[i]; return (n,w['x'],w['y'])
W.LINKS+= [(1,)+w0('DewfordTown'),(2,)+w0('SlateportCity'),(3,)+w0('MtChimney_CableCarStation'),(3,)+w0('Route112_CableCarStation')]
exec(open('gates.py').read()) if __import__('os').path.exists('gates.py') else None
first={}
reach={}
for t in range(9):
    pos=W.run(t,('LittlerootTown',10,9)); reach[t]=pos
    for n,m in W.MAPS.items():
        for i,o in enumerate(m.objs):
            if o['trainer_type']=='TRAINER_TYPE_NONE': continue
            if (n,i) in first: continue
            if W.engage(m,o)&pos.get(n,set()): first[(n,i)]=t
rows=[]
for n,m in W.MAPS.items():
    try: sc=open(R+'/data/maps/%s/scripts.inc'%n).read()
    except: sc=''
    for i,o in enumerate(m.objs):
        if o['trainer_type']=='TRAINER_TYPE_NONE': continue
        lab=o['script']; mm=re.search(r'^'+re.escape(lab)+r'::?\n((?:.*\n)*?)\s*(?:end|\n)',sc,re.M)
        ids=re.findall(r'trainerbattle\w*\s+(TRAINER_\w+)', sc[mm.start():mm.start()+600]) if mm else []
        if not ids or ids[0] not in TP: continue
        nm,cl,lv=TP[ids[0]]
        if not lv: continue
        t=first.get((n,i))
        rows.append(dict(map=n,x=o['x'],y=o['y'],id=ids[0],name=nm,cls=cl,lv=lv,seg=seg(max(lv)),early=None if t is None else t+1))
json.dump(rows,open('audit.json','w'))
skip=('TrickHouse','BattleFrontier','TrainerHill','SSTidal','Gym','BattleTent','Contest')
print('trainers',len(rows),'unreached',sum(r['early'] is None for r in rows))
for r in sorted(rows,key=lambda r:(r['map'],r['x'])):
    if any(k in r['map'] for k in skip): continue
    if r['early'] is None: print('UNREACHED',r['map'],r['name'],(r['x'],r['y']),r['lv']); continue
    if r['early']!=r['seg']: print('%-5s'%('EARLY' if r['early']<r['seg'] else 'late'),'%-28s %-10s %-16s (%d,%d) lv %s built seg %d, reachable seg %d'%(r['map'],r['name'],r['cls'],r['x'],r['y'],'-'.join(map(str,(min(r['lv']),max(r['lv'])))),r['seg'],r['early']))
