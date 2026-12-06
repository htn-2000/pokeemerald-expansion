import json,re
from decisions import D,EXTRA
e=json.load(open('earliest.json'))
FIX={'FARFETCHD_GALAR':"Galarian Farfetch'd",'SIRFETCHD':"Sirfetch'd",'MR_MIME':'Mr. Mime','MR_MIME_GALAR':'Galarian Mr. Mime','MIME_JR':'Mime Jr.','PORYGON_Z':'Porygon-Z','PORYGON2':'Porygon2','TYPE_NULL':'Type: Null','HAKAMO_O':'Hakamo-o'}
def nm(s):
    if s in FIX: return FIX[s]
    for suf,pre in (('_ALOLA','Alolan '),('_GALAR','Galarian '),('_HISUI','Hisuian ')):
        if s.endswith(suf): return pre+nm(s[:-len(suf)])
    s=re.sub(r'_(PHONY|ANTIQUE|AVERAGE|SMALL|LARGE|SUPER|PLANT|SANDY|TRASH|SHIELD|STRAWBERRY_VANILLA_CREAM|UNREMARKABLE|MASTERPIECE|COUNTERFEIT|ARTISAN|CHEST|ROAMING|WHITE_STRIPED|NORMAL|ZERO)$','',s)
    m={'LYCANROC_MIDDAY':'Lycanroc (Midday)','LYCANROC_MIDNIGHT':'Lycanroc (Midnight)','LYCANROC_DUSK':'Lycanroc (Dusk)','ROCKRUFF_OWN_TEMPO':'Own Tempo Rockruff','DUDUNSPARCE_TWO_SEGMENT':'Dudunsparce','MAUSHOLD_FOUR':'Maushold','URSHIFU_SINGLE_STRIKE':'Urshifu (Single Strike)','URSHIFU_RAPID_STRIKE':'Urshifu (Rapid Strike)','BASCULEGION_M':'Basculegion','MEOWSTIC_M':'Meowstic','OINKOLOGNE_M':'Oinkologne','TOXTRICITY_AMPED':'Toxtricity','BASCULIN':'White-Striped Basculin'}
    return m.get(s,s.replace('_',' ').title())
SEG={1:'Before Gym 1 (Salman), cap 18',2:'Gym 1 to Gym 2 (Brian), cap 26',3:'Gym 2 to Gym 3 (Gandhar), cap 34',4:'Gym 3 to Gym 4 (Natalyn), cap 38',5:'Gym 4 to Gym 5 (Max), cap 48',6:'Gym 5 to Gym 6 (Raiie), cap 53',7:'Gym 6 to Gym 7 (Myko & Tiff), cap 68',8:'Gym 7 to Gym 8 (Meggie), cap 74',9:'Victory Road, cap 94'}
def now(k,v): return f'Lv {v}' if k=='L' else f'{v.title()} Stone'
skip_dupe={('TYROGUE','HITMONLEE'),('TYROGUE','HITMONTOP'),('WURMPLE','CASCOON'),('ESPURR','MEOWSTIC_F'),('LECHONK','OINKOLOGNE_F'),('TOXEL','TOXTRICITY_LOW_KEY'),('DUNSPARCE','DUDUNSPARCE_THREE_SEGMENT'),('TANDEMAUS','MAUSHOLD_THREE'),('BASCULIN_WHITE_STRIPED','BASCULEGION_F'),('GIMMIGHOUL_ROAMING','GHOLDENGO'),('PUMPKABOO_SMALL','GOURGEIST_SMALL'),('PUMPKABOO_LARGE','GOURGEIST_LARGE'),('PUMPKABOO_SUPER','GOURGEIST_SUPER'),('SINISTEA_ANTIQUE','POLTEAGEIST_ANTIQUE'),('POLTCHAGEIST_ARTISAN','SINISTCHA_MASTERPIECE')}
rows=[];noW=[];keep=[]
items=list(D.items())+list(EXTRA.items())
for (a,b),(k,v,n) in items:
    if (a,b) in skip_dupe or a.startswith('BURMY_SANDY') or a.startswith('BURMY_TRASH'): continue
    if k=='K':
        keep.append(f'{nm(a)} → {nm(b) if not a.startswith("BURMY") else "Wormadam/Mothim"} ({n})'); continue
    ea=e.get(a)
    cell=f'{nm(a)} → {nm(b)}'
    if ea: rows.append((ea[0],ea[1],cell,n,now(k,v),f'{ea[2].split(" land")[0].split(" surf")[0].split(" old")[0].split(" good")[0].split(" super")[0]}, Lv {ea[1]}'+(' as '+nm(re.search(r"as (\w+)",ea[2]).group(1)) if '(as' in ea[2] else '')))
    else: noW.append((cell,n,now(k,v)))
rows.sort()
out={}
for s in range(1,10):
    rs=[r for r in rows if r[0]==s]
    if not rs: continue
    t=f'### {SEG[s]}\n\n| Evolution | Proposed | Was | First catch |\n| --- | --- | --- | --- |\n'
    t+=''.join(f'| {c} | **{p}** | {n} | {w} |\n' for _,_,c,n,p,w in rs)
    out[s]=t
open('evo_tables.json','w').write(json.dumps({'segs':out,'now':noW,'keep':keep}))
print(len(rows),len(noW),len(keep)); print(out[1][:1500])
