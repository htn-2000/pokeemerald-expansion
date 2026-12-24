"""render.py [--stems] theme... - compose, put in the scratch game, build, record. Scratch game folder: $GAME."""
import sys, os, subprocess, json, struct, wave, re, importlib.util, copy, numpy as np, mido
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); G = os.environ.get('GAME', '/root/work/emer'); O = os.environ.get('OUT', '/root/work/pv'); os.makedirs(O, exist_ok=True)
stems = '--stems' in sys.argv; names = [a for a in sys.argv[1:] if a[0] != '-']; jobs = []; slot = 0
def put(mid):
    global slot; mid.save(f'{G}/sound/songs/midi/mus_prev_{slot:02d}.mid'); slot += 1; return slot - 1
for n in names:
    sys.path.insert(0, H); sp = importlib.util.spec_from_file_location(n, f'{H}/{n}.py'); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
    S = M.S; tot = S.secs(M.BPM, S.end); lp = S.secs(M.BPM, M.LOOP); mid = mido.MidiFile(f'{H}/mus_rival_{n}.mid')
    jobs.append((put(mid), n, 'FULL', tot + (min(24, tot - lp)), S, M.BPM))
    if stems:
        for tr in mid.tracks[1:]:
            q = mido.MidiFile(type=1, ticks_per_beat=mid.ticks_per_beat); q.tracks += [mid.tracks[0], tr]; jobs.append((put(q), n, tr.name, tot, S, M.BPM))
r = subprocess.run(['make', '-j4'], cwd=G, capture_output=True, text=True)
if r.returncode: print(r.stdout[-1500:], r.stderr[-1500:]); sys.exit(1)
rom = open(G + '/pokeemerald.gba', 'rb').read(); k = rom.find(struct.pack('<3H', 0xBEEF, 0x1234, 0xCAFE)); base = int(re.search(r'MUS_PREV_00\s+(\d+)', open(G + '/include/constants/songs.h').read()).group(1))
def aw(f):
    f = np.maximum(f, 1.); q = f * f; return 12194**2 * q * q / ((q + 20.6**2) * np.sqrt((q + 107.7**2) * (q + 737.9**2)) * (q + 12194**2)) * 1.26
def go(j):
    s, n, tr, secs, S, bpm = j; d = bytearray(rom); d[k+6:k+10] = struct.pack('<2H', base + s, int(os.environ.get('CH', 8))); f = f'{O}/{n}_{tr}'; open(f + '.gba', 'wb').write(d)
    subprocess.run([O + '/record', f + '.gba', str(int(secs + 3)), f + '.wav']); os.remove(f + '.gba')
    w = wave.open(f + '.wav'); R = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float); a -= a.mean(0)
    if tr == 'FULL':
        st = np.argmax(np.abs(a).max(1) > 250); json.dump(st / R, open(f'{O}/{n}_start.json', 'w'))
    else: st = int(json.load(open(f'{O}/{n}_start.json')) * R)
    a = a[st:]; mono = a.mean(1); out = []
    for sec in S.at:
        x = mono[int(S.secs(bpm, S.at[sec]) * R):int(S.secs(bpm, S.at[sec] + S.n[sec] * S.B) * R)]; N = 4096
        if len(x) < N: continue
        F = np.abs(np.fft.rfft(x[:len(x)//N*N].reshape(-1, N) * np.hanning(N))); F[:, :2] = 0; A = aw(np.fft.rfftfreq(N, 1/R))
        e = 10 * np.log10((F * F * A * A).sum(1).mean() / N / N + 1e-3); out.append(f'{sec} {e:.0f}')
    if tr != 'FULL': os.remove(f + '.wav')
    return f'{n:10}{tr:8} ' + ' | '.join(out) + (f'  peak {np.abs(a).max():.0f} clipped {(np.abs(a) > 32700).sum()}' if tr == 'FULL' else '')
fulls = [j for j in jobs if j[2] == 'FULL']; rest = [j for j in jobs if j[2] != 'FULL']
with ThreadPoolExecutor(4) as p:
    for l in p.map(go, fulls): print(l)
    for l in p.map(go, rest): print(l)
