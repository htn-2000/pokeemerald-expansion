"""rig.py song[:stems] ... : put songs (and solo stems) in spare FRLG song slots of the scratch game, build, record. """
import sys,json,re,subprocess,copy,os,glob,struct,wave
import numpy as np
from concurrent.futures import ThreadPoolExecutor as T
G='/home/user/htn-2000/pokeemerald-expansion'; V='/home/user/work/vanilla-themes'; W='/home/user/work/pv'; os.chdir(G)
ids=dict(re.findall(r'#define (MUS_RG_\w+)\s+(\d+)',open('include/constants/songs.h').read()))
tbl=open('sound/song_table.inc').read()
slots=[k for k in ids if f'song {k.lower()}, MUSIC_PLAYER_BGM' in tbl and os.path.exists(f'sound/songs/midi/{k.lower()}.mid')]
jobs=[]
for a in sys.argv[1:]:
    n,_,st=a.partition(':'); p=json.load(open(f'{V}/build/{n}.json')); secs=p['end_beat']*60/p['tempo_bpm']
    for t in [None]+([x for x in p['tracks'] if not os.environ.get('STEMS') or x['name'] in os.environ['STEMS'].split(',')] if st else []):
        q=copy.deepcopy(p)
        if t: q['tracks']=[t]
        f=f'{V}/build/_s.json'; json.dump(q,open(f,'w')); k=slots[len(jobs)]
        subprocess.run(['python3','/home/user/work/midi_tool.py','arrange',f,f'sound/songs/midi/{k.lower()}.mid'],check=True,stdout=subprocess.DEVNULL)
        jobs.append((n,t['name'] if t else 'FULL',int(ids[k]),secs,k.lower(),p.get('voicegroup','custom_brothers')))
c=open('sound/songs/midi/midi.cfg').read().split('\n'); used={j[4]:j[5] for j in jobs}
c=[l for l in c if l.split('.mid')[0] not in used]+[f'{k}.mid: -E -R50 -G_{used[k]} -V100 -P1' for k in sorted(used)]
open('sound/songs/midi/midi.cfg','w').write('\n'.join(l for l in c if l)+'\n')
for k in used:
    for f in glob.glob(f'sound/songs/midi/{k}.s'): os.remove(f)
r=subprocess.run(['make','-j4'],capture_output=True,text=True); 
if r.returncode: print((r.stdout+r.stderr)[-2500:]); sys.exit(1)
rom=open('pokeemerald.gba','rb').read(); i=rom.find(struct.pack('<3H',0xBEEF,0x1234,0xCAFE)); assert i>0
def aw(f):
    f=np.maximum(f,1.0); f2=f*f; return (12194**2*f2*f2)/((f2+20.6**2)*np.sqrt((f2+107.7**2)*(f2+737.9**2))*(f2+12194**2))*1.26
def go(j):
    n,t,song,secs,k,_=j; d=bytearray(rom); d[i+6:i+8]=struct.pack('<H',song); b=f'{W}/{n}_{t}'; open(b+'.gba','wb').write(d)
    L=secs*(1 if t!='FULL' else 1.3)+12; subprocess.run([W+'/record',b+'.gba',str(int(L)),b+'.wav'],check=True,capture_output=True); os.remove(b+'.gba')
    w=wave.open(b+'.wav'); R=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float); a-=a.mean(0)
    m=np.abs(a).max(1); s=int(7*R)+int(np.argmax(m[int(7*R):]>300)); x=a[s:].mean(1); N=8192; fr=x[:min(len(x),int(secs*R))//N*N].reshape(-1,N)*np.hanning(N); S=np.abs(np.fft.rfft(fr)); S[:,:2]=0; f=np.fft.rfftfreq(N,1/R)
    e=10*np.log10((S*S*aw(f)**2).sum(1)/N/N+1e-9); act=e[e>e.max()-18]; seg=[int(round(float(10*np.log10(np.mean(10**(q/10)))))) for q in np.array_split(e,14)]
    return f'{n:11}{t:6} start {s/R:4.1f} peak {int(m.max()):6} active {10*np.log10(np.mean(10**(act/10))):5.1f}  {seg}'
with T(4) as p:
    for l in p.map(go,jobs): print(l,flush=True)
