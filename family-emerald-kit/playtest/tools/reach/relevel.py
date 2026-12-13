import re,glob,json,sys
R='/home/user/htn-2000/pokeemerald-expansion'; D='/mnt/project-files/emerald-setup/'
norm=lambda s: re.sub(r'[^A-Z0-9]+','_',s.upper()).strip('_')
# species info
INFO={}; PRE={}
for f in sorted(glob.glob(R+'/src/data/pokemon/species_info/gen_*_families.h')):
    t=open(f).read()
    for m in re.finditer(r'\n    \[SPECIES_(\w+)\] =\n    \{(.*?)\n    \},',t,re.S):
        sp,b=m.group(1),m.group(2)
        ab=re.search(r'\.abilities = \{([^}]*)\}',b); lu=re.search(r'\.levelUpLearnset = (\w+)',b); te=re.search(r'\.teachableLearnset = (\w+)',b)
        INFO[sp]=dict(ab=[norm(a.replace('ABILITY_','')) for a in ab.group(1).split(',')] if ab else [],lu=lu and lu.group(1),te=te and te.group(1))
        ev=re.search(r'\.evolutions = EVOLUTION\((.*?)\),\n',b,re.S)
        if ev:
            for e in re.finditer(r'\{(EVO_\w+),\s*(\w+),\s*SPECIES_(\w+)',ev.group(1)):
                PRE.setdefault(e.group(3),(sp,e.group(1),e.group(2)))
LU={}
t=open(R+'/src/data/pokemon/level_up_learnsets/gen_9.h').read()
for m in re.finditer(r'static const struct LevelUpMove (\w+)\[\] = \{(.*?)\};',t,re.S):
    LU[m.group(1)]=[(int(a),b) for a,b in re.findall(r'LEVEL_UP_MOVE\(\s*(\d+),\s*MOVE_(\w+)\)',m.group(2))]
TE={}
t=open(R+'/src/data/pokemon/teachable_learnsets.h').read()
for m in re.finditer(r'static const u16 (\w+)\[\] = \{(.*?)\};',t,re.S):
    TE[m.group(1)]=set(re.findall(r'MOVE_(\w+)',m.group(2)))
BAN={'DOUBLE_TEAM','MINIMIZE','SELF_DESTRUCT','EXPLOSION','FISSURE','GUILLOTINE','HORN_DRILL','SHEER_COLD','SPLASH','MISTY_EXPLOSION','SAND_ATTACK','FLASH','SMOKESCREEN','KINESIS','MUD_SLAP','MEMENTO','HEALING_WISH','LUNAR_DANCE','FINAL_GAMBIT','CELEBRATE','HOLD_HANDS'}
FORM={'ALOLAN':'ALOLA','GALARIAN':'GALAR','HISUIAN':'HISUI','PALDEAN':'PALDEA'}
def const(name):
    k=norm(name); p=k.split('_')
    if p[0] in FORM: k='_'.join(p[1:])+'_'+FORM[p[0]]
    if k not in INFO:
        for alt in (k.replace('_',''),k+'_NORMAL'):
            if alt in INFO: return alt
        return None
    return k
def disp(c): return ' '.join(w.capitalize() for w in c.split('_'))
def spname(c):
    p=c.split('_')
    for a,b in FORM.items():
        if p[-1]==b: return a.capitalize()+' '+disp('_'.join(p[:-1]))
    return disp(c)
LINE=re.compile(r'''\(\s*(["'])([^"']+)\1,\s*(\d+),\s*(None|"[^"]*"|'[^']*'),\s*(["'])([^"']+)\5,\s*\[(.*?)\]\)''')
log=[]
def fix(sp_name,lvl,ab,moves,new):
    c=const(sp_name); notes=[]
    if not c: return sp_name,ab,moves,['?? species '+sp_name]
    c0=c
    while c in PRE and PRE[c][1]=='EVO_LEVEL' and PRE[c][2].isdigit() and new<int(PRE[c][2])<=lvl:
        notes.append('%s -> %s (evolves at %s)'%(spname(c),spname(PRE[c][0]),PRE[c][2])); c=PRE[c][0]
    info=INFO[c]
    if c!=c0 and norm(ab) not in info['ab'] and info['ab']:
        a2=[a for a in info['ab'] if a!='NONE'][0]; notes.append('ability %s -> %s'%(ab,disp(a2))); ab=disp(a2)
    lu=LU.get(info['lu'],[]); te=TE.get(info['te'],set())
    def bad(mv):
        ls=[l for l,m in lu if m==mv]
        return bool(ls) and min(ls)>new and min(ls)<=lvl and mv not in te
    out=[]
    for mv in moves:
        if not bad(norm(mv)): out.append(mv)
        else:
            cand=[m for l,m in sorted(lu,reverse=True) if l<=new and m not in BAN and disp(m) not in out and m not in [norm(x) for x in moves]]
            if cand: out.append(disp(cand[0])); notes.append('%s: %s -> %s'%(spname(c),mv,disp(cand[0])))
            else: notes.append('%s: dropped %s'%(spname(c),mv))
    return (spname(c) if c!=c0 else sp_name),ab,out,notes
def relevel(fname,start_pat,delta,maxlvl=None):
    """start_pat: regex matching the line that opens the T entry"""
    s=open(D+fname).read(); m=re.search(start_pat,s,re.M); assert m,start_pat
    a=m.start(); b=s.index('])])',a)+4
    blk=s[a:b]
    def sub(mm):
        q,name,lvl,item,q2,ab,mv=mm.group(1),mm.group(2),int(mm.group(3)),mm.group(4),mm.group(5),mm.group(6),mm.group(7)
        moves=re.findall(r'''["']([^"']+)["']''',mv); new=lvl+delta
        if maxlvl: new=min(new,maxlvl)
        if delta<0: name2,ab2,mv2,notes=fix(name,lvl,ab,moves,new)
        else: name2,ab2,mv2,notes=name,ab,moves,[]
        log.append((start_pat,name,lvl,new,notes))
        return '(%s%s%s, %d, %s, %s%s%s, [%s])'%(q,name2,q,new,item,q2,ab2,q2,', '.join(q+x+q for x in mv2))
    blk2=LINE.sub(sub,blk); assert blk2!=blk or delta==0,start_pat
    open(D+fname,'w').write(s[:a]+blk2+s[b:])
