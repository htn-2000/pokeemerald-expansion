import numpy as np,sys
I=np.load('gm/I.npy');N=len(I)
PW=(np.random.RandomState(3).randint(1,2**62,64,dtype='i8')|1).reshape(8,8)
def hashes(f): # hash of every 8x8 window
    s=np.lib.stride_tricks.sliding_window_view(f,(8,8));return None
h1=np.random.RandomState(1).randint(1,2**31,8,dtype='i8')|1;h2=np.random.RandomState(2).randint(1,2**31,8,dtype='i8')|1
def H(f):
    a=sum(f[:,i:232+i+1].astype('i8')*h1[i] for i in range(8));a=(a^(a>>17))&0xFFFFFFFF
    return sum(a[i:152+i+1]*h2[i] for i in range(8))
def blocks(f): return f.reshape(20,8,30,8).transpose(0,2,1,3).reshape(600,64)
def encode(a,b,first=True):
    out=[];ph=H(I[a-1]) if a else None
    for n in range(a,b):
        cur=I[n];h=H(cur);bh=h[::8,::8].ravel();cb=blocks(cur);ops=[];intra=[]
        skip=(cb==blocks(I[n-2])).all(1) if n>=2 else np.zeros(600,bool)
        mv=[None]*600
        if n>=1:
            p=I[n-1];flat=ph.ravel();o=np.argsort(flat,kind='stable');sf=flat[o]
            l=np.searchsorted(sf,bh,'left');r=np.searchsorted(sf,bh,'right');last=(0,0)
            for k in range(600):
                if skip[k] or l[k]==r[k]:continue
                by,bx=k//30*8,k%30*8
                def at(m):
                    y,x=by+m[1],bx+m[0];return 0<=y<=152 and 0<=x<=232 and ph[y,x]==bh[k]
                m=None
                for q in ((0,0),last):
                    if at(q):m=q;break
                if m is None:
                    c=o[l[k]:min(r[k],l[k]+4000)];yy,xx=c//233-by,c%233-bx;j=(np.abs(yy)*3+np.abs(xx)).argmin();
                    ok=(np.abs(xx)<128)&(np.abs(yy)<128)
                    if not ok.any():continue
                    m=(int(xx[j]),int(yy[j]))
                    if abs(m[0])>127 or abs(m[1])>127:continue
                y,x=by+m[1],bx+m[0]
                if (p[y:y+8,x:x+8]!=cur[by:by+8,bx:bx+8]).any():continue
                mv[k]=m;last=m
        k=0;lm=None;by=bytearray()
        while k<600:
            j=k
            if skip[k]:
                while j<600 and skip[j] and j-k<64:j+=1
                by.append(j-k-1)
            elif mv[k] is not None:
                m=mv[k]
                while j<600 and not skip[j] and mv[j]==m and j-k<64:j+=1
                if m==lm:by.append(64|(j-k-1))
                else:by+=bytes([128|(j-k-1),m[0]&255,m[1]&255]);lm=m
            else:
                while j<600 and not skip[j] and mv[j] is None and j-k<64:j+=1
                by.append(192|(j-k-1));intra+=list(range(k,j))
            k=j
        out.append((bytes(by),cb[intra].tobytes(),int(skip.sum()),len(intra)));ph=h
    return out
if __name__=='__main__':
    import pickle;a,b=int(sys.argv[1]),int(sys.argv[2]);pickle.dump(encode(a,b),open(f'gm/e{a}.pkl','wb'))
