import sys,random,json,functools,re,multiprocessing as mp
import pool
pool.wild=functools.lru_cache(None)(pool.wild)
pool.movepool=functools.lru_cache(None)(pool.movepool)
_f=pool.forms; pool.forms=functools.lru_cache(None)(lambda sp,seg:tuple(_f(sp,seg)))
import an
an.wild=pool.wild; an.movepool=pool.movepool; an.forms=pool.forms
from an import *
import bosses
from inv import inventory
BOSS={x for b in bosses.B for x in b[1].split('+')}
ALL='ALL'
OPT={'Route104':['Darian','Billy','Cindy','Ivan'],'Route116':['Janice','Jerry','Sarah','Dawson'],'Route106':['Douglas','Kyla'],'Route109':ALL,'Route109_SeashoreHouse':ALL,
'Route110':['Anthony','Abigail','Benjamin','Jaclyn','Jacob','Joseph'],'Route103':ALL,'Route117':ALL,
'Route111':['BattleWinstrates','Daisuke','Drew','Heidi','Beau','Becky','Dusty','Celia','Bryan','Branden'],'Route112':['Brice'],'Route113':['Lao','Lung','Wyatt','Lawrence'],
'Route114':['Charlotte','Kai','Steve','Ivy','Nolan','Claude'],'Route115':ALL,'JaggedPass':['Eric','Diana','Autumn','Julio'],'Route105':ALL,'Route107':ALL,'Route108':ALL,
'Route118':['Perry','Wade'],'Route119':['Greg','Donald','Chris','Takashi','Dayton'],'Route120':['Colin','Chip','Keigo'],'Route121':['Walter'],
'MtPyre_2F':ALL,'MtPyre_3F':ALL,'MtPyre_4F':ALL,'MtPyre_5F':ALL,'MtPyre_6F':ALL,'Route123':ALL,'Route124':['Roland','Isabella','Chad','Lila'],'Route125':ALL,'Route126':ALL,
'Route127':['Camden','Aidan','Athena','Koji','Jonah','Roger','Henry'],'Route128':['Wayne','Katelyn','Alexa','Carlee','Harrison'],'Route131':['Herman','Susie','Reli'],
'Route132':ALL,'Route133':ALL,'Route134':ALL,'MeteorFalls_1F_2R':ALL,'MagmaHideout_3F_2R':['Grunt10'],'SeafloorCavern_Room4':['Grunt3','Grunt4'],
'MossdeepCity_Gym':ALL,'SootopolisCity_Gym_B1F':ALL}
SKIPMAP={'SSTidalLowerDeck','SSTidalRooms','MeteorFalls_StevensCave'}
def classify(i):
    m=i['map']
    if m.startswith('AbandonedShip') or m.startswith('Route110_TrickHouse'): return 'optional'
    o=OPT.get(m)
    if o==ALL or (o and i['script'] in o): return 'optional'
    return 'mandatory'
def rows():
    out=[];seen=set()
    for i in inventory():
        if i['map'] in SKIPMAP or i['tid'] in BOSS or i['tid'] in seen: continue
        if re.match(r'(MAY|BRENDAN|WALLY)_',i['tid']): continue
        seen.add(i['tid']); i['cls']=classify(i); out.append(i)
    # winstrate chain
    for t in ['VICTORIA','VIVI','VICKY']: out.append(dict(map='Route111',script='Winstrates',tid=t,cls='optional'))
    return out
def one(i):
    random.seed(11)
    try:
        team,pots=bosses.team(i['tid'])
    except Exception as e:
        return dict(i,err=repr(e))
    mx=max(b.lvl for b in team); seg=next(s for s in range(1,10) if CAPS[s]>=mx)
    w=weather_of(team); fam,leg=build(seg,team,'x')
    info={}
    for r,f in fam.items():
        c=[]
        for m in f['mons']:
            v=[duel(m,b,w)[0] for b in team]; c.append((m,v))
        if c: info[r]=dict(common=f['common'],best=max(c,key=lambda c:sum(c[1])))
    commons=[r for r in info if info[r]['common'] and r not in STARTERS]
    N=60;f2=0;w2=0
    for n in range(N):
        box=random.sample(commons,14)+[random.choice(STARTERS)]
        t2=sorted([info[x]['best'][0] for x in box],key=lambda m:-(sum(m.st.values())+m.hp))[:6]
        r=fight(t2,team,pots,w,smart=False); w2+=r[0]; f2+=(6-r[1]) if r[0] else 6
    name=re.search(r'=== TRAINER_%s ===\nName: (.*)\nClass: (.*)'%i['tid'],bosses.tp)
    return dict(i,seg=seg,cap=CAPS[seg],n=len(team),lv=[b.lvl for b in team],items=sum(1 for b in team if b.item),lost=round(f2/N,2),win=round(w2/N*100),name=name.group(1) if name else '',klass=name.group(2) if name else '',mons=[b.sp for b in team])
if __name__=='__main__':
    R_=rows(); print(len(R_),sum(1 for r in R_ if r['cls']=='optional'),flush=True)
    with mp.Pool(4) as p: res=p.map(one,R_,chunksize=4)
    json.dump(res,open('all_trainers.json','w'),indent=0)
    print('done',sum(1 for r in res if 'err' in r))
