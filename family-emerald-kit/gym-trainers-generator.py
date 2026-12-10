import re,glob,json,random
R='/home/user/htn-2000/pokeemerald-expansion/'
dex={}
for i,n in enumerate(re.findall(r'^\s+NATIONAL_DEX_(\w+),',open(R+'include/constants/pokedex.h').read(),re.M)):
    dex[n]=i  # NONE is 0
def gen_of(num):
    for g,hi in enumerate([151,251,386,493,649,721,809,905,1025],1):
        if num<=hi: return g
sp=json.load(open('/tmp/claude-0/wb/species.json'))
info={};pre={};first={}
for f in sorted(glob.glob(R+'src/data/pokemon/species_info/gen_*_families.h')):
    s=open(f).read()
    parts=re.split(r'\n    \[SPECIES_([A-Z0-9_]+)\]\s*=\s*\n?\s*\{', s)
    for n,b in zip(parts[1::2],parts[2::2]):
        a=re.search(r'\.abilities = \{([^}]*)\}',b); l=re.search(r'\.levelUpLearnset = (\w+)',b)
        d=re.search(r'\.natDexNum = NATIONAL_DEX_(\w+)',b)
        g=re.search(r'\.genderRatio = ([^,\n]+)',b)
        num=dex.get(d.group(1)) if d else None
        info[n]=dict(ab=[x.strip().replace('ABILITY_','') for x in a.group(1).split(',')] if a else [],lu=l.group(1) if l else None,num=num)
        if num and num not in first: first[num]=n
        e=re.search(r'\.evolutions = EVOLUTION\((.*?)\)\s*,\s*\n',b,re.S)
        if e:
            for meth,par,tgt in re.findall(r'\{EVO_(\w+),\s*([^,]+),\s*SPECIES_(\w+)',e.group(1)):
                info[n].setdefault('evo',[]).append((meth,par.strip(),tgt))
                pre.setdefault(tgt,(n,meth,par.strip()))
lus={}
for f in glob.glob(R+'src/data/pokemon/level_up_learnsets/gen_9.h'):
    for m in re.finditer(r'static const struct LevelUpMove (\w+)\[\] = \{(.*?)\};', open(f).read(), re.S):
        lus[m.group(1)]=[(int(a),b) for a,b in re.findall(r'LEVEL_UP_MOVE\(\s*(\d+),\s*MOVE_([A-Z0-9_]+)\)',m.group(2))]
BAN={'SAND_ATTACK','SMOKESCREEN','MUD_SLAP','DOUBLE_TEAM','MINIMIZE','FLASH','KINESIS','MUDDY_WATER','OCTAZOOKA','MIRROR_SHOT','NIGHT_DAZE','LEAF_TORNADO','MUD_BOMB','SPLASH','MEMENTO','DESTINY_BOND','SELF_DESTRUCT','EXPLOSION','MISTY_EXPLOSION','FINAL_GAMBIT','HEALING_WISH','LUNAR_DANCE','TRANSFORM','AFTER_YOU','HELPING_HAND','ALLY_SWITCH','FOLLOW_ME','RAGE_POWDER','CELEBRATE','HOLD_HANDS','TEETER_DANCE','SAFEGUARD','MEAN_LOOK','SPITE','TRICK_ROOM','BELCH','SPIT_UP','SWALLOW','STOCKPILE','NATURAL_GIFT','FLING','BIDE','LAST_RESORT','SKETCH','STRUGGLE','COPYCAT','MIMIC','METRONOME','HAPPY_HOUR','SPOTLIGHT','DECORATE','INSTRUCT','QUASH','BESTOW','ENTRAINMENT','PLAY_NICE','LUCKY_CHANT','TEATIME'}
REG=('_ALOLA','_GALAR','_HISUI','_PALDEA')
def minlv(n,d=0):
    if n not in pre or d>4: return 1
    p,meth,par=pre[n]; b=minlv(p,d+1)
    if meth=='LEVEL' and par.isdigit() and int(par)>0: return max(b,int(par))
    return max(b+8, 18 if b<15 else b+10)
def maxlv(n):
    ev=info[n].get('evo',[])
    lv=[int(p) for m,p,t in ev if m=='LEVEL' and p.isdigit() and int(p)>0]
    if lv: return min(lv)+4
    if ev and n not in pre and all(m.startswith('FRIENDSHIP') or (m=='LEVEL' and p=='0') for m,p,t in ev): return 20  # baby
    if ev: return 45   # stone/trade evolvers stop being used unevolved late
    return 100
def ok(n,L):
    v=sp.get(n); i=info.get(n)
    if not i or not any(a!='NONE' and a for a in i['ab']): return False
    if not v or not i or v['bad'] or v['para'] or not i['lu'] or i['lu'] not in lus or not i['num']: return False
    if not (first.get(i['num'])==n or any(r in n for r in REG)): return False
    return minlv(n)<=L<=maxlv(n)
def gen(n): return gen_of(info[n]['num'])
def moves(n,L):
    lst=[(l,m) for l,m in lus[info[n]['lu']] if l<=max(L,1) and m not in BAN]
    out=[]
    for l,m in reversed(lst):
        if m not in out: out.append(m)
        if len(out)==4: break
    return out[::-1]
