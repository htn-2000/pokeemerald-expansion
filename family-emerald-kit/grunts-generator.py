import re,json,random,glob,sys
R='/home/user/htn-2000/pokeemerald-expansion/'
def C(n): return re.sub(r'[^A-Z0-9]+','_',n.upper()).strip('_')
info={}
for f in glob.glob(R+'src/data/pokemon/species_info/gen_*_families.h'):
    s=open(f).read()
    for m in re.finditer(r'\[SPECIES_([A-Z0-9_]+)\]\s*=\s*\{(.*?)\n    \},', s, re.S):
        b=m.group(2); a=re.search(r'\.abilities = \{([^}]*)\}',b); l=re.search(r'\.levelUpLearnset = (\w+)',b)
        info[m.group(1)]=dict(ab=[x.strip().replace('ABILITY_','') for x in a.group(1).split(',')] if a else [],lu=l.group(1) if l else None)
lus={}
s=open(R+'src/data/pokemon/level_up_learnsets/gen_9.h').read()
for m in re.finditer(r'static const struct LevelUpMove (\w+)\[\] = \{(.*?)\};', s, re.S):
    lus[m.group(1)]=[(int(a),b) for a,b in re.findall(r'LEVEL_UP_MOVE\(\s*(\d+),\s*MOVE_([A-Z0-9_]+)\)',m.group(2))]
BAN={'SAND_ATTACK','SMOKESCREEN','MUD_SLAP','DOUBLE_TEAM','MINIMIZE','FLASH','KINESIS','MUDDY_WATER','OCTAZOOKA','MIRROR_SHOT','NIGHT_DAZE','LEAF_TORNADO','MUD_BOMB','SPLASH','MEMENTO','DESTINY_BOND','SELF_DESTRUCT','EXPLOSION','MISTY_EXPLOSION','FINAL_GAMBIT','HEALING_WISH','LUNAR_DANCE','TRANSFORM','AFTER_YOU','HELPING_HAND','ALLY_SWITCH','FOLLOW_ME','RAGE_POWDER','CELEBRATE','HOLD_HANDS','TEETER_DANCE','SAFEGUARD','MEAN_LOOK','SPITE','TRICK_ROOM','BELCH','SPIT_UP','SWALLOW','STOCKPILE','NATURAL_GIFT','FLING','BIDE','LAST_RESORT'}
def nice(m): return ' '.join(w.capitalize() for w in m.split('_')).replace('U Turn','U-turn').replace('Will O Wisp','Will-O-Wisp')
CH={'Poochyena':[('Poochyena',0),('Mightyena',18)],'Carvanha':[('Carvanha',0),('Sharpedo',30)],'Zubat':[('Zubat',0),('Golbat',22),('Crobat',45)],
'Wingull':[('Wingull',0),('Pelipper',25)],'Tentacool':[('Tentacool',0),('Tentacruel',30)],'Grimer':[('Grimer',0),('Muk',38)],'Corphish':[('Corphish',0),('Crawdaunt',30)],
'Croagunk':[('Croagunk',0),('Toxicroak',37)],'Mareanie':[('Mareanie',0),('Toxapex',38)],'Sneasel':[('Sneasel',0),('Weavile',45)],
'Numel':[('Numel',0),('Camerupt',33)],'Koffing':[('Koffing',0),('Weezing',35)],'Slugma':[('Slugma',0),('Magcargo',38)],'Baltoy':[('Baltoy',0),('Claydol',36)],
'Geodude':[('Geodude',0),('Graveler',25),('Golem',45)],'Houndour':[('Houndour',0),('Houndoom',24)],'Sandile':[('Sandile',0),('Krokorok',29),('Krookodile',40)],'Salandit':[('Salandit',0),('Salazzle',33)]}
AQUA=['Poochyena','Carvanha','Zubat','Wingull','Tentacool','Grimer','Corphish','Croagunk','Mareanie','Sneasel']
MAGMA=['Poochyena','Numel','Zubat','Koffing','Slugma','Baltoy','Geodude','Houndour','Sandile','Salandit']
BOOM={'Koffing','Grimer','Geodude'}
def evo(base,lv):
    sp=base
    for s_,l in CH[base]:
        if lv>=l: sp=s_
    return sp
