# Collects every drafted trainer team into one table: {TRAINER_ID: (label, [(species, level, item, ability, [moves])])}.
# Used by apply-teams.py. Each draft file keeps its own format; this file maps draft keys to trainer slots.
import os, json
D = os.path.dirname(os.path.abspath(__file__))

def load(fname):
    g = {}
    exec(open(os.path.join(D, fname), encoding="utf-8").read(), g)
    return g

def mons(team):
    return [tuple(m[:5]) for m in team]

BOSS = {"B1": "TRAINER_TABITHA_MT_CHIMNEY", "B2": "TRAINER_MAXIE_MT_CHIMNEY",
        "B3": "TRAINER_SHELLY_WEATHER_INSTITUTE", "B4": "TRAINER_TABITHA_MAGMA_HIDEOUT",
        "B5": "TRAINER_MAXIE_MAGMA_HIDEOUT", "B6": "TRAINER_MATT",
        "B7a": "TRAINER_MAXIE_MOSSDEEP", "B7b": "TRAINER_TABITHA_MOSSDEEP",
        "B8": "TRAINER_SHELLY_SEAFLOOR_CAVERN", "B9": "TRAINER_ARCHIE"}
STARTERS = ["MUDKIP", "TREECKO", "TORCHIC"]
def both(place):
    return ["TRAINER_%s_%s_%s" % (who, place, s) for who in ("BRENDAN", "MAY") for s in STARTERS]
RIVAL = {"R1": both("ROUTE_103"), "R2": both("RUSTBORO"), "R3": both("ROUTE_110"),
         "R4": ["TRAINER_WALLY_MAUVILLE"], "R5": both("ROUTE_119"), "R6": both("LILYCOVE"),
         "R7": ["TRAINER_WALLY_VR_1"]}
WINSTRATE = {"W1": "TRAINER_VICTOR", "W2": "TRAINER_VICTORIA", "W3": "TRAINER_VIVI", "W4": "TRAINER_VICKY"}
NATALYN = {"J": "TRAINER_LARRY", "I": "TRAINER_CAROL"}
RT104 = {"D": "TRAINER_DARIAN", "C": "TRAINER_CINDY_1", "B": "TRAINER_BILLY"}
STEVEN = {"S1": "TRAINER_WALLY_VR_2"}

def all_teams(include_generated=True):
    out = {}
    def put(tid, label, team, src):
        out[tid] = (label, mons(team), src)
    if include_generated and os.path.exists(os.path.join(D, "route-trainers-draft.py")):
        for tid, (label, _, team) in load("route-trainers-draft.py")["T"].items():
            put(tid, label, team, "route-trainers-draft.py")
    for tid, v in json.load(open(os.path.join(D, "grunts-draft.json"))).items():
        put(tid, v[0], v[2], "grunts-draft.json")
    for gym, trainers in json.load(open(os.path.join(D, "gym-trainers-draft.json"))).items():
        for tid, team in trainers.items():
            put(tid, gym, team, "gym-trainers-draft.json")
    for fname, keymap in [("boss-sets-draft.py", BOSS), ("winstrate-sets-draft.py", WINSTRATE),
                          ("natalyn-split-trainers-draft.py", NATALYN), ("route104-cameos-draft.py", RT104),
                          ("steven-sets-draft.py", STEVEN)]:
        for k, (label, _, team) in load(fname)["T"].items():
            put(keymap[k], label, team, fname)
    for k, (label, _, team) in load("rival-sets-draft.py")["T"].items():
        for tid in RIVAL[k]:
            put(tid, label, team, "rival-sets-draft.py")
    for fname in ["friends-sets-draft.py", "victory-road-sets-draft.py"]:
        g = load(fname)
        for k, (label, _, team) in g["T"].items():
            put(g["SLOT"][k], label, team, fname)
    g = load("leader-sets-draft.py")
    for tid, (label, _, team) in g["T"].items():
        put(tid, label, team, "leader-sets-draft.py")
    _stretch(out)
    _optional_rule(out)
    return out, g.get("AI", {})

# Optional-trainer rule (Heston 2026-12-04): trainers the story never forces (list in optional-trainers.json)
# are harder than the forced ones around them. Ace = 3 under the level cap, everyone else 4 under, levels are
# never lowered, and every Pokemon holds a low-tier item (its type's booster, or a Sitrus Berry).
OPT_CAPS = [18, 26, 34, 42, 50, 56, 70, 78, 100]

# v1.0.8 cap stretch (Heston 2026-12-06): caps 18/26/34/42/50/56/70/78/100. Every split's last boss has its ace
# 2 under the cap (Champion 3 under), and trainers rise by how early in the split you meet them.
# split-stages.json says where each trainer of splits 4-9 stands: [split, stage]; stage 0/1/2 = early/middle/late,
# "gym" = inside the gym, "leader", "keep" = not moved (rival Ambition, post-game Steven).
# STRETCH adds levels on top of the draft files; OPT_STAGE_CAP is the cap the optional-trainer rule uses per stage.
STRETCH = {4: {"gym": 2, "leader": 2},
           5: {0: 3, 1: 3, 2: 3, "gym": 3, "leader": 3},
           6: {0: 1, 1: 2, 2: 3, "gym": 4, "leader": 4},
           7: {0: 3, 1: 3, 2: 3, "gym": 4, "leader": 4},
           8: {0: 3, 1: 4, 2: 5, "gym": 6, "leader": 6},
           9: {0: 4, 1: 4, 2: 4, "gym": 4, "leader": 4}}
