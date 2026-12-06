import json,struct,sys
lays={l['id']:l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
def load(m):
    mj=json.load(open(f'data/maps/{m}/map.json')); L=lays[mj['layout']]
    b=open(L['blockdata_filepath'],'rb').read(); w,h=L['width'],L['height']
    g=[[struct.unpack_from('<H',b,2*(y*w+x))[0] for x in range(w)] for y in range(h)]
    return mj,L,g,w,h
def best(m,maxw=6,maxh=4):
    mj,L,g,w,h=load(m)
    bad=set()
    for k in ('object_events','warp_events','coord_events','bg_events'):
        for o in mj.get(k) or []:
            for dx in (-1,0,1):
                for dy in (-1,0,1): bad.add((o['x']+dx,o['y']+dy))
    ok=lambda x,y: (g[y][x]&0x3FF)==1 and not (g[y][x]>>10)&3 and (x,y) not in bad
    res=None
    for y in range(h):
        for x in range(w):
            for hh in range(maxh,1,-1):
                for ww in range(maxw,1,-1):
                    if x+ww>w or y+hh>h: continue
                    if all(ok(x+i,y+j) for i in range(ww) for j in range(hh)):
                        if not res or ww*hh>res[2]*res[3]: res=(x,y,ww,hh)
    return res
if __name__=='__main__':
    for m in sys.argv[1:]:
        r=best(m); mj,L,g,w,h=load(m)
        print(m,r, sum((v&0x3FF)==1 for row in g for v in row),'plain grass tiles')
