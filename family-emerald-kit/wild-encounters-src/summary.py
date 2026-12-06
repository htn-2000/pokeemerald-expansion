import json
d=json.load(open('design.json'))
R={'land':[20,20,10,10,10,10,5,5,4,4,1,1],'surf':[60,30,5,3,2],'old':[70,30],'good':[60,20,20],'super':[40,40,15,4,1],'rock':[60,30,5,4,1]}
LBL={'land':'Grass / cave','surf':'Surf','old':'Old Rod','good':'Good Rod','super':'Super Rod','rock':'Rock Smash'}
SEG={1:'Before Gym 1 (Salman), cap 19',2:'Gym 1 to Gym 2 (Brian), cap 27',3:'Gym 2 to Gym 3 (Gandhar), cap 35',4:'Gym 3 to Gym 4 (Natalyn), cap 39',5:'Gym 4 to Gym 5 (Max), cap 49',6:'Gym 5 to Gym 6 (Raiie), cap 54',7:'Gym 6 to Gym 7 (Myko & Tiff), cap 69',8:'Gym 7 to Gym 8 (Meggie), cap 75',9:'Victory Road, cap 95'}
FIX={'FARFETCHD':"Farfetch'd",'MR_MIME':'Mr. Mime','JANGMO_O':'Jangmo-o','HAKAMO_O':'Hakamo-o','KOMMO_O':'Kommo-o','NIDORAN_F':'Nidoran♀','NIDORAN_M':'Nidoran♂','FLABEBE_RED':'Flabébé','INDEEDEE_M':'Indeedee','LYCANROC_MIDNIGHT':'Lycanroc (Midnight)'}
STRIP=['_PLANT','_GREEN','_SPRING','_RED_STRIPED','_SOLO','_AMPED','_PHONY','_AVERAGE','_DISGUISED','_UNREMARKABLE','_SHIELD','_EAST','_RED']
def nm(s):
    if s in FIX: return FIX[s]
    if s.endswith('_ALOLA'): return 'Alolan '+nm(s[:-6])
    for x in STRIP:
        if s.endswith(x): s=s[:-len(x)]; break
    return s.replace('_',' ').title()
o=['# Wild encounter tables (draft)','',
'Draft only. Nothing is in your game until you run `emerald-setup/wild-encounters.py`.','',
'**Rules used**','',
'- No pool has more than 14 Pokemon. (The game only has 12 grass slots, 5 Surf, 2/3/5 rod slots and 5 Rock Smash slots, so pools are 12 or fewer.)',
'- No area has more than 24 different species across grass, water, fishing and Rock Smash. (Grass alone tops out at 12, the game\'s slot count.)',
'- Every pool mixes generations 1-9.',
'- Every route after Brian (Gym 2) has a 2% Paradox Pokemon: the two 1% grass slots, and the last Surf slot (Surf odds changed to 60/30/5/3/2 to make a clean 2%). Routes 101-104, 115 and 116 get none because you walk them before Brian.',
'- Wild levels stay under each badge cap. Water levels follow when you get each tool: Old Rod in Oldale (start), Good Rod after Gym 2, Surf after Gym 5, Super Rod after Gym 6, Dive after Gym 7.',
'- New town grass (small patch, lower encounter rate) in 13 towns: all except Mauville, Littleroot (no Pokemon yet) and Pacifidlog (only water). Painted by town-grass.py.',
'- Every early fishing spot has its own Old Rod pair, so Nuzlocke players get a different fish at each one.',
'- Safari Zone: South = rare finds (Eevee, Chansey, Ditto, Hisuian forms, Dragonair, Porygon); Southwest = marsh + Hisuian/Galarian forms, dragon fishing (Dratini, Feebas, Lapras, Milotic); North = pseudo-legendary and fossil mountain; Northwest = mysterious forest (Absol, Zoroark, Mimikyu, Rotom, Spiritomb, Kleavor, Ursaluna) with rare fishing.',
'',
'**Type focus of the first 12 areas**','',
'| # | Area | Focus |','|---|---|---|',
'| 1 | Route 101 | Normal, Flying |','| 2 | Oldale Town | Fairy, Bug |','| 3 | Route 103 | Water, Dark |','| 4 | Route 102 | Grass, Poison |','| 5 | Petalburg City | Psychic, Dragon |','| 6 | Route 104 | Bug, Ground |','| 7 | Petalburg Woods | Ghost, Grass |','| 8 | Rustboro City | Rock, Electric |','| 9 | Route 116 | Fighting, Fire |','| 10 | Rusturf Tunnel | Ground, Steel |','| 11 | Dewford Town | Water, Ice |','| 12 | Granite Cave | Rock, Fighting, Dark |',
"- Kept out of the wild: Crocalor, Skeledirge, Snorlax and every legendary and mythical (legendaries come from the portals).",
'**Paradox by route (weak early, strong late)**','',
'| First reachable | Route: Paradox (method) |','|---|---|']
by={}
for m,r in d.items():
    if not r['paradox']: continue
    ps=[(k,p) for k,p in r['pools'].items() if any(s[0]==r['paradox'] for s in p['slots'])]
    seg=min(p['seg'] for k,p in ps); how=' + '.join('grass' if k=='land' else 'Surf' for k,p in ps)
    by.setdefault(seg,[]).append(f"{r['name'].split(' (')[0]}: {nm(r['paradox'])} ({how})")
for s in sorted(by): o.append(f"| {SEG[s].split(',')[0]} | {'; '.join(by[s])} |")
o+=['','Iron Crown is a bonus on Victory Road 1F (not a route). Drop it if you want routes only.','',
'Each map is listed under the badge stretch when you can first reach its grass/cave. Its water rows use the later tool timing above.','']
cur=None
for m,r in d.items():
    if r['seg']!=cur:
        cur=r['seg']; o+=['',f'## {SEG[cur]}','']
    o+=[f"### {r['name']}  ({r['distinct']} species)",'','| Method | Pokemon (chance, levels) |','|---|---|']
    for k in ['land','surf','old','good','super','rock']:
        if k not in r['pools']: continue
        agg={}
        for (sp,a,b),pct in zip(r['pools'][k]['slots'],R[k]):
            x=agg.setdefault(sp,[0,a,b]); x[0]+=pct; x[1]=min(x[1],a); x[2]=max(x[2],b)
        cells=[]
        for sp,(p,a,b) in agg.items():
            t=f"{nm(sp)} {p}% ({a if a==b else f'{a}-{b}'})"
            cells.append(f'**{t} Paradox**' if sp==r['paradox'] else t)
        o.append(f"| {'Dive' if m.startswith('MAP_UNDERWATER') else LBL[k]} | {', '.join(cells)} |")
    o.append('')
open('wild-encounters-summary.md','w').write('\n'.join(o))
