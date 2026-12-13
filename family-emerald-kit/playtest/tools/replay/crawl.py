# Talk to every NPC on every map. usage: crawl.py <worker> <nworkers> [mapfilter]
import g, json, os, sys, glob, struct, time
R=g.REPO; W=int(sys.argv[1]); NW=int(sys.argv[2]); FILT=sys.argv[3] if len(sys.argv)>3 else ''
SKIPMAP=('BattleFrontier','TrainerHill','SecretBase','BattleColosseum','TradeCenter','RecordCorner','UnionRoom','BattlePyramid','ContestHall','InsideOfTruck','NavelRock','BirthIsland','FarawayIsland','SouthernIsland','ArtisanCave','AlteringCave','MarineCave','TerraCave','DesertUnderpass')
SKIPGFX=('CUTTABLE_TREE','BREAKABLE_ROCK','BERRY_TREE','PUSHABLE_BOULDER','ITEM_BALL','TRUCK','MOVING_BOX','MR_BRINEYS_BOAT','SS_TIDAL','SUBMARINE')
lay={l['id']:l for l in json.load(open(R+'/data/layouts/layouts.json'))['layouts'] if l}
def coll(l,x,y):
    if x<0 or y<0 or x>=l['width'] or y>=l['height']: return 3
    b=l['_b']; return (struct.unpack_from('<H',b,2*(x+y*l['width']))[0]>>10)&3
jobs=[]
for mp in sorted(glob.glob(R+'/data/maps/*/map.json')):
    name=mp.split('/')[-2]
    if any(name.startswith(s) for s in SKIPMAP) or name.endswith('_Frlg') or FILT not in name: continue
    d=json.load(open(mp))
    if d.get('layout') not in lay: continue
    for i,o in enumerate(d.get('object_events',[])):
        if o.get('script') in ('0x0','NULL','0',None): continue
        if any(s in o['graphics_id'] for s in SKIPGFX): continue
        jobs.append((name,d['id'],d['layout'],i+1,o))
jobs=[j for k,j in enumerate(jobs) if k%NW==W]
G=g.G('base.ss',quiet=True); G.nosee()
out=open('crawl_%d.jsonl'%W,'a'); done=set()
if os.path.exists('crawl_%d.jsonl'%W):
    for ln in open('crawl_%d.jsonl'%W):
        try: r=json.loads(ln); done.add((r['map'],r['lid']))
        except: pass
DIRS={'D':(0,1,'UP'),'U':(0,-1,'DOWN'),'L':(-1,0,'RIGHT'),'R':(1,0,'LEFT')}
def ok(): return G.r32(g.sym('gMain')+4)==(g.sym('CB2_Overworld')|1)
def attempt(mid,x,y,face):
    gr,nu=g.const('MAP_GROUP(%s)'%mid,'MAP_NUM(%s)'%mid)
    G.hook(1,gr,nu,x,y); G.k('',150)
    if not G.settle(900,'B'): return 'entry-timeout'
    G.log=[]; G.face(face); G.k('A',2); G.k('',10)
    r=G.mash(2400,'B')
    if r=='battle':
        r=G.battle(30000)
        n=0
        while r=='battle' and n<4: r=G.battle(30000); n+=1
    if r=='timeout':
        for i in range(40):
            G.k('A',3); G.k('',20); G.k('B',3); G.k('',20)
            if G.control(): r='control'; break
    return r
t0=time.time()
for n,(name,mid,lid_layout,lid,o) in enumerate(jobs):
    if (name,lid) in done: continue
    l=lay[lid_layout]
    if '_b' not in l: l['_b']=open(R+'/'+l['blockdata_filepath'],'rb').read()
    x,y=o['x'],o['y']; res=None; txt=[]; tried=[]
    cands=[]
    for d,(dx,dy,f) in DIRS.items():
        if coll(l,x+dx,y+dy)==0: cands.append((x+dx,y+dy,f))
    for d,(dx,dy,f) in DIRS.items():
        if coll(l,x+dx,y+dy)!=0 and coll(l,x+2*dx,y+2*dy)==0: cands.append((x+2*dx,y+2*dy,f))
    for (cx,cy,f) in cands[:5]:
        G.cmd('load %s/base.ss'%g.PT); G.k('',2); G.nosee()
        fl=o.get('flag','0')
        if fl.startswith('FLAG_') and not fl.startswith('FLAG_TEMP'):
            try: G.flag(fl,False)
            except Exception as e: pass
        res=attempt(mid,cx,cy,f); txt=list(G.log); tried.append((cx,cy,res,len(txt)))
        if txt or res!='control': break
    if (res is None or (res=='control' and not txt)):
        live=[ob for ob in G.objs() if ob[0]==lid] if res is not None else None
        if res is None:
            G.cmd('load %s/base.ss'%g.PT); G.k('',2); G.nosee()
            gr,nu=g.const('MAP_GROUP(%s)'%mid,'MAP_NUM(%s)'%mid); G.hook(1,gr,nu,x,y); G.k('',150); G.settle(900,'B')
            live=[ob for ob in G.objs() if ob[0]==lid]
        if not live: res='absent'
        else:
            lx,ly=live[0][2],live[0][3]; res='no-text'
            for d,(dx,dy,f) in DIRS.items():
                if (lx+dx,ly+dy) in [(c[0],c[1]) for c in tried]: continue
                gr,nu=g.const('MAP_GROUP(%s)'%mid,'MAP_NUM(%s)'%mid)
                G.hook(1,gr,nu,lx+dx,ly+dy); G.k('',150)
                if not G.settle(900,'B'): continue
                G.log=[]; G.face(f); G.k('A',2); G.k('',10); r2=G.mash(2400,'B')
                if r2=='battle': r2=G.battle(30000)
                tried.append((lx+dx,ly+dy,r2,len(G.log)))
                if G.log or r2!='control':
                    txt=list(G.log); res=r2; break
    if res not in ('control',):
        try: G.shot('cr_%s_%d'%(name,lid))
        except Exception: pass
    rec={'map':name,'lid':lid,'gfx':o['graphics_id'][14:],'script':o['script'],'xy':[x,y],'res':res,'tried':tried,'text':[t for t in txt if len(t)>3][:12]}
    out.write(json.dumps(rec,ensure_ascii=False)+'\n'); out.flush()
    if not ok() and res=='timeout':
        pass
print('worker',W,'done',len(jobs),'in',int(time.time()-t0),'s')
