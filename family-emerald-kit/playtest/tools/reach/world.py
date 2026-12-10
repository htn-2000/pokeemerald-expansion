import json,struct,re,collections,os,sys
R='/home/user/htn-2000/pokeemerald-expansion'
LAY={l['id']:l for l in json.load(open(R+'/data/layouts/layouts.json'))['layouts'] if l}
# behaviors
MB={}
i=0
for l in open(R+'/include/constants/metatile_behaviors.h'):
    m=re.match(r'\s*(MB_\w+)',l)
    if m: MB[m.group(1)]=i; i+=1
BN={v:k for k,v in MB.items()}
hdr=open(R+'/src/data/tilesets/headers.h').read()
TSA={m.group(1):m.group(2) for m in re.finditer(r'const struct Tileset (gTileset_\w+) =.*?\.metatileAttributes = (\w+)',hdr,re.S)}
mt=open(R+'/src/data/tilesets/metatiles.h').read()
ATTR={m.group(2):(m.group(1),m.group(3)) for m in re.finditer(r'const u(16|32) (gMetatileAttributes_\w+)\[\] = INCBIN_U\d+\("([^"]+)"\)',mt)}
_ac={}
def attrs(ts):
    if ts not in _ac:
        bits,p=ATTR[TSA[ts]]; d=open(R+'/'+p,'rb').read()
        if bits=='16': _ac[ts]=[x&0xFF for x in struct.unpack('<%dH'%(len(d)//2),d)]
        else: _ac[ts]=[x&0x1FF for x in struct.unpack('<%dI'%(len(d)//4),d)]
    return _ac[ts]
DIRS={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
JUMP={'MB_JUMP_EAST':(1,0),'MB_JUMP_WEST':(-1,0),'MB_JUMP_NORTH':(0,-1),'MB_JUMP_SOUTH':(0,1)}
WATER={'MB_POND_WATER','MB_INTERIOR_DEEP_WATER','MB_DEEP_WATER','MB_WATERFALL','MB_SOOTOPOLIS_DEEP_WATER','MB_OCEAN_WATER','MB_NO_SURFACING','MB_SEAWEED','MB_SEAWEED_NO_SURFACING','MB_FAST_WATER','MB_EASTWARD_CURRENT','MB_WESTWARD_CURRENT','MB_NORTHWARD_CURRENT','MB_SOUTHWARD_CURRENT','MB_UNUSED_SOOTOPOLIS_DEEP_WATER','MB_UNUSED_SOOTOPOLIS_DEEP_WATER_2'}
CUR={'MB_EASTWARD_CURRENT':(1,0),'MB_WESTWARD_CURRENT':(-1,0),'MB_NORTHWARD_CURRENT':(0,-1),'MB_SOUTHWARD_CURRENT':(0,1)}
DIVE={'MB_INTERIOR_DEEP_WATER','MB_DEEP_WATER','MB_SOOTOPOLIS_DEEP_WATER'}
NAMES=[n for n in os.listdir(R+'/data/maps') if os.path.exists(R+'/data/maps/%s/map.json'%n) and not n.endswith('_Frlg')]
class M:
    def __init__(s,name):
        s.name=name; s.j=json.load(open(f'{R}/data/maps/{name}/map.json')); l=LAY[s.j['layout']]; s.ok=l.get('layout_version','emerald')=='emerald'
        s.w,s.h=l['width'],l['height']; b=open(R+'/'+l['blockdata_filepath'],'rb').read()
        s.b=struct.unpack('<%dH'%(s.w*s.h),b[:2*s.w*s.h]); s.objs=s.j.get('object_events',[]) or []
        a1=attrs(l['primary_tileset']); a2=attrs(l['secondary_tileset'])
        def beh(v):
            t=v&0x3FF
            x=a1[t] if t<0x200 else (a2[t-0x200] if t-0x200<len(a2) else 0)
            return BN.get(x,'MB_NORMAL')
        s.beh=[beh(v) for v in s.b]
        s.under=s.j.get('map_type')=='MAP_TYPE_UNDERWATER'
        s.warps=s.j.get('warp_events',[]) or []
        s.wat={(w['x'],w['y']):w for w in s.warps}
        s.conn=s.j.get('connections') or []
    def inb(s,x,y): return 0<=x<s.w and 0<=y<s.h
    def col(s,x,y): return (s.b[x+y*s.w]>>10)&3
    def el(s,x,y): return s.b[x+y*s.w]>>12
    def bh(s,x,y): return s.beh[x+y*s.w]
MAPS={}
for n in NAMES:
    try:
        m=M(n)
        if m.ok: MAPS[n]=m
    except Exception as e: pass
ID={m.j['id']:n for n,m in MAPS.items()}
def gate(o):
    """tier needed to pass an object, None = permanent wall, 0 = ignore"""
    g=o['graphics_id']; fl=o.get('flag','0')
    if 'CUTTABLE_TREE' in g: return 1
    if 'BREAKABLE_ROCK' in g: return 3
    if 'PUSHABLE_BOULDER' in g: return 4
    if 'ITEM_BALL' in g: return 0
    if 'KECLEON' in g: return 6
    if 'WAILMER' in g and fl not in('0',''): return 6
    mv=o['movement_type']
    if o['trainer_type']!='TRAINER_TYPE_NONE' and o['trainer_type']!='TRAINER_TYPE_SEE_ALL_DIRECTIONS' and ('WANDER' not in mv and 'WALK_SEQ' not in mv): return None if fl in('0','') else 0
    if fl in('0','') and ('FACE' in mv or 'LOOK' in mv or 'BERRY' in mv or 'INVISIBLE' in mv or 'WALK_IN_PLACE' in mv): return None
    return 0
EXTRA=collections.defaultdict(dict)   # map -> {(x,y): tier}  story gates
LINKS=[]   # (tier, map, x, y) seeds
def run(tier, start, extra_seeds=()):
    seen=set(); q=collections.deque()
    OB={}
    for n,m in MAPS.items():
        d={}
        for o in m.objs:
            g=gate(o)
            if g is None or g>tier: d[(o['x'],o['y'])]=1
        for p,t in EXTRA.get(n,{}).items():
            if t>tier: d[p]=1
        OB[n]=d
    def push(n,x,y,e):
        st=(n,x,y,e)
        if st not in seen: seen.add(st); q.append(st)
    for n,x,y in [start]+[(a,b,c) for t,a,b,c in LINKS if t<=tier]+list(extra_seeds):
        push(n,x,y,MAPS[n].el(x,y))
    while q:
        n,x,y,e=q.popleft(); m=MAPS[n]
        b=m.bh(x,y)
        # warp
        w=m.wat.get((x,y))
        if w and w['dest_map'] in ID and w['dest_map']!='MAP_DYNAMIC':
            dm=MAPS[ID[w['dest_map']]]
            try:
                dw=dm.warps[int(w['dest_warp_id'])]; push(dm.name,dw['x'],dw['y'],dm.el(dw['x'],dw['y']))
            except Exception: pass
        # dive / emerge
        if tier>=7:
            for c in m.conn:
                if c['map'] not in ID: continue
                dm=MAPS[ID[c['map']]]
                if c['direction']=='dive' and b in DIVE and dm.inb(x,y) and dm.col(x,y)==0: push(dm.name,x,y,dm.el(x,y))
                if c['direction']=='emerge' and 'NO_SURFACING' not in b and dm.inb(x,y) and dm.col(x,y)==0: push(dm.name,x,y,dm.el(x,y))
        moves=DIRS.values()
        if b in CUR and not m.under: moves=[CUR[b]]
        for dx,dy in moves:
            nx,ny=x+dx,y+dy; tm=m
            if not m.inb(nx,ny):
                # connection
                done=False
                for c in m.conn:
                    if c['map'] not in ID: continue
                    dm=MAPS[ID[c['map']]]; o=c['offset']; d=c['direction']
                    if d=='up' and ny<0: tx,ty=nx-o,dm.h-1
                    elif d=='down' and ny>=m.h: tx,ty=nx-o,0
                    elif d=='left' and nx<0: tx,ty=dm.w-1,ny-o
                    elif d=='right' and nx>=m.w: tx,ty=0,ny-o
                    else: continue
                    if dm.inb(tx,ty): tm=dm; nx,ny=tx,ty; done=True; break
                if not done: continue
            if (nx,ny) in OB[tm.name]: continue
            nb=tm.bh(nx,ny)
            if nb in JUMP:
                if JUMP[nb]==(dx,dy) and tm is m:
                    jx,jy=nx+dx,ny+dy
                    if tm.inb(jx,jy) and tm.col(jx,jy)==0 and (jx,jy) not in OB[tm.name]: push(tm.name,jx,jy,e if tm.el(jx,jy)==15 else tm.el(jx,jy))
                continue
            iswarp=(nx,ny) in tm.wat
            if tm.col(nx,ny)!=0 and not iswarp: continue
            if not tm.under:
                if nb in WATER and tier<5: continue
                if nb=='MB_WATERFALL' and tier<8: continue
            if tm.name=='Route111' and nb in('MB_SAND','MB_DEEP_SAND','MB_FOOTPRINTS') and tier<4 and 30<ny<110: continue
            ne=tm.el(nx,ny)
            if ne==15: ne2=e
            elif ne==0: ne2=0
            elif tm is not m or e in(0,15) or ne==e or ({ne,e}=={1,3} and (nb in WATER or b in WATER)): ne2=ne
            else: continue
            push(tm.name,nx,ny,ne2)
    pos=collections.defaultdict(set)
    for n,x,y,e in seen: pos[n].add((x,y))
    return pos
def engage(m,o):
    mvt=o['movement_type']; s=o['trainer_sight_or_berry_tree_id']; sight=int(s) if str(s).isdigit() else 0
    dirs=[d for d in DIRS if 'FACE_'+d in mvt]
    if not dirs or 'AND' in mvt or 'ROTATE' in mvt or 'LOOK_AROUND' in mvt or 'WANDER' in mvt or 'WALK' in mvt: dirs=list(DIRS)
    t=set()
    for d,(dx,dy) in DIRS.items():
        x,y=o['x']+dx,o['y']+dy
        if m.inb(x,y): t.add((x,y))
        if d in dirs:
            for i in range(sight-1):
                x+=dx;y+=dy
                if not m.inb(x,y) or m.col(x,y)!=0: break
                t.add((x,y))
    return t
