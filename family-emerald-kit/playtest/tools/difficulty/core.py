import re,json,pickle,math,sys
S='/tmp/claude-0/-home-user/b28aee68-0aa3-52ee-8ca9-de1883435f47/scratchpad/dc/'
R='/home/user/htn-2000/pokeemerald-expansion/'
D=pickle.load(open(S+'data.pkl','rb')); SP=D['SP'];MV=D['MV'];LV=D['LV'];TE=D['TE'];EG=D['EG'];MEGA=D['MEGA'];LS=D['LS']
T='NORMAL FIRE WATER ELECTRIC GRASS ICE FIGHTING POISON GROUND FLYING PSYCHIC BUG ROCK GHOST DRAGON DARK STEEL FAIRY'.split()
_c='''NORMAL: ROCK.5 GHOST0 STEEL.5
FIRE: FIRE.5 WATER.5 GRASS2 ICE2 BUG2 ROCK.5 DRAGON.5 STEEL2
WATER: FIRE2 WATER.5 GRASS.5 GROUND2 ROCK2 DRAGON.5
ELECTRIC: WATER2 ELECTRIC.5 GRASS.5 GROUND0 FLYING2 DRAGON.5
GRASS: FIRE.5 WATER2 GRASS.5 POISON.5 GROUND2 FLYING.5 BUG.5 ROCK2 DRAGON.5 STEEL.5
ICE: FIRE.5 WATER.5 GRASS2 ICE.5 GROUND2 FLYING2 DRAGON2 STEEL.5
FIGHTING: NORMAL2 ICE2 POISON.5 FLYING.5 PSYCHIC.5 BUG.5 ROCK2 GHOST0 DARK2 STEEL2 FAIRY.5
POISON: GRASS2 POISON.5 GROUND.5 ROCK.5 GHOST.5 STEEL0 FAIRY2
GROUND: FIRE2 ELECTRIC2 GRASS.5 POISON2 FLYING0 BUG.5 ROCK2 STEEL2
FLYING: ELECTRIC.5 GRASS2 FIGHTING2 BUG2 ROCK.5 STEEL.5
PSYCHIC: FIGHTING2 POISON2 PSYCHIC.5 DARK0 STEEL.5
BUG: FIRE.5 GRASS2 FIGHTING.5 POISON.5 FLYING.5 PSYCHIC2 GHOST.5 DARK2 STEEL.5 FAIRY.5
ROCK: FIRE2 ICE2 FIGHTING.5 GROUND.5 FLYING2 BUG2 STEEL.5
GHOST: NORMAL0 PSYCHIC2 GHOST2 DARK.5
DRAGON: DRAGON2 STEEL.5 FAIRY0
DARK: FIGHTING.5 PSYCHIC2 GHOST2 DARK.5 FAIRY.5
STEEL: FIRE.5 WATER.5 ELECTRIC.5 ICE2 ROCK2 STEEL.5 FAIRY2
FAIRY: FIRE.5 FIGHTING2 POISON.5 DRAGON2 DARK2 STEEL.5'''
CH={}
for l in _c.split('\n'):
    a,b=l.split(': ')
    for x in b.split():
        m=re.match(r'([A-Z]+)([\d.]+)',x); CH[(a,m.group(1))]=float(m.group(2))
def eff(mt,types):
    e=1.0
    for t in types: e*=CH.get((mt,t),1.0)
    return e
