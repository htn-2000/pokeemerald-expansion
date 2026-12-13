# Tall-grass / land encounter test. usage: grass.py <worker> <nworkers> [mapfilter]
import g, json, sys, struct, re, collections, random, math
R=g.REPO; W=int(sys.argv[1]); NW=int(sys.argv[2]); FILT=sys.argv[3] if len(sys.argv)>3 else ''
NS=1000; NREAL=10
ODDS=[20,20,10,10,10,10,5,5,4,4,1,1]
wd=json.load(open(R+'/src/data/wild_encounters.json'))['wild_encounter_groups'][0]['encounters']
maps={}
import glob
for mp in glob.glob(R+'/data/maps/*/map.json'):
    d=json.load(open(mp)); maps[d['id']]=(mp.split('/')[-2],d)
lay={l['id']:l for l in json.load(open(R+'/data/layouts/layouts.json'))['layouts'] if l}
jobs=[e for e in wd if 'land_mons' in e and e['map'] in maps and not maps[e['map']][0].endswith('_Frlg') and FILT in maps[e['map']][0]]
_s=set(); jobs=[j for j in jobs if not (j['map'] in _s or _s.add(j['map']))]
jobs=[j for k,j in enumerate(jobs) if k%NW==W]
def norm(s): return re.sub('[^A-Z0-9]','',s.upper())
G=g.G('base.ss',quiet=True)
OUT=g.sym('gTestOut'); OUTN=g.sym('gTestOutN'); WILD=g.sym('gTestWild')
out=open('grass_%d.jsonl'%W,'w')
def rd(n):
    b=b''
    for o in range(0,4*n,800): b+=G.r(OUT+o,min(800,4*n-o))
    return struct.unpack('<%dH'%(2*n),b)
def hookw(c,x=0):
    G.w(OUTN,[0x77,0x77]); G.hook(c,x=x)
    for _ in range(400):
        v=G.r16(OUTN)
        if v!=0x7777: return v
        G.k('',2)
    raise Exception('hook timeout')
def ow(): return G.r32(g.sym('gMain')+4)==(g.sym('CB2_Overworld')|1)
for e in jobs:
    name,d=maps[e['map']]; mid=e['map']; lm=e['land_mons']; res={'map':name,'label':e['base_label'],'rate':lm['encounter_rate']}
    exp=collections.Counter(); rng={}
    for o,m in zip(ODDS,lm['mons']):
        exp[m['species']]+=o; a,b=rng.get(m['species'],(999,0)); rng[m['species']]=(min(a,m['min_level']),max(b,m['max_level']))
    res['table']={k:v for k,v in exp.items()}
    l=lay[d['layout']]; b=open(R+'/'+l['blockdata_filepath'],'rb').read(); w,h=l['width'],l['height']
    free=[(x,y) for y in range(h) for x in range(w) if (struct.unpack_from('<H',b,2*(x+y*w))[0]>>10)&3==0]
    try:
        G.cmd('load %s/base.ss'%g.PT); G.k('',2); G.nosee(); G.w(WILD,[0])
        gr,nu=g.const('MAP_GROUP(%s)'%mid,'MAP_NUM(%s)'%mid)
        x,y=free[len(free)//2]; G.hook(1,gr,nu,x,y); G.k('',150)
        if not G.settle(900,'B'): res['res']='entry-timeout'; raise StopIteration
        n=hookw(9); dd=rd(min(n,1024))
        tiles=list(zip(dd[0::2],dd[1::2])); res['grass_tiles']=n
        res['on_map']=(G.pos()[:2]==(gr,nu))
        n2=hookw(8,NS)
        if n2>=0xFFFE: res['res']='no-header'; raise StopIteration
        dd=rd(n2); sp=dd[0::2]; lv=dd[1::2]
        names={g.const(s):s for s in exp}
        cnt=collections.Counter(); bad=[]; lvbad=[]
        for s,v in zip(sp,lv):
            if s not in names: bad.append(s); continue
            cnt[names[s]]+=1
            a,bb=rng[names[s]]
            if not a<=v<=bb: lvbad.append((names[s],v))
        res['sample']={k:cnt[k] for k in exp}; res['n']=n2; res['off_table']=bad[:10]; res['lv_bad']=lvbad[:10]
        res['lv_seen']=[min(lv),max(lv)]
        chi=sum((cnt[k]-n2*exp[k]/100)**2/(n2*exp[k]/100) for k in exp); res['chi2']=round(chi,2); res['df']=len(exp)-1
        res['missing']=[k for k in exp if cnt[k]==0]
        # real walking
        real=[]; steps_tot=0
        ts=set(tiles); pairs=[(t,(t[0]+dx,t[1]+dy),dn) for t in tiles for dx,dy,dn in ((1,0,'RIGHT'),(0,1,'DOWN')) if (t[0]+dx,t[1]+dy) in ts]
        if not tiles: res['res']='no-grass'; raise StopIteration
        random.seed(hash(name)&0xffff); random.shuffle(pairs)
        OPP={'RIGHT':'LEFT','DOWN':'UP'}
        pi=0; fails=0
        while len(real)<NREAL and pi<len(pairs) and pi<12 and steps_tot<1500:
            (ax,ay),_,dn=pairs[pi]; pi+=1
            G.w(WILD,[0]); G.hook(7); G.hook(1,gr,nu,ax,ay); G.k('',150)
            if not G.settle(900,'B'): fails+=1; continue
            p0=G.pos()[2:]; G.w(WILD,[1]); st=0; cur=dn; moved=False
            while st<300 and len(real)<NREAL:
                G.log=[]; G.k(cur,16); G.k('',4); st+=1; steps_tot+=1
                if G.pos()[2:]!=p0: moved=True
                cur=OPP[dn] if cur==dn else dn
                if not ow() or G.inbattle():
                    spc=0
                    for _ in range(120):
                        G.k('',10)
                        if G.inbattle():
                            spc=G.r16(g.sym('gBattleMons')+0x8C)
                            if spc: break
                    G.k('',30)
                    lvl=G.r8(G.r32(g.sym('gEnemyPartyPtr'))+84)
                    nm=names.get(spc,'OFF:%d'%spc)
                    if spc in names and not rng[names[spc]][0]<=lvl<=rng[names[spc]][1]: nm+=' LVBAD'
                    r=G.battle(20000)
                    real.append({'text':nm,'lv':lvl,'steps':st,'end':r}); st=0
                    if r!='control': break
                    G.hook(7)
            if not moved: fails+=1
        res['real']=real; res['real_steps']=steps_tot; res['walk_fails']=fails
        res['real_off']=[r['text'] for r in real if r['text'].startswith('OFF') or 'LVBAD' in r['text']]
        res['res']='ok'
    except StopIteration: pass
    except Exception as ex: res['res']='error '+repr(ex)[:200]; G=g.G('base.ss',quiet=True)
    out.write(json.dumps(res)+'\n'); out.flush()
    print(name,res.get('res'),res.get('grass_tiles'),res.get('chi2'),len(res.get('real',[])),res.get('real_steps'),[r['text'][:30] for r in res.get('real',[])][:3],flush=True)
