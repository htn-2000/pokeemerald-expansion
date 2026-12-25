import numpy as np, math, sys, os
from PIL import Image
from functools import lru_cache
G='/home/user/htn-2000/pokeemerald-expansion/'; O='/mnt/project-files/sprites/out/'
W,H=240,160; FPS=60
rng=np.random.RandomState(7)
C=lambda *a: np.array(a,'u1')
def hexc(s): return tuple(int(s[i:i+2],16) for i in (0,2,4))
def rgba(p): return np.asarray(Image.open(p).convert('RGBA')).copy()
def idx(p,box=None):
    im=Image.open(p); a=np.asarray(im); rgb=np.asarray(im.convert('RGB')); o=np.dstack([rgb,(a>0)*255]).astype('u1')
    return o if not box else o[box[1]:box[3],box[0]:box[2]].copy()
def blit(f,s,x,y,tint=None,alpha=1.0):
    x=int(round(x));y=int(round(y));h,w=s.shape[:2];x0=max(0,x);y0=max(0,y);x1=min(f.shape[1],x+w);y1=min(f.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    q=s[y0-y:y1-y,x0-x:x1-x];m=q[...,3]>0;c=q[...,:3][m]
    if tint is not None: c=np.clip(c.astype('f4')*np.array(tint,'f4'),0,255).astype('u1')
    r=f[y0:y1,x0:x1]
    r[m]=c if alpha>=1 else (r[m]*(1-alpha)+c*alpha).astype('u1')
def scale(s,k): 
    h,w=s.shape[:2]; nw,nh=max(1,int(w*k)),max(1,int(h*k)); return s[(np.arange(nh)*h//nh)[:,None],(np.arange(nw)*w//nw)[None]]
def rot(s,ang,k):  # affine sprite, nearest
    h,w=s.shape[:2];n=int(max(h,w)*k*1.42)+2;y,x=np.mgrid[:n,:n]-n/2;c,d=math.cos(ang)/k,math.sin(ang)/k
    u=(x*c+y*d+w/2).astype(int);v=(-x*d+y*c+h/2).astype(int);ok=(u>=0)&(v>=0)&(u<w)&(v<h);o=np.zeros((n,n,4),'u1');o[ok]=s[v[ok],u[ok]];return o
def solid(s,c): o=s.copy();o[...,:3]=np.where(s[...,3:]>0,np.array(c,'u1'),0);return o
def ramp(s,cols,lo=0,hi=255):
    l=s[...,:3]@np.array([.3,.59,.11]);k=np.clip((l-lo)/(hi-lo)*len(cols),0,len(cols)-1).astype(int);o=s.copy();o[...,:3]=np.array(cols,'u1')[k];o[s[...,3]==0]=0;return o
def rim(s,c,dx=1,dy=-1):
    m=s[...,3]>0;n=np.zeros_like(m);h,w=m.shape
    P=np.pad(m,2);n=~P[2+dy:2+dy+h,2+dx:2+dx+w];o=s.copy();o[m&n,:3]=c;return o
FORCE=None
FADES=[]
def fade(f,c,a):
    if os.environ.get('GAME'):   # whole-screen fades are done by the hardware
        a=min(16,round(max(0,a)*16))
        if a: FADES.append((a,sum(c)>380))
        return f
    if a<=0:return f
    a=min(1,round(a*16)/16);return (f*(1-a)+np.array(c)*a).astype('u1')
ease=lambda x:1-(1-min(1,max(0,x)))**3
def bands(cols,n=160,dith=3):  # GBA style banded sky, dithered seams
    o=np.zeros((n,W,3),'u1');k=len(cols);yy,xx=np.mgrid[:n,:W];t=yy/n*k;i=t.astype(int);fr=t-i;B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
    j=np.minimum(k-1,i+((fr>1-dith/10)&((fr-(1-dith/10))/(dith/10)*1>B[yy%4,xx%4])));return np.array([hexc(c) for c in cols],'u1')[j]
# ---- font
F=np.asarray(Image.open(G+'graphics/fonts/latin_normal.png'))
def glyph(ch):
    if ch==' ':return np.zeros((16,4),bool)
    base={**{chr(65+i):0xBB+i for i in range(26)},**{chr(97+i):0xD5+i for i in range(26)},'?':0xAC,'!':0xAB,'.':0xAD}[ch]
    g=F[base//16*16:base//16*16+16,base%16*16:base%16*16+16];m=(g==g_ink);c=np.where(m.any(0))[0];return m[:,c[0]:c[-1]+2] if c[-1]+2<=16 else m[:,c[0]:]
_a=F[0xBB//16*16:0xBB//16*16+16,0xBB%16*16:0xBB%16*16+16]
_rgb=np.asarray(Image.open(G+'graphics/fonts/latin_normal.png').convert('RGB'))[0xB0:0xC0,0xB0:0xC0].sum(2);g_ink=_a[np.unravel_index(_rgb.argmin(),_rgb.shape)]
@lru_cache(None)
def text(s,k=1,col=(248,248,248),out=(24,24,40),sp=0):
    m=np.concatenate([np.pad(glyph(c),((0,0),(0,1 if k==1 else 0))) if sp==0 else np.pad(glyph(c),((0,0),(0,sp))) for c in s],1)
    m=np.kron(m,np.ones((k,k),bool));m=np.pad(m,k+1);o=np.zeros(m.shape+(4,),'u1');e=np.zeros_like(m)
    for dx in range(-k,k+1):
        for dy in range(-k,k+1): e|=np.roll(np.roll(m,dx,1),dy,0)
    o[e]=out+(255,);o[m]=col+(255,);return o
def ctext(f,t,y,cx=120,a=1.0): blit(f,t,cx-t.shape[1]//2,y,alpha=a)
# ---- art
A={n:rgba(f'as/{n}.png') for n in 'tate_big kip_big heston_big tate_mid kip_mid heston_mid back quoc shana'.split()}
b=A['back'];A['back']=b
TOWN=np.asarray(Image.open('as/town.png').convert('RGB'))
TP=G+'graphics/intro/scene_2/trees.png';TREES=[idx(TP,b) for b in ((2,56,40,105),(42,56,81,105),(85,56,122,97))]
def bb(s): y,x=np.where(s[...,3]>0);return s[y.min():y.max()+1,x.min():x.max()+1]
TREES=[bb(t) for t in TREES]
TRUCK=bb(idx(G+'graphics/object_events/pics/misc/truck.png'))[:,::-1]
PORT=idx(O+'light/overworld.png')[:, :16]; LF=[bb(idx(O+'light/overworld.png')[:,k*16:k*16+16]) for k in (0,3,4)]
def mapart(n,box): a=np.asarray(Image.open(f'as/{n}_map.png')).copy()[box[1]:box[3],box[0]:box[2]];m=(a!=a[0,0]).any(2);return bb(np.dstack([a,m*255]).astype('u1'))
GROU=mapart('groudon',(110,118,300,218));KYO=mapart('kyogre',(100,78,245,180))
def recol(s,body,line,eye=None):
    o=solid(s,body);r=s[...,0].astype(int);red=(np.abs(s[...,:3].astype(int)-np.array(s_line(s))).sum(2)<60)&(s[...,3]>0);o[red,:3]=line;return o
def s_line(s):
    v=s[s[...,3]>0][:,:3];u,c=np.unique(v,axis=0,return_counts=True);k=np.argsort(-c);return u[k[1]]
_b=Image.open(G+'graphics/intro/scene_3/pokeball.png').convert('RGB');_m=np.fromfile(G+'graphics/intro/scene_3/pokeball_map.bin','u1').reshape(-1,32)
BALL=np.zeros((256,256,3),'u1');_t=np.asarray(_b)
for i in range(32):
    for j in range(32):
        v=int(_m[i,j]);Y,X=v//16*8,v%16*8;BALL[i*8:i*8+8,j*8:j*8+8]=_t[Y:Y+8,X:X+8]
FLY=np.zeros((64,128,4),'u1');_f=idx(G+'graphics/intro/scene_2/flygon.png');FLY[:,:64]=_f[:64];FLY[:,64:]=_f[64:];FLY=bb(FLY)[:,::-1]
MET=bb(idx(G+'graphics/pokemon/metagross/anim_front.png',(0,0,64,64)))
SUP={n:rgba(f'as/{n}.png') for n in 'salman brian gandhar natalyn max raiie mykotiff meggie ariz gsandy tomas tracey'.split()}
SM={n:rgba(f'as/{n}_s.png') for n in 'salman brian gandhar natalyn max raiie mykotiff meggie ariz gsandy'.split()}
GP={n:rgba(f'as/{n}_g.png') for n in ('tate','kip','heston')}
FR=[bb(idx(O+n+'/front.png')) for n in 'jacob hoa paolo destinee holly linh sami irene audrey jimmy michelle-winstrate'.split()]
# ---- timing, measured from the music file
VB=59.7275
if os.environ.get('GAME'): D,FA,BR,TI,END=0,1028/VB,2096/VB,3056/VB,99   # vblanks, from the song's own tempo
else: D,FA,BR,TI,END=.055,17.28,35.17,51.21,62.6
db=(FA-D)/6;fb=(BR-FA)/8;bt=(TI-BR)/40
CUTS=[D+3*db,D+5*db,FA,FA+2*fb,FA+4*fb,FA+6*fb,BR,BR+8*bt,BR+16*bt,BR+24*bt,BR+32*bt,TI]
# ---- backgrounds
def ridge(seed,n,base,amp,rough): 
    r=np.random.RandomState(seed);x=np.arange(n)*2*math.pi/n;y=sum(a*np.sin(k*x+r.rand()*7) for k,a in ((2,amp),(3,amp*.7),(7,amp*.35),(13,rough),(29,rough*.5)));return (base+y).astype(int)
def strip(rd,cb,cl,n):  # silhouette with lit edge
    h=160;o=np.zeros((h,n,4),'u1');yy=np.arange(h)[:,None];o[yy>=rd]=cb+(255,);o[(yy>=rd)&(yy<rd+2)]=cl+(255,);return o
def tile(f,s,off,y=0,tint=None):
    n=s.shape[1];off=int(off)%n;ix=(np.arange(W)+off)%n;blit(f,s[:,ix],0,y,tint)
SUN=bands(['203060','503868','904868','c85c60','f08050','f8a858','f8c878','f8c878','f8c878','f8c878'])
NIT=bands(['080818','080c20','10142c','101c38','182444','203050','283c5c','283c5c','283c5c','283c5c'])
FAR=strip(ridge(3,512,92,7,1.2),(120,72,104),(176,104,112),512);NEAR=strip(ridge(8,768,106,5,1.5),(72,52,88),(112,72,96),768)
def treerow(seed,n,cnt,ks):
    r=np.random.RandomState(seed);o=np.zeros((60,n+64,4),'u1')
    for i in range(cnt):
        s=scale(TREES[r.randint(3)],ks[r.randint(len(ks))]);x=int((i+r.rand()*.6)*n/cnt);blit4(o,s,x,60-s.shape[0])
    o[:,:64][o[:,n:][...,3]>0]=o[:,n:][o[:,n:][...,3]>0];return o[:,:n]
def blit4(o,s,x,y):
    h,w=s.shape[:2];r=o[y:y+h,x:x+w];q=s[:r.shape[0],:r.shape[1]];m=q[...,3]>0;r[m]=q[m]
T1=treerow(1,640,26,(.5,.6));T2=treerow(2,960,17,(1,1,.8))
STARS=[(rng.randint(W),rng.randint(76),rng.randint(3)) for _ in range(46)]
def light(f,x,y,t,k=1,a=1):
    s=LF[int(t*8)%3];s=scale(s,k) if k!=1 else s;n=int(13*k+2*math.sin(t*9));yy,xx=np.mgrid[:H,:W];d=(xx-x)**2+(yy-y)**2
    for r,c in ((n*1.7,.16),(n,.26)):
        m=d<r*r;f[m]=np.minimum(255,f[m]+np.array((230,240,255))*c*a).astype('u1')
    blit(f,s,x-s.shape[1]/2,y-s.shape[0]/2,alpha=a)
def drive(t):
    u=t/(D+3*db);n=min(1,max(0,u*1.15-.1));n=round(n*24)/24
    if FORCE is not None:n=FORCE
    f=(SUN*(1-n)+NIT*n).astype('u1');tw=np.array((1,.86,.86))*(1-n)+np.array((.34,.42,.72))*n
    sy=70+u*44;yy,xx=np.mgrid[:H,:W];m=((xx-176)**2+(yy-sy)**2<15**2);f[m]=(250,232,150)
    if n>.4:
        for x,y,k in STARS:
            if (k+int(t*3))%7: f[y,x]=np.maximum(f[y,x],int(90+165*(n-.4)/.6)*(1 if k else .7))
    tile(f,FAR,t*6,0,tw);tile(f,NEAR,t*14,0,tw)
    tile(f,T1,t*30,64,tw*(.55,.6,.8));tile(f,T2,t*58,68,tw*(.62,.7,.72))
    f[126:]=(np.array((88,120,72))*tw).astype('u1');f[132:154]=(np.array((92,84,100))*tw).astype('u1');f[132]=f[153]=(np.array((160,150,150))*tw).astype('u1')
    ph=int(t*120);x=np.arange(W);f[142:144,((x+ph)%44)<22]=(np.array((232,216,150))*tw).astype('u1')
    r=np.random.RandomState(4)
    for i in range(26):
        gx=int((r.rand()*300-t*(120 if i%2 else 118))%300)-20;gy=[127,129,156,158][i%4]
        if 0<=gx<W-2: f[gy:gy+2,gx:gx+2]=(np.array((132,168,88))*tw).astype('u1')
    tx=-54+ease(t/3.2)*128+math.sin(t*.8)*3;ty=100+(int(t*7)%2);yy2=ty+30
    if n>.35:
        hx=int(tx+44);X=xx-hx;k=(X>0)&(X<86)&(np.abs(yy-(yy2+2+X*.06))<3+X*.17);f[k]=np.minimum(255,f[k]+np.outer(np.clip(1-X[k]/86,0,1)*(n-.35)*1.3,(120,110,60))).astype('u1')
    blit(f,TRUCK,tx,ty,np.minimum(1.0,tw*1.12+.08))
    if n>.35: f[int(yy2)+1:int(yy2)+4,int(tx+43):int(tx+45)]=(255,248,190)
    z=t-(D+2*db+.6)
    if z>0: light(f,216-z*9,72+math.sin(t*3)*4,t,.8,min(1,z*2))
    for s,a,b in (('original game by GAME FREAK',1.0,3.5),('a FAMILY story',4.1,6.4)):
        k=min((t-a)*3,(b-t)*3,1)
        if k>0: ctext(f,text(s),24,a=round(k*8)/8)
    return fade(f,(0,0,0),1-t/.8)
def rear(t):
    q=t-CUTS[0];f=NIT.copy();hy=66
    for x,y,k in STARS:
        if (k+int(t*3))%7:f[int(y*.8),x]=(210,220,250) if k else (140,150,200)
    tile(f,FAR,40+q*1.5,-24,(.34,.42,.72))
    yy,xx=np.mgrid[:H,:W].astype('f4');g=yy>hy;f[g]=(22,40,44);z=np.where(g,60/np.maximum(yy-hy,.5),0);road=g&(np.abs(xx-120)<(yy-hy)*1.25);v=(z-q*2.6)
    f[g&((v*1.2%1)<.5)]=(26,48,50);f[road]=(48,50,72);f[road&((v*1.2%1)<.5)]=(44,46,66);ed=g&(np.abs(np.abs(xx-120)-(yy-hy)*1.18)<(yy-hy)*.05+.4);f[ed]=(110,110,130)
    f[g&(np.abs(xx-120)<(yy-hy)*.04+.3)&((v*.9%1)<.45)]=(200,188,130)
    L=[]
    for i in range(26):
        zz=((i*.5+q*2.6)%13)+.75;L.append((zz,i))
    for zz,i in sorted(L)[::-1]:
        s=scale(TREES[i%3],2.6/zz);sd=1 if i%2 else -1;gx=120+sd*(96+(i*37%40))/zz*1.0;gy=hy+60/zz;c=max(.2,.62-zz*.03);blit(f,s,gx-s.shape[1]/2,gy-s.shape[0],(.24*c/.5,.36*c/.5,.55*c/.5))
    z2=q-1.1
    if z2>0:
        p=min(1,z2/4.6);light(f,120+math.sin(t*1.7)*16*p+3,hy-3-p*9+math.sin(t*3)*2,t,.25+.6*p*p,min(1,z2))
    # truck interior frame
    fr=np.ones((H,W),bool);fr[14:128,30:210]=False;f[fr]=(14,13,24);j=int(t*7)%2 if int(t*1.3)%2 else 0
    f[12:14,28:212]=f[14:130,28:30]=f[14:130,210:212]=(64,62,88);f[128:131,24:216]=(74,70,96);f[131:]=(24,21,36)
    for y in range(136,160,8):f[y]=(16,14,26)
    for x,y,w,h in ((0,84,36,60),(6,56,26,28),(202,94,38,52),(214,66,26,28)):
        f[y:y+h,x:x+w]=(46,34,40);f[y:y+2,x:x+w]=(92,72,70);f[y+h//2-1:y+h//2+1,x:x+w]=(64,48,50);f[y:y+h,min(W-1,x+w-1)]=(26,20,28)
    s=ramp_night(A['back']);blit(f,s,78-s.shape[1]//2,163-s.shape[0]+j)
    return fade(f,(0,0,0),max(1-q/.35,(t-(CUTS[1]-.2))/.2))
@lru_cache(None)
def _rn(k):
    s=A['back'].copy();s[...,:3]=(s[...,:3]*np.array((.42,.5,.8))).astype('u1');s=bb(s);return rim(rim(s,(120,140,200),0,-1),(96,112,170),1,0)
def ramp_night(s): return _rn(0)
def town(t):
    q=t-CUTS[1];dur=FA-CUTS[1];p=ease(q/(dur*.75));cy=int(28+p*84);cx=174
    f=TOWN[cy:cy+H,cx:cx+W].astype('f4');f=(f*np.array((.36,.44,.78))).astype('u1')
    # lit windows and door light
    yy,xx=np.mgrid[:H,:W]
    for wx,wy,ww,wh in WIN:
        X,Y=wx-cx,wy-cy;x0,x1,y0,y1=max(0,X),min(W,X+ww),max(0,Y),min(H,Y+wh)
        if x1>x0 and y1>y0:
            f[y0:y1,x0:x1]=(np.array((250,214,120))*.55+f[y0:y1,x0:x1]*.8).clip(0,255).astype('u1');k=((xx-(X+ww/2))/22)**2+((yy-(Y+wh+7))/9)**2<1;f[k]=np.minimum(255,f[k]*1.0+np.array((60,46,8))).astype('u1')
    tx=-60+ease(q/(dur*.7))*(262-cx+60);ty=218-cy
    a=max(0,1-q/1.9)
    U=xx-tx-44;k=(U>0)&(U<70)&(np.abs(yy-(ty+34))<4+U*.16);f[k]=np.minimum(255,f[k]+np.outer(1-U[k]/70,(110,100,50))).astype('u1')
    blit(f,TRUCK,tx,ty+(int(t*7)%2 if q<dur*.6 else 0),(.62,.7,.98))
    z=q-.95
    if z>0:
        lx,ly=352-cx-z*8,146-cy+math.sin(t*4)*3;al=min(1,z*3,(dur-.35-q)*6)
        if al>0: light(f,lx,ly,t,1,al)
    return fade(f,(0,0,0),max(1-q/.3,(q-(dur-.22))/.22))
WIN=[(175,188,17,11),(383,188,17,11),(193,312,30,16)]
# ---- parents
RED=bands(['180810','300810','500c14','781418','a02418','c83c18','e86420','f89838','f8c860','f8c860']);BLU=bands(['040818','081028','0c1c40','102c5c','18407c','205c9c','3080b8','58a8d0','90d0e0','90d0e0'])
def volcano():
    o=np.zeros((160,W,4),'u1');yy,xx=np.mgrid[:160,:W];sl=np.abs(xx-168)-11;top=58+np.maximum(0,sl)*.62+np.where(sl>0,3*np.sin(xx*.5)+2*np.sin(xx*.23),0);m=yy>=top;o[m]=(44,10,20,255);o[m&(yy<top+2)]=(150,36,24,255)
    for x0,s in ((164,1),(170,-1),(176,2)):
        x=x0
        for y in range(58,150):
            x+=rng.choice([-1,0,0,1])+(.25*s if y%2 else 0);X=int(x);w=1+(y%17<6)
            if 0<=X<W-3:o[y,X:X+w+1]=(248,(120+y)%90+110,40,255)
    return o
VOL=volcano();HILL=strip(ridge(21,512,138,5,2),(20,6,14),(104,24,24),512)
EMB=[(rng.rand()*W,rng.rand()*H,.5+rng.rand()) for _ in range(60)]
def silh(s,cols,patch,rimc,dx):
    s=s.copy();x0,y0,x1,y1=patch;o=ramp(s,cols,10,235)
    p=o[y0:y1,x0:x1];p[p[...,3]>0]=cols[0]+(255,);return rim(rim(o,rimc,dx,0),rimc,0,-1)
Q=A['quoc'].copy();Q[int(140*.25):int(140*.40),:6]=0;Q=bb(Q);qh,qw=Q.shape[:2]
QS=silh(Q,[(24,6,16),(24,6,16),(44,10,22),(68,16,26)],(int(qw*.2),int(qh*.17),int(qw*.72),int(qh*.39)),(248,152,64),1)
S=A['shana'];sh,sw=S.shape[:2];SS=silh(S,[(8,14,36),(8,14,36),(16,28,60),(28,48,88)],(int(sw*.3),int(sh*.2),int(sw*.7),int(sh*.35)),(136,216,248),-1)
GR=recol(GROU,(28,4,12),(248,96,32));KY=recol(KYO,(8,14,44),(112,200,248))
def ember(f,t,col=((248,200,96),(240,112,40)),up=26):
    for i,(x,y,s) in enumerate(EMB):
        X=int((x+math.sin(t*1.3+i)*6+t*10*s)%W);Y=int((y-t*up*s)%H);f[Y,X]=col[i%2]
        if i%4==0 and X<W-1:f[Y,X+1]=col[i%2]
def father(t,f0=False):
    q=t-FA;f=RED.copy();pan=int(14*(1-ease(q/(2*fb))))
    g=q-2*fb
    f[(np.arange(H)%2==0),:]=f[(np.arange(H)%2==0),:]
    if g>-.2:   # Groudon rises behind the mountain
        k=scale(GR,1.35);a=min(1,(g+.2)/1.6);yy=150-ease((g+.2)/3.2)*128
        pul=.5+.5*math.sin(g*2*math.pi/fb*2);kk=k.copy();m=(kk[...,0]>200);kk[m,:3]=np.array((180+68*pul,50+80*pul,24)).astype('u1');blit(f,kk,-8,yy,alpha=1)
    blit(f,VOL,0,pan//2);tile(f,HILL,60+q*2,pan)
    g>0 and blit(f,TOM,250-ease((g-fb*.5)/1.0)*62 if g>fb*.5 else 250,160-TOM.shape[0]-6+pan)
    ember(f,t);blit(f,QS,92 if g<0 else 92+ease(g/2)*42,160-QS.shape[0]+4+pan)
    if 0<=g<.14 : f=fade(f,(255,200,120),.6-g*4)
    return fade(f,(255,240,200) if q<.3 else (0,0,0),max(.9-q*3.2,0))
WAV=[]
for i,(c,l) in enumerate((((40,112,168),(120,200,224)),((24,80,140),(96,176,216)),((14,52,108),(80,152,208)),((10,32,76),(72,136,200)))):
    y=(104+i*13+3*np.abs(np.sin(np.arange(480)*math.pi/ (24+i*8)*1.0))*-1).astype(int);n=(24+i*8)*(480//(24+i*8));WAV.append(strip(y[:n],c,l,n))
def mother(t):
    q=t-FA-4*fb;f=BLU.copy();yy,xx=np.mgrid[:H,:W]
    m=((xx-60)**2+(yy-44)**2<17**2);f[m]=(232,248,248);f[((xx-54)**2+(yy-40)**2<15**2)&m]=(248,255,250)
    for i in range(2):tile(f,WAV[i],q*(8+6*i)*(1 if i%2 else -1),int(2*math.sin(t*1.5+i)))
    for i in range(14):
        Y=106+i*3;w=max(2,int(14-i*.6+3*math.sin(t*5+i)));f[Y,60-w:60+w]=(200,232,240)
    k=scale(KY,1.35);a=ease((q-.6)/3.4);X=280-a*(178)
    if q>.5: blit(f,k,X-10,92-a*46+math.sin(t*2)*3,alpha=1)
    for i in range(2,4):tile(f,WAV[i],q*(12+8*i)*(1 if i%2 else -1),int(3*math.sin(t*1.6+i*2)))
    # cliff
    cl=np.zeros((40,130,4),'u1');cy,cx=np.mgrid[:40,:130];mm=cy>=(np.maximum(0,cx-104)*1.3+2*np.sin(cx*.4)).astype(int);cl[mm]=(6,12,30,255);cl[mm&(cy<np.maximum(0,cx-104)*1.3+2*np.sin(cx*.4)+1)]=(88,152,208,255)
    blit(f,cl,0,138);ember(f,t,((200,240,248),(128,200,232)),-14)
    blit(f,TRA,-56+ease((q-1.5*fb)/1.0)*60,160-TRA.shape[0]-19);blit(f,SS,46,160-SS.shape[0]-20+2);return fade(f,(230,248,255),.9-q*3.2)
def both(t):
    q=t-FA-6*fb;l=RED.copy();r=BLU.copy()
    k=scale(GR,1.0);blit(l,k,-34,40-q*3);blit(l,VOL,-60,8);tile(l,HILL,60+q*2);ember(l,t)
    for i in range(4):tile(r,WAV[i],q*(8+6*i)*(1 if i%2 else -1),int(2*math.sin(t*1.5+i)))
    k=scale(KY,1.0);blit(r,k,142-q*2,44+math.sin(t*2)*3);
    for i in range(2,4):tile(r,WAV[i],q*(8+6*i)*(1 if i%2 else -1),int(2*math.sin(t*1.5+i)))
    ember(r,t,((200,240,248),(128,200,232)),-14)
    e=ease(q/.5);blit(l,QS,int(-90+e*104),30);blit(r,SS,int(240-e*70),44)
    yy,xx=np.mgrid[:H,:W];w=4+ease((q-fb*.6)/(fb*1.2))*22;sx=120+(80-yy)*.18
    f=np.where((xx<sx)[...,None],l,r);path=np.abs(xx-sx)<w*(.35+yy/160*.9);f[path]=(12,12,22);f[path&(np.abs(np.abs(xx-sx)-w*(.35+yy/160*.9))<1.3)]=(248,248,240)
    c=q-fb*.55
    if c>0:   # the kid, walking up between them
        fr=[1,5,1,6][int(t*6)%4];s=PL[:, fr*16:fr*16+16];s=scale(s,2);blit(f,s,120-16+ (80-120)*.18*.3,164-min(1,c/2.4)*96)
    return fade(f,(255,255,255),max(.8-q*3.2,(t-(BR-.3))/.3))
PL=idx(O+'player/overworld.png')
TOM=silh(SUP['tomas'],[(24,6,16)]*3+[(44,10,22)],(0,0,1,1),(224,104,40),1)
TRA=silh(SUP['tracey'],[(8,14,36)]*3+[(20,34,70)],(0,0,1,1),(112,184,232),-1)
def crew(f,q,who,y0=26):   # friends step in behind him, one per beat, same background
    for j,(n,cx,y,side) in enumerate(who):
        d=q-(3+j)*bt
        if d<0:continue
        s=SUP[n];e=ease(d/.2);X=cx-s.shape[1]//2+side*(1-e)*150;blit(f,s,X,y+(1-e)*20)
        if d<.05: blit(f,solid(s,(255,255,255)),X,y+(1-e)*20)
def slide(q): return ease((q-2.6*bt)/.45)
# ---- brothers
def streak(cols,seed):
    r=np.random.RandomState(seed);o=np.zeros((160,960,3),'u1');o[:]=cols[0];y=0
    while y<160:
        h=r.choice([1,1,2,2,3,5]);c=cols[r.randint(1,len(cols))]
        for _ in range(3):
            x=r.randint(960);l=r.randint(80,420);o[y:y+h,np.arange(x,x+l)%960]=c
        y+=h
    return o
STK={'T':streak([(232,152,56),(248,192,88),(248,216,136),(208,120,48),(248,176,72)],1),'K':streak([(40,56,96),(56,80,128),(80,112,160),(32,40,76),(120,152,192)],2),'H':streak([(24,136,104),(40,168,120),(96,208,152),(16,104,88),(168,232,184)],3)}
def scroll(s,o): return s[:,(np.arange(W)+int(o))%s.shape[1]].copy()
def city():
    r=np.random.RandomState(5);o=np.zeros((160,720,4),'u1');x=0
    while x<716:
        w=r.randint(16,38);h=r.randint(30,92);o[160-h:,x:x+w]=(136,64,48,255);o[160-h:160-h+2,x:x+w]=(248,232,176,255)
        for y in range(160-h+6,156,7):
            for X in range(x+4,min(x+w-4,716),6):
                if r.rand()<.6:o[y:y+3,X:X+3]=(248,216,120,255)
        x+=w+r.randint(0,5)
    return o
CITY=city()
def gear(R,n,c,l):
    N=2*R+16;y,x=np.mgrid[:N,:N]-N/2;d=np.hypot(x,y);a=np.arctan2(y,x);o=np.zeros((N,N,4),'u1');m=(d<R+(np.sin(a*n)>0)*7)&(d>R*.36);o[m]=c+(255,);o[m&((d>R-6)&(d<R-3)|(d<R*.36+3))]=l+(255,)
    for k in range(6): o[(np.hypot(x-R*.66*math.cos(k*math.pi/3),y-R*.66*math.sin(k*math.pi/3))<R*.13)]=0
    return o
GE=[gear(78,16,(28,36,68),(96,120,160)),gear(46,11,(36,48,84),(112,136,176))]
NC={'TATE':((255,236,170),(110,52,24)),'KIP':((214,230,250),(24,30,64)),'HESTON':((232,255,232),(8,60,52))}
def plate(f,name,q,side):
    e=ease(q/.22);c,o=NC[name];y=122;yy,xx=np.mgrid[:H,:W];d=(xx+ (yy-y)*.6) if side<0 else (W-xx-(yy-y)*.6)
    m=(yy>=y)&(yy<y+26)&(d<e*150);f[m]=o;m2=m&((yy<y+2)|(yy>=y+24));f[m2]=c
    s=text(name,2,c,o);x=-120+e*(134) if side<0 else W+120-e*(134)-s.shape[1];blit(f,s,x,y-5)
def person(f,s,q,x,y,side,z=0):
    e=ease(q/.24);blit(f,s,x+side*(1-e)*220-side*q*5,y+z)
def tateS(t):
    q=t-BR;f=scroll(STK['T'],q*900);tile(f,CITY,q*260,34);
    p=q/(8*bt);blit(f,FLY,-150+p*400,8+math.sin(t*5)*7)
    crew(f,q,(('natalyn',92,20,-1),('raiie',24,8,-1),('gandhar',50,62,-1)));person(f,A['tate_big'],q,84+slide(q)*22,6,1);
    r=np.random.RandomState(int(q*30))
    for _ in range(10):
        y=r.randint(H);x=r.randint(-40,W);x0,x1=max(0,x),x+r.randint(30,90);f[y:y+1,x0:max(x0,x1)]=(255,248,216)
    return fade(f,(255,255,255),.95-q*5)
HIT=[(0,.7),(1/3,.7),(2/3,.8),(1,1),(2,1),(3,.5),(4,.8),(4+1/3,.8),(4+2/3,.8),(5,1),(6,1)]
HK=[0,1/3,2/3,1,2,4,5,6,7,7.5]
def shake(q,hits,amp=5):
    b=q/bt;l=[h for h in hits if h<=b]
    if not l:return 0,0
    d=(b-l[-1])*bt;k=max(0,1-d/.16);return k,round(amp*k*(1 if len(l)%2 else -1))
def kipS(t):
    q=t-BR-8*bt;k,s=shake(q,HK);f=scroll(STK['K'],-q*500)
    n=sum(h<=q/bt for h in HK);blit(f,rot(GE[0],n*.2+q*.3,1),110,-40);blit(f,rot(GE[1],-n*.33-q*.5,1),82,62)
    p=q/(8*bt);blit(f,MET,250-q/(3.4*bt)*330+s,12+math.sin(t*4)*4)
    crew(f,q,(('mykotiff',172,4,1),('salman',212,60,1),('brian',150,68,1)));person(f,A['kip_big'],q,-6-slide(q)*26+s,8+abs(s),-1)
    if k>0:
        r=np.random.RandomState(n);cx,cy=62,88
        for _ in range(18):
            a=r.rand()*6.28;d=(1-k)*70*r.rand()+8;x=int(cx+math.cos(a)*d);y=int(cy+math.sin(a)*d);
            if 0<=x<W-2 and 0<=y<H-2:f[y:y+2,x:x+2]=(255,240,150)
        last=max(h for h in HK if h<=q/bt)
        if last in (2,6): f=fade(f,(255,255,255),max(0,k-.6)*.8)
    return fade(f,(255,255,255),.95-q*5)
def hesS(t):
    q=t-BR-16*bt;k,s=shake(q,[0,1/3,2/3,1,2,4,4+1/3,4+2/3,5,6],3);f=scroll(STK['H'],q*700)
    a=q*4.2;lx,ly=146+math.cos(a)*84,64+math.sin(a)*22
    if math.sin(a)<0: light(f,lx,ly,t,.9)
    crew(f,q,(('ariz',36,8,-1),('meggie',88,22,-1),('max',28,62,-1)));person(f,A['heston_big'],q,86+slide(q)*20+s,8+abs(s),1)
    if math.sin(a)>=0: light(f,lx,ly,t,1.1)
    return fade(f,(255,255,255),.95-q*5)
def frame0(p):
    s=idx(G+p);return bb(s[:64,:64])
MG=[scale(frame0('graphics/pokemon/steelix/mega/front.png')[:,::-1],1.7),scale(frame0('graphics/pokemon/alakazam/mega/anim_front.png'),1.5),scale(frame0('graphics/pokemon/metagross/mega/front.png'),1.6)]
MC=[(255,196,88),(140,255,190),(150,200,255)]
MB=[(212,120,40),(24,136,104),(48,72,124)]
YY,XX=np.mgrid[:H,:W]
def finale(q):   # the three brothers with the Megas from their last battles, one shared background
    f=np.zeros((H,W,3),'u1');zone=np.clip(((XX-(80-YY)*.22)/80).astype(int),0,2);ang=np.arctan2(YY-70,XX-120);ray=((ang*14/math.pi+q*.8)%2)<1
    for i in range(3):
        m=zone==i;f[m]=MB[i];f[m&ray]=np.minimum(255,np.array(MB[i])*1.28).astype('u1')
    pos=[(42,58),(120,50),(194,52)];rush=max(0,(q-4.0*bt)/(1.0*bt))
    for i in (0,2,1):
        d=q-(i*.5)*bt
        if d<=0:continue
        s=MG[i];cx,cy=pos[i];cy=cy+math.sin(q*3.2+i*2)*2.5
        r=d*260                                  # ring of light as it Mega Evolves
        if r<190:
            dd=np.hypot(XX-cx,YY-cy);m=np.abs(dd-r)<5;f[m]=MC[i]
        if d<.3: s=scale(solid(s,(255,255,255) if d<.2 else MC[i]),.4+.6*ease(d/.18))
        elif rush>0: s=scale(s,1+.3*rush**2)
        blit(f,s,cx-s.shape[1]/2,cy-s.shape[0]/2)
    r=np.random.RandomState(int(q*20))
    for _ in range(16):
        x,y=r.randint(W),r.randint(110);f[y:y+2,x:x+1]=MC[min(2,x//80)]
    e=ease((q+.1)/.25)
    for n,cx,top in (('tate_mid',46,99),('kip_mid',198,99),('heston_mid',122,92)):
        s=A[n];blit(f,s,cx-s.shape[1]//2,top+(1-e)*90)
    return fade(f,(255,255,255),1-q*4.5)
def trio(t):
    q=t-BR-24*bt;f=np.zeros((H,W,3),'u1');f[:]=(16,16,28);yy,xx=np.mgrid[:H,:W];sl=(80-yy)*.22
    if q>=3*bt: return fade(finale(q-3*bt),(255,255,255),(q-7.75*bt)/(.25*bt))
    for i,(n,K,ox) in enumerate((('tate_big','T',-28),('heston_big','H',-22),('kip_big','K',-24))):
        d=q-i*bt*.5
        if d<0:continue
        e=ease(d/.14);g=scroll(STK[K],(q*600)*(1 if i%2 else -1));off=(1-e)*170*(1 if i%2 else -1)
        blit(g,A[n],i*80+ox-(8 if i==0 else 0),14+off)
        m=(xx-sl>=i*80+(1 if i else -60))&(xx-sl<(i+1)*80-1+(60 if i==2 else 0));f[m]=g[m]
    b=q-1.55*bt
    for i in range(3):
        d=b-i*.05
        if d>0:
            k=.1+(d/(1.35*bt))**2*(1.7 if i==1 else .9);cx=[40,120,200][i];s=rot(BALLS,d*9*(1 if i%2 else -1),k);blit(f,s,cx-s.shape[1]/2,78-s.shape[0]/2)
    return fade(f,(255,255,255),(q-2.7*bt)/(.3*bt))
def mk():
    a=BALL.copy()
    for o,n in (((222,98,57),(224,48,48)),((148,65,32),(152,24,32)),((74,32,16),(80,8,24)),((131,131,189),(240,240,248)),((82,82,123),(168,168,192)),((164,139,90),(248,248,248)),((106,90,57),(168,168,184))): a[(BALL==o).all(2)]=n
    bg=a[0,0];m=(a!=bg).any(2);y,x=np.where(m);return bb(np.dstack([a,m*255]).astype('u1'))
BALLS=mk()
EMO=[('ADVENTURE',(40,176,88)),('GLUTTONY',(232,192,48)),('SADNESS',(56,104,216)),('ENVY',(144,72,200)),('ANGER',(216,48,48)),('ISOLATION',(144,148,160)),('AMBITION',(20,18,28))]
HB=rgba('as/heston_big.png')[:,::-1]
def emo(t):
    q=t-BR-32*bt;i=int(q/bt);d=q-i*bt
    f=np.zeros((H,W,3),'u1')
    if i>=7:
        k=max(0,1-d/(bt*.8))
        if k>.05: light(f,120,70,t,.4+1.2*k,1)
        return f
    n,c=EMO[i];f[:]=c;ray=np.arctan2(*(np.mgrid[:H,:W]-np.array([60,120])[:,None,None]));m=((ray*12/math.pi+q*1.5)%2)<1;f[m]=np.minimum(255,np.array(c)*1.22+(14 if i==6 else 0)).astype('u1')
    k=.55+i*.17+d*.12;s=scale(SIL[i],k);hx=s.shape[1]*.62;hy=s.shape[0]*(.13);cy=[84,78,74,72,70,68,66][i]
    blit(f,s,120-hx,cy-hy-6)
    return fade(f,(255,255,255),.35-d*5)
SIL=[rim(solid(HB,tuple(int(v*.16) for v in c) if i<6 else (4,4,8)),tuple(min(255,int(v*.9)) for v in c) if i<6 else (232,232,248),1,0) for i,(n,c) in enumerate(EMO)]
def title(t):
    k=min(4499,3641+int((t-TI)*FPS));return np.asarray(Image.open(f'v/t{k:05d}.png').convert('RGB')).copy()
def frame(t):
    fn=[drive,rear,town,father,father,mother,both,tateS,kipS,hesS,trio,emo,title][sum(t>=c for c in CUTS)]
    f=fn(t)
    if t>END-.8:f=fade(f,(0,0,0),(t-END+.8)/.8)
    return f&0xF8|(f>>5)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[3:]];c=6;S=Image.new('RGB',(c*244,(len(ts)+c-1)//c*164))
        for k,t in enumerate(ts):S.paste(Image.fromarray(frame(t)),(k%c*244,k//c*164))
        S.save(sys.argv[2])
    if sys.argv[1]=='seg':
        a,b=int(sys.argv[2]),int(sys.argv[3])
        for k in range(a,b): sys.stdout.buffer.write(frame(k/FPS).tobytes())
    if sys.argv[1]=='game':
        a,b=int(sys.argv[2]),int(sys.argv[3]);fr=[];fd=[]
        for k in range(a,b):
            FADES.clear();fr.append(frame(k*2/VB)&0xF8);fd.append(max(FADES,default=(0,False)))
        np.savez(sys.argv[4],f=np.array(fr),fd=np.array([x[0]*(1 if x[1] else -1) for x in fd]))
    if sys.argv[1]=='tints':
        for i,v in enumerate((0.,1.,.5)):
            FORCE=v;np.save(f'gm/t{i}.npy',np.array([frame(k*2/VB)&0xF8 for k in range(257)]))
