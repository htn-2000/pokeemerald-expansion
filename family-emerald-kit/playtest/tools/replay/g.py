import subprocess, re, os, struct, sys
REPO='/home/user/htn-2000/pokeemerald-expansion'
PT=os.path.dirname(os.path.abspath(__file__))
KEYS={"A":1,"B":2,"SELECT":4,"START":8,"RIGHT":16,"LEFT":32,"UP":64,"DOWN":128,"R":256,"L":512,"":0}
def _charmap():
    m={}
    for ln in open(REPO+'/charmap.txt',encoding='utf-8'):
        mm=re.match(r"^'(\\?.)'\s*=\s*([0-9A-F]{2})\s*(@.*)?$",ln.strip())
        if mm:
            ch=mm.group(1); ch=ch[-1] if ch.startswith('\\') else ch
            m.setdefault(int(mm.group(2),16),ch)
    m[0]=' '; m[0xFE]=' / '; m[0xFA]=' / '; m[0xFB]=' | '; m[0x53]='PK'; m[0x54]='MN'; m[0xB0]='…'
    return m
CM=_charmap()
def dec(b):
    o=[];i=0
    while i<len(b):
        c=b[i]
        if c==0xFF: break
        if c==0xFC:
            a=b[i+1] if i+1<len(b) else 0
            i+=2+({1:1,2:1,3:1,4:3,5:1,6:1,8:1,0xB:2,0xC:1,0xD:1,0xE:1,0x10:2,0x11:1,0x12:1,0x13:1,0x14:1}.get(a,0)); continue
        if c==0xFD: o.append('{%02x}'%(b[i+1] if i+1<len(b) else 0)); i+=2; continue
        if c==0xF9: i+=2; o.append('~'); continue
        o.append(CM.get(c,'<%02x>'%c)); i+=1
    return ''.join(o)
_syms=None
def sym(n):
    global _syms
    if _syms is None:
        _syms={}
        for ln in subprocess.run(['arm-none-eabi-nm',REPO+'/pokeemerald.elf'],capture_output=True,text=True).stdout.splitlines():
            p=ln.split()
            if len(p)==3: _syms[p[2]]=int(p[0],16)
    return _syms[n]
_cc={}
def const(*names):
    need=[n for n in names if n not in _cc]
    if need:
        src='#include <stdio.h>\n#include <stdint.h>\ntypedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef int8_t s8;typedef int16_t s16;typedef int32_t s32;\n#define TRUE 1\n#define FALSE 0\n#include "config/general.h"\n#include "constants/global.h"\n#include "constants/flags.h"\n#include "constants/vars.h"\n#include "constants/maps.h"\n#include "constants/items.h"\n#include "constants/opponents.h"\n#include "constants/species.h"\nint main(){'+''.join('printf("%%d\\n",(int)(%s));'%n for n in need)+'}'
        cf=PT+'/_c%d'%os.getpid(); open(cf+'.c','w').write(src)
        r=subprocess.run(['gcc','-w','-I',REPO+'/include','-I',REPO,cf+'.c','-o',cf],capture_output=True,text=True)
        if r.returncode: raise Exception(r.stderr[:3000])
        out=subprocess.run([cf],capture_output=True,text=True).stdout.split()
        for n,v in zip(need,out): _cc[n]=int(v)
    r=[_cc[n] for n in names]
    return r[0] if len(r)==1 else r
