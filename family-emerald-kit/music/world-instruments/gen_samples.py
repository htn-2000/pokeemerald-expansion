"""gen_samples.py VCSL_FOLDER OUT_FOLDER - instrument samples for the custom_world set.
Oud, supersaw, reese bass, kick and snare are synthesized here from scratch. Darbuka and tambourine come from the
Versilian Community Sample Library (github.com/sgossner/VCSL, CC0 / public domain dedication)."""
import sys, struct, glob, subprocess, numpy as np
from math import gcd
R = 13379; HI = 53516; rng = np.random.default_rng(7)      # HI = 4 x R
SRC, OUT = sys.argv[1], sys.argv[2]
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def lp(x, fc, sr=HI, n=127):
    t = np.arange(n) - n // 2; h = np.sinc(2 * fc / sr * t) * np.hamming(n); return np.convolve(x, h / h.sum(), "same")
def bp(x, lo, hi, sr=HI): return lp(x, hi, sr) - lp(x, lo, sr, 511)
def down(x): return lp(x, 6200)[::4]
def save(name, x, root=60, loop=None, peak=.97):
    x = x / np.abs(x).max() * peak; d = (x * 32767).astype("<i2").tobytes()
    lo = struct.pack("<6I", 0, 0, loop, len(x) - 1, 0, 0) if loop is not None else b""
    smpl = struct.pack("<9I", 0, 0, 10**9 // R, root, 0, 0, 0, 1 if lo else 0, 0) + lo
    body = b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, R, 2 * R, 2, 16) + b"data" + struct.pack("<I", len(d)) + d + b"smpl" + struct.pack("<I", len(smpl)) + smpl
    open(f"{OUT}/{name}.wav", "wb").write(b"RIFF" + struct.pack("<I", len(body)) + body); print(name, len(x), "bytes on cart")
def pluck(f, secs, bright, pos, decay):                      # Karplus-Strong string with fractional tuning
    n = int(HI * secs); per = HI / f - .5; N = int(per); fr = per - N; a = (1 - fr) / (1 + fr)
    ex = lp(rng.uniform(-1, 1, N * 3), bright, n=63)[N:2*N]; ex -= ex.mean(); ex = ex - np.roll(ex, max(1, int(N * pos)))
    buf = ex.tolist(); y = [0.0] * n; g = 10 ** (-3 / (decay * f)); ap = px = last = 0.0
    for i in range(n):
        v = buf[i % N]; y[i] = v; s = g * .5 * (v + last); last = v
        ap = a * s + px - a * ap; px = s; buf[i % N] = ap
    return np.array(y)
for root in (50, 57, 64, 71):                                # oud: paired strings, short warm decay, wooden body
    f = hz(root); secs = 1.15 if root < 60 else .9
    x = pluck(f, secs, 4200, .17, 1.5) + .8 * pluck(f * 1.0022, secs, 3600, .21, 1.4)
    body = bp(x, 95, 260) * .5 + bp(x, 330, 520) * .45; x = x + body
    k = int(.006 * HI); click = bp(rng.uniform(-1, 1, k * 4), 900, 3500) * np.exp(-np.arange(k * 4) / k); x[:k*4] += click * .5 * np.abs(x).max()
    t = np.arange(len(x)) / len(x); x *= np.minimum(1, (1 - t) / .25); save(f"world_oud_{root}", down(x), root)
def saws(freqs, amps, n):
    t = np.arange(n * 4) / HI; x = np.zeros(n * 4)
    for f, am in zip(freqs, amps):
        ph = rng.uniform(0, 1)
        for h in range(1, int(6000 / f) + 1): x += am / h * np.sin(2 * np.pi * (h * (f * t + ph)))
    return x
for root, n in ((60, 8028), (72, 8028)):                     # supersaw: whole cycles in the loop, so it repeats seamlessly
    u = R / n; c = round(hz(root) / u); d = (0, 1, -1, 2, -2, 3, -3) if root == 60 else (0, 2, -2, 4, -4, 7, -7)
    save(f"world_supersaw_{root}", saws([(c + k) * u for k in d], (1, .8, .8, .7, .7, .5, .5), n)[::4], root, 0)