BOOST={'CHARCOAL':'FIRE','MYSTIC_WATER':'WATER','MAGNET':'ELECTRIC','MIRACLE_SEED':'GRASS','NEVER_MELT_ICE':'ICE','BLACK_BELT':'FIGHTING','POISON_BARB':'POISON','SOFT_SAND':'GROUND','SHARP_BEAK':'FLYING','TWISTED_SPOON':'PSYCHIC','SILVER_POWDER':'BUG','HARD_STONE':'ROCK','SPELL_TAG':'GHOST','DRAGON_FANG':'DRAGON','BLACK_GLASSES':'DARK','METAL_COAT':'STEEL','SILK_SCARF':'NORMAL','SPLASH_PLATE':'WATER','SEA_INCENSE':'WATER','WAVE_INCENSE':'WATER','FAIRY_FEATHER':'FAIRY'}
RESB={'OCCA':'FIRE','PASSHO':'WATER','WACAN':'ELECTRIC','RINDO':'GRASS','YACHE':'ICE','CHOPLE':'FIGHTING','KEBIA':'POISON','SHUCA':'GROUND','COBA':'FLYING','PAYAPA':'PSYCHIC','TANGA':'BUG','CHARTI':'ROCK','KASIB':'GHOST','HABAN':'DRAGON','COLBUR':'DARK','BABIRI':'STEEL','ROSELI':'FAIRY'}
IMM={'LEVITATE':'GROUND','EARTH_EATER':'GROUND','FLASH_FIRE':'FIRE','WELL_BAKED_BODY':'FIRE','WATER_ABSORB':'WATER','STORM_DRAIN':'WATER','DRY_SKIN':'WATER','VOLT_ABSORB':'ELECTRIC','LIGHTNING_ROD':'ELECTRIC','MOTOR_DRIVE':'ELECTRIC','SAP_SIPPER':'GRASS'}
ATE={'PIXILATE':'FAIRY','REFRIGERATE':'ICE','AERILATE':'FLYING','GALVANIZE':'ELECTRIC'}
WAB={'DRIZZLE':'rain','DROUGHT':'sun','SAND_STREAM':'sand','SNOW_WARNING':'snow','DESOLATE_LAND':'sun','PRIMORDIAL_SEA':'rain'}
WSPE={'SWIFT_SWIM':'rain','CHLOROPHYLL':'sun','SAND_RUSH':'sand','SLUSH_RUSH':'snow'}
HALF={'HYPER_BEAM','GIGA_IMPACT','FRENZY_PLANT','BLAST_BURN','HYDRO_CANNON','ROCK_WRECKER','ROAR_OF_TIME','PRISMATIC_LASER','ETERNABEAM','METEOR_ASSAULT','SOLAR_BEAM','SOLAR_BLADE','FLY','DIG','DIVE','BOUNCE','SKY_ATTACK','SKULL_BASH','RAZOR_WIND','PHANTOM_FORCE','SHADOW_FORCE','FREEZE_SHOCK','ICE_BURN','METEOR_BEAM','ELECTRO_SHOT','GEOMANCY','FUTURE_SIGHT','DOOM_DESIRE'}
SKIP={'FOCUS_PUNCH','DREAM_EATER','LAST_RESORT','BELCH','EXPLOSION','SELF_DESTRUCT','MISTY_EXPLOSION','FAKE_OUT','FIRST_IMPRESSION','SNORE','SYNCHRONOISE','BURN_UP','STEEL_ROLLER','POLTERGEIST','SPIT_UP','NATURAL_GIFT','FLING','MIND_BLOWN','STEEL_BEAM','CHLOROBLAST','FINAL_GAMBIT','COUNTER','MIRROR_COAT','METAL_BURST','BIDE','ENDEAVOR','SUPER_FANG','NATURES_MADNESS','RUINATION','HIDDEN_POWER','UPPER_HAND','FOCUS_BLAST' if False else 'THOUSAND_ARROWS_X'}
DROP={'OVERHEAT':.75,'LEAF_STORM':.75,'DRACO_METEOR':.75,'PSYCHO_BOOST':.75,'FLEUR_CANNON':.75,'MAKE_IT_RAIN':.85,'SUPERPOWER':.8,'CLOSE_COMBAT':1,'OUTRAGE':.9,'PETAL_DANCE':.9,'THRASH':.9,'HAMMER_ARM':1}
SETUP={'DRAGON_DANCE','SWORDS_DANCE','CALM_MIND','BULK_UP','NASTY_PLOT','QUIVER_DANCE','SHELL_SMASH','BELLY_DRUM','COIL','CURSE','SHIFT_GEAR','AGILITY','TAIL_GLOW','VICTORY_DANCE','TIDY_UP','WORK_UP','HONE_CLAWS','GROWTH','IRON_DEFENSE','COSMIC_POWER','AMNESIA','ROCK_POLISH','AUTOTOMIZE','NO_RETREAT','CLANGOROUS_SOUL','FILLET_AWAY','TORCH_SONG'}
STATUS={'SPORE','SLEEP_POWDER','HYPNOSIS','YAWN','GLARE','THUNDER_WAVE','TOXIC','WILL_O_WISP','STUN_SPORE','CONFUSE_RAY','SWAGGER','LEECH_SEED','SING','LOVELY_KISS','TOXIC_SPIKES','STEALTH_ROCK','SPIKES','NUZZLE','DARK_VOID','ENCORE','TAUNT','DESTINY_BOND','PERISH_SONG','PROTECT'}
def stat(base,lvl,iv,hp=False):
    return (2*base+iv)*lvl//100+(lvl+10 if hp else 5)
