# Water / fishing / rock smash table sampling (generator only). usage: wsample.py
import g, json, struct, collections, glob
R=g.REPO; NS=1000
wd=json.load(open(R+'/src/data/wild_encounters.json'))['wild_encounter_groups'][0]['encounters']
maps={}
for mp in glob.glob(R+'/data/maps/*/map.json'):
    d=json.load(open(mp)); maps[d['id']]=(mp.split('/')[-2],d)
lay={l['id']:l for l in json.load(open(R+'/data/layouts/layouts.json'))['layouts'] if l}
KINDS=[('water_mons',1,[60,30,5,3,2],0),('rock_smash_mons',2,[60,30,5,4,1],0),('old_rod',3,[70,30],0),('good_rod',4,[60,20,20],2),('super_rod',5,[40,40,15,4,1],5)]
G=g.G('base.ss',quiet=True); OUT=g.sym('gTestOut'); OUTN=g.sym('gTestOutN')
def rd(n):
    b=b''
    for o in range(0,4*n,800): b+=G.r(OUT+o,min(800,4*n-o))
    return struct.unpack('<%dH'%(2*n),b)
def hookw(c,a=0,x=0):
    G.w(OUTN,[0x77,0x77]); G.hook(c,a=a,x=x)
    for _ in range(600):
        v=G.r16(OUTN)
        if v!=0x7777: return v
        G.k('',2)
    raise Exception('hook timeout')
out=open('wsample.jsonl','w'); seen=set()
for e in wd:
    if e['map'] not in maps or maps[e['map']][0].endswith('_Frlg') or e['map'] in seen: continue
    if not any(k in e for k in ('water_mons','rock_smash_mons','fishing_mons')): continue
    seen.add(e['map']); name,d=maps[e['map']]
    l=lay[d['layout']]; b=open(R+'/'+l['blockdata_filepath'],'rb').read(); w,h=l['width'],l['height']
    free=[(x,y) for y in range(h) for x in range(w) if (struct.unpack_from('<H',b,2*(x+y*w))[0]>>10)&3==0] or [(1,1)]
    G.cmd('load %s/base.ss'%g.PT); G.k('',2); G.nosee()
    gr,nu=g.const('MAP_GROUP(%s)'%e['map'],'MAP_NUM(%s)'%e['map'])
    x,y=free[len(free)//2]; G.hook(1,gr,nu,x,y); G.k('',150)
    if not G.settle(900,'B'): out.write(json.dumps({'map':name,'res':'entry-timeout'})+'\n'); print(name,'entry-timeout'); continue
    wt=hookw(9,a=1)
    for kind,area,odds,off in KINDS:
        key='fishing_mons' if 'rod' in kind else kind
        if key not in e: continue
        ms=e[key]['mons'][off:off+len(odds)]
        exp=collections.Counter(); rng={}
        for o,m in zip(odds,ms):
            exp[m['species']]+=o; a,bb=rng.get(m['species'],(999,0)); rng[m['species']]=(min(a,m['min_level']),max(bb,m['max_level']))
        n=hookw(8,a=area,x=NS); res={'map':name,'kind':kind,'water_tiles':wt,'on_map':G.pos()[:2]==(gr,nu),'table':dict(exp)}
        if n>=0xFFFE: res['res']='no-table-in-rom'
        else:
            dd=rd(n); names={g.const(s):s for s in exp}; cnt=collections.Counter(); bad=[]; lvbad=[]
            for s,v in zip(dd[0::2],dd[1::2]):
                if s not in names: bad.append(s); continue
                cnt[names[s]]+=1
                if not rng[names[s]][0]<=v<=rng[names[s]][1]: lvbad.append((names[s],v))
            res.update(res='ok',n=n,sample={k:cnt[k] for k in exp},off_table=bad[:8],n_off=len(bad),lv_bad=lvbad[:8],missing=[k for k in exp if cnt[k]==0],
                       chi2=round(sum((cnt[k]-n*exp[k]/100)**2/(n*exp[k]/100) for k in exp),2),df=len(exp)-1)
        out.write(json.dumps(res)+'\n'); out.flush()
    print(name,flush=True)
