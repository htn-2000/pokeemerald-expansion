#!/usr/bin/env python3
"""Move rebalance (v1.0.10 + Platinum Kaizo picks v1.0.11, Heston approved 2026-12-09, thread "Rebalance signature moves and move accuracy").

Signature moves become solid mid-game picks (Octazooka-style), every 95-accuracy move goes to 100,
plus Run & Bun accuracy fixes and Platinum (Renegade/Kaizo) power fixes for weak everyday moves.
Edits src/data/moves_info.h in place and gives Needle Arm back to Cacnea / Cacturne.
Run from the pokeemerald-expansion folder, after stat-buffs.py (which rewrites learnsets). Re-runnable.
Proposal doc: https://claude.ai/artifact/6Dt2kZ5ERDzc4Cx3E3dPep
"""
import re, sys

# move: {field: value}; fields: power, accuracy, pp, chance (secondary effect chance)
SIGNATURE = {
    "OCTAZOOKA":      dict(power=80, accuracy=100, chance=30),
    "NEEDLE_ARM":     dict(power=85),
    "POISON_TAIL":    dict(power=80, pp=15),
    "CRUSH_CLAW":     dict(power=80, accuracy=100),
    "BLAZE_KICK":     dict(power=90, accuracy=100),
    "CHATTER":        dict(power=75, pp=15),          # keeps 100% confusion (Heston 2026-12-09)
    "LEAF_TORNADO":   dict(power=75, accuracy=100, chance=30),
    "NIGHT_DAZE":     dict(accuracy=100, chance=30),
    "MUDDY_WATER":    dict(accuracy=95),
    "TRIPLE_KICK":    dict(power=15, accuracy=100),
    "DUAL_CHOP":      dict(accuracy=100),
    "GEAR_GRIND":     dict(accuracy=100),
    "TRIPLE_DIVE":    dict(accuracy=100),
    "BONEMERANG":     dict(accuracy=100),
    "ICE_HAMMER":     dict(accuracy=100),
    "FROST_BREATH":   dict(accuracy=100),
    "ELECTROWEB":     dict(accuracy=100),
    "TAIL_SLAP":      dict(accuracy=100),
    "SYRUP_BOMB":     dict(power=70, accuracy=100),
    "STEEL_WING":     dict(accuracy=100),
    "CRABHAMMER":     dict(accuracy=100),
    "METEOR_MASH":    dict(accuracy=100),
    "SKITTER_SMACK":  dict(accuracy=100),
    "PSYSHIELD_BASH": dict(power=80, accuracy=100),
    "SHADOW_PUNCH":   dict(power=80, pp=15),
}

# Sweep B: Run & Bun accuracy fixes
RB_ACC = {
    100: "BIND WRAP FIRE_SPIN WHIRLPOOL SAND_TOMB DOUBLE_SLAP FURY_ATTACK TAKE_DOWN SUBMISSION HYPER_FANG SUPER_FANG "
         "DOUBLE_HIT DUAL_WINGBEAT ROCK_THROW ROCK_SLIDE ROCK_BLAST ZEN_HEADBUTT PLAY_ROUGH HAMMER_ARM SKY_UPPERCUT "
         "ICICLE_CRASH SCALE_SHOT HEAT_WAVE OVERHEAT LEAF_STORM DRACO_METEOR FLEUR_CANNON HYPER_BEAM GIGA_IMPACT "
         "FRENZY_PLANT BLAST_BURN HYDRO_CANNON SKY_ATTACK BELCH ROCK_WRECKER METEOR_BEAM THUNDER_CAGE NATURES_MADNESS "
         "LIGHT_OF_RUIN PSYCHO_BOOST ROAR_OF_TIME FREEZE_SHOCK ICE_BURN ORIGIN_PULSE PRECIPICE_BLADES",
    95: "AQUA_TAIL CIRCLE_THROW DRAGON_TAIL BOUNCE",
    90: "CROSS_CHOP FURY_SWIPES MEGAHORN POWER_WHIP MAGMA_STORM",
    85: "HYDRO_PUMP STONE_EDGE GUNK_SHOT HEAD_SMASH IRON_TAIL MEGA_KICK DRAGON_RUSH",
    80: "THUNDER HURRICANE FOCUS_BLAST",
}