def moves(sp,lv):
    lst=[(l,m) for l,m in lus[info[C(sp)]['lu']] if l<=max(lv,1) and m not in BAN]
    out=[]
    for l,m in reversed(lst):
        if m not in out: out.append(m)
        if len(out)==4: break
    return out[::-1]
def has(sp,lv,mv):
    return any(m==mv and l<=lv for l,m in lus[info[C(sp)]['lu']])
# location bands: (lo,hi,size_lo,size_hi,item_pool)
BAND={'Petalburg Woods':(14,14,2,2,['Oran Berry']),'Rusturf Tunnel':(14,15,2,2,['Oran Berry']),'Slateport Museum':(20,22,2,2,['Oran Berry']),
'Mt. Chimney':(26,28,2,3,['Oran Berry','Charcoal']),'Jagged Pass':(26,28,2,3,['Oran Berry','Charcoal']),'Weather Institute':(40,43,3,3,['Sitrus Berry','Mystic Water','Poison Barb']),
'Mt. Pyre':(50,53,3,3,['Sitrus Berry','Black Glasses','Poison Barb']),'Magma Hideout':(54,58,3,4,['Sitrus Berry','Charcoal','Black Glasses','Hard Stone']),
'Aqua Hideout':(54,58,3,4,['Sitrus Berry','Mystic Water','Black Glasses','Poison Barb']),'Mossdeep Space Center':(62,64,4,4,['Sitrus Berry','Charcoal','Black Glasses']),
'Seafloor Cavern':(63,65,4,4,['Sitrus Berry','Mystic Water','Black Glasses','Poison Barb'])}
o=json.load(open('/tmp/claude-0/wb/order.json'))['order']
random.seed(77)
G={}; T={}; booms=0
for s,l,t in o:
    if t['cls'] not in ('Team Aqua','Team Magma'): continue
    loc=l if l in BAND else next(k for k in BAND if k in l)
    lo,hi,nlo,nhi,items=BAND[loc]
    pool=AQUA if 'Aqua' in t['cls'] else MAGMA
    n=random.randint(nlo,nhi)
    if lo<20: pool=[p for p in pool if p in('Poochyena','Zubat','Carvanha','Numel','Wingull','Tentacool','Koffing','Geodude','Houndour','Slugma','Baltoy','Grimer','Corphish')]
    if lo<40: pool=[p for p in pool if p not in('Mareanie','Sneasel','Salandit','Sandile')] if lo<26 else pool
    picks=random.sample(pool,n)
    boom = random.random()<0.22 and lo>=14
    if boom and not BOOM&set(picks):
        cand=[b for b in BOOM if b in pool]
        if cand: picks[random.randrange(max(1,n-1))]=random.choice(cand)
    lvls=sorted(random.randint(lo,hi) for _ in picks)
    lvls[-1]=hi
    mons=[]; used=False
    for i,(b,lv) in enumerate(zip(picks,lvls)):
        sp=evo(b,lv); mv=moves(sp,lv)
        if boom and b in BOOM and not used and i!=len(picks)-1:
            used=True
            ex='EXPLOSION' if has(sp,lv,'EXPLOSION') else 'SELF_DESTRUCT'
            mv=[ex]+[m for m in mv if m!=ex][-3:]; booms+=1
        item=random.choice(items) if i==len(picks)-1 else None
        mons.append((sp,lv,item,nice(info[C(sp)]['ab'][0]),[nice(m) for m in mv]))
    T[t['id']]=(f"Grunt, {l}",t['cls'],mons)
json.dump(T,open('/tmp/claude-0/wb/grunts.json','w'))
print(len(T),'grunts,',booms,'boom users')
for k,(w,c,m) in T.items(): print(k,'|',w,'|',', '.join(f"{a} {b}"+(f" @ {it}" if it else '') for a,b,it,_,_ in m))
