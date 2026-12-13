"""Nuzlocke run simulator (paper model) for Pokemon Family Emerald.
One first encounter per area (dupes clause), gifts allowed, casino claim, player at the level cap,
boss fights in story order; a fainted Pokemon is dead for the rest of the run; a wipe ends the run.
Usage: python3 nuz.py N [claim_badges] [legend_prob]"""
import os,sys,re,json,random,copy,collections
from an import *
sys.path.insert(0,'/mnt/project-files/emerald-setup/wild-encounters-src'); import pools
N=int(sys.argv[1]) if len(sys.argv)>1 else 300
CLAIM=int(sys.argv[2]) if len(sys.argv)>2 else 3
LEGP=float(sys.argv[3]) if len(sys.argv)>3 else 0.7
random.seed(11)
J=json.load(open(R+'src/data/wild_encounters.json'))['wild_encounter_groups'][0]
RATES={f['type']:f['encounter_rates'] for f in J['fields']}
ENC={e['map']:e for e in J['encounters']}
GROUP=['Granite Cave','Mirage Tower','Mt. Pyre','Magma Hideout','Shoal Cave','Seafloor Cavern','Safari Zone','New Mauville','Cave of Origin','Sky Pillar','Victory Road','Abandoned Ship B1F']
def gkey(name):
    for g in GROUP:
        if name.startswith(g): return g
    if name.startswith('Meteor Falls'): return 'Meteor Falls' if 'entrance' in name else 'Meteor Falls (deep)'
    if name.startswith('Underwater'): return 'Underwater'
    return re.sub(r' \(.*\)$','',name)
LABELS=[b[0] for b in bosses.B]
def idx(l): return LABELS.index(l)
LATE8={'Underwater':'Tracey (Seafloor)','Route 128':'Tracey (Seafloor)','Seafloor Cavern':'Tracey (Seafloor)',
       'Sootopolis City':'Quoc (Sky Pillar)','Cave of Origin':'Quoc (Sky Pillar)','Sky Pillar':'Quoc (Sky Pillar)'}
AREAS=collections.OrderedDict()
for mp_,name,seg,*_ in pools.MAPS:
    k=gkey(name)
    a=AREAS.setdefault(k,dict(seg=seg,maps=[]))
    a['maps'].append('MAP_'+mp_)
for k,a in AREAS.items():
    s=a['seg']
    if s==8: a['from']=idx(LATE8.get(k,'Meggie (Gym 8)'))
    else: a['from']=min(i for i,b in enumerate(bosses.B) if b[2]>=s)
def table(a):
    """first-encounter table: land, else surf (Surf from seg 6, Dive seg 8), else Old Rod"""
    for kind in ('land_mons','water_mons','fishing_mons'):
        rows=[]
        for m in a['maps']:
            e=ENC.get(m)
            if not e or kind not in e: continue
            mons=e[kind]['mons']; rt=RATES[kind]
            if kind=='fishing_mons': mons=mons[:2]; rt=rt[:2]
            if kind=='water_mons' and a['seg']<6: continue
            rows+= [(mon['species'].replace('SPECIES_',''),r) for mon,r in zip(mons,rt)]
            break
        if rows: return kind,rows
    return None,[]
for k,a in AREAS.items(): a['kind'],a['rows']=table(a)
GIFT=[('starter',['TREECKO','TORCHIC','MUDKIP'],'Rival 2 (Rustboro)'),  # starter available from the start; index fixed below
      ('Kip gift',['PAWNIARD'],'Tomas (Mt. Chimney)'),('Tate gift',['ONIX'],'Tomas (Mt. Chimney)'),
      ('Wynaut egg',['WYNAUT'],'Natalyn (Gym 4)'),('Fossil',['LILEEP','ANORITH'],'Max (Gym 5)'),('Castform',['CASTFORM_NORMAL'],'Raiie (Gym 6)')]
import importlib.util
CT={2:["SMOOCHUM","ELEKID","MAGBY","HAPPINY"],3:["TAUROS","MILTANK","PINSIR","HERACROSS"],4:["DRUDDIGON","HAWLUCHA","ROTOM","TOXEL"],5:["LARVITAR","BAGON","AXEW","FRIGIBAX"],6:["DRATINI","DEINO","GOOMY"],7:["GIBLE","JANGMO_O","DREEPY"],8:["CELEBI","VICTINI","SHAYMIN","KELDEO","MAGEARNA","HOOPA"]}
CLAIM_AT={2:'Gandhar (Gym 3)',3:'Tomas (Mt. Chimney)',4:'Max (Gym 5)',5:'Tracey (Weather Inst.)',6:'Rival 6 (Lilycove)',7:'Quoc + Tomas (Space Center)',8:'Rival 7 (Victory Road)'}
_pk={}
def cand(sp,s,label,team,item=None):
    k=(sp,label,item)
    if k not in _pk: _pk[k]=pick4(sp,s,team,item=item,iv=20 if s<=3 else 31)
    return _pk[k]
