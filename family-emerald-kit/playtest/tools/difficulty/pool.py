import sys,json,re
from core import *
sys.path.insert(0,'/mnt/project-files/emerald-setup/wild-encounters-src'); sys.path.insert(0,'/mnt/project-files/emerald-setup')
import pools
CAPS={1:18,2:26,3:34,4:38,5:48,6:53,7:68,8:74,9:94}
STONE={2:["FIRE_STONE","WATER_STONE","THUNDER_STONE","LEAF_STONE"],3:["MOON_STONE","SUN_STONE","ICE_STONE"],4:["SHINY_STONE","DUSK_STONE","DAWN_STONE"]}
bf=open('/mnt/project-files/emerald-setup/balance-fixes.py').read()
MT=eval(re.search(r'MEGA_TIERS = (\{.*?\n\})',bf,re.S).group(1))
TMSEG=dict(BULLET_SEED=1,ROCK_TOMB=2,CUT=2,STEEL_WING=3,BULK_UP=3,THIEF=3,FLASH=3,SHOCK_WAVE=4,ROCK_SMASH=4,SECRET_POWER=4,DIG=4,ROAR=4,IRON_TAIL=4,RETURN=4,STRENGTH=4,CALM_MIND=5,SANDSTORM=5,TOXIC=5,FACADE=6,SURF=6,SLUDGE_BOMB=6,ICE_BEAM=6,FLY=6,FLAMETHROWER=6,THUNDERBOLT=6,PSYCHIC=6,AERIAL_ACE=7,SHADOW_BALL=7,GIGA_DRAIN=7,SOLAR_BEAM=7,FIRE_BLAST=7,THUNDER=7,BLIZZARD=7,HYPER_BEAM=7,MOONBLAST=8,DIVE=8,EARTHQUAKE=8,BRICK_BREAK=8,WATERFALL=9,WATER_PULSE=9,DRAGON_CLAW=9)
TUTOR='BODY_SLAM DOUBLE_EDGE DYNAMIC_PUNCH FIRE_PUNCH ICE_PUNCH ICY_WIND MEGA_KICK MEGA_PUNCH MUD_SLAP ROCK_SLIDE SEISMIC_TOSS SWIFT THUNDER_PUNCH FURY_CUTTER ROLLOUT'.split()
PRE={}
for n,d in SP.items():
    for e in d['evo']: PRE.setdefault(e[2],n)
def wild(seg):
    """returns {species: 'common'|'rare'} available for bosses of segment seg"""
    j=json.load(open(R+'src/data/wild_encounters.json'))['wild_encounter_groups'][0]
    rates={f['type']:f['encounter_rates'] for f in j['fields']}
    segof={'MAP_'+m[0]:m[2] for m in pools.MAPS}
    out={}
    for e in j['encounters']:
        if e['map'] not in segof: continue
        ms=segof[e['map']]
        uw='UNDERWATER' in e['map']
        for kind in('land_mons','water_mons','rock_smash_mons','fishing_mons'):
            if kind not in e: continue
            for i,mon in enumerate(e[kind]['mons']):
                r=rates[kind][i]
                if kind=='land_mons': need=ms; com=r>=4
                elif kind=='water_mons': need=max(ms,8 if uw else 6); com=r>=5
                elif kind=='rock_smash_mons': need=max(ms,4); com=r>=5
                else:
                    need=ms if i<2 else max(ms,3) if i<5 else max(ms,7); com=r>=15
                if need<=seg:
                    sp=mon['species'].replace('SPECIES_','')
                    if com or sp not in out: out[sp]='common' if com else out.get(sp,'rare')
    return out
def root(sp):
    while sp in PRE: sp=PRE[sp]
    return sp
def forms(sp,seg):
    """terminal reachable forms from sp at cap of seg"""
    cap=CAPS[seg]; badges=seg-1
    stones={'ITEM_'+x for b,l in STONE.items() if b<=badges for x in l}
    res=[];seen=set()
    def go(s):
        if s in seen: return
        seen.add(s); nxt=[]
        for m,p,t in SP[s]['evo']:
            if t not in SP: continue
            if m=='EVO_ITEM':
                if p in stones: nxt.append(t)
            elif re.fullmatch(r'\d+',p):
                if int(p)<=cap: nxt.append(t)
        if not nxt: res.append(s)
        for t in nxt: go(t)
    go(sp); return res
def megas(seg):
    badges=seg-1; out={}
    for b,l in MT.items():
        if b<=badges:
            for st in l:
                if st in MEGA: out.setdefault(MEGA[st].split('_MEGA')[0],[]).append(st)
    return out
def movepool(sp,seg):
    cap=CAPS[seg]; chain=[sp]; 
    while chain[-1] in PRE: chain.append(PRE[chain[-1]])
    mv=set()
    for s in chain:
        lu,te,eg=LS.get(s,(None,None,None))
        for l,m in LV.get(lu,[]): 
            if l<=cap: mv.add(m)
        if eg: mv|=EG.get(eg,set())
    te=TE.get(LS.get(sp,(0,0,0))[1],set())
    mv|={m for m in TUTOR if m in te}
    mv|={m for m,s_ in TMSEG.items() if s_<=seg and m in te}
    return [m for m in mv if m in MV and MV[m]['power']>1 and MV[m]['cat']!='STATUS' and m not in SKIP]
