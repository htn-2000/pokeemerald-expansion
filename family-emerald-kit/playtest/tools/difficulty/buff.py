import allt,json,multiprocessing as mp,random,re
from allt import *
_team=bosses.team
def bteam(tid):
    team,pots=_team(tid)
    mx=max(b.lvl for b in team); seg=next(s for s in range(1,10) if CAPS[s]>=mx); cap=CAPS[seg]
    top=cap-2
    out=[]
    for k,b in enumerate(sorted(team,key=lambda b:b.lvl)):
        # ace at cap-2, others 1-2 below, never lowered
        tgt=max(b.lvl, top-(1 if k<len(team)-1 else 0))
        m=Mon(b.sp,tgt,b.moves+b.setup,b.item or 'SITRUS_BERRY',b.abil,boss=True); out.append(m)
    return out,pots
if __name__=='__main__':
    R_=[r for r in rows() if r['cls']=='optional']
    bosses.team=bteam
    with mp.Pool(4) as p: res=p.map(one,R_,chunksize=4)
    json.dump(res,open('opt_buffed.json','w'))
