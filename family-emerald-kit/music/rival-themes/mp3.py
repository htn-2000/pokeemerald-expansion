"""mp3.py theme... - turn the recordings into previews and print where each section starts."""
import sys, json, subprocess, importlib.util, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); O = os.environ.get('OUT', '/root/work/pv'); P = os.path.dirname(H) + '/previews/originals'
for n in sys.argv[1:]:
    sp = importlib.util.spec_from_file_location(n, f'{H}/{n}.py'); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M); S = M.S
    st = json.load(open(f'{O}/{n}_start.json')); tot = S.secs(M.BPM, S.end); L = tot + 18
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(max(0, st - .05)),'-i',f'{O}/{n}_FULL.wav','-af',f'volume=4dB,alimiter=limit=0.95:level=0,afade=t=out:st={L-6}:d=6','-t',str(L),'-b:a','160k',f'{P}/rival_{n}.mp3'], check=True)
    f = lambda x: f'{int(x)//60}:{int(x)%60:02d}'
    print(n, 'loop at', f(tot), {k: f(S.secs(M.BPM, v)) for k, v in S.at.items()})