OPT_STAGE_CAP = {5: {0: 50, 1: 50, 2: 50}, 6: {0: 53, 1: 54, 2: 56}, 7: {0: 68, 1: 69, 2: 70}, 8: {0: 74, 1: 76, 2: 78}}
def _stages():
    p = os.path.join(D, "split-stages.json")
    return json.load(open(p)) if os.path.exists(p) else {}
def _stretch(out):
    for tid, (seg, st) in _stages().items():
        if tid not in out:
            continue
        d = STRETCH.get(seg, {}).get(st if isinstance(st, str) else int(st), 0)
        if not d:
            continue
        label, team, src = out[tid]
        # Pokemon under Lv 10 are gimmicks (Paolo's Lv 1 Cyndaquil) and stay as they are.
        out[tid] = (label, [(sp, lvl + d if lvl >= 10 else lvl, item, ab, mv) for sp, lvl, item, ab, mv in team], src)
_BOOST = {"Normal": "Silk Scarf", "Fire": "Charcoal", "Water": "Mystic Water", "Electric": "Magnet", "Grass": "Miracle Seed",
          "Ice": "Never-Melt Ice", "Fighting": "Black Belt", "Poison": "Poison Barb", "Ground": "Soft Sand",
          "Flying": "Sharp Beak", "Psychic": "Twisted Spoon", "Bug": "Silver Powder", "Rock": "Hard Stone",
          "Ghost": "Spell Tag", "Dragon": "Dragon Fang", "Dark": "Black Glasses", "Steel": "Metal Coat"}
# The Winstrates stand between Gandhar and Natalyn (cap 38) although their levels start at 33.
_OPT_CAP_OVERRIDE = {"TRAINER_VICTOR": 38, "TRAINER_VICTORIA": 38, "TRAINER_VIVI": 38, "TRAINER_VICKY": 38}
def _move_types():
    import re
    p = os.path.join(os.getcwd(), "src", "data", "moves_info.h")
    if not os.path.exists(p):
        return {}
    t = open(p, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"\[MOVE_(\w+)\]\s*=\s*\{(.*?)\n    \},", t, re.S):
        ty = re.search(r"\.type = TYPE_(\w+)", m.group(2)); pw = re.search(r"\.power = ([^\n]*?)(\d+),", m.group(2))
        if ty: out[m.group(1)] = (ty.group(1).title(), bool(pw) and int(pw.group(2)) > 1)
    return out
def _optional_rule(out):
    p = os.path.join(D, "optional-trainers.json")
    if not os.path.exists(p):
        return
    import re
    mt = _move_types()
    _po = os.path.join(D, "optional-cap-overrides.json")
    _ovr = json.load(open(_po)) if os.path.exists(_po) else {}
    _stg = _stages()
    _seg = load("route-trainers-draft.py").get("SEG", {}) if os.path.exists(os.path.join(D, "route-trainers-draft.py")) else {}
    for tid in json.load(open(p)):
        if tid not in out:
            continue
        label, team, src = out[tid]
        # v1.0.8: the cap comes from optional-cap-overrides.json (Natalyn's split ramps 38/40/42), else from the
        # trainer's segment in route-trainers-draft.py, else from its highest level.
        _st = _stg.get(tid)
        cap = (_OPT_CAP_OVERRIDE.get(tid) or _ovr.get(tid)
               or (OPT_STAGE_CAP.get(_st[0], {}).get(_st[1]) if _st and not isinstance(_st[1], str) else None)
               or (OPT_CAPS[_seg[tid] - 1] if tid in _seg else None)
               or next((c for c in OPT_CAPS if c >= max(m[1] for m in team)), 100))
        raise_levels = cap != 100   # after Gym 8 the band is too wide; only items are added there
        ace = max(range(len(team)), key=lambda i: (team[i][1], i))
        new = []
        for i, (sp, lvl, item, ab, moves) in enumerate(team):
            if raise_levels:
                lvl = max(lvl, cap - 3 if i == ace else cap - 4)
            if not item:
                item = "Sitrus Berry"
                for mv in moves:
                    k = re.sub(r"[^A-Z0-9]+", "_", mv.upper()).strip("_")
                    if k in mt and mt[k][1] and mt[k][0] in _BOOST and mt[k][0] != "Normal":
                        item = _BOOST[mt[k][0]]; break
            new.append((sp, lvl, item, ab, moves))
        out[tid] = (label, new, src)

def partner_team():
    label, _, team = load("kip-partner-draft.py")["T"]["K1"]
    d = STRETCH[8][0]   # Space Center is the first stop of Meggie's split
    return [(sp, lvl + d, item, ab, mv) for sp, lvl, item, ab, mv in mons(team)]
