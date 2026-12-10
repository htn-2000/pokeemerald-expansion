import re,json,glob
D='../pe/src/data/pokemon/species_info/'
info={}
for g in range(1,10):
    t=open(D+f'gen_{g}_families.h').read()
    parts=re.split(r'\n\s*\[(SPECIES_\w+)\]\s*=\s*\n',t)
    for i in range(1,len(parts),2):
        sp=parts[i][8:]; body=parts[i+1]
        evos=[(m[0],int(m[1]),m[2][8:]) for m in re.findall(r'\{EVO_(\w+),\s*(\d+),\s*(SPECIES_\w+)',body)]
        flags=[f for f in ('isLegendary','isMythical','isParadox','isUltraBeast','isRestrictedLegendary','isSubLegendary') if f'.{f} = TRUE' in body]
        info[sp]={'gen':g,'evos':evos,'flags':flags}
minlvl={}; method={}
for sp,v in info.items():
    for m,l,to in v['evos']:
        if to in info:
            method.setdefault(to,[]).append((m,l,sp))
            if m.startswith('LEVEL'): minlvl[to]=min(minlvl.get(to,999),l if l>0 else 1)
for sp,v in info.items():
    v['min']=minlvl.get(sp,1); v['from']=method.get(sp,[])
    v['evolvesAt']=min([l for m,l,to in v['evos'] if m.startswith('LEVEL') and l>0],default=None)
json.dump(info,open('dex.json','w'))
print(len(info)); print({k:info[k] for k in ['SCREAM_TAIL','AZUMARILL','PIKACHU','RATTATA_ALOLA','GOLBAT','TINKATINK']})
print([k for k,v in info.items() if 'isParadox' in v['flags']])
