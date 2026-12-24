"""gen_rival.py OUT_FOLDER - extra sounds for the seven rival themes, all synthesized here from scratch (no recordings)."""
import sys, struct, numpy as np
R = 13379; OS = 4; HI = R * OS; rng = np.random.default_rng(52); OUT = sys.argv[1]
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def filt(x, lo=0, hi=1e9, sr=HI, k=4, wrap=False):
    n = len(x); p = 0 if wrap else n
    X = np.fft.rfft(np.concatenate([x, np.zeros(p)])); f = np.fft.rfftfreq(n + p, 1 / sr) + 1e-6
    H = 1 / np.sqrt(1 + (f / hi) ** (2 * k)); H = H / np.sqrt(1 + (lo / f) ** (2 * k)) if lo else H
    return np.fft.irfft(X * H, n + p)[:n]
def save(name, x, root=60, loop=None, rate=R, peak=.97):
    x = x / np.abs(x).max() * peak; d = (x * 32767).astype("<i2").tobytes()
    lo = struct.pack("<6I", 0, 0, loop, len(x) - 1, 0, 0) if loop is not None else b""
    sm = struct.pack("<9I", 0, 0, 10**9 // rate, root, 0, 0, 0, 1 if lo else 0, 0) + lo
    b = b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, rate, 2 * rate, 2, 16) + b"data" + struct.pack("<I", len(d)) + d + b"smpl" + struct.pack("<I", len(sm)) + sm
    open(f"{OUT}/{name}.wav", "wb").write(b"RIFF" + struct.pack("<I", len(b)) + b); print(name, len(x), "bytes on cart")
def saw(f, t, hmax=6500):
    x = np.zeros_like(t); ph = rng.uniform(0, 1)
    for h in range(1, int(hmax / f) + 1): x += np.sin(2 * np.pi * h * (f * t + ph)) / h
    return x
def fade(x, s, sr=HI): return x * np.minimum(1, (len(x) - np.arange(len(x))) / (s * sr))
# power chord (root + fifth + octave in one sample, so a whole chord costs one voice): pick attack, then a seamless loop
for root, c in ((40, 50), (52, 100)):            # whole cycles in the loop, so it repeats seamlessly and stays in tune
    n = round(R * c / hz(root)); u = R / n; tl = np.arange(n * OS) / HI
    x = sum(a * saw(k * u, tl) for k, a in ((c, 1), (c + 1, .5), (round(c * 1.5), .85), (2 * c, .6)))
    y = np.tanh(5.5 * x / np.abs(x).max()); y = filt(y, 90, 4300, wrap=True) + .35 * filt(y, 1500, 3200, wrap=True)
    na = 1500 * OS; ta = np.arange(na) / HI; a = y[-na:] * (1 + .5 * np.exp(-ta * 30))
    a += filt(rng.uniform(-1, 1, na), 1200, 4500) * np.exp(-ta * 110) * 1.3 * np.abs(y).max(); a[:40] *= np.linspace(0, 1, 40)
    save(f"rival_power_{root}", np.concatenate([a, y])[::OS], root, 1500)
    if root == 40:                                   # palm-muted chug
        t = np.arange(int(.2 * HI)) / HI; g = np.tanh(4 * (saw(hz(40), t) + .8 * saw(hz(47), t)) * np.exp(-t * 14) / 1.8)
        g = filt(g, 80, 1900) + .25 * filt(g, 1500, 3500) * np.exp(-t * 45) + .5 * filt(rng.uniform(-1, 1, len(t)), 900, 3500) * np.exp(-t * 160)
        save("rival_chug", fade(g * np.exp(-t * 9), .03)[::OS], 40)
# singing lead guitar: one overdriven string with a little feedback octave
c = 148; n = round(R * c / hz(64)); u = R / n; tl = np.arange(n * OS) / HI
x = saw(c * u, tl) + .3 * saw((c + 1) * u, tl); y = np.tanh(3 * x / np.abs(x).max()) + .18 * np.sin(2 * np.pi * 2 * c * u * tl)
y = filt(y, 200, 3600, wrap=True); na = 900 * OS; ta = np.arange(na) / HI
a = y[-na:] * np.minimum(1, ta * 250) + filt(rng.uniform(-1, 1, na), 900, 4000) * np.exp(-ta * 130) * np.abs(y).max()
save("rival_glead", np.concatenate([a, y])[::OS], 64, 900)
# whale call: a hollow tone that swells, climbs and sinks. Its middle sits on the written note.
t = np.arange(int(2.0 * HI)) / HI; L = t[-1]
st = np.interp(t / L, [0, .18, .5, .72, 1], [-3, 0, 0, 1.2, -5]); f = hz(44) * 2 ** (st / 12) * (1 + .006 * np.sin(2 * np.pi * 4.6 * t)); ph = np.cumsum(f) / HI
x = sum(a * np.sin(2 * np.pi * h * ph) for h, a in ((1, 1), (2, .75), (3, .5), (4, .22), (5, .12), (6, .05)))
x += .12 * filt(rng.uniform(-1, 1, len(t)), 200, 900); env = np.interp(t / L, [0, .15, .6, 1], [0, .9, 1, 0]) ** 1.3
save("rival_whale", filt(x * env, 60, 2600)[::OS * 2], 44, None, R // 2)
# crunch (a big bite), impact, riser
t = np.arange(int(.2 * HI)) / HI; g = np.zeros(len(t))
for s, a in ((0, 1), (.022, .7), (.041, .9), (.068, .5), (.09, .35), (.12, .2)):
    d = np.maximum(0, t - s); g += (t >= s) * a * np.exp(-d * 90)
save("rival_crunch", fade(filt(rng.uniform(-1, 1, len(t)) * g, 500, 5200) + .5 * np.sin(2 * np.pi * 95 * t) * np.exp(-t * 28), .02)[::OS])
t = np.arange(int(1.1 * HI)) / HI
x = np.tanh(2.2 * np.sin(2 * np.pi * (38 * t + 95 / 16 * (1 - np.exp(-16 * t)))) * np.exp(-t * 3.4)) + .55 * filt(rng.uniform(-1, 1, len(t)), 150, 2600) * np.exp(-t * 9)
save("rival_boom", fade(x, .2)[::OS * 2], 60, None, R // 2)
t = np.arange(int(1.5 * HI)) / HI; x = np.zeros(len(t)); w = rng.uniform(-1, 1, len(t))
for i in range(12):
    lo, hi = 300 * 1.27 ** i, 300 * 1.27 ** (i + 1); x += filt(w, lo, hi) * np.exp(-((t / t[-1] * 13 - i) / 2.2) ** 2)
save("rival_riser", (x * (t / t[-1]) ** 1.5)[::OS])
