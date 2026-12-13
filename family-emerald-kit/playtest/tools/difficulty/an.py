import sys,random,json,itertools
from core import *
from pool import *
import bosses
random.seed(7)
STARTERS=['TREECKO','TORCHIC','MUDKIP']
PA=["RAIKOU","UXIE","MESPRIT","AZELF","COBALION","TERRAKION","VIRIZION","REGIELEKI"]
PB=["LATIAS","LATIOS","ZAPDOS","CRESSELIA","TORNADUS_INCARNATE","THUNDURUS_INCARNATE","LANDORUS_INCARNATE","TAPU_KOKO","TAPU_LELE","TAPU_BULU","TAPU_FINI","JIRACHI","WO_CHIEN","CHIEN_PAO","TING_LU","CHI_YU"]
PC=["MEWTWO","LUGIA","HO_OH","GIRATINA_ALTERED","RESHIRAM","ZEKROM","XERNEAS_NEUTRAL","YVELTAL","SOLGALEO","LUNALA","ZACIAN_HERO","KORAIDON"]
def legends(seg,label):
    out=[]
    if seg>=6: out.append(('A',PA))
    if seg>=9 or label.startswith('Meggie'): out.append(('B',PB)); 
    if seg>=9: out.append(('B2',PB)); out.append(('C',PC))
    return out
_bc={}
def pick4(sp,seg,team,item=None,iv=31):
    mp=movepool(sp,seg); cap=CAPS[seg]
    import os
    if os.environ.get('PLVL')=='ace': cap=max(b.lvl for b in team)
    m=Mon(sp,cap,mp,item,iv=iv)
    chosen=[]
    table={mv:[dmg(m,b,mv)/b.hp for b in team] for mv in m.moves}
    cur=[0]*len(team)
    for _ in range(4):
        bestm=None;bg=0
        for mv,row in table.items():
            if mv in chosen: continue
            g=sum(max(0,min(r,1.0)-min(c,1.0)) for r,c in zip(row,cur))
            if g>bg: bg=g;bestm=mv
        if not bestm: break
        chosen.append(bestm); cur=[max(c,r) for c,r in zip(cur,table[bestm])]
    m.moves=chosen; return m
def weather_of(team):
    for b in team:
        if b.abil in WAB: return WAB[b.abil]
    return None
def build(seg,team,label):
    iv=20 if seg<=3 else 31
    w=wild(seg); fam={}
    for sp,c in w.items():
        sp=resolve(sp)
        if not sp: continue
        r=root(sp)
        f=fam.setdefault(r,dict(common=False,forms=set()))
        f['common']|=(c=='common')
        for x in forms(sp,seg): f['forms'].add(x)
    for s in STARTERS: fam[s]=dict(common=True,forms=set(forms(s,seg)),starter=True)
    mg=megas(seg)
    for r,f in fam.items():
        f['mons']=[pick4(x,seg,team,iv=iv) for x in f['forms'] if x in SP]
        f['megas']=[pick4(x,seg,team,item=st,iv=iv) for x in f['forms'] for st in mg.get(x,[])]
    leg={}
    for nm,pl in legends(seg,label):
        leg[nm]=[pick4(x,seg,team,iv=31) for x in pl if x in SP]
    return fam,leg
def cduel(p,b,w,**k): return duel(p,b,w,**k)
def counter_stats(fam,team,w):
    res=[]
    for b in team:
        hard=[];soft=[];rarehard=[]
        for r,f in fam.items():
            hs=False;ss=False
            for m in f['mons']+f['megas']:
                d=duel(m,b,w,free_hit=True)
                if d[0] and d[1]>=0.25*m.hp: hs=True
                if duel(m,b,w)[0]: ss=True
            if hs: (hard if f['common'] else rarehard).append(r)
            if ss and f['common']: soft.append(r)
        res.append((b,hard,soft,rarehard))
    return res
POT={'Potion':20,'Super Potion':60,'Hyper Potion':120,'Max Potion':9999,'Full Restore':9999}
def fight(pteam,team,pots,w0,smart=True):
    """pteam: list of Mon (player). returns (win, player mons left, boss mons left)"""
    P=[[m,ehp(m),True] for m in pteam]; Bq=[[b,ehp(b),True] for b in team]; pots=list(pots)
    megaused=False
    bi=0; w=None; wt=0
    def setw(b):
        nonlocal w,wt
        if b.abil in WAB: w=WAB[b.abil]; wt=8 if b.item in('DAMP_ROCK','HEAT_ROCK','SMOOTH_ROCK','ICY_ROCK') else 5
    def value(pm,ph,first,b,bh,free):
        d=duel(pm,b,w,php=None if first else ph,bhp=bh,free_hit=free)
        return (1 if d[0] else 0, (d[1]/pm.hp) if d[0] else -d[2]/b.hp)
    def choose(b,bh,free,cur=None):
        best=None;bv=None
        for e in P:
            if e[1]<=0 or e is cur: continue
            v=value(e[0],e[1],e[2] and not free,b,bh,free)
            if bv is None or v>bv: bv=v;best=e
        return best,bv
    b=Bq[0]; setw(b[0])
    cur,_=choose(b[0],None,False)
    guard=0
    while guard<60:
        guard+=1
        if cur is None: return (False,0,sum(1 for x in Bq if x[1]>0))
        # smart switch option at start of each matchup
        if smart:
            stay=value(cur[0],cur[1],False,b[0],b[1],False)
            alt,av=choose(b[0],b[1],True,cur)
            if alt is not None and stay[0]==0 and av[0]==1: cur=alt; cur[1]-=best(b[0],cur[0],w)[0]
        d=duel(cur[0],b[0],w,php=cur[1],bhp=b[1])
        if d[4]: b[0]=boosted(b[0])
        wt-=d[3]
        if wt<=0: w=None
        if d[0]:
            # boss potion: if any left, boss mon gets healed once (costs boss a turn => player gets extra hit, roughly cancels) -> model as extra HP
            if pots and b[2]:
                h=min(POT.get(pots.pop(0),0),b[0].hp)*0.6
                b[1]=h; b[2]=False; cur[1]=d[1]
                if cur[1]<=0: cur=None
                continue
            cur[1]=d[1]; b[1]=0; bi+=1
            if bi>=len(Bq): return (True,sum(1 for x in P if x[1]>0),0)
            b=Bq[bi]; setw(b[0])
        else:
            cur[1]=0; b[1]=d[2]; b[2]=b[2]
            cur,_=choose(b[0],b[1],False)
    return (False,0,0)
