import json,sys
from pools import *
dex=json.load(open('dex.json'))
van={e['map']:e for e in json.load(open('../pe/src/data/wild_encounters.json'))['wild_encounter_groups'][0]['encounters'] if e['base_label'].startswith('g')}
RATES={'land':[20,20,10,10,10,10,5,5,4,4,1,1],'surf':[60,30,5,3,2],'old':[70,30],'good':[60,20,20],'super':[40,40,15,4,1],'rock':[60,30,5,4,1],'dive':[60,30,5,3,2]}
UW={'UNDERWATER_ROUTE124':'U124','UNDERWATER_ROUTE126':'U126'}
CAPS=[19,27,35,39,49,54,69,75,95]
errs=[];warns=[];out={}
def lv(lo,hi,n,i):
    p=[0,.1,.2,.3,.3,.4,.5,.6,.6,.7,.8,.8][i] if n==12 else i/(n-1)*0.7
    a=lo+round((hi-lo)*p); return a,min(hi,a+2)
def band(seg,kind):
    s=max(seg,{'surf':6,'old':1,'good':3,'super':7,'rock':4,'dive':8}[kind]); lo,hi=BANDS[s]; mid=(lo+hi)//2
    return s,{'surf':(lo+2,hi-1),'old':(lo,lo+4),'good':(lo+2,lo+7),'super':(mid,hi),'rock':(lo,lo+6),'dive':(lo+2,hi)}[kind]
for key,name,seg,land,lr,kit,rock in MAPS:
    m='MAP_'+key; v=van.get(m,{'map':m}); pdx=PARADOX.get(key); rec={'name':name,'seg':seg,'paradox':pdx,'pools':{}}
    def add(kind,species,lo,hi,s):
        slots=[]
        n=len(species)
        for i,sp in enumerate(species):
            a,b=lv(lo,hi,n,i) if kind=='land' else (min(hi,lo+i),min(hi,lo+i+(hi-lo)//2))
            slots.append([sp,a,b])
        if pdx and kind in('land','surf','dive') and key.startswith(('ROUTE','VICTORY')):
            if kind=='land' and n==10: slots+= [[pdx,hi,hi],[pdx,hi,hi]]
            elif kind=='surf': slots[4]=[pdx,hi,hi]
        rec['pools'][kind]=dict(seg=s,slots=slots)
    if land:
        add('land',L[land],lr[0],lr[1],seg)
    if key in UW:
        s,(lo,hi)=band(8,'dive'); add('surf',UNDERWATER[UW[key]],lo,hi,s)
    if kit:
        K=KITS[kit]
        if 'water_mons' in v: s,(lo,hi)=band(seg,'surf'); add('surf',K['surf'],lo,hi,s)
        if 'fishing_mons' in v:
            for k in('old','good','super'): s,(lo,hi)=band(seg,k); add(k,OLD_ROD.get(key,K[k]) if k=='old' else K[k],lo,hi,s)
    if key in STARTER_RODS: rec['pools']['super']['slots'][4][0]=STARTER_RODS[key]
    if rock:
         s,(lo,hi)=band(seg,'rock'); add('rock',ROCK[rock],lo,hi,s)
    for meth in ('land_mons','water_mons','fishing_mons','rock_smash_mons'):
        k={'land_mons':'land','water_mons':'surf','fishing_mons':'old','rock_smash_mons':'rock'}[meth]
        if meth in v and k not in rec['pools']: errs.append(f'{m} missing {meth}')
    # checks
    allsp=set()
    for kind,p in rec['pools'].items():
        sl=p['slots']; exp=len(RATES[kind])
        if len(sl)!=exp: errs.append(f'{m} {kind} has {len(sl)} slots, needs {exp}')
        sp=[x[0] for x in sl]; allsp|=set(sp)
        if len(set(sp))>14: errs.append(f'{m} {kind} >14')
        gens={dex[s]['gen'] for s in sp if s in dex}
        if kind=='land' and len(gens)<4: warns.append(f'{m} land only {len(gens)} gens')
        for s,a,b in sl:
            if s not in dex: errs.append(f'{m} unknown {s}'); continue
            d=dex[s]
            if s in FORBIDDEN: errs.append(f'{m} forbidden {s}')
            if s!=pdx and set(d['flags'])&{'isLegendary','isMythical','isParadox','isUltraBeast','isRestrictedLegendary','isSubLegendary'}: errs.append(f'{m} legendary {s}')
            if a<d['min']: errs.append(f'{m} {kind} {s} Lv{a} < evolves-in Lv{d["min"]}')
            if d['from'] and not any(f[0].startswith('LEVEL') and f[1]>0 for f in d['from']) and a<30: warns.append(f'{m} {s} (non-level evo) at Lv{a}')
            if kind=='land' and d['evolvesAt'] and a>=d['evolvesAt']+12: warns.append(f'{m} {s} Lv{a} underevolved (evolves {d["evolvesAt"]})')
            cap=CAPS[p['seg']-1]
            if b>=cap: errs.append(f'{m} {s} Lv{b} >= cap {cap}')
    if len(allsp)>24: errs.append(f'{m} {len(allsp)} species (>24)')
    rec['distinct']=len(allsp); out[m]=rec
json.dump(out,open('design.json','w'),indent=0)
print('ERRORS',len(errs)); print('\n'.join(errs)); print('WARN',len(warns)); print('\n'.join(warns))