def nice(m): return ' '.join(w.capitalize() for w in m.split('_')).replace('U Turn','U-turn').replace('Will O Wisp','Will-O-Wisp').replace('X Scissor','X-Scissor').replace('Double Edge','Double-Edge').replace('Baby Doll','Baby-Doll').replace('Self Destruct','Self-Destruct').replace('Soft Boiled','Soft-Boiled').replace('Lock On','Lock-On').replace('Mud Slap','Mud-Slap').replace('Wake Up','Wake-Up').replace('Power Up Punch','Power-Up Punch').replace('Freeze Dry','Freeze-Dry').replace('Topsy Turvy','Topsy-Turvy').replace('Trick Or Treat',"Trick-or-Treat").replace('Forests Curse',"Forest's Curse").replace('King S Shield',"King's Shield")
def niceab(a): return ' '.join(w.capitalize() for w in a.split('_'))
def name(n): return sp[n]['name']+('-Alola' if '_ALOLA' in n else '-Galar' if '_GALAR' in n else '-Hisui' if '_HISUI' in n else '-Paldea' if '_PALDEA' in n else '')
def nitems(size): return 1 if size<=3 else 2 if size<=5 else 3
import json,random,sys
exec(open('/tmp/claude-0/wb/gymgen.py').read())
GYMS=[
 ('Rustboro Gym','ROCK',16,4,['GEODUDE','NUMEL','NACLI','ARCHEN'],['JOSH','TOMMY','MARC'],'Hard Stone','Oran Berry'),
 ('Dewford Gym','FIGHTING',24,4,['PRIMEAPE','KUBFU','HARIYAMA','MACHOKE'],['LAURA','TAKAO','BRENDEN','LILITH','CRISTIAN','JOCELYN'],'Black Belt','Oran Berry'),
 ('Mauville Gym','ELECTRIC',32,5,['MAGNETON','BELLIBOLT','LUXIO','TOXTRICITY','MANECTRIC'],['VIVIAN','KIRK','BEN','ANGELO','SHAWN'],'Magnet','Sitrus Berry'),
 ('Lavaridge Gym','PSYCHIC',35,5,['MEDICHAM','GRUMPIG','INDEEDEE','XATU','GARDEVOIR'],['COLE','AXLE','KEEGAN','DANIELLE','GERALD','JACE','JEFF','ELI'],'Twisted Spoon','Sitrus Berry'),
 ('Petalburg Gym','NORMAL',45,5,['URSARING','DUDUNSPARCE','STARAPTOR','SLAKING','KANGASKHAN'],['RANDALL','PARKER','GEORGE','BERKE','MARY','ALEXIA','JODY'],'Silk Scarf','Sitrus Berry'),
 ('Fortree Gym','FLYING',50,6,['SWELLOW','TALONFLAME','KILOWATTREL','ARTICUNO','DRIFBLIM','ALTARIA'],['HUMBERTO','ASHLEY','JARED','FLINT','DARIUS','EDWARDO'],'Sharp Beak','Sitrus Berry'),
 ('Mossdeep Gym','FAIRY',64,6,['GRIMMSNARL','SYLVEON','HATTERENE','TOGEKISS','MAUSHOLD','GYARADOS'],['PRESTON','VIRGIL','BLAKE','HANNAH','SAMANTHA','MAURA','SYLVIA','NATE','MACEY','CLIFFORD','NICHOLAS','KATHLEEN'],'Fairy Feather','Sitrus Berry'),
 ('Sootopolis Gym','WATER',70,6,['PELIPPER','KINGDRA','LANTURN','SEISMITOAD','STARMIE','SWAMPERT'],['ANDREA','CRISSY','BRIANNA','CONNIE','BRIDGET','OLIVIA','TIFFANY','BETHANY','ANNIKA','DAPHNE'],'Mystic Water','Sitrus Berry'),
]
LEADGEN={'KUBFU':8,'TOXTRICITY':8,'INDEEDEE':8,'DUDUNSPARCE':9,'MAUSHOLD':9}
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 11)
OUT={};REPORT=[]
for gname,T,A,lsize,leader,trainers,titem,berry in GYMS:
    size=lsize-1; N=len(trainers); repeat=(gname=='Mossdeep Gym')
    lnames={(name(n) if n in sp else n.title()) for n in leader}
    used=set(leader); gens=set(LEADGEN.get(n) or gen(n) for n in leader)
    teams={}
    for ti,tr in enumerate(trainers):
        late = ti>=N/2
        lo,hi=(A-4,A-1) if late else (A-5,A-2)
        lv=sorted([lo,hi]+[random.randint(lo,hi) for _ in range(size-2)])
        mine=set(); team=[]
        for L in lv:
            cands=[n for n in sp if T in sp[n]['types'] and ok(n,L) and n not in mine and n not in leader and name(n) not in lnames and name(n) not in {(name(u) if u in sp else u.title()) for u in (mine if repeat else used)} and n!='DITTO' and not n.startswith('PIKACHU_') and len(moves(n,L))>=2]
            fresh=[n for n in cands if n not in used] or (cands if repeat else [])
            if not fresh: raise SystemExit(f'{gname} {tr} L{L} no candidates')
            miss=[n for n in fresh if gen(n) not in gens]
            # spread missing gens across remaining slots
            pick=random.choice(miss if miss and random.random()<0.85 else fresh)
            used.add(pick); mine.add(pick); gens.add(gen(pick)); team.append((pick,L))
        k=nitems(size)
        team.sort(key=lambda x:x[1])
        mons=[]
        for i,(n,L) in enumerate(team):
            it=None
            if i>=len(team)-k: it= titem if i==len(team)-1 else berry
            ab=next(a for a in info[n]['ab'] if a!='NONE')
            mons.append([name(n),L,it,niceab(ab),[nice(m) for m in moves(n,L)],n])
        teams['TRAINER_'+tr]=mons
    REPORT.append((gname,sorted(gens),len(used)))
    OUT[gname]=teams
json.dump(OUT,open('/tmp/claude-0/wb/gymteams.json','w'),indent=0)
for r in REPORT: print(r)