class Mon:
    def __init__(s,sp,lvl,moves,item=None,abil=None,iv=31,boss=False):
        s.name=sp; s.item=item or ''; s.boss=boss
        if s.item in MEGA and MEGA[s.item] in SP and MEGA[s.item].startswith(sp.split('_MEGA')[0]):
            base=SP[sp]; sp2=MEGA[s.item]; s.mega=True; d=SP[sp2]; abil=d['abil'][0]
        else: d=SP[sp]; s.mega=False
        s.sp=sp; s.lvl=lvl; s.types=d['types']; s.abil=abil or d['abil'][0]
        s.hp=stat(d['hp'],lvl,iv,True)
        s.st={k:stat(d[k],lvl,iv) for k in('atk','def','spa','spd','spe')}
        s.canevo=bool(SP[sp]['evo'])
        if s.item=='EVIOLITE' and s.canevo: s.st['def']=s.st['def']*3//2; s.st['spd']=s.st['spd']*3//2
        if s.item=='ASSAULT_VEST': s.st['spd']=s.st['spd']*3//2
        if s.item=='CHOICE_SCARF': s.st['spe']=s.st['spe']*3//2
        if s.abil in('HUGE_POWER','PURE_POWER'): s.st['atk']*=2
        if s.abil=='GORILLA_TACTICS': s.st['atk']=s.st['atk']*3//2
        if s.abil=='HUSTLE': s.st['atk']=s.st['atk']*3//2
        if s.abil=='SLOW_START': s.st['atk']//=2; s.st['spe']//=2
        if s.item=='BOOSTER_ENERGY' and s.abil in('PROTOSYNTHESIS','QUARK_DRIVE'):
            k=max(s.st,key=lambda k:s.st[k]); s.st[k]=int(s.st[k]*(1.5 if k=='spe' else 1.3))
        if s.item=='LIGHT_BALL': s.st['atk']*=2; s.st['spa']*=2
        if s.item=='CHOICE_BAND': s.st['atk']=s.st['atk']*3//2
        if s.item=='CHOICE_SPECS': s.st['spa']=s.st['spa']*3//2
        s.moves=[m for m in moves if m in MV]
        s.setup=[m for m in moves if m in SETUP]; s.status=[m for m in moves if m in STATUS]
