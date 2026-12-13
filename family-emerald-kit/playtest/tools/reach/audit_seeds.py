import world as W,os
def w0(n,i=0):
    w=W.MAPS[n].warps[i]; return (n,w['x'],w['y'])
W.LINKS+= [(1,)+w0('DewfordTown'),(2,)+w0('SlateportCity'),(3,)+w0('MtChimney_CableCarStation'),(3,)+w0('Route112_CableCarStation')]
if os.path.exists('gates.py'): exec(open('gates.py').read())
_c={}
def reach(t):
    if t not in _c: _c[t]=W.run(t,('LittlerootTown',10,9))
    return _c[t]
