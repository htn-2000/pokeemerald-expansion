# Real surfing / fishing / Rock Smash sample. usage: water.py <worker> <n>
import g,struct,sys,json,glob
R=g.REPO; W=int(sys.argv[1]); NW=int(sys.argv[2])
MAPS=['Route102','Route103','PetalburgCity','DewfordTown','Route104','Route110','Route117','Route118','Route119','Route120','Route124','Route128','LilycoveCity','MossdeepCity','SootopolisCity','EverGrandeCity','MeteorFalls_1F_1R','VictoryRoad_B2F','SafariZone_Southwest','SeafloorCavern_Room6','Route134','PacifidlogTown','SlateportCity','Route122']
import os
if os.environ.get('MAPS'): MAPS=os.environ['MAPS'].split(',')
SKIP=int(os.environ.get('SKIP','0')); CASTS=int(os.environ.get('CASTS','20'))
wd=json.load(open(R+'/src/data/wild_encounters.json'))['wild_encounter_groups'][0]['encounters']
ids={}
for mp in glob.glob(R+'/data/maps/*/map.json'):
    d=json.load(open(mp)); ids[mp.split('/')[-2]]=d['id']
enc={}
for e in wd: enc.setdefault(e['map'],e)
rocks=[n for n,i in ids.items() if i in enc and 'rock_smash_mons' in enc[i] and not n.endswith('_Frlg')]
jobs=[('w',m) for m in MAPS]+([] if os.environ.get('MAPS') else [('r',m) for m in rocks])
jobs=[j for k,j in enumerate(jobs) if k%NW==W]
G=g.G('base.ss',quiet=True); G.nosee(); G.script('Test_Surfer'); G.k('',60); G.settle(600,'B'); G.save('wbase%d'%W)
OUT=g.sym('gTestOut'); OUTN=g.sym('gTestOutN'); WILD=g.sym('gTestWild')
TF=g.sym('Task_Fishing')|1; TK=g.sym('gTasks')
def water():
    G.w(OUTN,[0x77,0x77]); G.hook(9,a=1)
    for _ in range(300):
        n=G.r16(OUTN)
        if n!=0x7777: break
        G.k('',2)
    n=min(n,1000); d=struct.unpack('<%dH'%(2*n),b''.join(G.r(OUT+o,min(800,4*n-o)) for o in range(0,4*n,800))) if n else ()
    return set(zip(d[0::2],d[1::2]))
def enemy():
    spc=0
    for _ in range(120):
        G.k('',10)
        if G.inbattle():
            spc=G.r16(g.sym('gBattleMons')+0x8C)
            if spc: break
    G.k('',30); return spc,G.r8(G.r32(g.sym('gEnemyPartyPtr'))+84)
def check(ms,spc,lvl):
    for m in ms:
        if g.const(m['species'])==spc: 
            if any(g.const(x['species'])==spc and x['min_level']<=lvl<=x['max_level'] for x in ms): return m['species'][8:]+' %d'%lvl
            return 'LVBAD %s %d'%(m['species'],lvl)
    return 'OFF %d lv %d'%(spc,lvl)
