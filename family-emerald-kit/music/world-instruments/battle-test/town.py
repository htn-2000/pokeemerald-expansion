import g,sys
m,x,y,chn=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
G=g.G(state=g.PT+'/base.ss',quiet=True); G.w(g.sym('gSoundInfo')+6,[chn]); G.warp(m,x,y)
G.cmd('stat %d %d'%(g.sym('gSoundInfo'),g.sym('gMPlayTrack_BGM'))); l=G.r32(g.sym('gTestLoops')); d=G.r32(g.sym('gTestDropTrack'))
for k in (4,0,8): G.w(g.sym('gPrevLines')+k,[0]*4)
for i in range(20): [G.k(k,40) for k in ('B+LEFT','B+RIGHT')]
import struct; L=struct.unpack('<3I',G.r(g.sym('gPrevLines'),12)); n=1600
print(m,'n',chn,'song',G.r16(g.sym('sCurrentMapMusic')) if 'sCurrentMapMusic' in g._syms else '','lag %d/%d'%(n-(G.r32(g.sym('gTestLoops'))-l),n),'sound %.1f/%.1f%%'%(L[1]/L[0]/2.28,L[2]/2.28),'refused',G.r32(g.sym('gTestDropTrack'))-d)
