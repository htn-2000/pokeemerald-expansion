import sys,random,json,pickle
from an import *
N=int(sys.argv[1]) if len(sys.argv)>1 else 300
BOX=14
out=[]
for label,tid,seg,kind in bosses.B:
    team,pots=bosses.team(tid); w=weather_of(team)
    fam,leg=build(seg,team,label)
    # per-mon matrices
    def sc(m): 
        v=[duel(m,b,w) for b in team]; h=[duel(m,b,w,free_hit=True) for b in team]
        return [x[0] for x in v],[x[0] and x[1]>=0.25*m.hp for x in h]
    info={}
    for r,f in fam.items():
        cands=[(m,)+sc(m) for m in f['mons']]
        mc=[(m,)+sc(m) for m in f['megas']]
        if not cands: continue
        bestc=max(cands,key=lambda c:(sum(c[1])+0.5*sum(c[2])))
        bestm=max(mc,key=lambda c:(sum(c[1])+0.5*sum(c[2]))) if mc else None
        info[r]=dict(common=f['common'],best=bestc,mega=bestm,any_soft=[any(c[1][i] for c in cands+mc) for i in range(len(team))],any_hard=[any(c[2][i] for c in cands+mc) for i in range(len(team))])
    linfo={k:[(m,)+sc(m) for m in v] for k,v in leg.items()}
    commons=[r for r in info if info[r]['common'] and r not in STARTERS]
    permon=[]
    for i,b in enumerate(team):
        hard=[r for r in commons+STARTERS if info[r]['any_hard'][i]]; soft=[r for r in commons+STARTERS if info[r]['any_soft'][i]]
        # threat: share of common families' best form that this boss mon beats 1v1
        permon.append(dict(mon=b.sp+(' (Mega)' if b.mega else ''),lvl=b.lvl,hard=len(hard),soft=len(soft),hard_ex=sorted(hard,key=lambda r:-sum(info[r]['best'][1]))[:6],legend_hard={k:sum(1 for c in v if c[2][i]) for k,v in linfo.items()}))
    def select(box,extra):
        # box: list of family roots; extra: list of legend cands
        cands=[info[r]['best'] for r in box]+extra
        megas_=[(r,info[r]['mega']) for r in box if info[r]['mega']]
        chosen=[];cov=[False]*len(team)
        pool_=list(cands)
        while len(chosen)<6 and pool_:
            c=max(pool_,key=lambda c:(sum(1 for i in range(len(team)) if c[1][i] and not cov[i]),sum(c[1])+0.5*sum(c[2]),sum(c[0].st.values())))
            pool_.remove(c); chosen.append(c); cov=[a or b_ for a,b_ in zip(cov,c[1])]
        t=[c[0] for c in chosen]
        if megas_:
            r,mm=max(megas_,key=lambda x:sum(x[1][1])+0.5*sum(x[1][2]))
            base=info[r]['best'][0]
            if base in t: t[t.index(base)]=mm[0]
            elif sum(mm[1])>sum(chosen[-1][1]): t[-1]=mm[0]
        return t
    wins=0;cas=0;left=0;rnd=0;f1=0;f2=0
    for n in range(N):
        box=random.sample(commons,min(BOX,len(commons)))+[random.choice(STARTERS)]
        extra=[random.choice(v) for k,v in linfo.items() if v and random.random()<0.7]
        t=select(box,extra)
        r=fight(t,team,pots,w,smart=True); wins+=r[0]; left+=r[1] if r[0] else 0; f1+=(6-r[1]) if r[0] else 6
        t2=sorted([info[x]['best'][0] for x in box],key=lambda m:-(sum(m.st.values())+m.hp))[:6]
        r2=fight(t2,team,pots,w,smart=False); cas+=r2[0]; f2+=(6-r2[1]) if r2[0] else 6
        t3=[info[x]['best'][0] for x in random.sample(box,6)]
        rnd+=fight(t3,team,pots,w,smart=False)[0]
    bt=select(commons+STARTERS,[])
    br=fight(bt,team,pots,w,smart=True)
    rec=dict(label=label,seg=seg,kind=kind,cap=CAPS[seg],levels=[b.lvl for b in team],weather=w,pots=pots,families=len(commons)+1,prepared=wins/N,casual=cas/N,faint_prep=f1/N,faint_strong=f2/N,rnd=rnd/N,left=left/max(1,wins),best_team=[m.sp+('-Mega' if m.mega else '') for m in bt],best_result=br,permon=permon,setup=[(b.sp,b.setup) for b in team if b.setup],status=[(b.sp,b.status) for b in team if b.status])
    out.append(rec)
    print(f"{label:30s} cap {CAPS[seg]} lv {min(rec['levels'])}-{max(rec['levels'])} box {rec['families']:3d} prepared {rec['prepared']*100:5.1f}% strongest6 {rec['casual']*100:5.1f}% random6 {rec['rnd']*100:5.1f}% left {rec['left']:.1f} best {br}",flush=True)
    for p in permon: print(f"      {p['mon']:22s} L{p['lvl']} hard {p['hard']:3d} soft {p['soft']:3d} {p['hard_ex'][:4]} leg {p['legend_hard']}")
import os
json.dump(out,open('out_%s.json'%os.environ.get('PLVL','cap'),'w'),indent=1,default=str)
