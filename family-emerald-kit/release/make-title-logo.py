import sys
from PIL import Image, ImageDraw, ImageFont
src, out, capH, thr = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
im = Image.open(src); pal = im.getpalette(); p = im.load(); W,H = im.size
new = Image.new('P', (W,H), 0); new.putpalette(pal); q = new.load()
SH=8
for y in range(3,24):
    for x in range(W):
        if (y<=18 or x<19 or x>=89) and p[x,y] and y+SH<H: q[x,y+SH]=p[x,y]
for x in range(19,89):
    if q[x,26] and q[x,27]==0: q[x,27]=4
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf', 200)
big = Image.new('L',(1600,300),0); d=ImageDraw.Draw(big); x=20
for c in 'FAMILY':
    d.text((x,20),c,font=font,fill=255); x+= d.textlength(c,font=font)+18
big=big.crop(big.getbbox()); bw,bh=big.size
tw=round(bw*capH/bh); sm=big.resize((tw,capH),Image.LANCZOS); m=sm.load()
fill={(x,y) for x in range(tw) for y in range(capH) if m[x,y]>=thr}
ox=(W-tw)//2-4; oy=1
for (x,y) in fill:
    for dx in (-1,0,1):
        for dy in (-1,0,1,2):
            X,Y=ox+x+dx,oy+y+dy
            if (x+dx,y+dy) not in fill and 0<=X<W and 0<=Y<H and q[X,Y]==0: q[X,Y]=4 if dy<2 else 7
for (x,y) in fill: q[ox+x,oy+y]=0xf
new.save(out); new.convert('RGBA').resize((W*4,H*4),0).save(out+'.preview.png')
