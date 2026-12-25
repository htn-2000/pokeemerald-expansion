from PIL import Image, ImageDraw
import numpy as np, os
G='/home/user/htn-2000/pokeemerald-expansion/'; I='/mnt/project-files/sprites/inbox/'; O='/mnt/project-files/sprites/out/'
os.makedirs('as',exist_ok=True)
def flood(im,thr,seed=None):
    im=im.convert('RGB'); m=im.copy(); W,H=m.size; key=(255,0,255)
    pts=[(x,y) for x in range(0,W,max(1,W//24)) for y in (0,H-1)]+[(x,y) for y in range(0,H,max(1,H//24)) for x in (0,W-1)]
    for p in pts:
        if m.getpixel(p)!=key and (seed is None or min(im.getpixel(p))>seed): ImageDraw.floodfill(m,p,key,thresh=thr)
    a=np.asarray(m); al=~((a==(255,0,255)).all(2)); return Image.fromarray(np.dstack([np.asarray(im),al*255]).astype('u1'))
def small(im,h,col=15,box=None):
    if box: im=im.crop(box)
    a=np.asarray(im).astype('f4'); al=a[...,3:]/255; pm=np.dstack([a[...,:3]*al,a[...,3:]]).clip(0,255)
    w=round(im.width*h/im.height); ch=[Image.fromarray(pm[...,k]).resize((w,h),Image.BOX) for k in range(4)]
    b=np.dstack([np.asarray(c) for c in ch]); A=b[...,3]; rgb=(b[...,:3]/np.maximum(A,1)[...,None]*255).clip(0,255).astype('u1'); on=A>128
    q=Image.fromarray(rgb[on][None]).quantize(col,method=Image.MAXCOVERAGE,kmeans=2,dither=0).convert('RGB'); rgb[on]=np.asarray(q)[0]; rgb=rgb&0xF8; rgb[~on]=0
    return Image.fromarray(np.dstack([rgb,on*255]).astype('u1'))
def bbox(im): return im.crop(im.getchannel('A').getbbox())
def keep_big(im):
    import cv2; a=np.asarray(im).copy(); n,l,s,_=cv2.connectedComponentsWithStats((a[...,3]>0).astype('u1')); k=1+s[1:,4].argmax(); a[l!=k]=0; return Image.fromarray(a)
tate=bbox(keep_big(flood(Image.open(I+'tate/art.png'),60))); kip=bbox(keep_big(flood(Image.open(I+'kip/art.png'),60)))
h=Image.open(I+'heston/concept-sheet.png').crop((0,0,520,887)); a=np.asarray(h).copy(); a[a[...,3]<200]=0; heston=bbox(keep_big(Image.fromarray(a)))
for n,im in (('tate',tate),('kip',kip),('heston',heston)):
    print(n,im.size); small(im,270,48).save(f'as/{n}_big.png'); small(im,150,40).save(f'as/{n}_mid.png')
b=Image.open(I+'player/back-frames.png'); a=np.asarray(b).copy(); a[a[...,3]<200]=0; b=flood(Image.fromarray(a),14) if a[2,2,3] else Image.fromarray(a)
f4=bbox(keep_big(b.crop((1629,0,2172,724)))); print('back',f4.size); small(f4,104,30).save('as/back.png')
q=Image.open(I+'quoc/concept-sheet.png').convert('RGB').crop((770,20,1138,1000)); q=bbox(keep_big(flood(q,70,190))); print(q.size); small(q,140,12).save('as/quoc.png')
s=Image.open(I+'shana/concept-sheet.png').convert('RGB').crop((1118,606,1270,974)); s=bbox(keep_big(flood(s,38))); print(s.size); small(s,120,12).save('as/shana.png')
W=Image.new('RGB',(1300,700),(120,160,130));x=0
for n in 'tate_big kip_big heston_big back quoc shana'.split():
    im=Image.open(f'as/{n}.png'); im=im.resize((im.width*2,im.height*2),0) if im.height<150 else im; W.paste(im,(x,0),im); x+=im.width+6
def aff(n,w,pal=None):
    im=Image.open(G+f'graphics/intro/scene_3/{n}.png').convert('RGB'); m=np.fromfile(G+f'graphics/intro/scene_3/{n}.bin','u1'); H=len(m)//w; o=Image.new('RGB',(w*8,H*8)); c=im.width//8
    for i,t in enumerate(m[:w*H]):
        X,Y=t%c*8,t//c*8
        if Y<im.height: o.paste(im.crop((X,Y,X+8,Y+8)),(i%w*8,i//w*8))
    return o
x=0
for n in ('groudon','kyogre'):
    o=aff(n,64); print(n,o.size); o.save(f'as/{n}_map.png'); W.paste(o.crop((0,0,512,400)).resize((256,200)),(x,300)); x+=260
f=Image.open(G+'graphics/fonts/latin_normal.png').convert('RGB'); print('font',f.size); W.paste(f.crop((0,0,256,400)),(560,300))

def pal(p): return [tuple(map(int,l.split())) for l in open(p).read().split('\n')[3:19]]
D=G+'data/tilesets/'; Pp=[pal(D+f'primary/general/palettes/{k:02d}.pal') for k in range(6)]+[pal(D+f'secondary/petalburg/palettes/{k:02d}.pal') for k in range(6,13)]
T=[np.asarray(Image.open(D+k+'/tiles.png')) for k in ('primary/general','secondary/petalburg')]; print([t.shape+(int(t.max()),) for t in T])
M=[np.fromfile(D+k+'/metatiles.bin','<u2').reshape(-1,8) for k in ('primary/general','secondary/petalburg')]
def tile(v):
    t=v&1023;s=T[0] if t<512 else T[1];t=t if t<512 else t-512;c=s.shape[1]//8;y,x=t//c*8,t%c*8
    k=s[y:y+8,x:x+8]
    if k.shape!=(8,8):k=np.zeros((8,8),'u1')
    if v&1024:k=k[:,::-1]
    if v&2048:k=k[::-1]
    return np.array(Pp[min(v>>12,12)],'u1')[k%16],k%16>0
m=np.fromfile(G+'data/layouts/LittlerootTown/map.bin','<u2').reshape(20,20)
bd=np.fromfile(G+'data/layouts/LittlerootTown/border.bin','<u2').reshape(2,2)
R=np.zeros((28*16,36*16,3),'u1')
for y in range(28):
  for x in range(36):
    X,Y=x-8,y-4; v=(m[Y,X] if 0<=X<20 and 0<=Y<20 else bd[y%2,x%2])&1023
    mt=M[0][v] if v<512 else M[1][v-512]
    for k in range(8):
        c,o=tile(int(mt[k]));yy,xx=y*16+k%4//2*8,x*16+k%2*8;r=R[yy:yy+8,xx:xx+8];r[o]=c[o]
Image.fromarray(R).save('as/town.png'); W.paste(Image.fromarray(R),(820,250))
W.save('chk.png')
