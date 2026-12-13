import world as W,sys,collections
import audit_seeds
def show(n,t,x0=0,x1=None,y0=0,y1=None):
    pos=audit_seeds.reach(t); m=W.MAPS[n]; p=pos.get(n,set())
    tr={(o['x'],o['y']) for o in m.objs}
    for y in range(y0,y1 or m.h):
        print('%3d'%y,''.join(('T' if (x,y) in tr else '+' if (x,y) in p else '#' if m.col(x,y) else str(m.el(x,y)%16 if m.el(x,y)<10 else 'f')) for x in range(x0,x1 or m.w)))
if __name__=='__main__':
    a=sys.argv; show(a[1],int(a[2]),*[int(v) for v in a[3:]])
