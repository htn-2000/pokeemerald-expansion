import re
src=open('art1.py').read().split("tate=bbox(")[0];exec(src)
def cut(p,box=None,thr=50,seed=200,h=170):
    im=Image.open(I+p).convert('RGBA');im=im.crop(box) if box else im
    a=np.asarray(im).copy()
    if a[...,3].min()<100: a[a[...,3]<200]=0;im=Image.fromarray(a)
    else: im=flood(im,thr,seed)
    return small(bbox(keep_big(im)),h,40)
J={'salman':('salman/concept-art.png',(150,0,780,1024)),'brian':('brian/concept-art.png',(150,0,740,1024)),'gandhar':('gandhar/concept-art.png',),
'natalyn':('natalyn/cutout.png',),'max':('max/concept-art.png',(790,0,1400,1024)),'raiie':('raiie/concept-sheet.png',(490,0,868,1024),26),'mykotiff':('myko-tiff/couple.png',),
'meggie':('meggie/concept-art.png',),'ariz':('ariz/concept-art.png',),'gsandy':('gsandy/concept-art.png',(100,0,840,1448),30),
'tomas':('tomas/sheet.png',(0,60,370,760),12,-1,100),'tracey':('tracey/sheet.png',(130,0,560,690),12,-1,96)}
S=Image.new('RGB',(1500,360),(24,136,104));x=y=0
for k,v in J.items():
    im=cut(*v)
    if k=='gandhar':
        a=np.asarray(im).copy();r=a[24:50,48:76];w=(r[...,:3].min(2)>=232)&(r[...,3]>0);r[w]=0;im=Image.fromarray(a)
    im.save(f'as/{k}.png')
    if len(v)<4: small(im,92,30).save(f'as/{k}_s.png');print(k,im.size)
    if x+im.width>1500:x=0;y=180
    S.paste(im,(x,y),im);x+=im.width+4
S.save('chk2.png')

for n,im in (('tate','tate_big'),('kip','kip_big'),('heston','heston_big')): small(Image.open(f'as/{im}.png'),128,40).save(f'as/{n}_g.png')
