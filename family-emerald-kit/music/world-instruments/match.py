import sys,subprocess,numpy as np
for n in sys.argv[1:]:
    f=f'pv/{n}.mp3'; a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','s16le','-ac','1','-ar','13379','-'],capture_output=True).stdout,'<i2').astype(float)
    g=20*np.log10(3800/np.sqrt((a*a).mean())); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af',f'volume={g:.2f}dB,alimiter=limit=0.95:level=0','-b:a','160k','pv/_m.mp3']); subprocess.run(['mv','pv/_m.mp3',f])
    print(n,round(g,1),'dB',round(len(a)/13379),'s')