# Sweep C: power fixes for weak everyday moves
POWER = {
    "ABSORB": dict(power=40), "MEGA_DRAIN": dict(power=60), "LICK": dict(power=40), "ASTONISH": dict(power=40),
    "SMOG": dict(accuracy=90, chance=100), "CHARGE_BEAM": dict(power=40, accuracy=100, chance=100),
    "ROCK_SMASH": dict(power=60), "DISARMING_VOICE": dict(power=50), "DRAINING_KISS": dict(power=60),
    "POISON_FANG": dict(power=65), "FLAME_WHEEL": dict(power=75, pp=15), "AURORA_BEAM": dict(power=75, pp=15),
    "BUBBLE_BEAM": dict(power=75, pp=15), "SLUDGE": dict(power=75, pp=15), "CUT": dict(power=60),
    "SHADOW_CLAW": dict(power=80), "CROSS_POISON": dict(power=80, pp=15), "STRENGTH": dict(power=90),
    "WILD_CHARGE": dict(power=100),
}

# Platinum Kaizo picks (v1.0.11, Heston 2026-12-10 "My picks (group 1 only)"): a little under PK's numbers
KAIZO = {
    "FIRE_PUNCH": dict(power=90), "ICE_PUNCH": dict(power=90), "THUNDER_PUNCH": dict(power=90),
    "FIRE_FANG": dict(power=80), "ICE_FANG": dict(power=80), "THUNDER_FANG": dict(power=80),
    "POISON_STING": dict(power=40), "PECK": dict(power=40), "RAZOR_LEAF": dict(power=60),
    "FURY_SWIPES": dict(power=25), "HYPER_FANG": dict(power=90, chance=30), "TRI_ATTACK": dict(power=90, chance=30),
    "PURSUIT": dict(power=70), "FORCE_PALM": dict(power=80), "PSYCHO_CUT": dict(power=80), "POWER_GEM": dict(power=90),
    "DRAGON_BREATH": dict(power=70), "TWISTER": dict(power=60), "STEEL_WING": dict(power=80), "PAYBACK": dict(power=60),
    "SLAM": dict(accuracy=100), "BONE_RUSH": dict(accuracy=100), "BLAZE_KICK": dict(chance=20),
    "CROSS_POISON": dict(chance=20),
}

# Description text for moves whose effect chance became 100% (old line -> new line, inside that move only)
DESCRIPTIONS = {
    "SMOG": ('"that may also poison."', '"that always poisons."'),
    "CHARGE_BEAM": ('"May raise Sp. Atk."', '"Raises Sp. Atk."'),
    "OCTAZOOKA": ('"damage. May lower accuracy."', '"damage. May lower Speed."'),
    "LEAF_TORNADO": ('"to damage and cut accuracy."', '"to damage and cut Speed."'),
    "NIGHT_DAZE": ('"wave. May lower accuracy."', '"wave. May lower Speed."'),
    "MUDDY_WATER": ('"May lower accuracy."', '"May lower Speed."'),
}

# Heston 2026-12-09: these lower the target's Speed instead of its accuracy (no accuracy drops in this game)
SPEED_DROP = {"OCTAZOOKA", "LEAF_TORNADO", "NIGHT_DAZE", "MUDDY_WATER"}

# Sweep A: every move at 95 accuracy goes to 100 (signature ones are in SIGNATURE)
ACC95 = ("AEROBLAST AIR_CUTTER AIR_SLASH BADDY_BAD CHLOROBLAST CUT DIAMOND_STORM DRILL_RUN FIRE_FANG FLOATY_FALL FLY "
         "FLYING_PRESS FURY_CUTTER GLACIATE GLITZY_GLOW HIGH_HORSEPOWER ICE_FANG ICY_WIND JUMP_KICK METAL_CLAW MUD_SHOT "
         "PIN_MISSILE RAZOR_LEAF RAZOR_SHELL ROCK_TOMB SACRED_FIRE SNARL SPACIAL_REND STEAM_ERUPTION STEEL_BEAM "
         "STRANGE_STEAM STRING_SHOT SUPERCELL_SLAM THUNDER_FANG V_CREATE")