n = 12264; u = R / n; c = round(hz(36) / u)                  # reese bass
x = saws([(c + k) * u for k in (0, 1, -1)], (1, .8, .8), n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / HI); x = np.fft.irfft(X / (1 + (fr / 700) ** 2), len(x))
x = np.tanh(2.2 * x / np.abs(x).max()); save("world_reese_36", x[::4], 36, 0)
t = np.arange(int(.30 * HI)) / HI                            # kick, snare
x = np.sin(2 * np.pi * (48 * t + 120 / 28 * (1 - np.exp(-28 * t)))) * np.exp(-t * 9) ; x[:200] += rng.uniform(-.6, .6, 200); save("world_kick", down(np.tanh(2 * x)))
t = np.arange(int(.30 * HI)) / HI; no = bp(rng.uniform(-1, 1, len(t)), 700, 6000)
x = no / np.abs(no).max() * (np.exp(-t * 22) + .32 * (t < .2)) + .7 * np.sin(2 * np.pi * (185 * t + 1.2 * (1 - np.exp(-60 * t)))) * np.exp(-t * 26)
x *= np.minimum(1, (t[-1] - t) / .03); save("world_snare", down(np.tanh(1.8 * x)))
def lib(name, pat, secs):
    f = sorted(glob.glob(f"{SRC}/{pat}"))[0]
    a = np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-ac","1","-ar",str(HI),"-f","f32le","-"], capture_output=True).stdout, "<f4").astype(float)
    s = max(0, np.argmax(np.abs(a) > .06 * np.abs(a).max()) - 60); a = a[s:s + int(secs * HI)]; a *= np.minimum(1, (len(a) - np.arange(len(a))) / (.03 * HI)); save(name, down(a))
D = "Membranophones/Struck Membranophones/Darbuka/Darbuka_"
lib("world_darbuka_doum", D + "1_hit_vl2_rr1.wav", .55); lib("world_darbuka_tek", D + "2_hit_vl2_rr1.wav", .28)
lib("world_darbuka_ka", D + "3_hit_vl2_rr1.wav", .2); lib("world_tamb", "Idiophones/Struck Idiophones/Tambourine 1/Tamb1_Hit_v2_rr1_Mid.wav", .28)
t = np.arange(int(.22 * HI)) / HI                            # cowbell and two congas, synthesized
x = np.sign(np.sin(2 * np.pi * 562 * t)) + .8 * np.sign(np.sin(2 * np.pi * 845 * t)); save("world_cowbell", down(bp(x, 500, 4500) * (np.exp(-t * 60) + .35 * np.exp(-t * 14)) * np.minimum(1, (t[-1] - t) / .02)))
for name, f, dec in (("world_conga_hi", 330, 17), ("world_conga_lo", 215, 13)):
    t = np.arange(int(.30 * HI)) / HI; x = np.sin(2 * np.pi * (f * t + .5 * (1 - np.exp(-45 * t)))) + .35 * np.sin(2 * np.pi * f * 1.58 * t) * np.exp(-t * 20)
    x = x * np.exp(-t * dec); k = int(.012 * HI); x[:k] += bp(rng.uniform(-1, 1, 2048), 900, 5000)[:k] * np.linspace(1.6, 0, k); save(name, down(np.tanh(1.5 * x * np.minimum(1, (t[-1] - t) / .03))))
D = "Chordophones/Zithers/Dan Tranh/Normal/"                 # dan tranh, the Vietnamese zither (VCSL, CC0), tuned by measuring each recording
def tranh(name, file, root, secs):
    a = np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f"{SRC}/{D}{file}_ff_1.wav","-ac","1","-ar",str(HI),"-f","f32le","-"], capture_output=True).stdout, "<f4").astype(float)
    s = max(0, np.argmax(np.abs(a) > .06 * np.abs(a).max()) - 60); a = a[s:]; w = a[4000:4000 + HI // 2]; F = np.abs(np.fft.rfft(w * np.hanning(len(w)), 1 << 19)); fr = np.fft.rfftfreq(1 << 19, 1 / HI)
    band = (fr > hz(root) * .94) & (fr < hz(root) * 1.06); f = fr[band][F[band].argmax()]; low = (fr > hz(root) * .47) & (fr < hz(root) * .53)
    print(file, "measured", round(f, 1), "wanted", round(hz(root), 1), "octave below/peak", round(F[low].max() / F[band].max(), 3))
    r = hz(root) / f; a = np.interp(np.arange(0, int(secs * HI)) * r, np.arange(len(a)), a); a *= np.minimum(1, (len(a) - np.arange(len(a))) / (.3 * HI)); save(name, down(a), root)
for f, r in (("F#3",66),("B3",71),("F#4",78),("B4",83)): tranh(f"world_tranh_{r}", f, r, 1.0)