class G:
    def __init__(s,state=None,rom=None,quiet=False):
        s.p=subprocess.Popen([PT+'/drv',rom or PT+'/test.gba'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
        s.log=[]; s.quiet=quiet; s.nshot=0
        if state: s.cmd('load '+state)
        s.cmd('watch %d'%sym('gStringVar4')); s.cmd('watch %d'%sym('gDisplayedStringBattle'))
        s.k('',1); s.log=[]
    def cmd(s,c):
        s.p.stdin.write(c+'\n'); out=[]
        while True:
            l=s.p.stdout.readline().strip()
            if l=='OK': break
            if l=='': raise Exception('driver died')
            if l[0]=='T' and l[2]==' ':
                t=dec(bytes.fromhex(l[3:])).strip()
                if t and (not s.log or s.log[-1]!=t):
                    s.log.append(t)
                    if l[1]=='1' and not any(w in t for w in ('challenged','defeated','sent out','got ','Evolv','reacting')) and not (s.log and False): continue
                    if not s.quiet: print(('  B> ' if l[1]=='1' else '  > ')+t)
            else: out.append(l)
        return out
    def k(s,keys,frames=1,period=0):
        m=0
        for x in keys.split('+'): m|=KEYS[x]
        s.cmd('k %d %d %d'%(m,frames,period))
    def r(s,a,n): return bytes.fromhex(s.cmd('r %d %d'%(a,n))[0])
    def r8(s,a): return s.r(a,1)[0]
    def r16(s,a): return struct.unpack('<H',s.r(a,2))[0]
    def r32(s,a): return struct.unpack('<I',s.r(a,4))[0]
    def w(s,a,b): s.cmd('w %d %s'%(a,bytes(b).hex()))
    def shot(s,name):
        f='%s/shots/%s.png'%(PT,name); s.cmd('shot '+f)
        from PIL import Image
        im=Image.open(f); im.resize((720,480),Image.NEAREST).save(f); print('  [shot %s]'%name)
    def save(s,name): s.cmd('save %s/%s.ss'%(PT,name))
    def pos(s):
        sb=s.r32(sym('gSaveBlock1Ptr')); d=s.r(sb,6); x,y=struct.unpack('<hh',d[:4]); return (d[4],d[5],x,y)
    def control(s):
        return s.r32(sym('gMain')+4)==(sym('CB2_Overworld')|1) and s.r8(sym('sLockFieldControls'))==0 and s.r8(sym('sGlobalScriptContextStatus'))!=0
    def inbattle(s): return s.r32(sym('gMain')+4)==(sym('BattleMainCB2')|1)
    def hook(s,cmd,a=0,b=0,x=0,y=0,ptr=0):
        s.w(sym('gTestHook'),struct.pack('<BBBBhhI',cmd,a&255,b&255,0,x,y,ptr)); s.k('',3)
    def flag(s,name,on=True): s.hook(2 if on else 3,x=const(name))
    def var(s,name,v): s.hook(4,x=const(name),y=v if isinstance(v,int) else const(v))
    def item(s,name,n=1): s.hook(6,x=const(name),y=n)
    def script(s,label): s.hook(5,ptr=sym(label))
    def nosee(s,on=True): s.w(sym('gTestNoSee'),[1 if on else 0])
    def warp(s,mapname,x,y):
        g_,n_=const('MAP_GROUP(%s)'%mapname,'MAP_NUM(%s)'%mapname)
        s.hook(1,g_,n_,x,y); s.k('',200); s.settle(600)
        print('  @',mapname,s.pos()[2:])
    def settle(s,maxf=1200,key=''):
        """run until player has control"""
        f=0
        while f<maxf:
            s.k(key,10,10 if key else 0); f+=10
            if s.control(): s.k('',4); 
            if s.control(): return True
        return False
    def mash(s,maxf=3000,key='A',stop_battle=True):
        """press key until control returns (or battle starts)"""
        f=0
        while f<maxf:
            s.k(key,24,12); f+=24
            if s.control():
                s.k('',20)
                if s.control(): return 'control'
            if stop_battle and s.inbattle(): return 'battle'
        return 'timeout'
    def step(s,d,n=1):
        for _ in range(n): s.k(d,16); 
        s.k('',2)
    def face(s,d): s.k(d,3); s.k('',10)
    def talk(s,d=None,maxf=3000,key='B'):
        if d: s.face(d)
        s.k('A',2); s.k('',10)
        return s.mash(maxf,key)
    def battle(s,maxf=40000):
        f=0; q=s.quiet
        while f<maxf:
            n=len(s.log)
            if getattr(s,'mega',False): s.k('START',2); s.k('',6); s.k('A',2); s.k('',10)
            else: s.k('A',20,10)
            f+=20
            new=' '.join(s.log[n:])
            if getattr(s,'altmove',False) and 'What will' in new:
                s.k('',20); s.k('A',3); s.k('',25); s.k('RIGHT',3); s.k('',10); s.k('A',3); s.k('',20)
            if 'Choose a' in new or 'no energy' in new:
                print('  !! player mon fainted; last:',[t for t in s.log[max(0,n-12):n]][-8:])
                s.k('B',40,10); s.k('',30); s.k('RIGHT',3); s.k('',20); s.k('A',3); s.k('',30); s.k('A',3); s.k('',60)
            elif 'Will you' in new or 'Do what' in new or 'nickname' in new:
                s.k('',40); s.k('B',60,12)
            if not s.inbattle() and s.r32(sym('gMain')+4)==(sym('CB2_Overworld')|1):
                return s.mash(3000)
        return 'timeout'
    def coll(s,x,y):
        a=sym('gBackupMapLayout'); w,h,p=struct.unpack('<iiI',s.r(a,12))
        x+=7;y+=7
        if x<0 or y<0 or x>=w or y>=h: return 3
        return (s.r16(p+2*(x+y*w))>>10)&3
    def objs(s):
        a=sym('gObjectEvents'); o=[]
        for i in range(16):
            d=s.r(a+i*0x24,0x24)
            if d[0]&1: o.append((d[8],struct.unpack('<H',d[4:6])[0],struct.unpack('<h',d[16:18])[0]-7,struct.unpack('<h',d[18:20])[0]-7))
        return o
    def goto_adj(s,mapname,x,y,prefer='DRLU'):
        """warp next to tile (x,y) on a free walkable neighbour; returns direction to face"""
        s.warp(mapname,x,y)
        os_=[o for o in s.objs() if o[0] not in (255,254)]
        if os_:
            o=min(os_,key=lambda o:abs(o[2]-x)+abs(o[3]-y))
            if 0<abs(o[2]-x)+abs(o[3]-y)<=3: x,y=o[2],o[3]; print('  (moved to',x,y,')')
        occ={(o[2],o[3]) for o in os_}
        for d in prefer:
            dx,dy,f={'D':(0,1,'UP'),'U':(0,-1,'DOWN'),'L':(-1,0,'RIGHT'),'R':(1,0,'LEFT')}[d]
            if s.coll(x+dx,y+dy)==0 and (x+dx,y+dy) not in occ:
                s.warp(mapname,x+dx,y+dy); return f
        raise Exception('no free neighbour')
    def trainer(s,mapname,x,y,tag,prefer='DRLU'):
        print('== trainer',tag); s.hook(7)
        for d in prefer:
            f=s.goto_adj(mapname,x,y,d+''.join(c for c in prefer if c!=d))
            n=len(s.log); r=s.talk(f,key='A')
            if len(s.log)>n or r!='control': break
        print('  ->',r)
        if r=='battle':
            for _ in range(60):
                s.k('',10)
                if any('challenged' in t for t in s.log[-3:]): break
            s.k('',25); s.shot(tag)
            r=s.battle(); print('  ->',r)
            while r=='battle':
                s.k('A',420,30); r=s.battle(); print('  ->',r)
            s.k('',30); r=s.talk(f); print('  post ->',r)
        return r
