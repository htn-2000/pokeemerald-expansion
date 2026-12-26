import re,struct,subprocess,wave,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor as T
G='/home/user/htn-2000/pokeemerald-expansion/'; W='/home/user/work/pv'
ids=dict(re.findall(r'#define (MUS_\w+)\s+(\d+)',open(G+'include/constants/songs.h').read())); rom=open(G+'pokeemerald.gba','rb').read(); i=rom.find(struct.pack('<3H',0xBEEF,0x1234,0xCAFE))
def aw(f):
    f=np.maximum(f,1.0); f2=f*f; return (12194**2*f2*f2)/((f2+20.6**2)*np.sqrt((f2+107.7**2)*(f2+737.9**2))*(f2+12194**2))*1.26
def go(n):
    d=bytearray(rom); d[i+6:i+8]=struct.pack('<H',int(ids[n])); b=f'{W}/ref_{n}'; open(b+'.gba','wb').write(d); subprocess.run([W+'/record',b+'.gba','60',b+'.wav'],check=True,capture_output=True)
    w=wave.open(b+'.wav');R=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)[int(8.2*R):];a-=a.mean(0);x=a.mean(1);N=8192;fr=x[:len(x)//N*N].reshape(-1,N)*np.hanning(N);S=np.abs(np.fft.rfft(fr));S[:,:2]=0;f=np.fft.rfftfreq(N,1/R)
    e=10*np.log10((S*S*aw(f)**2).sum(1)/N/N+1e-9);act=e[e>e.max()-18];return f'{n:28} peak {int(np.abs(a).max())} active {10*np.log10(np.mean(10**(act/10))):.1f}'
with T(4) as p:
    for l in p.map(go,sys.argv[1:]): print(l)