def dmg(a,d,mname,w=None):
    """expected damage (hp) of a using mname on d, per turn"""
    m=MV[mname]
    if m['power']<=1 or m['cat']=='STATUS' or mname in SKIP: 
        if mname in('SEISMIC_TOSS','NIGHT_SHADE'): return 0 if (mname=='SEISMIC_TOSS' and 'GHOST' in d.types) or (mname=='NIGHT_SHADE' and 'NORMAL' in d.types) else a.lvl
        return 0
    mt=m['type']; p=m['power']
    if mt=='NORMAL' and a.abil in ATE: mt=ATE[a.abil]; p*=1.2
    if mname=='WEATHER_BALL' and w: mt={'rain':'WATER','sun':'FIRE','sand':'ROCK','snow':'ICE'}[w]; p*=2
    mold=a.abil in('MOLD_BREAKER','TERAVOLT','TURBOBLAZE')
    e=eff(mt,d.types)
    if mname=='FREEZE_DRY' and 'WATER' in d.types: e*=4
    if not mold:
        if IMM.get(d.abil)==mt: return 0
        if d.abil=='WONDER_GUARD' and e<=1: return 0
    if mt=='GROUND' and d.item=='AIR_BALLOON': return 0
    if e==0: 
        if a.abil=='SCRAPPY' and mt in('NORMAL','FIGHTING'): e=1
        else: return 0
    if m['effect']=='MULTI_HIT': p*=3.1 if a.abil!='SKILL_LINK' else 5
    elif m['strike']>1: p*=m['strike']
    if a.abil=='TECHNICIAN' and m['power']<=60: p*=1.5
    if mname in HALF and not (mname in('SOLAR_BEAM','SOLAR_BLADE') and w=='sun'): p*=0.5
    p*=DROP.get(mname,1)
    if mname=='FACADE' and a.abil=='GUTS': pass
    phys=m['cat']=='PHYSICAL'
    A=a.st['atk'] if phys else a.st['spa']; Df=d.st['def'] if phys else d.st['spd']
    if mname in('BODY_PRESS',): A=a.st['def']
    if mname=='FOUL_PLAY': A=d.st['atk']
    if mname in('PSYSHOCK','PSYSTRIKE','SECRET_SWORD'): Df=d.st['def']
    if phys and d.abil=='INTIMIDATE' and a.abil not in('CLEAR_BODY','WHITE_SMOKE','HYPER_CUTTER','INNER_FOCUS','OWN_TEMPO','OBLIVIOUS','SCRAPPY','DEFIANT','FULL_METAL_BODY','GUARD_DOG','CONTRARY','COMPETITIVE'): A=A*2/3
    if w=='sand' and 'ROCK' in d.types and not phys: Df*=1.5
    if w=='snow' and 'ICE' in d.types and phys: Df*=1.5
    x=((2*a.lvl/5+2)*p*A/Df/50+2)
    if mt in a.types: x*=2 if a.abil=='ADAPTABILITY' else 1.5
    x*=e
    if w=='rain': x*=1.5 if mt=='WATER' else .5 if mt=='FIRE' else 1
    if w=='sun': x*=1.5 if mt=='FIRE' else .5 if mt=='WATER' else 1
    if BOOST.get(a.item)==mt: x*=1.2
    if a.item=='LIFE_ORB': x*=1.3
    if a.item=='EXPERT_BELT' and e>1: x*=1.2
    if a.abil=='TOUGH_CLAWS' and m['contact']: x*=1.3
    if a.abil=='TINTED_LENS' and e<1: x*=2
    if a.abil=='SHEER_FORCE' and mname in('FLAMETHROWER','ICE_BEAM','THUNDERBOLT','EARTH_POWER','SLUDGE_BOMB','ROCK_SLIDE','IRON_HEAD','CRUNCH','FIRE_PUNCH','ICE_PUNCH','THUNDER_PUNCH','PSYCHIC','SHADOW_BALL','FLASH_CANNON','FIRE_BLAST','HEADLONG_RUSH'): x*=1.3
    if a.abil in('IRON_FIST',) and 'PUNCH' in mname: x*=1.2
    if a.abil=='STRONG_JAW' and mname in('CRUNCH','FIRE_FANG','ICE_FANG','THUNDER_FANG','PSYCHIC_FANGS','JAW_LOCK','BITE','FISHIOUS_REND'): x*=1.5
    if a.abil=='MEGA_LAUNCHER' and ('PULSE' in mname or mname=='AURA_SPHERE'): x*=1.5
    if a.abil in('WATER_BUBBLE',) and mt=='WATER': x*=2
    if a.abil in('TRANSISTOR',) and mt=='ELECTRIC': x*=1.3
    if a.abil in('DRAGONS_MAW',) and mt=='DRAGON': x*=1.5
    if a.abil in('STEELWORKER','STEELY_SPIRIT') and mt=='STEEL': x*=1.5
    if not mold:
        if d.abil=='THICK_FAT' and mt in('FIRE','ICE'): x*=.5
        if d.abil=='HEATPROOF' and mt=='FIRE': x*=.5
        if d.abil=='WATER_BUBBLE' and mt=='FIRE': x*=.5
        if d.abil in('FILTER','SOLID_ROCK','PRISM_ARMOR') and e>1: x*=.75
        if d.abil=='FUR_COAT' and phys: x*=.5
        if d.abil=='ICE_SCALES' and not phys: x*=.5
        if d.abil=='FLUFFY': x*= .5 if m['contact'] else 1; x*=2 if mt=='FIRE' else 1
        if d.abil=='PURIFYING_SALT' and mt=='GHOST': x*=.5
        if d.abil=='MULTISCALE': x*=.85
    if a.abil=='TRUANT': x*=.5
    if a.abil=='PARENTAL_BOND': x*=1.25
    if a.abil=='SAND_FORCE' and w=='sand' and mt in('ROCK','GROUND','STEEL'): x*=1.3
    acc=m['acc'] or 100
    if a.abil=='HUSTLE' and phys: acc*=.8
    if a.abil in('NO_GUARD','COMPOUND_EYES'): acc=min(100,acc*1.3)
    if mname in('THUNDER','HURRICANE') and w=='rain': acc=100
    if mname=='BLIZZARD' and w=='snow': acc=100
    return x*0.925*acc/100