def options(fsp,seg,label,team,mg,joined):
    """best mons for one owned family at this boss: (normal candidates, mega candidates)"""
    fs=set()
    for sp,j in joined:
        fs|=set(forms(sp,seg)) if (resolve(sp) or sp) in SP else set()
    fs=[x for x in fs if x in SP]
    return [cand(x,seg,label,team) for x in fs],[cand(x,seg,label,team,item=st) for x in fs for st in mg.get(x,[])]
_sc={}
def sc(m,team,w,label):
    k=(id(m),label)
    if k not in _sc:
        v=[duel(m,b,w)[0] for b in team]; h=[]
        for b in team:
            d=duel(m,b,w,free_hit=True); h.append(d[0] and d[1]>=0.25*m.hp)
        _sc[k]=(v,h)
    return _sc[k]
def select(cands,megas_,team,w,label):
    chosen=[];cov=[False]*len(team);pool_=list(cands)
    while len(chosen)<6 and pool_:
        def key(m):
            v,h=sc(m,team,w,label)
            return (sum(1 for i in range(len(team)) if v[i] and not cov[i]),sum(v)+0.5*sum(h),sum(m.st.values()))
        c=max(pool_,key=key); pool_.remove(c); chosen.append(c)
        cov=[a or b_ for a,b_ in zip(cov,sc(c,team,w,label)[0])]
    if megas_:
        fam_,mm=max(megas_,key=lambda x:sum(sc(x[1],team,w,label)[0])+0.5*sum(sc(x[1],team,w,label)[1]))
        base=[c for c in chosen if c._fam==fam_]
        if base: chosen[chosen.index(base[0])]=mm
        elif chosen and sum(sc(mm,team,w,label)[0])>sum(sc(chosen[-1],team,w,label)[0]): chosen[-1]=mm
    return chosen
def fight_d(pteam,team,pots,smart=True):
    """an.fight with faint tracking. returns (win, [fainted Mon])"""
    P=[[m,ehp(m),True] for m in pteam]; Bq=[[b,ehp(b),True] for b in team]; pots=list(pots)
    bi=0; w=None; wt=0
    def setw(b):
        nonlocal w,wt
        if b.abil in WAB: w=WAB[b.abil]; wt=8 if b.item in('DAMP_ROCK','HEAT_ROCK','SMOOTH_ROCK','ICY_ROCK') else 5
    def value(pm,ph,first,b,bh,free):
        d=duel(pm,b,w,php=None if first else ph,bhp=bh,free_hit=free)
        return (1 if d[0] else 0,(d[1]/pm.hp) if d[0] else -d[2]/b.hp)
    def choose(b,bh,free,cur=None):
        best_=None;bv=None
        for e in P:
            if e[1]<=0 or e is cur: continue
            v=value(e[0],e[1],e[2] and not free,b,bh,free)
            if bv is None or v>bv: bv=v;best_=e
        return best_,bv
    dead=lambda:[e[0] for e in P if e[1]<=0]
    b=Bq[0]; setw(b[0]); cur,_=choose(b[0],None,False); guard=0
    while guard<80:
        guard+=1
        if cur is None: return (False,dead())
        if smart:
            stay=value(cur[0],cur[1],False,b[0],b[1],False)
            alt,av=choose(b[0],b[1],True,cur)
            if alt is not None and stay[0]==0 and av[0]==1: cur=alt; cur[1]-=best(b[0],cur[0],w)[0]
            if cur[1]<=0: cur,_=choose(b[0],b[1],False); continue
        d=duel(cur[0],b[0],w,php=cur[1],bhp=b[1])
        if d[4]: b[0]=boosted(b[0])
        wt-=d[3]
        if wt<=0: w=None
        if d[0]:
            if pots and b[2]:
                b[1]=min(POT.get(pots.pop(0),0),b[0].hp)*0.6; b[2]=False; cur[1]=d[1]
                if cur[1]<=0: cur=None
                continue
            cur[1]=d[1]; b[1]=0; bi+=1
            if bi>=len(Bq): return (True,dead())
            b=Bq[bi]; setw(b[0])
        else:
            cur[1]=0; b[1]=d[2]; cur,_=choose(b[0],b[1],False)
    return (False,dead())
