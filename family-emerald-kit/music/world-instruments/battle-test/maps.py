import g,sys,os,re,json
C={int(m[2]):m[1] for m in re.finditer(r'#define (MUS_\w+)\s+(\d+)',open(g.REPO+'/include/constants/songs.h').read())}
G=g.G(state=g.PT+'/base.ss',quiet=True); c=os.environ.get('CHAR')
if c: G.w(G.r32(g.sym('gSaveBlock2Ptr'))+0x90,[int(c)])
import io,contextlib
for m in sys.argv[1:]:
    G.cmd('load '+g.PT+'/base.ss'); G.k('',2)
    if c: G.w(G.r32(g.sym('gSaveBlock2Ptr'))+0x90,[int(c)])
    j=json.load(open(g.REPO+'/data/maps/'+m+'/map.json')); w=j['warp_events'][0] if j['warp_events'] else dict(x=8,y=8)
    with contextlib.redirect_stdout(io.StringIO()): G.warp(j['id'],w['x'],w['y'])
    G.k('',90); l=G.r32(g.sym('gTestLoops')); G.k('',600)
    print('char',c or 0,m,G.pos()[:2],'plays',C.get(G.r16(g.sym('sCurrentMapMusic'))),'lag',600-(G.r32(g.sym('gTestLoops'))-l),flush=True)
