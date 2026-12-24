"""orch_samples.py VSCO_FOLDER VCSL_FOLDER OUT_FOLDER - orchestral samples for the custom_orch set.
All recordings are Versilian Studios' VSCO 2 Community Edition (github.com/sgossner/VSCO-2-CE) and the Versilian Community
Sample Library (github.com/sgossner/VCSL), both CC0. Each is tuned exactly to its note, evened out, cut short and looped
(crossfaded), at the GBA mixer's own 13379 Hz and stored as 8-bit in the game."""
import sys, struct, subprocess, numpy as np
R = 13379; OS = 4; HI = R * OS
VS, VC, OUT = sys.argv[1:4]
SEMI = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def midi(n): return 12 * (int(n[-1]) + 1) + SEMI[n[0]] + n.count("#")
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def lp(x, fc, sr=HI, n=191):
    t = np.arange(n) - n // 2; h = np.sinc(2 * fc / sr * t) * np.hamming(n); return np.convolve(x, h / h.sum(), "same")
def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-t", "5", "-ac", "1", "-ar", str(HI), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, "<f4").astype(float)
def f0(x, guess):
    """fundamental within +-70 cents of guess: strongest summed harmonics in a long zero-padded spectrum"""
    n = min(len(x), HI * 2); w = x[:n] * np.hanning(n); N = 1 << 19; S = np.abs(np.fft.rfft(w, N)); fr = HI / N
    c = np.arange(-70, 70.5, 1); H = [h for h in range(1, 9) if h * guess < 5500]
    s = [sum(np.log(S[int(h * guess * 2 ** (k / 1200) / fr + .5)] + 1e-3 * S.max()) for h in H) for k in c]
    return guess * 2 ** (c[int(np.argmax(s))] / 1200), max(s) / len(H)