TEAMS={l:bosses.team(t) for l,t,s,k in bosses.B}
LEG=[(6,PA),(9,PB),(9,PB),(9,PC)]
def run_one():
    owned=collections.OrderedDict()   # fam root -> list of (species, from boss idx)
    caught=[]
    def add(sp,frm,src):
        r=root(resolve(sp) or sp)
        if r in owned: return False
        owned[r]=[(sp,frm)]; caught.append((src,sp,frm)); return True
    add(random.choice(['TREECKO','TORCHIC','MUDKIP']),0,'starter')
    for k,a in AREAS.items():
        if not a['rows']: continue
        sps=[s for s,_ in a['rows']]; ws=[r for _,r in a['rows']]
        for _ in range(10):
            sp=random.choices(sps,ws)[0]
            if add(sp,a['from'],k): break
    for g,l,at in GIFT[1:]: add(random.choice(l),idx(at),g)
    tier=CT[max(2,min(8,CLAIM))]; add(random.choice(tier),idx(CLAIM_AT[max(2,min(8,CLAIM))]),'casino')
    for s,pl in LEG:
        if random.random()<LEGP:
            at=min(i for i,b in enumerate(bosses.B) if b[2]>=s)
            for _ in range(5):
                if add(random.choice(pl),at,'legend'): break
    deadfam=set(); log=[]
    for i,(label,tid,seg,kind) in enumerate(bosses.B):
        team,pots=TEAMS[label]; w=weather_of(team); mg=megas(seg)
        cands=[];megas_=[]
        for r,j in owned.items():
            if r in deadfam or j[0][1]>i: continue
            c,m=options(r,seg,label,team,mg,j)
            if not c: continue
            bestc=max(c,key=lambda x:sum(sc(x,team,w,label)[0])+0.5*sum(sc(x,team,w,label)[1]))
            bestc._fam=r; cands.append(bestc)
            if m:
                bm=max(m,key=lambda x:sum(sc(x,team,w,label)[0])+0.5*sum(sc(x,team,w,label)[1])); bm._fam=r; megas_.append((r,bm))
        alive=len(cands)
        import os
        if os.environ.get('CASUAL'):
            t=sorted(cands,key=lambda m:-(sum(m.st.values())+m.hp))[:6]
            if megas_ and t:
                fam_,mm=max(megas_,key=lambda x:sum(x[1].st.values()))
                base=[c for c in t if c._fam==fam_]
                if base: t[t.index(base[0])]=mm
            win,dead=fight_d(t,team,pots,smart=False)
        else:
            t=select(cands,megas_,team,w,label)
            win,dead=fight_d(t,team,pots)
        for m in dead: deadfam.add(m._fam)
        log.append((label,alive,len(t),win,len(dead)))
        if not win: return False,log,caught
    return True,log,caught
if __name__=='__main__':
    res=[run_one() for _ in range(N)]
    reach=collections.Counter(); die=collections.Counter(); deaths=collections.defaultdict(list); alive=collections.defaultdict(list)
    for ok,log,c in res:
        for label,al,n,win,d in log:
            reach[label]+=1; deaths[label].append(d); alive[label].append(al)
            if not win: die[label]+=1
    print(f'runs {N} claim at {CLAIM} badges, legend prob {LEGP}: full clears {sum(1 for r in res if r[0])/N*100:.1f}%')
    out=[]
    for label in LABELS:
        r=reach[label]
        if not r: continue
        dl=deaths[label]
        print(f'{label:30s} reach {r/N*100:5.1f}%  wiped here {die[label]/r*100:5.1f}% of arrivals  avg deaths {sum(dl)/len(dl):.2f}  usable box {sum(alive[label])/len(alive[label]):.1f}')
        out.append(dict(label=label,reach=r/N,wipe=die[label]/r,deaths=sum(dl)/len(dl),box=sum(alive[label])/len(alive[label])))
    json.dump(dict(full=sum(1 for r in res if r[0])/N,rows=out,claim=CLAIM,legp=LEGP),open(f'nuz_{CLAIM}_{LEGP}{os.environ.get("CASUAL","")}.json','w'))
