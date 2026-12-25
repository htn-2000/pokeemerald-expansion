import pickle,numpy as np,lz4.block
# movie.bin: u32 offset of the LZ4 part, then the pictures (flags, palette, u16 count of new blocks, commands), then the LZ4 chunks
E=sum((pickle.load(open(f'gm/e{382*s}.pkl','rb')) for s in range(4)),[]);fd=np.load('gm/fd.npy');Pz=np.load('gm/P.npz');P=dict(zip(Pz['k'].tolist(),Pz['p']))
CH=1024
o=bytearray();raw=b''.join(e[1] for e in E)
for n,(ops,intra,_,nb) in enumerate(E):
    v=int(fd[n]);o.append((n in P)|(2 if v>0 else 0)|(abs(v)<<3))
    if n in P:o+=P[n].astype('<u2').tobytes()
    o+=nb.to_bytes(2,'little')+ops
z=bytearray()
for a in range(0,len(raw),CH):
    c=lz4.block.compress(raw[a:a+CH],mode='high_compression',compression=12,store_size=False,dict=raw[max(0,a-65535):a]);z+=len(c).to_bytes(2,'little')+c
while len(o)%4:o.append(0)
d=(4+len(o)).to_bytes(4,'little')+o+z+b'\0\0'
open('movie.bin','wb').write(d);print(len(d)/2**20,len(o),len(z),len(raw)%CH)
