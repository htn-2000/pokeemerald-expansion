import numpy as np
c=np.load('gm/c.npy');N=len(c);I=np.zeros((N,160,240),'u1');P={}  # frame->palette
def rgb(v): return np.stack([v&31,v>>5&31,v>>10&31],-1).astype(int)
def quant(vals,cnt,m=256):
    o=np.argsort(-cnt);keep=vals[o[:m]];
    if len(vals)<=m:return keep
    # merge rare colours
    return keep
B=[257,429,514,1048,1144,1240,1336,1432,1528]
# drive: material id = colours at three tints
pk=lambda a:(a[...,0].astype('i8')>>3)|(a[...,1].astype('i8')>>3<<5)|(a[...,2].astype('i8')>>3<<10)
k=pk(np.load('gm/t0.npy'))|pk(np.load('gm/t1.npy'))<<15|pk(np.load('gm/t2.npy'))<<30
u,inv,cn=np.unique(k,return_inverse=True,return_counts=True);inv=inv.reshape(k.shape);print('materials',len(u))
o=np.argsort(-cn);top=o[:256];feat=lambda q:np.concatenate([rgb(q&32767),rgb(q>>15&32767),rgb(q>>30)],-1)
mp=np.zeros(len(u),int);Ft=feat(u[top])
mp=np.array([np.abs(Ft-x).sum(1).argmin() for x in feat(u)]);mp[top]=np.arange(len(top))
I[:257]=mp[inv]
step=[round(max(0,min(1,(i*2/59.7275)/(514/59.7275)*1.15-.1))*24) for i in range(257)]
err=0
for s in sorted(set(step)):
    fr=[i for i in range(257) if step[i]==s];ii=I[fr].ravel();cc=c[fr].ravel();pal=np.zeros(256,'u2')
    pr=ii.astype('i8')*32768+cc;uu,n=np.unique(pr,return_counts=True)
    for z in np.argsort(n):pal[uu[z]//32768]=uu[z]%32768
    err+=(pal[ii]!=cc).sum();P[fr[0]]=pal
print('drive wrong px frac',err/I[:257].size)
for a,b in zip(B,B[1:]):
    u,inv,cn=np.unique(c[a:b],return_inverse=True,return_counts=True);keep=quant(u,cn);kk=rgb(keep);w=np.array([2,4,1])
    mp=np.array([((kk-x)**2*w).sum(1).argmin() for x in rgb(u)]);I[a:b]=mp[inv].reshape(b-a,160,240);pal=np.zeros(256,'u2');pal[:len(keep)]=keep;P[a]=pal
    print(a,len(u),'changed',cn[~np.isin(u,keep)].sum()/cn.sum())
np.save('gm/I.npy',I);np.savez('gm/P.npz',k=sorted(P),p=np.array([P[x] for x in sorted(P)]))
