import re,json,pickle,sys
S='/tmp/claude-0/-home-user/b28aee68-0aa3-52ee-8ca9-de1883435f47/scratchpad/dc/'
R='/home/user/htn-2000/pokeemerald-expansion/'
def ev(x):
    x=x.strip().rstrip(',')
    try: return int(eval(re.sub(r'\b([A-Z_][A-Z_0-9]*)\b',lambda m:'"%s"'%m.group(1),x).replace('?',' and ').replace(':',' or ')) ) if not re.fullmatch(r'\d+',x) else int(x)
    except Exception: return None
def tern(x):
    # evaluate C ternary with numeric condition, returns token
    x=x.strip().rstrip(',').strip()
    while x.startswith('(') and x.endswith(')'): x=x[1:-1].strip()
    m=re.match(r'(.+?)\?(.+):(.+)$',x)
    if m:
        try: c=eval(m.group(1))
        except Exception: c=True
        return tern(m.group(2) if c else m.group(3))
    return x
t=open(S+'pokemon.i').read()
SP={}
parts=re.split(r'\[SPECIES_(\w+)\]\s*=\s*\{',t)
for i in range(1,len(parts),2):
    n=parts[i]; b=parts[i+1]
    if '.baseHP' not in b[:400]: continue
    d={}
    try:
        for k,f in [('hp','baseHP'),('atk','baseAttack'),('def','baseDefense'),('spe','baseSpeed'),('spa','baseSpAttack'),('spd','baseSpDefense')]:
            d[k]=int(tern(re.search(r'\.%s\s*=\s*([^\n]+)'%f,b).group(1)))
        ty=re.search(r'\.types\s*=\s*\{(.*?)\}\s*,\n',b,re.S).group(1)
        tl=[]
        depth=0;cur=''
        for ch in ty:
            if ch=='(':depth+=1
            if ch==')':depth-=1
            if ch==',' and depth==0: tl.append(cur);cur=''
            else: cur+=ch
        tl.append(cur)
        d['types']=sorted(set(tern(x).replace('TYPE_','') for x in tl if x.strip()))
        ab=re.search(r'\.abilities\s*=\s*\{(.*?)\}',b,re.S).group(1)
        d['abil']=[tern(x).replace('ABILITY_','') for x in ab.split(',') if x.strip()]
        e=re.search(r'\.evolutions = \(const struct Evolution\[\]\) \{(.*?)\{ 0xFFFF \}',b[:b.find('[SPECIES_') if '[SPECIES_' in b else None],re.S)
        d['evo']=[]
        if e:
            for m in re.finditer(r'\{(EVO_\w+),\s*([^,]+),\s*SPECIES_(\w+)',e.group(1)):
                d['evo'].append((m.group(1),m.group(2).strip(),m.group(3)))
    except Exception as ex:
        continue
    if n not in SP: SP[n]=d
MEGA={}
for m in re.finditer(r'\{FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM,\s*SPECIES_(\w+),\s*ITEM_(\w+)\}',t): MEGA[m.group(2)]=m.group(1)
# learnsets
LV={}
for m in re.finditer(r's(\w+)LevelUpLearnset\[\]\s*=\s*\{(.*?)\};',t,re.S):
    LV[m.group(1).lower()]=[(int(tern(l)),mv) for l,mv in re.findall(r'\{\s*\.move\s*=\s*MOVE_(\w+),\s*\.level\s*=\s*([^}]+?)\s*\}',m.group(2)) and [(l,mv) for mv,l in re.findall(r'\{\s*\.move\s*=\s*MOVE_(\w+),\s*\.level\s*=\s*([^}]+?)\s*\}',m.group(2))]]
TE={}
for m in re.finditer(r's(\w+)TeachableLearnset\[\]\s*=\s*\{(.*?)\};',t,re.S): TE[m.group(1).lower()]=set(re.findall(r'MOVE_(\w+)',m.group(2)))-{'UNAVAILABLE'}
EG={}
for m in re.finditer(r's(\w+)EggMoveLearnset\[\]\s*=\s*\{(.*?)\};',t,re.S): EG[m.group(1).lower()]=set(re.findall(r'MOVE_(\w+)',m.group(2)))-{'UNAVAILABLE'}
# which learnset each species uses
LS={}
for i in range(1,len(parts),2):
    n=parts[i]; b=parts[i+1][:parts[i+1].find('[SPECIES_')] if '[SPECIES_' in parts[i+1] else parts[i+1]
    a=re.search(r'\.levelUpLearnset\s*=\s*s(\w+)LevelUpLearnset',b); c=re.search(r'\.teachableLearnset\s*=\s*s(\w+)TeachableLearnset',b); e=re.search(r'\.eggMoveLearnset\s*=\s*s(\w+)EggMoveLearnset',b)
    if n in SP and n not in LS: LS[n]=(a and a.group(1).lower(), c and c.group(1).lower(), e and e.group(1).lower())
mt=open(S+'move.i').read()
MV={}
parts=re.split(r'\[MOVE_(\w+)\]\s*=\s*\{',mt)
for i in range(1,len(parts),2):
    n=parts[i]; b=parts[i+1]
    def g(f,dflt=None):
        m=re.search(r'\.%s\s*=\s*([^\n]+)'%f,b[:3000]); return tern(m.group(1)) if m else dflt
    try:
        MV[n]=dict(power=int(g('power','0')),type=g('type','TYPE_NORMAL').replace('TYPE_',''),acc=int(g('accuracy','0')),prio=int(g('priority','0')),cat=g('category','').replace('DAMAGE_CATEGORY_',''),effect=g('effect','').replace('EFFECT_',''),strike=int(g('strikeCount','1')),contact='makesContact = 1' in b[:3000] or 'makesContact = TRUE' in b[:3000])
    except Exception as ex: print('mv fail',n,ex)
print(len(SP),len(MV),len(LV),len(TE),len(EG),len(MEGA),len(LS))
print(SP['GARDEVOIR'],SP['KIRLIA']['evo'],LS['GARDEVOIR'],LV['gardevoir'][:5],MV['FLAMETHROWER'],MV['HYPER_BEAM'],MV['BULLET_SEED'],MEGA.get('GARDEVOIRITE'))
pickle.dump(dict(SP=SP,MV=MV,LV=LV,TE=TE,EG=EG,MEGA=MEGA,LS=LS),open(S+'data.pkl','wb'))