def env(x, ms):
    k = max(3, int(HI * ms / 1000 / 16)); p = (x * x)[:len(x) // 16 * 16].reshape(-1, 16).mean(1); w = np.hanning(k) / np.hanning(k).sum()
    return np.interp(np.arange(len(x)) / 16, np.arange(len(p)), np.sqrt(np.convolve(p, w, "same") + 1e-12))
def save(name, x, root, loop, peak=.97):
    x = x / np.abs(x).max() * peak; d = (x * 32767).astype("<i2").tobytes()
    lo = struct.pack("<6I", 0, 0, loop, len(x) - 1, 0, 0) if loop is not None else b""
    smpl = struct.pack("<9I", 0, 0, 10**9 // R, root, 0, 0, 0, 1 if lo else 0, 0) + lo
    body = b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, R, 2 * R, 2, 16) + b"data" + struct.pack("<I", len(d)) + d + b"smpl" + struct.pack("<I", len(smpl)) + smpl
    open(f"{OUT}/{name}.wav", "wb").write(b"RIFF" + struct.pack("<I", len(body)) + body)
def prep(path, root, octv, thresh=.03, pre=.004, tune=True, at=.35):
    x = load(path); x -= x.mean(); s = np.argmax(np.abs(x) > thresh * np.abs(x).max()); x = x[max(0, s - int(pre * HI)):]
    cents = 0
    if tune:
        g = hz(root); f, _ = f0(x[int(at * HI):], g); cents = 1200 * np.log2(f / g)
        pos = np.arange(0, len(x) - 2, g / f); x = np.interp(pos, np.arange(len(x)), x)
    return x, cents
def best_loop(x, a, b, xf):
    """loop [s,e): the pair of points whose surroundings match best (x at R)"""
    n = xf; best = (-9, 0, 0); E = np.arange(b - int(.3 * R), b)
    for s in range(a, a + int(.3 * R), 29):
        t = x[s - n:s]; 
        if s < n: continue
        seg = np.lib.stride_tricks.sliding_window_view(x[E[0] - n:E[-1]], n)
        c = seg @ t / (np.linalg.norm(seg, axis=1) * np.linalg.norm(t) + 1e-9); i = int(np.argmax(c))
        if c[i] > best[0]: best = (c[i], s, E[0] + i)
    return best
def sustain(name, path, root, start, end, flat=1.0, bright=6300, octv=0, attack_cut=0, mix=()):
    """held instrument: natural attack, then a crossfaded loop from ~start to ~end seconds"""
    x, cents = prep(path, root, octv); x = x[int(attack_cut * HI):]
    for q, r2, target, lev in mix:                           # extra organ ranks, blended in so they cost no extra notes
        z, _ = prep(q, r2, 0); z = np.interp(np.arange(0, len(z) - 2, 2 ** ((target - r2) / 12)), np.arange(len(z)), z); n = min(len(x), len(z)); x = x[:n] / np.abs(x).max() + lev * z[:n] / np.abs(z).max()
    x = lp(x, bright)
    e = env(x, 180); i0 = int(start * HI * .5); ref = np.median(e[int(start * HI):int(end * HI)])
    g = np.ones(len(x)); g[i0:] = (ref / np.maximum(e[i0:], ref * .2)) ** flat; g[:i0] = g[i0]; g[:i0] = np.minimum(g[i0], 1.3 * ref / e[:i0].max() if e[:i0].max() > 0 else 1)
    q = g[::16]; k = int(.05 * HI / 16); q = np.convolve(np.pad(q, k, "edge"), np.hanning(2 * k + 1) / np.hanning(2 * k + 1).sum(), "valid"); g = np.interp(np.arange(len(x)) / 16, np.arange(len(q)), q)
    x = (x * g)[::OS]; xf = int(.09 * R); c, s, t = best_loop(x, int(start * R), int(end * R), xf); c = max(c, 0)
    w = np.linspace(0, 1, xf); y = x[:t].copy(); a, b = x[t - xf:t], x[s - xf:s]
    norm = np.sqrt((1 - w) ** 2 + w ** 2 + 2 * w * (1 - w) * c); y[t - xf:t] = ((1 - w) * a + w * b) / norm
    f = int(.002 * R); y[:f] *= np.linspace(0, 1, f); save(name, y, root, s); print(f"{name:18} root {root} tuned {cents:+5.0f}c loop match {c:.2f} {len(y)} bytes")
def struck(name, path, root, secs, decay, loop=None, bright=6300, tune=True, sus=20):
    """struck/plucked: the game's envelope supplies most of the decay (decay = m4a value), so the sample stays loud and clean"""
    x, cents = prep(path, root, 0, tune=tune, at=.15); x = lp(x, bright)[:int((secs + .3) * HI)]
    t = np.arange(len(x)) / HI
    if decay:                                                # divide by what the sound engine will do: vol = vol * decay >> 8, down to the sustain level
        v, vs = 255, []
        for _ in range(int(t[-1] * 59.73) + 3): vs.append(v); v = max(sus, v * decay >> 8)
        x = x / np.interp(t * 59.73, np.arange(len(vs)), np.array(vs) / 255)
    if loop:
        e = env(x, 120); i0 = int(loop * HI * .55); ref = e[i0]; g = np.ones(len(x)); g[i0:] = ref / np.maximum(e[i0:], ref * .02); x = x * g
        x = x[::OS]; xf = int(.08 * R); c, s, q = best_loop(x, int(loop * R), int(secs * R), xf); c = max(c, 0); w = np.linspace(0, 1, xf); y = x[:q].copy()
        y[q - xf:q] = ((1 - w) * x[q - xf:q] + w * x[s - xf:s]) / np.sqrt((1 - w) ** 2 + w ** 2 + 2 * w * (1 - w) * c)
    else:
        y = x[::OS][:int(secs * R)]; y = y * np.minimum(1, (len(y) - np.arange(len(y))) / (.25 * len(y))); s, c = None, 0
    y[:8] *= np.linspace(0, 1, 8); save(name, y, root, s); print(f"{name:18} root {root} tuned {cents:+5.0f}c loop match {c:.2f} {len(y)} bytes")
JOBS = []
def job(*a): JOBS.append(a)
def run(j): j[0](*j[1:]); return j[1]
def build():
    for f, r in (("G2", 55), ("D3", 62), ("A3", 69), ("E4", 76), ("B4", 83)):
        job(sustain, f"orch_violins_{r}", f"{VS}/Strings/Violin Section/susVib/VlnEns_susVib_{f}_v2.wav", r, .75, 1.9)
    for f, r in (("A2", 57), ("A3", 69), ("E4", 76)):
        job(sustain, f"orch_tremolo_{r}", f"{VS}/Strings/Violin Section/Trem/VlnEns_Trem_{f}_v2.wav", r, .5, 1.5, .7)
    for f, r in (("E1", 40), ("B1", 47), ("F2", 53), ("C3", 60)):
        job(sustain, f"orch_celli_{r}", f"{VS}/Strings/Cello Section/susvib/susvib_{f}_v3_1.wav", r, .75, 1.9)
    for f, r in (("G3", 55), ("C4", 60), ("E4", 64), ("A4", 69), ("E5", 76), ("A5", 81)):
        job(sustain, f"orch_solovln_{r}", f"{VS}/Strings/Solo Violin/Arco Vib/LLVln_ArcoVib_{f}_f.wav", r, .7, 1.7)
    for f, r in (("D2", 50), ("A2", 57), ("C3", 60)):
        job(sustain, f"orch_horn_{r}", f"{VS}/Brass/F Horn/sus/MOHorn_sus_{f}_v3_1.wav", r, .6, 1.4)
    MAN = {f"{n}{o}": 12 * (o + 2) + d for o in range(1, 7) for n, d in (("C", 0), ("D#", 3), ("F#", 6), ("A", 9)) if o < 6 or n == "C"}
    O = f"{VC}/Aerophones/Edge-blown Aerophones/Pipe Organ/"
    for f, r in (("C1", 48), ("A1", 57), ("F#2", 66), ("D#3", 75), ("C4", 84)):
        def rank(t):
            c = min(MAN, key=lambda k: (abs(MAN[k] - t), k)); return f"{O}Loud/Rode_Man3Open_{c}.wav", MAN[c], t
        ranks = [(12, .7), (19, .42), (24, .4), (31, .2)] if r < 80 else [(12, .5)]
        job(sustain, f"orch_organ_{r}", f"{O}Loud/Rode_Man3Open_{f}.wav", r, .6, 1.3, 1.0, 6300, 0, 0, [rank(r + a) + (l,) for a, l in ranks if r + a <= 108])
    for f, r in (("D#1", 27), ("D#2", 39)): job(sustain, f"orch_orgpedal_{r}", f"{O}Loud Pedal/Rode_Pedal_{f}.wav", r, .7, 1.6)
    P = f"{VC}/Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_"
    for f, r, l, s, d in (("E1", 28, 1.1, 1.9, 254), ("A#1", 34, 1.1, 1.8, 254), ("E2", 40, 1.0, 1.7, 254), ("A#2", 46, .9, 1.6, 254), ("E3", 52, .9, 1.5, 254),
                          ("A#3", 58, .8, 1.4, 253), ("E4", 64, .7, 1.3, 253), ("A#4", 70, .6, 1.1, 252), ("E5", 76, .5, 1.0, 251), ("A#5", 82, .4, .8, 249), ("E6", 88, .35, .7, 246)):
        job(struck, f"orch_piano_{r}", f"{P}{f}_vl3_rr1.wav", r, s, d, l)
    T = f"{VS}/Percussion/Timpani/Timpani"
    job(timp, f"orch_timpani_41", f"{T}1_Hit_v3_rr1_Sum.wav", 41, 41.5, 1.7); job(timp, "orch_timpani_47", f"{T}2_Hit_v4_rr1_Sum.wav", 47, 46.8, 1.5)
    job(struck, "orch_pizzvln_62", f"{VS}/Strings/Violin Section/Pizz/VlnEns_Pizz_D3_v2_rr1.wav", 62, .6, 0)
    for f, r in (("G1", 43), ("D2", 50)): job(struck, f"orch_pizzvc_{r}", f"{VS}/Strings/Cello Section/pizzT/pizzT_{f}_v2_RR1.wav", r, .8, 0)
    # second batch: winds, brass and harp for the map songs (wind recordings are named an octave below where they sound)
    for tag, d, fs, e in (("trumpet", f"{VS}/Brass/Trumpet/sus/Sum_SHTrumpet_sus_%s_v3_rr1.wav", (("A2", 57), ("D#3", 63), ("A#3", 70), ("F4", 77)), 1.5),
                          ("mutetpt", f"{VS}/Brass/Trumpet/straightM-sus/Sum_SHTrumpet_straightM-sus_%s_v3_rr1.wav", (("D3", 62), ("A#3", 70), ("F4", 77)), 1.3),
                          ("trombone", f"{VS}/Brass/Tenor Trombone/sus/tenortbn_sus_%s_v2_1.wav", (("A#1", 46), ("F2", 53), ("C3", 60)), 1.5),
                          ("clarinet", f"{VS}/Woodwinds/Clarinet/susLong/DCClar_susLong_%s_v2_rr1_sum.wav", (("F2", 53), ("D3", 62), ("A#3", 70), ("F4", 77)), 1.3),
                          ("flute", f"{VS}/Woodwinds/Flute/susvib/LDFlute_susvib_%s_v1_1.wav", (("A3", 69), ("E4", 76), ("C5", 84)), 1.6)):
        for f, r in fs: job(sustain, f"orch_{tag}_{r}", d % f, r, .55, e)
    for f, r in (("A#2_var4", 58), ("E3_var3", 64), ("A#3_var3", 70), ("E4_var4", 76)):
        job(sustain, f"orch_tenorsax_{r}", f"{VC}/Aerophones/Reed Aerophones/Tenor Saxophone/Vibrato/BrettTenor_Vib_Main_{f}.wav", r, .6, 1.6)
    for f, r in (("A2", 45), ("E3", 52), ("B3", 59), ("F4", 65), ("C5", 72), ("G5", 79)): job(struck, f"orch_harp_{r}", f"{VS}/Strings/Harp/KSHarp_{f}_mf.wav", r, 1.3, 250)
def timp(name, path, root, now, secs):
    """drum modes aren't harmonic, so the main mode was read off the spectrum by hand"""
    x, _ = prep(path, root, 0, tune=False); r = 2 ** ((now - root) / 12); x = np.interp(np.arange(0, len(x) - 2, 1 / r), np.arange(len(x)), x)
    y = lp(x, 6300)[::OS][:int(secs * R)]; y = y * np.minimum(1, (len(y) - np.arange(len(y))) / (.4 * len(y))); y[:6] *= np.linspace(0, 1, 6)
    save(name, y, root, None); print(name, len(y), "bytes")
if __name__ == "__main__":
    import multiprocessing as mp, os
    build()
    with mp.Pool(4) as p: names = p.map(run, JOBS, 1)
    print("total", sum((os.path.getsize(f"{OUT}/{n}.wav") - 88) // 2 for n in names), "bytes on cart")
