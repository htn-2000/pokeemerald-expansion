"""anvil.py OUT.wav - a synthesized anvil strike for Kip's Steel team (no recording used): stretched metal-bar partials + a hammer click"""
import sys,struct,numpy as np
R=13379; t=np.arange(int(.62*R))/R; rng=np.random.default_rng(5); x=0
for f,a,d in ((1180,.8,5),(1893,.7,6),(2410,1,7),(3127,.75,9),(3870,.6,12),(4620,.5,16),(5510,.4,22),(590,.35,9)): x=x+a*np.sin(2*np.pi*f*t+rng.uniform(0,6))*np.exp(-d*t)
x=x+1.8*rng.standard_normal(len(t))*np.exp(-t*260); x[:4]*=np.linspace(0,1,4); x=np.tanh(x/np.abs(x).max()*1.7); x*=np.minimum(1,(len(x)-np.arange(len(x)))/800); x=x/np.abs(x).max()*.97
d=(x*32767).astype("<i2").tobytes(); s=struct.pack("<9I",0,0,10**9//R,60,0,0,0,0,0)
b=b"WAVEfmt "+struct.pack("<IHHIIHH",16,1,1,R,2*R,2,16)+b"data"+struct.pack("<I",len(d))+d+b"smpl"+struct.pack("<I",len(s))+s
open(sys.argv[1],"wb").write(b"RIFF"+struct.pack("<I",len(b))+b)
