import wave,numpy as np,json,sys
W=int(__import__("os").environ.get("W",100))
for n in sys.argv[1:]:
    p=json.load(open(f'vanilla-themes/build/{n}.json')); w=wave.open(f'pv/{n}_FULL.wav');R=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float).mean(1);a-=a.mean()
    b=60/p['tempo_bpm']; L=(p['end_beat']-p['loop_start_beat'])*b; t0=7.75+p['loop_start_beat']*b
    x=a[int(7.8*R):int((7.8+p['end_beat']*b*1.25)*R)]; k=int(.5*R); r=np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1))
    e=lambda s:np.array([np.sqrt((a[int((s+i*.1)*R):int((s+i*.1+.1)*R)]**2).mean()) for i in range(W)])
    best=max((np.corrcoef(e(t0+2),e(t0+2+L+d))[0,1],d) for d in np.arange(-.6,.65,.05))
    print(n,'loop %.2f @%.2f'%best,'quietest',int(r.min()),'at',round(r.argmin()*.5,1),'median',int(np.median(r)))
