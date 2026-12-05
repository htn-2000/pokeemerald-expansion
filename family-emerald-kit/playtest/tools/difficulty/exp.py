import sys,random
from an import *
from bosses import key
def mk(team):
    out=[]
    for sp,lvl,item,ab,mv in team:
        s=resolve(key(sp)); assert s,sp
        for m in mv: assert key(m) in MV,m
        out.append(Mon(s,lvl,[key(m) for m in mv],key(item) if item else None,key(ab) if ab else None,boss=True))
    return out
def score(team,seg,pots,label='x',N=300,seed=7):
    random.seed(seed)
    team=mk(team); w=weather_of(team); fam,leg=build(seg,team,label)
    def sc(m): return [duel(m,b,w)[0] for b in team],[(lambda d:d[0] and d[1]>=0.25*m.hp)(duel(m,b,w,free_hit=True)) for b in team]
    info={}
    for r,f in fam.items():
        c=[(m,)+sc(m) for m in f['mons']]
        if c: info[r]=dict(common=f['common'],best=max(c,key=lambda c:sum(c[1])+.5*sum(c[2])),hard=[any(x[2][i] for x in c) for i in range(len(team))])
    commons=[r for r in info if info[r]['common'] and r not in STARTERS]
    f2=0;w2=0;wp=0
    for n in range(N):
        box=random.sample(commons,14)+[random.choice(STARTERS)]
        t2=sorted([info[x]['best'][0] for x in box],key=lambda m:-(sum(m.st.values())+m.hp))[:6]
        r=fight(t2,team,pots,w,smart=False); w2+=r[0]; f2+=(6-r[1]) if r[0] else 6
    hard=[sum(1 for r in commons+STARTERS if info[r]['hard'][i]) for i in range(len(team))]
    return round(f2/N,2),round(w2/N*100),hard
if __name__=='__main__':
    HP=['Hyper Potion','Hyper Potion']
    base=[("Musharna",33,"Twisted Spoon","Synchronize",["Stored Power","Calm Mind","Moonlight","Yawn"]),
 ("Meowstic",33,None,"Prankster",["Fake Out","Psybeam","Sucker Punch","Charm"]),
 ("Indeedee",34,None,"Inner Focus",["Psybeam","Shadow Ball","Disarming Voice","Calm Mind"]),
 ("Xatu",34,None,"Synchronize",["Psyshock","Air Slash","Confuse Ray","Reflect"]),
 ("Gardevoir",35,"Sitrus Berry","Synchronize",["Psychic","Dazzling Gleam","Calm Mind","Draining Kiss"])]
    star=("Starmie",33,"Mystic Water","Natural Cure",["Surf","Psychic","Power Gem","Recover"])
    mal=("Malamar",34,"Black Glasses","Contrary",["Superpower","Night Slash","Psycho Cut","Hypnosis"])
    arm=("Armarouge",34,"Charcoal","Flash Fire",["Psyshock","Lava Plume","Will-O-Wisp","Night Shade"])
    gal=("Gallade",34,None,"Sharpness",["Psycho Cut","Sacred Sword","Night Slash","Swords Dance"])
    exe=("Exeggutor",34,None,"Chlorophyll",["Psyshock","Giga Drain","Hypnosis","Leech Seed"])
    cly=("Claydol",34,None,"Levitate",["Earth Power","Extrasensory","Ancient Power","Cosmic Power"])
    meo=("Meowstic",33,"Light Clay","Prankster",["Fake Out","Psybeam","Sucker Punch","Charm"])
    print('base',score(base,4,HP))
    for nm,t in {'star for Mush':[star]+base[1:],'mal for Ind':base[:2]+[mal]+base[3:],'arm for Xatu':base[:3]+[arm,base[4]],
      'star+mal':[star,base[1],mal,base[3],base[4]],'star+mal+arm':[star,base[1],mal,arm,base[4]],'star+arm':[star,base[1],base[2],arm,base[4]],'mal+arm':[base[0],base[1],mal,arm,base[4]],
      'star+mal+gal':[star,base[1],mal,gal,base[4]],'star+arm+cly(Ind)':[star,base[1],cly,arm,base[4]],'star+mal+arm +1lvl':[(a,b+1,c,d,e) for a,b,c,d,e in [star,base[1],mal,arm,base[4]]]}.items():
        print(nm,score(t,4,HP))
