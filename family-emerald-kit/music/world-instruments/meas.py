import json,subprocess,re,wave,numpy as np,struct
from concurrent.futures import ThreadPoolExecutor as T
W='/home/user/work'; jobs=json.load(open(W+'/jobs.json'))
h=open('/home/user/game/include/constants/songs.h').read(); base=int(re.search(r'MUS_PREV_00\s+(\d+)',h).group(1))
rom=bytearray(open('/home/user/game/pokeemerald.gba','rb').read()); i=rom.find(struct.pack('<3H',0xBEEF,0x1234,0xCAFE))
kk=rom.find(struct.pack('<3H',0xBEE5,0x4321,0xFACE)); rom[kk+6:kk+8]=struct.pack('<H',8) # gPrevChn
def aw(f):
    f=np.maximum(f,1.0); f2=f*f; return (12194**2*f2*f2)/((f2+20.6**2)*np.sqrt((f2+107.7**2)*(f2+737.9**2))*(f2+12194**2))*1.26
def go(j):
    s,song,name,secs=j; d=bytearray(rom); d[i+6:i+8]=struct.pack('<H',base+s); r=f'{W}/pv/s{s}.gba'; open(r,'wb').write(d)
    o=f'{W}/pv/s{s}.wav'; subprocess.run([W+'/pv/record',r,str(int(secs+9)),o]); import os; os.remove(r)
    w=wave.open(o); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float).mean(1); R=w.getframerate(); a=a[int(7.77*R):]
    N=8192; fr=a[:len(a)//N*N].reshape(-1,N)*np.hanning(N); S=np.abs(np.fft.rfft(fr)); S[:, :2]=0; f=np.fft.rfftfreq(N,1/R)
    e=10*np.log10((S*S*aw(f)**2).sum(1)/N/N+1e-9); act=e[e>e.max()-18]
    k=14; seg=[round(float(10*np.log10(np.mean(10**(x/10)))),0) for x in np.array_split(e,k)]
    return f'{song:9}{name:10} active {10*np.log10(np.mean(10**(act/10))):5.1f}  eighths {[int(x) for x in seg]}'
with T(4) as p:
    for l in p.map(go,jobs): print(l)
