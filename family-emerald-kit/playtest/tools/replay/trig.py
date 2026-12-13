# Trigger crawl: fire every step trigger and every on-frame map script on main-game maps. usage: trig.py <worker> <nworkers> [mapfilter]
import g, json, os, sys, glob, struct, time, re
R=g.REPO; W=int(sys.argv[1]); NW=int(sys.argv[2]); FILT=sys.argv[3] if len(sys.argv)>3 else ''
SKIPMAP=('BattleFrontier','TrainerHill','SecretBase','BattleColosseum','TradeCenter','RecordCorner','UnionRoom','BattlePyramid','ContestHall','NavelRock','BirthIsland','FarawayIsland','SouthernIsland','ArtisanCave','AlteringCave','MarineCave','TerraCave','DesertUnderpass','SafariZone','SSTidal','LilycoveCity_ContestLobby','BattleTent','MirageTower','TrickHouse','Route110_TrickHouse','MtChimney_CableCar','Route112_CableCar','Underwater')
lay={l['id']:l for l in json.load(open(R+'/data/layouts/layouts.json'))['layouts'] if l}
def coll(l,x,y):
    if x<0 or y<0 or x>=l['width'] or y>=l['height']: return 3
    if '_b' not in l: l['_b']=open(R+'/'+l['blockdata_filepath'],'rb').read()
    return (struct.unpack_from('<H',l['_b'],2*(x+y*l['width']))[0]>>10)&3
jobs=[]
for mp in sorted(glob.glob(R+'/data/maps/*/map.json')):
    name=mp.split('/')[-2]
    if any(s in name for s in SKIPMAP) or name.endswith('_Frlg') or FILT not in name: continue
    d=json.load(open(mp))
    if d.get('layout') not in lay: continue
    l=lay[d['layout']]; seen=set()
    trig=[c for c in d.get('coord_events',[]) if c.get('type')=='trigger']
    tt={(c['x'],c['y']) for c in trig}
    for c in trig:
        key=(c['script'],c['var'],c['var_value'])
        if key in seen: continue
        seen.add(key)
        jobs.append(dict(map=name,mid=d['id'],lay=d['layout'],kind='step',x=c['x'],y=c['y'],var=c['var'],val=c['var_value'],script=c['script'],tt=sorted(tt)))
    sc=mp.replace('map.json','scripts.inc')
    if os.path.exists(sc):
        s=open(sc).read()
        for m in re.finditer(r'map_script MAP_SCRIPT_ON_FRAME_TABLE, (\w+)',s):
            t=re.search(r'^'+m.group(1)+r':+\n((?:\s*map_script_2 .*\n)+)',s,re.M)
            if not t: continue
            for e in re.finditer(r'map_script_2 (\w+), (\w+), (\w+)',t.group(1)):
                # entry point: next to first warp, else any walkable tile near centre
                pts=[(w['x'],w['y']) for w in d.get('warp_events',[])] or [(l['width']//2,l['height']//2)]
                jobs.append(dict(map=name,mid=d['id'],lay=d['layout'],kind='frame',x=pts[0][0],y=pts[0][1],var=e.group(1),val=e.group(2),script=e.group(3),tt=[]))
jobs=[j for k,j in enumerate(jobs) if k%NW==W]
G=g.G('base.ss',quiet=True); G.nosee()
OUT='trig_%d.jsonl'%W; done=set()
if os.path.exists(OUT):
    for ln in open(OUT):
        try: r=json.loads(ln); done.add((r['map'],r['kind'],r['script'],r['var'],str(r['val'])))
        except: pass
out=open(OUT,'a')
DIRS=[(0,1,'UP'),(0,-1,'DOWN'),(-1,0,'RIGHT'),(1,0,'LEFT')]
def cv(v):
    try: return int(v,0)
    except: return g.const(v)
def state(): 
    cb=G.r32(g.sym('gMain')+4)
    return 'ow' if cb==(g.sym('CB2_Overworld')|1) else 'battle' if G.inbattle() else hex(cb)
def run(maxf=24000):
    """mash to the end of a scene, fighting battles; returns result"""
    f=0; nb=0; last=len(G.log); idle=0
    while f<maxf:
        G.k('B',24,12); f+=24
        if G.inbattle():
            r=G.battle(40000); nb+=1; f+=600
            if r=='timeout': return 'battle-timeout',nb
            if r=='control': 
                G.k('',40)
                if G.control(): return 'control',nb
            continue
        if G.control():
            G.k('',30)
            if G.control(): return 'control',nb
        if f%480==0: G.k('A',3); G.k('',10)
        if f%1200==0: G.k('START',3); G.k('',10); G.k('B',3)
    return 'timeout',nb
def hideflags(mapname):
    d=json.load(open(R+'/data/maps/%s/map.json'%mapname))
    return sorted({o['flag'] for o in d.get('object_events',[]) if o.get('flag','0').startswith('FLAG_') and not o['flag'].startswith('FLAG_TEMP')})
t0=time.time()
for j in jobs:
    key=(j['map'],j['kind'],j['script'],j['var'],str(j['val']))
    if key in done: continue
    l=lay[j['lay']]; gr,nu=g.const('MAP_GROUP(%s)'%j['mid'],'MAP_NUM(%s)'%j['mid'])
    best=None
    for mode in ('natural','shown'):
        G.cmd('load %s/base.ss'%g.PT); G.k('',2); G.nosee(); G.log=[]
        try:
            if mode=='shown':
                for fl in hideflags(j['map']): G.flag(fl,False)
            if j['kind']=='frame':
                G.var(j['var'],cv(j['val']))
                c=[(j['x']+dx,j['y']+dy) for dx,dy,_ in DIRS if coll(l,j['x']+dx,j['y']+dy)==0] or [(j['x'],j['y'])]
                G.hook(1,gr,nu,c[0][0],c[0][1]); G.k('',200)
                res,nb=run()
            else:
                c=[(j['x']+dx,j['y']+dy,f) for dx,dy,f in DIRS if coll(l,j['x']+dx,j['y']+dy)==0 and [j['x']+dx,j['y']+dy] not in [list(t) for t in j['tt']]]
                c+= [(j['x']+dx,j['y']+dy,f) for dx,dy,f in DIRS if coll(l,j['x']+dx,j['y']+dy)==0]
                if not c: res,nb='no-approach',0
                else:
                    G.hook(1,gr,nu,c[0][0],c[0][1]); G.k('',200)
                    if not G.settle(900,'B'): res,nb='entry-timeout',0
                    else:
                        G.log=[]; G.var(j['var'],cv(j['val'])); G.step(c[0][2]); G.k('',20)
                        res,nb=run()
        except Exception as e:
            res,nb='error:'+str(e)[:80],0
        rec=dict(map=j['map'],kind=j['kind'],script=j['script'],var=j['var'],val=j['val'],xy=[j['x'],j['y']],mode=mode,res=res,battles=nb,st=state(),pos=list(G.pos()),text=[t for t in G.log if len(t)>3][:60])
        if best is None or (res=='control' and best['res']!='control'): 
            if best is not None: rec['natural_res']=best['res']
            best=rec
        if res=='control' and (rec['text'] or j['kind']=='frame'): break
        if res=='control' and mode=='natural' and not rec['text']: continue
    if best['res']!='control':
        try: G.shot('tr_%s_%s'%(j['map'],j['script'][-30:]))
        except Exception: pass
    out.write(json.dumps(best,ensure_ascii=False)+'\n'); out.flush()
print('worker',W,'done',len(jobs),'in',int(time.time()-t0),'s')
