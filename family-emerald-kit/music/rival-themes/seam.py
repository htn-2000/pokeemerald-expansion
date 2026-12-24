"""seam.py theme... - after the loop, does the music repeat the first pass? Finds the best time offset and compares."""
import json,wave,numpy as np,importlib.util,sys,os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); O=os.environ.get('OUT','/root/work/pv')
for n in sys.argv[1:]:
    sp=importlib.util.spec_from_file_location(n,f'{H}/{n}.py'); M=importlib.util.module_from_spec(sp); sp.loader.exec_module(M); S=M.S; k=60/59.7275
    w=wave.open(f'{O}/{n}_FULL.wav'); R=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float).mean(1); st=json.load(open(f'{O}/{n}_start.json'))
    p=st+S.secs(M.BPM,M.LOOP)*k; q=st+S.secs(M.BPM,S.end)*k; f=lambda t,L=14:np.log(np.abs(np.fft.rfft(a[int(t*R):int(t*R)+int(L*R)//2048*2048].reshape(-1,2048)*np.hanning(2048)))+50).ravel()
    r=f(p); best=max((float(np.corrcoef(r,f(q+d))[0,1]),d) for d in np.arange(-.8,.8,.01)); print('  ',n,'repeat matches',round(best[0],3),'at offset',round(best[1],2),'s')