def speed(m,w):
    s=m.st['spe']
    if WSPE.get(m.abil)==w and w: s*=2
    return s
def best(a,d,w=None):
    """returns (dmg/turn, movename, prio dmg, prio move)"""
    b=(0,None); bp=(0,None)
    for mn in a.moves:
        x=dmg(a,d,mn,w)
        if x>b[0]: b=(x,mn)
        if MV[mn]['prio']>0 and x>bp[0]: bp=(x,mn)
    return b+bp
def ehp(d,a_best_type_eff=None):
    h=d.hp
    if d.item=='SITRUS_BERRY': h+=d.hp//4
    if d.item=='ORAN_BERRY': h+=10
    if d.item=='LEFTOVERS' or d.item=='BLACK_SLUDGE': h+=d.hp//6
    return h
def _duel(p,b,w=None,php=None,bhp=None,free_hit=False):
    """deterministic 1v1. returns (p_wins, p_hp_left, b_hp_left, turns). php/bhp current hp; free_hit: boss hits once first (switch-in)."""
    pb=best(p,b,w); bb=best(b,p,w)
    PH=ehp(p) if php is None else php; BH=ehp(b) if bhp is None else bhp
    # one-time protections
    psash = (p.item=='FOCUS_SASH' or p.abil=='STURDY') and php is None
    bsash = (b.item=='FOCUS_SASH' or b.abil in('STURDY','DISGUISE')) and bhp is None
    def hit_b(x):
        nonlocal BH,bsash,resb
        if resb and x>0: x*=resb; resb=None
        if bsash and x>=BH and x>0: BH=1; bsash=False
        else:
            if b.abil=='DISGUISE' and bsash and x>0: bsash=False; return
            BH-=x
    def hit_p(x):
        nonlocal PH,psash
        if psash and x>=PH and x>0: PH=1; psash=False
        else: PH-=x
    resb=None
    if pb[1]:
        mt=MV[pb[1]]['type']
        for k,v in RESB.items():
            if b.item==k+'_BERRY' and v==mt and eff(mt,b.types)>1: resb=.5
    if free_hit: hit_p(bb[0])
    if PH<=0: return (False,0,BH,0)
    ps=speed(p,w); bs=speed(b,w)
    t=0
    if pb[0]<=0 and bb[0]<=0: return (False,PH,BH,99)
    while t<40:
        t+=1
        # priority finishing
        pmove=pb[0]; pprio=0
        if pb[2]>=BH: pmove=pb[2]; pprio=1
        bmove=bb[0]; bprio=0
        if bb[2]>=PH: bmove=bb[2]; bprio=1
        pfirst = (pprio,ps)>(bprio,bs) if (pprio,ps)!=(bprio,bs) else False
        if pfirst:
            hit_b(pmove)
            if BH<=0: return (True,PH,0,t)
            hit_p(bmove)
            if PH<=0: return (False,0,BH,t)
        else:
            hit_p(bmove)
            if PH<=0: return (False,0,BH,t)
            hit_b(pmove)
            if BH<=0: return (True,PH,0,t)
    return (PH/ehp(p)>BH/ehp(b),PH,BH,t)

