import g,sys,struct,re,os,json
# dump GetBattleBGM for every trainer, for each player character
names={}
for l in open(g.REPO+'/include/constants/songs.h'):
    m=re.match(r'#define (MUS_\w+)\s+(\d+)',l)
    if m: names.setdefault(int(m[2]),m[1])
tr={}
for l in open(g.REPO+'/include/constants/opponents.h'):
    m=re.match(r'#define (TRAINER_\w+)\s+(\d+)\s*$',l)
    if m and int(m[2])<863: tr.setdefault(int(m[2]),m[1])
G=g.G(state=g.PT+'/base.ss',quiet=True); sb2=G.r32(g.sym('gSaveBlock2Ptr')); out={}
for c in ([0,1,2] if 'brothers' in open(g.REPO+'/data/specials.inc').read() or os.path.exists(g.REPO+'/src/brothers.c') else [0]):
    if c or os.path.exists(g.REPO+'/src/brothers.c'): G.w(sb2+0x90,[c])
    G.hook(12); G.k('',120); b=b''.join(G.r(g.sym('gTestBgm')+k,min(256,1726-k)) for k in range(0,1726,256)); d=struct.unpack('<863H',b)
    by={}
    for i in range(863): by.setdefault(names.get(d[i],d[i]),[]).append(tr.get(i,i))
    out[c]=by; print('==',['HESTON','TATE','KIP'][c])
    for s,t in sorted(by.items(),key=lambda x:-len(x[1])): print(' ',s,len(t),' '.join(str(x).replace('TRAINER_','') for x in t[:14]))
json.dump(out,open(g.PT+'/bgm.json','w'))