def free_map_tile(name):
    lay={l['id']:l for l in json.load(open(R+'/data/layouts/layouts.json'))['layouts'] if l}
    d=json.load(open(R+'/data/maps/%s/map.json'%name)); l=lay[d['layout']]; b=open(R+'/'+l['blockdata_filepath'],'rb').read(); w=l['width']
    fr=[(i%w,i//w) for i in range(len(b)//2) if (struct.unpack_from('<H',b,2*i)[0]>>10)&3==0]; return fr[len(fr)//2]
out=open('water_%d.jsonl'%W,'a' if os.environ.get('MAPS') else 'w')
for kind,name in jobs:
    mid=ids[name]; e=enc[mid]; res={'map':name,'kind':kind}
    try:
        G.cmd('load %s/wbase%d.ss'%(g.PT,W)); G.k('',2); G.nosee(); G.w(WILD,[0])
        x0,y0=free_map_tile(name); G.warp(mid,x0,y0)
        if kind=='r':
            ms=e['rock_smash_mons']['mons']; got=[]
            for t in range(25):
                G.hook(7); G.script('Test_RockSmash'); G.k('',20)
                if G.inbattle() or not G.control():
                    spc,lvl=enemy()
                    if spc: got.append(check(ms,spc,lvl)); r=G.battle(20000)
                    else: G.settle(300,'B')
                else: got.append('-')
            res['rock']=got
        else:
            ws=water(); s=None; skip=SKIP
            for (x,y) in sorted(ws):
                for dx,dy,f in ((0,-1,'DOWN'),(-1,0,'RIGHT'),(1,0,'LEFT'),(0,1,'UP')):
                    if (x+dx,y+dy) not in ws and G.coll(x+dx,y+dy)==0:
                        G.warp(mid,x+dx,y+dy)
                        if G.pos()[2:]==(x+dx,y+dy) and not any(abs(o[2]-x-dx)+abs(o[3]-y-dy)<=2 for o in G.objs() if o[0]!=255 and (o[2],o[3])!=(x+dx,y+dy)):
                            if skip>0: skip-=1; continue
                            s=(x+dx,y+dy,f,x,y); break
                if s: break
            if not s: res['res']='no shore spot'; raise StopIteration
            res['spot']=s[:3]; G.k(s[2],10); G.k('',20); G.save('wspot%d'%W)
            fm=e['fishing_mons']['mons'] if 'fishing_mons' in e else None
            if fm:
                for rod,(a,b) in enumerate(((0,2),(2,5),(5,10))):
                    got=[]
                    for t in range(12 if rod else CASTS):
                        G.hook(7); G.hook(11,x=rod); r=None; seen=set()
                        for i in range(1500):
                            G.k('',2)
                            if G.inbattle(): r='battle'; break
                            st=None
                            for k in range(16):
                                if G.r32(TK+40*k)==TF and G.r8(TK+40*k+4): st=G.r16(TK+40*k+8)
                            if st is not None: seen.add(st)
                            if st in (8,9,11,12,13,14,15,17): G.k('A',2)
                            if st is None and i>30 and G.control(): r='away' if 14 in seen else '-'; break
                        if r=='battle':
                            spc,lvl=enemy(); got.append(check(fm[a:b],spc,lvl)); rr=G.battle(20000)
                            if rr!='control': got.append('BATTLE-STUCK'); G.cmd('load %s/wspot%d.ss'%(g.PT,W)); G.k('',2)
                        else: got.append(r or 'STUCK')
                        if r is None: G.cmd('load %s/wspot%d.ss'%(g.PT,W)); G.k('',2)
                    res['rod%d'%rod]=got
            if 'water_mons' in e:
                G.cmd('load %s/wspot%d.ss'%(g.PT,W)); G.k('',2); G.nosee()
                G.log=[]; G.k('A',3); G.k('',30); t=' '.join(G.log); res['surf_prompt']=t[:80]
                for i in range(40):
                    G.k('A',3); G.k('',20)
                    if G.pos()[2:]==(s[3],s[4]): break
                G.settle(600); res['surfing']=G.pos()[2:]==(s[3],s[4])
                if res['surfing']:
                    # find neighbour water tile to pace
                    nb=[(dn,op) for dx,dy,dn,op in ((1,0,'RIGHT','LEFT'),(-1,0,'LEFT','RIGHT'),(0,1,'DOWN','UP'),(0,-1,'UP','DOWN')) if (s[3]+dx,s[4]+dy) in ws]
                    got=[]; steps=0
                    if nb:
                        dn,op=nb[0]; cur=dn; G.w(WILD,[1])
                        while len(got)<8 and steps<900:
                            px,py=G.pos()[2:]; opts=[d for dx,dy,d in ((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')) if (px+dx,py+dy) in ws]
                            import random; cur=random.choice(opts) if opts else op; G.k(cur,7); G.k('',8); steps+=1; res['mv']=res.get('mv',0)+(G.pos()[2:]!=(px,py))
                            if G.inbattle() or G.r32(g.sym('gMain')+4)!=(g.sym('CB2_Overworld')|1):
                                spc,lvl=enemy(); got.append(check(e['water_mons']['mons'],spc,lvl)); rr=G.battle(20000); G.hook(7)
                                if rr!='control': got.append('BATTLE-STUCK'); break
                    res['surf']=got; res['surf_steps']=steps; res['end']=G.pos()[2:]; res['nws']=len(ws); G.shot('surf_'+name)
        res.setdefault('res','ok')
    except StopIteration: pass
    except Exception as ex: res['res']='error '+repr(ex)[:200]; G=g.G('base.ss',quiet=True)
    out.write(json.dumps(res)+'\n'); out.flush(); print(json.dumps(res)[:900],flush=True)
