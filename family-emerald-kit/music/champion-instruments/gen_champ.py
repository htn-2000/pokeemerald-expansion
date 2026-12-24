"""gen_champ.py VSCO_FOLDER OUT_FOLDER - instruments for the Champion theme, on top of orchestra-instruments and rival-instruments.
Brass and percussion: VSCO 2 Community Edition (github.com/sgossner/VSCO-2-CE, CC0). The choir is synthesized here.
Brass and choir have two octaves baked into one sample, so a whole section costs one mixer note."""
import sys, os, numpy as np
VS, OUT = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H + "/../orchestra-instruments"); sys.argv = [sys.argv[0], VS, "", OUT]
import orch_samples as o
from orch_samples import R, HI, OS, lp, prep, save, sustain
B = VS + "/Brass/"
TB = lambda n: f"{B}OldTrombone/Sustain/Trombone_Sustain_{n}_v5_1.wav"
TU = lambda n: f"{B}Tuba/sus/Tuba3_sus_{n}_v3_rr1_Mid.wav"
TP = lambda n: f"{B}Trumpet/sus/Sum_SHTrumpet_sus_{n}_v3_rr1.wav"
HN = lambda n: f"{B}F Horn/sus/MOHorn_sus_{n}_v3_1.wav"
# low brass: trombone at pitch, tuba an octave under
for r, a, b, br in ((41,"F1",("A#0",34),6300), (48,"C2",("D#1",39),6300), (53,"F2",("F1",41),6300), (60,"C3",("A#1",46),6300)):
    sustain(f"champ_lobrass_{r}", TB(a), r, .55, 1.35, .9, br, 0, 0, [(TU(b[0]), b[1], r - 12, .75)])
# heroic brass: trumpet at pitch, trombone and horn an octave under
for r, a, b, h in ((60,"C3",("C2",48),("D2",50)), (67,"G3",("G2",55),("A2",57)), (74,"D4",("C3",60),("C3",60)), (77,"F4",("F3",65),("C3",60))):
    ar = {"C3":60,"G3":67,"D4":74,"F4":77}[a]
    sustain(f"champ_hibrass_{r}", TP(a), r, .55, 1.35, .9, 6300, 0, 0, [(TB(b[0]), b[1], r - 12, .7), (HN(h[0]), h[1], r - 12, .45)])
# percussion
def hit(name, path, secs, bright=6300, speed=1., fade=.4, drive=1.):
    x, _ = prep(path, 60, 0, tune=False, thresh=.02); x = np.interp(np.arange(0, len(x) - 2, speed), np.arange(len(x)), x)
    y = lp(x, bright)[::OS][:int(secs * R)]; y = np.tanh(y / np.abs(y).max() * drive); y *= np.minimum(1, (len(y) - np.arange(len(y))) / (fade * len(y))); y[:6] *= np.linspace(0, 1, 6)
    save(name, y, 60, None); print(name, len(y), "bytes")
P = VS + "/Percussion/"
hit("champ_bdrum", P + "BDrumNewhit_v7_rr1_Sum.wav", 1.3, 4000, 1.05, .5, 1.6)
hit("champ_gong", P + "gongHit_fff.wav", 3.6, 6300, 1., .7, 1.3)
hit("champ_anvil", P + "Anvil_Hit1_v3_Sum.wav", .6, 6300, 1., .6)
# choir: basses and tenors an octave under altos, 'ah' turning dark, 7 singers a side, each with their own pitch and vibrato
def choir(root, seed):
    rng = np.random.default_rng(seed); n = int(3.0 * HI); t = np.arange(n) / HI; out = np.zeros(n)
    for octv, size, form, lev in ((-12, 7, ((560,90,1.),(950,110,.6),(2450,160,.22),(2900,200,.18)), 1.), (0, 7, ((680,110,1.),(1100,130,.55),(2700,190,.2),(3400,260,.12)), .8)):
        for _ in range(size):
            f = o.hz(root + octv) * 2 ** (rng.normal(0, 8) / 1200); w = rng.uniform(4.6, 5.8); d = rng.uniform(6, 16)
            drift = np.convolve(rng.normal(0, 1, n // 4096 + 8), np.hanning(5) / 2, "same"); drift = np.interp(np.arange(n) / 4096, np.arange(len(drift)), drift) * 5
            ph = 2 * np.pi * np.cumsum(f * 2 ** ((d * np.sin(2 * np.pi * w * t + rng.uniform(0, 7)) + drift) / 1200)) / HI + rng.uniform(0, 7)
            for h in range(1, int(5800 / f)):
                g = sum(a / (1 + ((h * f - F) / bw) ** 2) for F, bw, a in form) + .02
                out += lev * g * h ** -.55 * np.sin(h * ph + rng.uniform(0, 6))
        br = np.convolve(rng.normal(0, 1, n), np.hanning(12), "same"); out += .02 * br * np.abs(out).max() / np.abs(br).max()
    x = lp(out, 5800)[::OS]; xf = int(.35 * R); best = o.best_loop(x, int(.6 * R), int(2.8 * R), xf); c, s, e = best; c = max(c, 0); w = np.linspace(0, 1, xf); y = x[:e].copy()
    y[e - xf:e] = ((1 - w) * x[e - xf:e] + w * x[s - xf:s]) / np.sqrt((1 - w) ** 2 + w ** 2 + 2 * w * (1 - w) * c); f = int(.05 * R); y[:f] *= np.linspace(0, 1, f) ** 1.5
    save(f"champ_choir_{root}", y, root, s); print("choir", root, len(y), f"{c:.2f}")
for r, sd in ((55, 3), (62, 5), (69, 8)): choir(r, sd)
