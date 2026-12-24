"""enrich.py KIT_FOLDER - re-orchestrates finished songs for the custom_orch instrument set.
Notes, keys, tempos and loop points stay as in songs/<song>/; this adds real dynamics, doublings and fuller chords."""
import sys, os, json
K = sys.argv[1]; sys.path.insert(0, K)
import midi_tool as mt, mido
from compose_lib import write
def src(song):
    p = json.load(open(f"{K}/songs/{song}/plan.json")); t, *_ = mt.load_notes(mido.MidiFile(f"{K}/songs/{song}/{p['source']}"))
    return p, {k: [tuple(n[:4]) for n in v] for k, v in t.items()}
def curve(pts):
    def f(b):
        if b <= pts[0][0]: return pts[0][1]
        for (a, x), (c, y) in zip(pts, pts[1:]):
            if a <= b <= c: return x + (y - x) * (b - a) / (c - a)
        return pts[-1][1]
    return f
def shape(ns, f, k=1.0, accent=0, bar=4, lo=0, hi=1e9, octave=0, ring=0):
    return [(s, e + ring, p + 12 * octave, round(min(127, f(s) * k + (accent if abs(s % bar) < 1e-6 else 0)))) for s, e, p, v in ns if lo <= s < hi]
def finish(song, plan, parts, end):
    """parts: name -> (notes, program, volume, pan, max_poly)"""
    d = f"{K}/songs/{song}/orch"; os.makedirs(d, exist_ok=True); names = list(parts)
    write(f"{d}/source.mid", 120, [(n, sorted(parts[n][0])) for n in names], end)
    q = {k: v for k, v in plan.items() if k not in ("tracks", "dynamics")}; q.update(source="source.mid", transpose=0, voicegroup="custom_orch")
    q["tracks"] = [dict(name=n, **{"from": [i + 1]}, program=parts[n][1], volume=parts[n][2], pan=parts[n][3], max_poly=parts[n][4]) for i, n in enumerate(names)]
    json.dump(q, open(f"{d}/plan.json", "w"), indent=1); mt.arrange(f"{d}/plan.json", f"{d}/{song}_orch.mid")

def rach2():
    p, t = src("rach2"); f = curve([(40, 84), (72, 94), (100, 80), (108, 76), (124, 94), (136, 118), (148, 118), (164, 96), (180, 84), (200, 78)])
    mel = t[1]; pi = t[2]; bass = t[3]; intro = [n for n in pi if n[0] < 40]; arp = [n for n in pi if n[0] >= 40]
    swell = [(s, e, q, min(127, round(v * 1.0 + 14))) for s, e, q, v in intro]
    low = [(s, e + (1.0 if s < 40 else 0), q, min(127, v + 12) if s < 40 else round(f(s) * .92)) for s, e, q, v in bass if q >= 28]
    # inner horn: a held chord tone per half bar, taken from the piano figure, moving as little as possible
    horn, last = [], 58
    for h in range(40, 200, 2):
        c = sorted({q % 12 for s, e, q, v in arp if h <= s < h + 2})
        if not c: continue
        n = min((x for x in range(52, 65) if x % 12 in c), key=lambda x: abs(x - last)); last = n
        if horn and horn[-1][2] == n and horn[-1][1] == h: horn[-1][1] = h + 2
        else: horn.append([h, h + 2, n, 0])
    horn = shape([tuple(x) for x in horn], f, .8, lo=72)
    finish("rach2", p, dict(
        violins=(shape(mel, f, 1.05, 5), 41, 116, 8, 1), celli=(shape(mel, f, .95, 5, octave=-1), 42, 88, -10, 1),
        piano=(swell + shape(arp, f, .82, 8, 2, ring=.45), 1, 104, 12, 4), pbass=(low, 1, 112, -4, 1),
        horn=(horn, 60, 60, -18, 1), lowstr=(shape([n for n in bass if n[2] >= 36 and n[0] >= 40], f, .8), 43, 60, 0, 1),
        timpani=(shape([n for n in t[4] if n[0] >= 40], f, 1) + [n for n in t[4] if n[0] < 40], 47, 92, 0, 1),
        bass=(shape(bass, f, .8, lo=40) , 87, 58, 0, 1)), 200)

def hungarian5():
    p, t = src("hungarian5"); f = curve([(0, 96), (31.9, 100), (32, 84), (63.9, 104), (64, 108), (95.9, 108), (96, 78), (127.9, 98), (128, 116), (160, 122)])
    v = t[1]; sect = lambda s: 64 <= s < 96 or s >= 128
    finish("hungarian5", p, dict(
        solo=(shape([n for n in v if not sect(n[0])], f, 1.08, 8, 2), 40, 112, -6, 1),
        violins=(shape([n for n in v if sect(n[0])], f, 1.05, 8, 2), 41, 112, -8, 1),
        cellomel=(shape([n for n in v if n[0] >= 128], f, .85, 6, 2, octave=-1), 42, 70, 10, 1),
        flute=(shape(t[2], f, .85, 5, 2), 73, 84, 14, 1),
        comp=(shape(t[3], f, .85), 45, 88, 16, 2), bass=(shape(t[4], f, .95), 45, 112, -4, 1),
        low=(shape([n for n in t[4] if sect(n[0])], f, .8), 43, 66, 0, 1),
        timpani=(shape(t[5], f, 1) + [(b, b + .9, 43 if (b // 2) % 4 else 38, 96) for b in range(128, 158, 4)], 47, 88, 0, 1)), 160)

def clair():
    p, t = src("clair_de_lune"); f = curve([(0, 68), (36, 74), (40, 66), (63, 72), (88, 98), (102, 104), (110, 84), (117, 68)])
    up = mt.pick_notes(t[1], "top", 1); inner = mt.pick_notes(t[1], "below_top", 2)
    finish("clair_de_lune", p, dict(
        melody=(shape(up, f, 1.22, ring=.1), 1, 112, 6, 1), inner=(shape(inner, f, .8), 1, 100, 2, 1), right=(shape(t[2], f, .85), 1, 100, 8, 1),
        left=(shape(t[3], f, .78), 1, 100, -8, 2), deep=(shape(t[4], f, .95, ring=.5), 1, 108, -10, 1),
        celli=(shape(mt.pick_notes(t[4], "bottom", 1), f, .75, lo=36), 42, 66, -14, 1),
        violins=(shape(up, f, .75, lo=63), 41, 72, 16, 1)), 117)

def toccata():
    p, t = src("toccata"); f = lambda b: 100; ped = t[3]
    finish("toccata", p, dict(
        right=(shape(t[1], f), 19, 104, 10, 2), left=(shape(t[2], f, .95), 19, 96, -10, 2),
        pedal=(shape(ped, f), 20, 110, 0, 1), sub=(shape(ped, f, octave=-1), 20, 96, 0, 1)), 60)
rach2(); hungarian5(); clair(); toccata()
