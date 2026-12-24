#!/bin/bash
# rec.sh SONGNUM SECS NAME : record a song from the scratch ROM, trimmed to its start
cd /home/user/work
python3 patch.py $1 ${CH:-5} pv/$1.gba
pv/record pv/$1.gba $2 pv/$3.wav
python3 - $3 <<'P'
import sys,wave,numpy as np
n=sys.argv[1]; w=wave.open(f'pv/{n}.wav'); r=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)
a-=a.mean(0); m=np.abs(a).max(1); s=np.argmax(m>300)/r; print(n,'start',round(s,2),'peak',m.max(),'len',len(a)/r)
rm=[int(np.sqrt((a[int((s+t)*r):int((s+t+5)*r)]**2).mean())) for t in range(0,int(len(a)/r-s-5),5)]
print('rms/5s',rm); print('clipped',(m>32000).sum())
P
