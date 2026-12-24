"""enrich2.py KIT_FOLDER - five map songs re-orchestrated for the custom_orch2 instrument set (custom_orch plus recorded trumpet,
muted trumpet, trombone, clarinet, flute, tenor sax and harp). Notes, keys, tempos and loop points stay as they are in the game."""
import sys; exec(open(__file__.replace("enrich2", "enrich")).read().split("def rach2():")[0])
def done(song, plan, parts, end):
    plan = dict(plan); plan.pop("dynamics", None); finish(song, plan, parts, end); f = f"{K}/songs/{song}/orch/plan.json"
    q = json.load(open(f)); q["voicegroup"] = "custom_orch2"; json.dump(q, open(f, "w"), indent=1); mt.arrange(f, f"{K}/songs/{song}/orch/{song}_orch.mid")
rng = lambda ns, *ab: [n for n in ns if any(a <= n[0] < b for a, b in ab)]
mv = lambda ns, o: [(s, e, p + o, v) for s, e, p, v in ns]
def zarathustra():
    p, t = src("zarathustra"); f = curve([(0, 58), (11, 84), (15, 88), (24, 78), (35, 98), (40, 88), (53, 114), (56, 124), (63.9, 124), (64, 74), (82, 84), (94, 72), (111, 64)])
    br = t[2]; top = mt.pick_notes(br, "top", 1); low = mt.pick_notes(br, "below_top", 2)
    done("zarathustra", p, dict(
        trumpet=(shape(t[1], f, 1.04), 56, 127, 8, 1), timpani=(shape(t[4], f, 1.0) , 47, 120, 0, 1),
        brass=(shape(top, f, .95), 56, 92, -6, 1), trombones=(shape(low, f, 1.0), 57, 80, -14, 2),
        pedal=(shape([n for n in t[3] if n[2] <= 45], f, .95), 20, 104, 0, 1),
        organ=(shape(rng(br, (53, 64)), f, .8, octave=0) + shape(rng([n for n in t[3] if n[2] > 45], (0, 112)), f, .8), 19, 74, 10, 1),
        strings=(shape(t[5], f, .92), 48, 96, 14, 3), echo=(shape(t[6], f, 1.0), 59, 96, -12, 1),
        bass=(shape([n for n in t[3] if n[2] <= 45], f, .7), 87, 40, 0, 1)), 112)
def rach2_adagio():
    p, t = src("rach2_adagio"); f = curve([(0, 74), (8, 98), (15, 74), (17, 72), (30, 74), (48, 90), (60, 108), (68, 104), (78, 80), (86, 68)])
    done("rach2_adagio", p, dict(
        flute=(shape(t[3], f, 1.05), 73, 92, 12, 1), clarinet=(shape(t[4], f, 1.1), 71, 108, -10, 1),
        arp=(shape(t[1], f, .82, 6, ring=.3), 1, 104, 6, 3), left=(shape(t[2], f, .8, 6), 1, 104, -4, 2),
        strings=(shape([n for n in t[5] + t[6]], f, .85), 48, 78, 16, 3), celli=(shape([n for n in t[7] if n[2] >= 28], f, .85), 43, 112, -8, 1),
        horn=(shape(t[8], f, .8), 60, 58, -18, 1)), 86)
def danny_boy():
    p, t = src("danny_boy"); t = {k: mv(v, 3) for k, v in t.items()}
    f = curve([(0, 70), (24, 84), (54, 98), (64, 82), (71, 76), (88, 90), (104, 102), (119, 122), (124, 104), (136, 74)])
    one, two = rng(t[1], (0, 70.4)), rng(t[1], (70.4, 137))
    done("danny_boy", p, dict(
        cello=(shape(one, f, 1.12) + shape(rng(two, (103, 137)), f, .9, octave=-1), 42, 112, -4, 1), violins=(shape(two, f, 1.02), 41, 104, 8, 1),
        clarinet=(shape(t[2], f, .85), 71, 74, -16, 1), harp=(shape(t[3], f, .92, 6, 2, ring=.6), 46, 104, -8, 3),
        strings=(shape(t[4], f, .62), 48, 58, 18, 1), low=(shape(t[5], f, .8), 43, 76, 0, 1), bass=(shape(t[5], f, .7), 87, 34, 0, 1)), 136)
def entertainer():
    p, t = src("entertainer"); f = curve([(0, 92), (16, 88), (80, 94), (144, 92), (208, 98), (271, 92), (272, 104), (336, 100), (352, 90)])
    up = mt.pick_notes(t[1], "top", 1); rest = mt.pick_notes(t[1], "below_top", 2); lb = mt.pick_notes(t[2], "bottom", 1); lh = mt.pick_notes(t[2], "below_top", 2) + [n for n in mt.pick_notes(t[2], "top", 1) if n not in lb]
    fit = lambda ns, lo, hi: [(s, e, q - 12 * max(0, -(-(q - hi) // 12)) if q > hi else q + 12 * max(0, -(-(lo - q) // 12)), v) for s, e, q, v in ns]
    done("entertainer", p, dict(
        melody=(shape(up, f, 1.06, 8, 2), 1, 112, 8, 1), right=(shape(rest, f, .8), 1, 104, 8, 2), left=(shape(sorted(set(lh)), f, .74), 1, 100, -8, 2),
        pbass=(shape(lb, f, .9), 1, 108, -8, 1), clarinet=(shape(fit(rng(up, (144, 208), (272, 336)), 57, 80), f, .82), 71, 78, -16, 1),
        trumpet=(shape(fit(rng(up, (208, 272)), 60, 79), f, .8), 59, 70, 16, 1), pizz=(shape(fit(rng(lb, (144, 352)), 36, 55), f, .9), 45, 124, 0, 1)), 352)
def rhapsody_town():
    p, t = src("rhapsody_town"); f = curve([(0, 88), (4, 100), (8, 92), (40, 90), (68, 88), (72, 90), (90, 108), (100, 88), (104, 98), (135, 100), (156, 90)])
    gl = [n for n in t[1] if n[0] < 8]; pi = [n for n in t[1] if n[0] >= 8]
    done("rhapsody_town", p, dict(
        clarinet=(shape(gl, f, 1.0) , 71, 104, 0, 1), piano=(shape(pi, f, 1.0, 6, 2), 1, 112, 6, 3),
        trumpet=(shape(t[2], f, 1.0, 6, 2), 59, 96, -10, 1), sax=(shape(t[3], f, 1.0, 5, 2), 66, 100, -10, 2),
        strings=(shape(t[4], f, .85), 48, 86, 18, 2), comp=(shape(t[5], f, .7), 1, 96, -14, 2), bass=(shape(t[6], f, 1.0, 6, 2), 45, 127, 0, 1),
        low=(shape(t[6], f, .8), 87, 46, 0, 1), hats=([(b + o, b + o + .1, 84, v) for b in range(8, 156) for o, v in ((0, 60), (.667, 44))], 127, 20, 12, 1)), 156)
if __name__ == "__main__":
    for g in (zarathustra, rach2_adagio, danny_boy, entertainer, rhapsody_town): g()
