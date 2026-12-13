# One-time draft edit (already applied to the drafts, 2026-12-02; kept as a record, NOT part of run-all.sh).
# Heston's rule: every trainer after Route 104 has at least 3 Pokemon. Extra Pokemon come from the area's
# wild pool where one fits, at the team's lowest level, with the newest four level-up moves and no extra item.
# Usage: python3 three-mon-floor-edit.py <path to pokeemerald-expansion>
import sys, re, json, glob, os
D = os.path.dirname(os.path.abspath(__file__)); REPO = sys.argv[1]
LS = {}
for f in glob.glob(REPO + "/src/data/pokemon/level_up_learnsets/gen_9.h"):
    for name, body in re.findall(r"s(\w+)LevelUpLearnset\[\] = \{(.*?)LEVEL_UP_END", open(f).read(), re.S):
        LS[name.lower()] = [(int(l), m) for l, m in re.findall(r"LEVEL_UP_MOVE\(\s*(\d+), MOVE_(\w+)\)", body)]
BAN = {"DOUBLE_TEAM", "MINIMIZE", "FISSURE", "HORN_DRILL", "GUILLOTINE", "SHEER_COLD", "SAND_ATTACK", "SMOKESCREEN", "FLASH", "MUD_SLAP", "KINESIS"}
def moves(sp, lv):
    out = []
    for l, m in LS[sp.lower().replace("-", "").replace(" ", "")]:
        if l <= lv and m not in BAN and m not in out: out.append(m)
    return [m.replace("_", " ").title() for m in out[-4:]]
ADD = {  # trainer: (species, ability)
 "TRAINER_JAMES_1": ("Bounsweet", "Leaf Guard"), "TRAINER_NED": ("Chinchou", "Volt Absorb"),
 "TRAINER_CLARK": ("Machop", "Guts"), "TRAINER_DAWSON": ("Vulpix", "Flash Fire"),
 "TRAINER_DEVAN": ("Tyrogue", "Guts"), "TRAINER_JERRY_1": ("Meditite", "Pure Power"),
 "TRAINER_JOEY": ("Pancham", "Iron Fist"), "TRAINER_JOHNSON": ("Mankey", "Vital Spirit"),
 "TRAINER_JOSE": ("Dustox", "Shield Dust"), "TRAINER_SARAH": ("Litleo", "Rivalry"),
 "TRAINER_GRUNT_RUSTURF_TUNNEL": ("Poochyena", "Run Away"), "TRAINER_GRUNT_MUSEUM_1": ("Carvanha", "Rough Skin"),
 "TRAINER_GRUNT_MUSEUM_2": ("Mareanie", "Merciless"), "TRAINER_GRUNT_MT_CHIMNEY_2": ("Houndour", "Early Bird"),
 "TRAINER_GRUNT_MT_CHIMNEY_1": ("Slugma", "Magma Armor"), "TRAINER_GRUNT_JAGGED_PASS": ("Hippopotas", "Sand Stream"),
}
p = D + "/route-trainers-draft.py"; s = open(p).read(); g = {}; exec(s, g)
for tid, (label, _, team) in g["T"].items():
    if tid in ADD and len(team) < 3:
        sp, ab = ADD[tid]; lv = min(m[1] for m in team)
        line = " (%r, %d, None, %r, %r),\n" % (sp, lv, ab, moves(sp, lv))
        head = "T[%r] = (%r, \"\", [\n" % (tid, label)
        assert s.count(head) == 1, tid
        s = s.replace(head, head + line); print(tid, line.strip())
open(p, "w").write(s)
p = D + "/grunts-draft.json"; raw = open(p).read(); j = json.loads(raw)
for tid, v in j.items():
    if tid in ADD and len(v[2]) < 3:
        sp, ab = ADD[tid]; lv = min(m[1] for m in v[2])
        v[2].insert(0, [sp, lv, None, ab, moves(sp, lv)]); print(tid, v[2][0])
open(p, "w").write(json.dumps(j, indent=1) if raw.startswith("{\n") else json.dumps(j))
