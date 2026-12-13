import re,json,glob,os
R='/home/user/htn-2000/pokeemerald-expansion/'
def inventory():
    out=[]
    for mp in sorted(glob.glob(R+'data/maps/*/map.json')):
        name=mp.split('/')[-2]
        if name.endswith('_Frlg'): continue
        j=json.load(open(mp)); sc=R+f'data/maps/{name}/scripts.inc'
        if not os.path.exists(sc): continue
        t=open(sc).read()
        lab={}
        for m in re.finditer(r'^(\w+)::?\n((?:[ \t].*\n|\n)*)',t,re.M):
            ids=re.findall(r'trainerbattle\w*\s+(?:\w+,\s*)?(TRAINER_\w+)',m.group(2))
            if ids: lab[m.group(1)]=ids
        seen=set()
        for o in j.get('object_events',[]):
            ids=lab.get(o.get('script'),[])
            for tid in ids[:2] if len(ids)>1 and 'Rematch' not in o['script'] else ids[:1]:
                if tid in seen: continue
                seen.add(tid)
                out.append(dict(map=name,script=o['script'].split('EventScript_')[-1],tid=tid[8:],x=o['x'],y=o['y'],sight=o.get('trainer_sight_or_berry_tree_id'),ttype=o.get('trainer_type'),move=o.get('movement_type','')[14:]))
        # script-only battles (no object script match)
        for l,ids in lab.items():
            for tid in ids[:1]:
                if tid not in seen and not any(x in l for x in ('Rematch',)):
                    seen.add(tid); out.append(dict(map=name,script=l.split('EventScript_')[-1],tid=tid[8:],x=None,y=None,sight=None,ttype='SCRIPT',move=''))
    return out
if __name__=='__main__':
    inv=inventory(); print(len(inv))
    from collections import Counter
    c=Counter(i['map'] for i in inv)
    print(' '.join(f'{k}:{v}' for k,v in c.items()))
