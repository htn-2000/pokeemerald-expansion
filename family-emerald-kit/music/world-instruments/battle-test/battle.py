import g,sys,struct,os
# battle.py SCENE SLOT CHN SECONDS TAG [low] [mega] [real]
scene,slot,chn,secs,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; opt=sys.argv[6:]
G=g.G(state=g.PT+'/'+os.environ.get('BASE','base')+'.ss',quiet=True)
import re
base=0
P=g.sym('gParties')
G.w(g.sym('gSoundInfo')+6,[chn])
# replace the two base mons by the audio team: empty party count then give
G.w(G.r32(g.sym('gPlayerPartyCountPtr')),[0])
for i in range(6*100//16+1): G.w(P+i*16,[0]*16)

if 'CHAR' in os.environ: G.w(G.r32(g.sym('gSaveBlock2Ptr'))+0x90,[int(os.environ['CHAR'])])
G.script('Test_Audio'); G.k('',60); G.settle(600,'B'); G.item('ITEM_MEGA_RING')
G.w(g.sym('gTestReal'),[1 if 'real' in opt else 0 if 'ko' in opt else 2])
G.w(g.sym('gTestSong'),struct.pack('<H',slot if slot>=0 else 0))
mx=[G.r16(P+i*100+0x58) for i in range(4)]
if 'low' in opt:
    for i in range(4): G.w(P+i*100+0x56,struct.pack('<H',max(1,mx[i]//6)))
G.cmd('stat %d %d'%(g.sym('gSoundInfo'),g.sym('gMPlayTrack_BGM')))
if 'wav' in opt: G.cmd('wav %s/%s.wav'%(g.PT,tag))
G.script('Test_Btl'+scene)
f=0; moves=0
while not G.inbattle() and f<900: G.k('A',10,10); f+=10
assert G.inbattle(),G.log[-5:]
l0=G.r32(g.sym('gTestLoops')); d0=G.r32(g.sym('gTestDropTrack')); G.cmd('stat %d %d'%(g.sym('gSoundInfo'),g.sym('gMPlayTrack_BGM')))
for k in (0,4,8): G.w(g.sym('gPrevLines')+k,[0]*4)
f=0; shots=0; big=[]
while f<secs*60 and G.inbattle():
    n=len(G.log); a=G.r32(g.sym('gTestLoops')); G.k('A',20,10); f+=20
    b=G.r32(g.sym('gTestLoops')); big.append(20-(b-a))
    new=' '.join(G.log[n:])
    if 'idle' in opt and 'What will' in new: opt.append('stop')
    if 'stop' in opt: G.k('',300); f+=300; continue
    if 'What will' in new:
        G.k('',24); G.k('A',2); G.k('',24); f+=50
        for bt in (0,2): G.w(g.sym('gMoveSelectionCursor')+bt,[moves%4])
        moves+=1
        if 'mega' in opt: G.k('START',2); G.k('',8); f+=10
        if shots<2 and 'shot' in opt: G.shot(tag+str(shots)); shots+=1
        G.k('A',2); G.k('',10); f+=12
    elif 'Choose a' in new: G.k('B',30,10); G.k('RIGHT',3); G.k('',10); G.k('A',3); G.k('',30); G.k('A',3); f+=80
if 'shot' in opt: G.shot(tag+'_end')
st=G.cmd('statp')[0].split(); fr=int(st[1]); loops=G.r32(g.sym('gTestLoops'))-l0; drops=G.r32(g.sym('gTestDropTrack'))-d0
L=struct.unpack('<3I',G.r(g.sym('gPrevLines'),12))
if 'wav' in opt: G.cmd('wavend')
bgm=g.sym('gMPlayTrack_BGM'); trk=struct.unpack('<64I',G.r(g.sym('gTestDropTrack')+4,256)); dt=[t for t in trk if t]
o=[int(x) for x in st[9:22]]; tot=sum(o)
print(f"{tag:20} song {G.r16(g.sym('sCurrentMapMusic')) if 'sCurrentMapMusic' in g._syms else ''} n{G.r8(g.sym('gSoundInfo')+6)} turns {moves:2} {fr/60:4.0f}s lag {100*(fr-loops)/fr:4.1f}% worst-third-sec {max(big)}/20 sound {L[1]/L[0]/2.28:4.1f}/{L[2]/2.28:4.1f}% cut(music {st[5]} fx {st[7]}) refused {drops} fxOnChip {100*int(st[3])/fr:3.0f}% full {100*o[G.r8(g.sym('gSoundInfo')+6)]/tot:3.0f}%",flush=True)
print('   ',[t for t in G.log if ' used ' in t or 'Mega' in t][:14] if 'log' in opt else '')