PATH = "src/data/moves_info.h"


def block_span(text, move):
    m = re.search(r"\n    \[MOVE_%s\] =\n" % move, text)
    if not m:
        sys.exit("move-changes: MOVE_%s not found" % move)
    nxt = re.search(r"\n    \[MOVE_\w+\] =\n|\n};", text[m.end():])
    return m.start(), m.end() + nxt.start()


def edit_block(block, changes, move):
    out, depth, seen = [], 0, set()
    for line in block.split("\n"):
        s = line.strip()
        if not s.startswith("#"):
            for f, v in changes.items():
                if f == "chance":
                    if depth >= 2 and re.match(r"\.chance = ", s):
                        line = re.sub(r"\.chance = [^,]*,", ".chance = %d," % v, line); seen.add(f)
                elif depth == 1 and re.match(r"\.%s = " % f, s):
                    line = re.sub(r"\.%s = .*,\s*$" % f, ".%s = %d," % (f, v), line); seen.add(f)
            if move in SPEED_DROP and depth >= 2 and s == ".accuracy = 1,":
                line = line.replace(".accuracy = 1,", ".speed = 1,"); seen.add("speed")
        depth += line.count("{") - line.count("}")
        out.append(line)
    missing = set(changes) - seen
    if move in SPEED_DROP and "speed" not in seen and ".speed = 1," not in block:
        missing.add("accuracy-drop effect")
    if missing:
        sys.exit("move-changes: MOVE_%s has no %s field" % (move, ", ".join(sorted(missing))))
    res = "\n".join(out)
    if move in DESCRIPTIONS:
        old, new = DESCRIPTIONS[move]
        if old in res:
            res = res.replace(old, new)
        elif new not in res:
            sys.exit("move-changes: description of MOVE_%s not found" % move)
    return res


def main():
    text = open(PATH).read()
    plan = {}
    for mv, ch in SIGNATURE.items(): plan.setdefault(mv, {}).update(ch)
    for acc, names in RB_ACC.items():
        for mv in names.split(): plan.setdefault(mv, {})["accuracy"] = acc
    for mv, ch in POWER.items(): plan.setdefault(mv, {}).update(ch)
    for mv, ch in KAIZO.items(): plan.setdefault(mv, {}).update(ch)
    for mv in ACC95.split():
        plan.setdefault(mv, {}).setdefault("accuracy", 100)
    n = 0
    for mv, ch in sorted(plan.items()):
        a, b = block_span(text, mv)
        new = edit_block(text[a:b], ch, mv)
        if new != text[a:b]:
            n += 1
        text = text[:a] + new + text[b:]
    open(PATH, "w").write(text)
    print("move-changes: %d moves updated" % n)

    # Needle Arm back for Cacnea / Cacturne at Lv 13 (replaces Sand Attack, an accuracy-lowering move)
    lp = "src/data/pokemon/level_up_learnsets/gen_9.h"
    t = open(lp).read()
    for sp in ("Cacnea", "Cacturne"):
        m = re.search(r"static const struct LevelUpMove s%sLevelUpLearnset\[\] = \{(.*?)\};" % sp, t, re.S)
        body = m.group(1)
        if "MOVE_NEEDLE_ARM" not in body:
            body2 = body.replace("LEVEL_UP_MOVE(13, MOVE_SAND_ATTACK)", "LEVEL_UP_MOVE(13, MOVE_NEEDLE_ARM)")
            if body2 == body:
                sys.exit("move-changes: no Lv 13 Sand Attack in %s learnset" % sp)
            t = t[:m.start(1)] + body2 + t[m.end(1):]
    open(lp, "w").write(t)
    print("move-changes: Needle Arm -> Cacnea / Cacturne Lv 13")


if __name__ == "__main__":
    main()
