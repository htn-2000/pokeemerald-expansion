#!/usr/bin/env python3
"""Bibarel, Exploud and Castform (v1.1.2 / v2.0.1, Heston 2026-12-24).

  Bibarel   Adaptability on every ordinary Bibarel (Simple stays as the hidden ability).
  Exploud   new ability ANGER BOOMBOX (getting hit doubles the power of its next damaging
            sound move), stats 120/65/80/130/90/35, and sound moves of other types.
  Castform  80/60/70/115/70/115 in all four weather forms.

Run from the repo root, after stat-buffs.py and apply-teams.py. Safe to re-run.
"""
import os, re, sys

if not os.path.exists("src/data/pokemon/species_info"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")


def read(p):
    return open(p, encoding="utf-8").read()


def write(p, t):
    open(p, "w", encoding="utf-8").write(t)


def insert(path, anchor, new, before=False):
    """Put `new` right after (or before) `anchor`, once."""
    t = read(path)
    if new in t:
        return
    if t.count(anchor) != 1:
        sys.exit("%s: expected one match, found %d, for:\n%s" % (path, t.count(anchor), anchor))
    write(path, t.replace(anchor, new + anchor if before else anchor + new))


# ---------------------------------------------------------------- 1. the ability
insert("include/constants/abilities.h", "    ABILITY_AURA_GUARD = 319,\n",
       "    ABILITY_ANGER_BOOMBOX = 320, // Family Emerald: Exploud\n")
insert("src/data/abilities.h",
       '        .name = _("Aura Guard"),\n        .description = COMPOUND_STRING("Unimplemented."),\n    },\n',
       '''
    [ABILITY_ANGER_BOOMBOX] =
    {
        .name = _("Anger Boombox"),
        .description = COMPOUND_STRING("Hits power up sound moves."),
        .aiRating = 5,
    },
''')
insert("include/constants/battle.h",
       "    F(VOLATILE_CHARGE_TIMER,                chargeTimer,                   (u32, 3)) \\\n",
       "    F(VOLATILE_SOUND_CHARGE,                soundCharge,                   (u32, 1)) \\\n")
insert("src/battle_debug.c", '    {COMPOUND_STRING("Charge"),             VOLATILE_CHARGE_TIMER},\n',
       '    {COMPOUND_STRING("Sound Charge"),       VOLATILE_SOUND_CHARGE},\n')
insert("include/constants/battle_string_ids.h", "    STRINGID_BEINGHITCHARGEDPKMNWITHPOWER,\n",
       "    STRINGID_BEINGHITCRANKEDUPVOLUME,\n")
insert("src/battle_message.c",
       '    [STRINGID_BEINGHITCHARGEDPKMNWITHPOWER]         = COMPOUND_STRING("Being hit by {B_CURRENT_MOVE} charged {B_EFF_NAME_WITH_PREFIX2} with power!"),\n',
       '    [STRINGID_BEINGHITCRANKEDUPVOLUME]              = COMPOUND_STRING("Being hit by {B_CURRENT_MOVE} cranked up {B_EFF_NAME_WITH_PREFIX2}\'s volume!"),\n')
insert("include/battle_scripts.h", "extern const u8 BattleScript_WindPowerActivates[];\n",
       "extern const u8 BattleScript_AngerBoomboxActivates[];\n")
insert("data/battle_scripts_1.s", "BattleScript_ToxicDebrisActivates::\n",
       '''BattleScript_AngerBoomboxActivates::
	call BattleScript_AbilityPopUp
	setvolatile BS_ABILITY_BATTLER, VOLATILE_SOUND_CHARGE, 1
	copybyte gEffectBattler, gBattlerAbility
	printstring STRINGID_BEINGHITCRANKEDUPVOLUME
	waitmessage B_WAIT_TIME_LONG
	return

''', before=True)
insert("src/battle_util.c", "        case ABILITY_TOXIC_DEBRIS:\n        {\n",
       '''        case ABILITY_ANGER_BOOMBOX:
            if (!gBattleStruct->unableToUseMove && IsBattlerTurnDamaged(battler, EXCLUDING_SUBSTITUTES))
            {
                gBattlerAbility = battler;
                BattleScriptCall(BattleScript_AngerBoomboxActivates);
                effect++;
            }
            break;
''', before=True)
insert("src/battle_util.c",
       "    if (moveType == TYPE_ELECTRIC && gBattleMons[battlerAtk].volatiles.chargeTimer > 0)\n"
       "        modifier = uq4_12_multiply(modifier, UQ_4_12(2.0));\n",
       "    if (gBattleMons[battlerAtk].volatiles.soundCharge && IsSoundMove(move))\n"
       "        modifier = uq4_12_multiply(modifier, UQ_4_12(2.0));\n")
# Spent by the next damaging sound move; Roar, Screech and other status moves don't waste it.
insert("src/battle_move_resolution.c", "    TryClearChargeVolatile(moveType);\n",
       "    if (IsSoundMove(gCurrentMove) && !IsBattleMoveStatus(gCurrentMove))\n"
       "        gBattleMons[cv->battlerAtk].volatiles.soundCharge = FALSE;\n")

# ---------------------------------------------------------------- 2. species
#                 HP  Atk Def SpA SpD Spe
STATS = {
    "EXPLOUD":        (120, 65, 80, 130, 90, 35),   # 490 -> 520
    "CASTFORM_NORMAL": (80, 60, 70, 115, 70, 115),  # 470 -> 510
    "CASTFORM_SUNNY":  (80, 60, 70, 115, 70, 115),
    "CASTFORM_RAINY":  (80, 60, 70, 115, 70, 115),
    "CASTFORM_SNOWY":  (80, 60, 70, 115, 70, 115),
}
ABILITIES = {
    # An empty second slot falls back to the first, so every ordinary Bibarel has Adaptability.
    "BIBAREL": ("ADAPTABILITY", "NONE", "SIMPLE"),
    # Whismur and Loudred have no second ability, so every one of them evolves into this first slot.
    "EXPLOUD": ("ANGER_BOOMBOX", "SOUNDPROOF", "SCRAPPY"),
}
FIELDS = ("HP", "Attack", "Defense", "SpAttack", "SpDefense", "Speed")


def edit_species(name, fn):
    hits = 0
    base = "src/data/pokemon/species_info/"
    for f in sorted(os.listdir(base)):
        t = read(base + f)
        m = re.search(r"    \[SPECIES_%s\] =\n    \{.*?\n    \},\n" % name, t, re.S)
        if m:
            write(base + f, t[:m.start()] + fn(m.group(0)) + t[m.end():])
            hits += 1
    if hits != 1:
        sys.exit("SPECIES_%s found %d times" % (name, hits))


for name, values in STATS.items():
    def stats(b):
        for field, v in zip(FIELDS, values):
            b, n = re.subn(r"(\.base%s\s*= )[^\n]*,\n" % field, r"\g<1>%d,\n" % v, b)
            if n != 1:
                sys.exit("%s base%s: %d matches" % (name, field, n))
        return b
    edit_species(name, stats)
for name, abils in ABILITIES.items():
    def abilities(b):
        b, n = re.subn(r"\.abilities = \{[^}]*\}", ".abilities = { %s }" % ", ".join("ABILITY_" + a for a in abils), b)
        if n != 1:
            sys.exit("%s abilities: %d matches" % (name, n))
        return b
    edit_species(name, abilities)

# ---------------------------------------------------------------- 3. sound moves by level
MOVES = {
    "Whismur": [(12, "DISARMING_VOICE"), (18, "SNARL")],
    "Loudred": [(1, "DISARMING_VOICE"), (18, "SNARL"), (34, "OVERDRIVE"), (46, "PSYCHIC_NOISE"),
                (53, "SPARKLING_ARIA"), (60, "ALLURING_VOICE")],
    "Exploud": [(1, "DISARMING_VOICE"), (18, "SNARL"), (34, "OVERDRIVE"), (42, "PSYCHIC_NOISE"),
                (49, "SPARKLING_ARIA"), (58, "ALLURING_VOICE")],
}
path = "src/data/pokemon/level_up_learnsets/gen_9.h"
t = read(path)
for mon, new in MOVES.items():
    m = re.search(r"(s%sLevelUpLearnset\[\] = \{\n)(.*?)(    LEVEL_UP_END)" % mon, t, re.S)
    rows = [(int(a), b) for a, b in re.findall(r"LEVEL_UP_MOVE\(\s*(\d+), MOVE_(\w+)\)", m.group(2))]
    rows = [r for r in rows if r[1] not in {x[1] for x in new}] + new
    rows.sort(key=lambda r: r[0])   # stable: old order kept inside a level
    t = t[:m.start(2)] + "".join("    LEVEL_UP_MOVE(%2d, MOVE_%s),\n" % r for r in rows) + t[m.end(2):]
write(path, t)

# ---------------------------------------------------------------- 4. the three Explouds on trainer teams
# They used Double-Edge / Outrage / Earthquake off the old 91 Attack.
KIT = {
    "PARKER": ["Echoed Voice", "Snarl", "Overdrive", "Psychic Noise"],
    "CRISTIN_1": ["Hyper Voice", "Snarl", "Overdrive", "Sparkling Aria"],
    "FERNANDO_1": ["Hyper Voice", "Snarl", "Overdrive", "Sparkling Aria"],
}
path = "src/data/trainers.party"
t = read(path)
for who, moves in KIT.items():
    m = re.search(r"=== TRAINER_%s ===\n.*?(?==== TRAINER_)" % who, t, re.S)
    b, n = re.subn(r"(\nExploud[^\n]*\n)Ability: [^\n]*\n(Level: \d+\nIVs: [^\n]*\n)(?:- [^\n]*\n)+",
                   lambda k: k.group(1) + "Ability: Anger Boombox\n" + k.group(2) + "".join("- %s\n" % x for x in moves),
                   m.group(0))
    if n != 1:
        sys.exit("%s: %d Explouds" % (who, n))
    t = t[:m.start()] + b + t[m.end():]
write(path, t)
print("Bibarel, Exploud (Anger Boombox) and Castform updated.")
