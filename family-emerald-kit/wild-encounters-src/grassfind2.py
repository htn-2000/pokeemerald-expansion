import json,sys; sys.path.insert(0,'..')
from grassfind import load
CFG={'DewfordTown':({0x124},0x00D,1),'FallarborTown':({0x279},0x20A,1),'EverGrandeCity':({0x001},0x00D,0)}
TOWNS=['OldaleTown','PetalburgCity','RustboroCity','DewfordTown','SlateportCity','VerdanturfTown','FallarborTown','LavaridgeTown','FortreeCity','LilycoveCity','MossdeepCity','SootopolisCity','EverGrandeCity']
def find(m,maxw=6,maxh=4):
    ground,tall,pad=CFG.get(m,({0x001},0x00D,1))
    mj,L,g,w,h=load(m); bad=set()
    for k in ('object_events','warp_events','coord_events','bg_events'):
        for o in mj.get(k) or []:
            p=pad if k!='warp_events' else 1
            for dx in range(-p,p+1):
                for dy in range(-p,p+1): bad.add((o['x']+dx,o['y']+dy))
    ok=lambda x,y:2<=x<w-2 and 2<=y<h-2 and (g[y][x]&0x3FF) in ground and not (g[y][x]>>10)&3 and (x,y) not in bad
    res=None
    for y in range(h):
        for x in range(w):
            for hh in range(maxh,0,-1):
                for ww in range(maxw,2,-1):
                    if x+ww<=w and y+hh<=h and all(ok(x+i,y+j) for i in range(ww) for j in range(hh)):
                        if not res or ww*hh>res[2]*res[3]: res=(x,y,ww,hh)
    return res,tall
if __name__=='__main__':
    out={}
    for m in TOWNS:
        r,t=find(m); out[m]=(r,t); print(m,r,hex(t))
        mj,L,g,w,h=load(m); x,y,ww,hh=r
        for yy in range(max(0,y-3),min(h,y+hh+3)):
            print('  '+''.join(('G' if x<=xx<x+ww and y<=yy<y+hh else ('#' if (g[yy][xx]>>10)&3 else '.')) for xx in range(max(0,x-8),min(w,x+ww+8))))
    json.dump(out,open('../grassrects.json','w'))