def resolve(sp):
    if sp in SP: return sp
    c=[k for k in SP if k.startswith(sp+'_') and 'MEGA' not in k and 'GMAX' not in k and 'TOTEM' not in k]
    return c[0] if c else None

import copy
BST={'SWORDS_DANCE':dict(atk=2),'DRAGON_DANCE':dict(atk=1.5,spe=1.5),'CALM_MIND':dict(spa=1.5,spd=1.5),'BULK_UP':dict(atk=1.5,**{'def':1.5}),'NASTY_PLOT':dict(spa=2),'QUIVER_DANCE':dict(spa=1.5,spd=1.5,spe=1.5),'SHELL_SMASH':dict(atk=2,spa=2,spe=2,spd=.67,**{'def':.67}),'BELLY_DRUM':dict(atk=4),'COIL':dict(atk=1.5,**{'def':1.5}),'CURSE':dict(atk=1.5,spe=.67,**{'def':1.5}),'SHIFT_GEAR':dict(atk=1.5,spe=2),'AGILITY':dict(spe=2),'ROCK_POLISH':dict(spe=2),'AUTOTOMIZE':dict(spe=2),'TAIL_GLOW':dict(spa=2.5),'VICTORY_DANCE':dict(atk=1.5,spe=1.5,**{'def':1.5}),'WORK_UP':dict(atk=1.5,spa=1.5),'HONE_CLAWS':dict(atk=1.5),'GROWTH':dict(atk=1.5,spa=1.5),'IRON_DEFENSE':{'def':2},'COSMIC_POWER':{'def':1.5,'spd':1.5},'AMNESIA':dict(spd=2),'TIDY_UP':dict(atk=1.5,spe=1.5)}
def boosted(b):
    if getattr(b,'_boost',None) is None:
        best_=None
        for mv in b.setup:
            c=copy.copy(b); c.st=dict(b.st); c.setup=[]; c.isboost=True
            for k,v in BST.get(mv,{}).items(): c.st[k]=int(c.st[k]*v)
            best_=c if best_ is None or sum(c.st.values())>sum(best_.st.values()) else best_
        b._boost=best_
    return b._boost
def duel(p,b,w=None,php=None,bhp=None,free_hit=False):
    r=_duel(p,b,w,php,bhp,free_hit)+(False,)
    if r[0] and b.setup and not getattr(b,'isboost',False):
        c=boosted(b)
        BH=(ehp(b) if bhp is None else bhp)-best(p,b,w)[0]
        if BH>0:
            r2=_duel(p,c,w,php,BH,free_hit)
            if not r2[0]: return r2+(True,)
    return r
