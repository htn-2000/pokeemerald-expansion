#!/usr/bin/env python3
"""Stat buffs (v1.0.4, Heston 2026-12-05, thread "Buff weak Pokemon into their niches").

Edits base stats, abilities and level-up moves in pokeemerald-expansion.
Run from the repo root (run-all.sh does this, after apply-teams so trainer
ability fixes stick). Safe to re-run: it writes absolute values.

Approved so far (rest of the buff plan doc still waits on Heston):
  Drifblim  +20 Atk, +20 Spe        (Raiie's Unburden Acrobatics threat)
  Crocalor / Skeledirge              (Skeledirge 600 total: Champion-grade)
  Munchlax / Snorlax
  Cubone / Marowak / Alolan Marowak
  Farfetch'd (Super Luck, Leaf Blade / Night Slash / Brave Bird by level)
  Pawniard, Onix, Minccino, Snom, Hatenna line, Mienfoo (bulky) / Mienshao (fast)
  Leek + Thick Club in every tiered shop from 2 badges
  Seedot / Nuzleaf / Shiftry (v1.0.5): A tier early, mid and late. Sharpness
    (slicing moves x1.5), Air Slash 16 / Night Slash 20 on Nuzleaf, Sacred Sword 56
"""
import os, re, sys, glob

if not os.path.exists("src/data/pokemon/species_info"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")

#          HP  Atk Def SpA SpD Spe
STATS = {
    "DRIFBLIM":      (150, 100, 44, 90, 54, 100),   # 498 -> 538
    "CROCALOR":      (85, 55, 85, 100, 65, 60),     # 411 -> 450
    "SKELEDIRGE":    (110, 75, 110, 130, 90, 85),   # 530 -> 600
    "MUNCHLAX":      (135, 95, 55, 40, 95, 5),      # 390 -> 425
    "SNORLAX":       (165, 120, 80, 65, 110, 30),   # 540 -> 570
    "CUBONE":        (55, 60, 95, 40, 60, 45),      # 320 -> 355
    "MAROWAK":       (75, 95, 110, 50, 85, 60),     # 425 -> 475
    "MAROWAK_ALOLA": (75, 95, 110, 50, 85, 60),     # 425 -> 475
    "FARFETCHD":     (65, 105, 75, 58, 72, 80),     # 377 -> 455
    # second batch (Heston 2026-12-05)
    "PAWNIARD":      (60, 100, 85, 40, 55, 70),     # 340 -> 410 (stays Pawniard until 52)
    "ONIX":          (55, 80, 160, 10, 55, 70),     # 385 -> 430 (Platinum Kaizo numbers)
    "MINCCINO":      (60, 70, 50, 40, 50, 85),      # 300 -> 355
    "SNOM":          (50, 30, 55, 70, 55, 30),      # 185 -> 290
    "HATENNA":       (55, 30, 55, 75, 65, 45),      # 265 -> 325
    "HATTREM":       (70, 45, 75, 100, 85, 55),     # 370 -> 430
    "HATTERENE":     (72, 90, 100, 136, 108, 29),   # 510 -> 535
    "MIENFOO":       (70, 90, 75, 55, 70, 55),      # 350 -> 415  bulky Regenerator brawler
    "MIENSHAO":      (65, 130, 60, 95, 60, 115),    # 510 -> 525  fast counter-sweeper
    "SEEDOT":        (60, 65, 65, 35, 45, 45),      # 220 -> 315
    "NUZLEAF":       (80, 95, 60, 60, 60, 75),      # 340 -> 430
    "SHIFTRY":       (95, 120, 70, 90, 70, 95),     # 480 -> 540  Sharpness slicer
}
ABILITIES = {
    # Keen Eye -> Super Luck (with a Leek every hit crits)
    "FARFETCHD": ("SUPER_LUCK", "INNER_FOCUS", "DEFIANT"),
    "MIENFOO":   ("REGENERATOR", "INNER_FOCUS", "RECKLESS"),
    "MIENSHAO":  ("RECKLESS", "REGENERATOR", "INNER_FOCUS"),
    # Sharpness guaranteed (slot 2 empty); Chlorophyll stays as the hidden slot so trainer sets that name it still build
    # v1.0.9 (Heston 2026-12-09): Early Bird out of the Ledyba line; an empty slot falls back to slot 1
    "LEDYBA":    ("SWARM", "NONE", "RATTLED"),
    "SEEDOT":    ("SHARPNESS", "NONE", "CHLOROPHYLL"),
    "NUZLEAF":   ("SHARPNESS", "NONE", "CHLOROPHYLL"),
    "SHIFTRY":   ("SHARPNESS", "NONE", "CHLOROPHYLL"),
}
# trainers that name an ability the species no longer has: species name in trainers.party, old, new
TRAINER_ABILITY = [("Farfetch'd", "Keen Eye", "Super Luck"), ("Farfetchd", "Keen Eye", "Super Luck")]
LEVEL_MOVES = {
    "sFarfetchdLevelUpLearnset": [(22, "LEAF_BLADE"), (26, "NIGHT_SLASH"), (34, "BRAVE_BIRD")],
    "sMienfooLevelUpLearnset":   [(18, "DRAIN_PUNCH"), (24, "BULK_UP")],
    "sMienshaoLevelUpLearnset":  [(1, "UPPER_HAND"), (1, "HIGH_JUMP_KICK"), (1, "KNOCK_OFF"), (1, "DRAIN_PUNCH"), (1, "BULK_UP")],
    "sNuzleafLevelUpLearnset":   [(16, "AIR_SLASH"), (20, "NIGHT_SLASH")],
    "sShiftryLevelUpLearnset":   [(1, "AIR_SLASH"), (1, "NIGHT_SLASH"), (56, "SACRED_SWORD")],
}
# moves taken out of a learnset (so the new early copy is the only one)
REMOVE_MOVES = {"sMienfooLevelUpLearnset": [(35, "DRAIN_PUNCH")], "sMienshaoLevelUpLearnset": [(66, "HIGH_JUMP_KICK")]}
# Leek (Farfetch'd) and Thick Club (Cubone/Marowak) on every tiered shop shelf from 2 badges (Heston 2026-12-05)

# ---- v1.0.8: the rest of the buff plan doc (Heston 2026-12-06 "Build all of it"), groups 1-6 ----
PLAN_STATS = {
    "METAPOD": (50, 20, 55, 25, 55, 30),  # total 235
    "KAKUNA": (45, 25, 50, 25, 55, 35),  # total 235
    "SILCOON": (50, 35, 55, 25, 55, 15),  # total 235
    "CASCOON": (50, 35, 55, 25, 55, 15),  # total 235
    "BUTTERFREE": (70, 45, 65, 90, 90, 85),  # total 445
    "BEAUTIFLY": (65, 50, 60, 115, 60, 95),  # total 445
    "DUSTOX": (80, 50, 90, 70, 110, 65),  # total 465
    "BEEDRILL": (65, 100, 50, 45, 80, 90),  # total 430
    "LEDYBA": (40, 50, 30, 40, 80, 55),  # total 295
    "LEDIAN": (55, 95, 50, 35, 110, 90),  # total 435
    "SPIDOPS": (70, 95, 92, 40, 86, 55),  # total 438
    "SURSKIT": (55, 30, 47, 65, 62, 65),  # total 324
    "MASQUERAIN": (70, 60, 62, 110, 82, 90),  # total 474
    "VOLBEAT": (75, 93, 75, 47, 85, 95),  # total 470
    "ILLUMISE": (75, 47, 75, 93, 85, 95),  # total 470
    "LOKIX": (71, 107, 78, 52, 65, 97),  # total 470
    "SENTRET": (35, 46, 34, 35, 45, 30),  # total 225
    "FURRET": (85, 76, 64, 45, 55, 95),  # total 420
    "PERSIAN": (65, 90, 60, 65, 65, 115),  # total 460
    "DELCATTY": (70, 80, 75, 55, 75, 105),  # total 460
    "PURUGLY": (86, 87, 72, 64, 64, 112),  # total 485
    "GUMSHOOS": (88, 110, 65, 55, 65, 60),  # total 443
    "BIBAREL": (79, 95, 70, 55, 70, 71),  # total 440
    "FEAROW": (65, 105, 70, 61, 61, 105),  # total 467
    "NOCTOWL": (100, 50, 70, 96, 96, 70),  # total 482
    "CHATOT": (76, 65, 55, 100, 62, 100),  # total 458
    "SPINDA": (80, 80, 80, 80, 80, 80),  # total 480
    "SMEARGLE": (60, 70, 75, 70, 85, 95),  # total 455
    "DELIBIRD": (65, 105, 60, 55, 65, 110),  # total 460
    "CASTFORM_NORMAL": (70, 60, 70, 105, 70, 95),  # total 470
    "KECLEON": (60, 90, 75, 60, 120, 60),  # total 465
    "LUVDISC": (80, 30, 80, 95, 90, 105),  # total 480
    "PLUSLE": (60, 50, 55, 105, 80, 110),  # total 460
    "MINUN": (70, 40, 65, 95, 95, 100),  # total 465
    "DEDENNE": (67, 58, 67, 91, 77, 101),  # total 461
    "TOGEDEMARU": (75, 98, 78, 40, 83, 96),  # total 470
    "CARNIVINE": (74, 110, 77, 80, 77, 75),  # total 493
    "TROPIUS": (105, 80, 90, 72, 92, 51),  # total 490
    "SEVIPER": (73, 110, 60, 70, 60, 95),  # total 468
    "CORSOLA": (65, 75, 105, 65, 105, 35),  # total 450
    "HEATMOR": (85, 102, 70, 105, 70, 72),  # total 504
    "WUGTRIO": (55, 105, 55, 50, 70, 120),  # total 455
    "QWILFISH": (75, 100, 90, 55, 55, 85),  # total 460
    "SEAKING": (80, 105, 70, 65, 80, 80),  # total 480
    "LUMINEON": (69, 60, 76, 90, 86, 96),  # total 477
    "SOLROCK": (90, 110, 85, 45, 65, 75),  # total 470
    "LUNATONE": (90, 45, 65, 110, 85, 75),  # total 470
    "MARACTUS": (75, 86, 77, 106, 77, 60),  # total 481
    "SHUPPET": (44, 85, 35, 63, 33, 45),  # total 305
    "BANETTE": (64, 125, 65, 83, 63, 75),  # total 475
    "DUSKNOIR": (85, 110, 120, 45, 120, 45),  # total 525
    "COFAGRIGUS": (75, 50, 145, 95, 105, 30),  # total 500
    "BEHEEYEM": (85, 75, 85, 125, 95, 30),  # total 495
    "GRUMPIG": (80, 45, 65, 105, 110, 85),  # total 490
    "JUMPLUFF": (75, 80, 70, 55, 95, 115),  # total 490
    "ELDEGOSS": (75, 50, 90, 90, 120, 60),  # total 485
    "CACTURNE": (70, 115, 70, 115, 70, 55),  # total 495
    "SHIINOTIC": (70, 45, 90, 100, 100, 30),  # total 435
    "SLUGMA": (55, 40, 60, 70, 55, 20),  # total 300
    "MAGCARGO": (75, 50, 120, 105, 90, 30),  # total 470
    "SANDSLASH": (75, 110, 120, 25, 65, 65),  # total 460
    "SANDSLASH_ALOLA": (75, 110, 120, 25, 65, 75),  # total 470
    "BASTIODON": (80, 72, 168, 27, 138, 30),  # total 515
    "CRADILY": (86, 81, 107, 81, 117, 43),  # total 515
    "NOIBAT": (40, 45, 45, 65, 50, 70),  # total 315
    "BRAMBLIN": (50, 75, 40, 45, 45, 70),  # total 325
    "SINISTEA_PHONY": (50, 45, 55, 84, 64, 55),  # total 353
    "SMOLIV": (50, 35, 50, 65, 55, 30),  # total 285
    "JIGGLYPUFF": (115, 45, 38, 60, 55, 20),  # total 333
    "WIGGLYTUFF": (140, 70, 65, 85, 70, 45),  # total 475
    "BRONZOR": (67, 54, 96, 44, 96, 23),  # total 380
    "CASTFORM_SUNNY": (70, 60, 70, 105, 70, 95),  # total 470
    "CASTFORM_RAINY": (70, 60, 70, 105, 70, 95),  # total 470
    "CASTFORM_SNOWY": (70, 60, 70, 105, 70, 95),  # total 470
    "SINISTEA_ANTIQUE": (50, 45, 55, 84, 64, 55),  # total 353
}
PLAN_ABILITIES = {
    "BEAUTIFLY": ("TINTED_LENS", "SWARM", "SHIELD_DUST"),
    "LEDIAN": ("IRON_FIST", "NONE", "SWARM"),  # Early Bird removed (Heston 2026-12-09)
    "VOLBEAT": ("PRANKSTER", "SWARM", "ILLUMINATE"),
    "ILLUMISE": ("PRANKSTER", "TINTED_LENS", "OBLIVIOUS"),
    "FURRET": ("FUR_COAT", "KEEN_EYE", "FRISK"),
    "PERSIAN": ("TECHNICIAN", "LIMBER", "UNNERVE"),
    "DELCATTY": ("WONDER_SKIN", "CUTE_CHARM", "NORMALIZE"),
    "PURUGLY": ("DEFIANT", "THICK_FAT", "OWN_TEMPO"),
    "GUMSHOOS": ("ADAPTABILITY", "STRONG_JAW", "STAKEOUT"),
    "BIBAREL": ("SIMPLE", "UNAWARE", "MOODY"),
    "FEAROW": ("SNIPER", "SUPER_LUCK", "KEEN_EYE"),
    "NOCTOWL": ("TINTED_LENS", "INSOMNIA", "KEEN_EYE"),
    "CHATOT": ("PUNK_ROCK", "KEEN_EYE", "BIG_PECKS"),
    "SPINDA": ("CONTRARY", "OWN_TEMPO"),
    "SMEARGLE": ("TECHNICIAN", "OWN_TEMPO", "MOODY"),
    "DELIBIRD": ("SKILL_LINK", "VITAL_SPIRIT", "INSOMNIA"),
    "KECLEON": ("PROTEAN", "COLOR_CHANGE"),
    "LUVDISC": ("HYDRATION", "REGENERATOR", "SWIFT_SWIM"),
    "PLUSLE": ("LIGHTNING_ROD", "PLUS"),
    "MINUN": ("VOLT_ABSORB", "MINUS"),
    "TROPIUS": ("HARVEST", "CHLOROPHYLL", "SOLAR_POWER"),
    "CORSOLA": ("REGENERATOR", "NATURAL_CURE", "HUSTLE"),
    "QWILFISH": ("INTIMIDATE", "POISON_POINT", "SWIFT_SWIM"),
    "SEAKING": ("SWIFT_SWIM", "LIGHTNING_ROD", "WATER_VEIL"),
    "SOLROCK": ("LEVITATE", "DROUGHT"),
    "MARACTUS": ("STORM_DRAIN", "WATER_ABSORB", "CHLOROPHYLL"),
    "BEHEEYEM": ("ANALYTIC", "SYNCHRONIZE", "TELEPATHY"),
    "ELDEGOSS": ("REGENERATOR", "COTTON_DOWN", "EFFECT_SPORE"),
    "CACTURNE": ("SAND_RUSH", "WATER_ABSORB"),
    "LURANTIS": ("CONTRARY", "LEAF_GUARD"),
    "SANDSLASH": ("SAND_RUSH", "SAND_FORCE"),
    "SANDSLASH_ALOLA": ("SLUSH_RUSH", "ICE_BODY"),
}
PLAN_LEVEL_MOVES = {
    "sButterfreeLevelUpLearnset": [(30, "QUIVER_DANCE"), (26, "TAILWIND"), (40, "HURRICANE")],
    "sBeautiflyLevelUpLearnset": [(30, "QUIVER_DANCE"), (40, "HURRICANE"), (28, "BUG_BUZZ")],
    "sDustoxLevelUpLearnset": [(24, "ROOST"), (34, "QUIVER_DANCE"), (40, "SLUDGE_BOMB")],
    "sBeedrillLevelUpLearnset": [(20, "FIRST_IMPRESSION"), (24, "U_TURN")],
    "sLedianLevelUpLearnset": [(18, "MACH_PUNCH"), (26, "DRAIN_PUNCH"), (30, "THUNDER_PUNCH"), (30, "ICE_PUNCH"), (30, "FIRE_PUNCH")],
    "sSpidopsLevelUpLearnset": [(20, "STICKY_WEB"), (24, "FIRST_IMPRESSION"), (28, "SILK_TRAP")],
    "sMasquerainLevelUpLearnset": [(30, "QUIVER_DANCE"), (38, "HURRICANE")],
    "sVolbeatLevelUpLearnset": [(28, "LUNGE"), (24, "U_TURN")],
    "sIllumiseLevelUpLearnset": [(28, "BUG_BUZZ"), (24, "WISH")],
    "sLokixLevelUpLearnset": [(28, "SUCKER_PUNCH")],
    "sFurretLevelUpLearnset": [(30, "KNOCK_OFF"), (26, "U_TURN")],
    "sPersianLevelUpLearnset": [(30, "U_TURN"), (34, "KNOCK_OFF")],
    "sPuruglyLevelUpLearnset": [(34, "U_TURN"), (38, "SUCKER_PUNCH")],
    "sBibarelLevelUpLearnset": [(20, "CURSE"), (15, "AQUA_JET")],
    "sFearowLevelUpLearnset": [(30, "DRILL_RUN")],
    "sNoctowlLevelUpLearnset": [(24, "CALM_MIND"), (20, "ROOST"), (34, "HURRICANE")],
    "sChatotLevelUpLearnset": [(40, "BOOMBURST"), (30, "NASTY_PLOT")],
    "sSpindaLevelUpLearnset": [(30, "SUPERPOWER"), (24, "DRAIN_PUNCH")],
    "sSmeargleLevelUpLearnset": [(21, "SPORE"), (31, "STICKY_WEB"), (41, "STEALTH_ROCK"), (51, "SHELL_SMASH")],
    "sDelibirdLevelUpLearnset": [(1, "ICICLE_SPEAR"), (1, "ICE_SHARD"), (40, "BRAVE_BIRD")],
    "sKecleonLevelUpLearnset": [(1, "SHADOW_SNEAK"), (30, "KNOCK_OFF"), (35, "DRAIN_PUNCH")],
    "sLuvdiscLevelUpLearnset": [(1, "DRAINING_KISS"), (1, "WISH"), (1, "CALM_MIND"), (1, "MOONBLAST")],
    "sMinunLevelUpLearnset": [(20, "WISH")],
    "sCarnivineLevelUpLearnset": [(40, "POWER_WHIP")],
    "sTropiusLevelUpLearnset": [(30, "DRAGON_DANCE")],
    "sSeviperLevelUpLearnset": [(30, "COIL"), (20, "GLARE")],
    "sHeatmorLevelUpLearnset": [(30, "SUCKER_PUNCH")],
    "sLunatoneLevelUpLearnset": [(40, "MOONBLAST")],
    "sBanetteLevelUpLearnset": [(1, "SHADOW_SNEAK"), (40, "GUNK_SHOT")],
    "sCacturneLevelUpLearnset": [(1, "SPIKY_SHIELD"), (30, "SUCKER_PUNCH")],
    "sSandslashLevelUpLearnset": [(20, "RAPID_SPIN"), (30, "KNOCK_OFF")],
    "sSandslashAlolaLevelUpLearnset": [(1, "RAPID_SPIN")],
    "sBastiodonLevelUpLearnset": [(30, "BODY_PRESS")],
}
TYPES = {"LUVDISC": ("WATER", "FAIRY")}
EVO_LEVELS = {  # target species: new level (from its pre-evolution)
    "FROSMOTH": 30,
    "NOIVERN": 40,
    "GALVANTULA": 24,
    "ESPATHRA": 28,
    "MORGREM": 24,
    "GRIMMSNARL": 36,
    "HATTREM": 24,
    "HATTERENE": 36,
    "BRAMBLEGHAST": 26,
    "DOUBLADE": 30,
    "BRONZONG": 30,
    "CLAYDOL": 30,
    "KLANG": 30,
    "KLINKLANG": 42,
    "LAMPENT": 32,
    "VANILLISH": 30,
    "VANILLUXE": 40,
    "MIENSHAO": 40,
    "DRAGALGE": 40,
    "TOXAPEX": 34,
    "BEHEEYEM": 36,
    "PURUGLY": 35,
    "BISHARP": 42,
    "KINGAMBIT": 56,
    "VOLCARONA": 52,
}
STATS.update(PLAN_STATS); ABILITIES.update(PLAN_ABILITIES); LEVEL_MOVES.update(PLAN_LEVEL_MOVES)

# ---- v1.0.12: tier re-check follow-up (Heston 2026-12-10, "I want Ledian to be at least a C") ----
# Re-rated on v1.0.11: Ledian F/F -> B/B/C, Seviper F/F -> C/C, Lurantis back to B/D/D, Arboliva D/D/C, Frosmoth D/D/C.
STATS.update({
    "LEDIAN":   (70, 110, 65, 35, 110, 95),    # 435 -> 485  boxing ladybug that can take a hit
    "SEVIPER":  (80, 115, 65, 70, 65, 95),     # 468 -> 490  physical poisoner
    "LURANTIS": (75, 115, 95, 80, 95, 65),     # 480 -> 525
    "DOLLIV":   (62, 53, 70, 88, 83, 40),      # 354 -> 396
    "ARBOLIVA": (85, 69, 95, 125, 109, 55),    # 510 -> 538
})
ABILITIES.update({
    "SNOM":     ("ICE_SCALES", "NONE", "SHIELD_DUST"),   # Ice Scales guaranteed (halves special damage)
    "FROSMOTH": ("ICE_SCALES", "NONE", "SHIELD_DUST"),
})
for _ls, _mv in {
    "sLedianLevelUpLearnset":   [(22, "LEECH_LIFE"), (34, "LUNGE"), (38, "DUAL_WINGBEAT")],
    "sSeviperLevelUpLearnset":  [(24, "POISON_JAB"), (36, "SUCKER_PUNCH"), (44, "GUNK_SHOT")],
    "sDollivLevelUpLearnset":   [(28, "HYPER_VOICE")],
    "sArbolivaLevelUpLearnset": [(1, "HYPER_VOICE"), (36, "EARTH_POWER")],
}.items():
    LEVEL_MOVES[_ls] = LEVEL_MOVES.get(_ls, []) + _mv

# ---- v1.1.0: Scolipede line (Heston 2026-12-16 "make Scolipede & Mega Scolipede an A tier mon ... attainable in
# the early-mid stages"). Venipede is wild on Route 102 (missing-species.py), Whirlipede at 18, Scolipede at 26,
# Scolipite in the first Mega tier (badge 5). Speed Boost guaranteed on every stage, Mega included.
# Rated with the power-rating tool on the v1.1.0 build: A early / A mid / A late (tool can't see Speed Boost).
STATS.update({
    "VENIPEDE":       (45, 60, 65, 30, 45, 65),     # 260 -> 310
    "WHIRLIPEDE":     (55, 75, 105, 40, 79, 56),    # 360 -> 410  Speed Boost + Iron Defense wall
    "SCOLIPEDE":      (75, 115, 95, 55, 75, 112),   # 485 -> 527
    "SCOLIPEDE_MEGA": (75, 140, 139, 55, 99, 77),   # 585 -> 585  same total, more HP/Speed, less SpA (Speed Boost does the rest)
})
ABILITIES.update({
    "VENIPEDE":       ("SPEED_BOOST", "NONE", "POISON_POINT"),
    "WHIRLIPEDE":     ("SPEED_BOOST", "NONE", "POISON_POINT"),
    "SCOLIPEDE":      ("SPEED_BOOST", "NONE", "POISON_POINT"),
    "SCOLIPEDE_MEGA": ("SPEED_BOOST", "SPEED_BOOST", "SPEED_BOOST"),   # was Shell Armor
})
for _ls, _mv in {
    "sVenipedeLevelUpLearnset":   [(9, "BUG_BITE"), (18, "POISON_JAB")],
    "sWhirlipedeLevelUpLearnset": [(1, "BUG_BITE"), (1, "POISON_JAB"), (22, "LEECH_LIFE")],
    "sScolipedeLevelUpLearnset":  [(1, "POISON_JAB"), (1, "LEECH_LIFE"), (34, "SWORDS_DANCE"), (40, "MEGAHORN"), (46, "EARTHQUAKE")],
}.items():
    LEVEL_MOVES[_ls] = LEVEL_MOVES.get(_ls, []) + _mv
EVO_LEVELS.update({"WHIRLIPEDE": 18, "SCOLIPEDE": 26})   # was 22 / 30: Scolipede by Brian's cap (26)

SHOP_ITEMS = ["ITEM_LEEK", "ITEM_THICK_CLUB"]
FIELDS = ["baseHP", "baseAttack", "baseDefense", "baseSpAttack", "baseSpDefense", "baseSpeed"]

done = set()
for path in sorted(glob.glob("src/data/pokemon/species_info/gen_*_families.h")):
    src = open(path).read(); orig = src
    for sp in list(STATS) + list(ABILITIES):
        m = re.search(r"\[SPECIES_%s\]\s*=\s*\{" % sp, src)
        if not m: continue
        start = m.end(); end = src.find("\n    },", start)
        block = src[start:end]
        if sp in STATS:
            for f, v in zip(FIELDS, STATS[sp]):
                block, n = re.subn(r"(\.%s\s*=\s*)[^,\n]+," % f, r"\g<1>%d," % v, block, count=1)
                if n != 1: sys.exit("stat-buffs: %s.%s not found" % (sp, f))
        if sp in ABILITIES:
            block, n = re.subn(r"\.abilities\s*=\s*\{[^}]*\}",
                               ".abilities = { %s }" % ", ".join("ABILITY_" + a for a in ABILITIES[sp]), block)  # every #if branch
            if n < 1: sys.exit("stat-buffs: %s abilities not found" % sp)
        src = src[:start] + block + src[end:]
        done.add(sp)
    if src != orig:
        open(path, "w").write(src)
# types and evolution levels
for path in sorted(glob.glob("src/data/pokemon/species_info/gen_*_families.h")):
    src = open(path).read(); orig = src
    for sp, ty in TYPES.items():
        m = re.search(r"\[SPECIES_%s\]\s*=\s*\{" % sp, src)
        if not m: continue
        start = m.end(); end = src.find("\n    },", start)
        block, n = re.subn(r"\.types\s*=\s*MON_TYPES\([^)]*\)", ".types = MON_TYPES(%s)" % ", ".join("TYPE_" + t for t in ty), src[start:end])
        if n < 1: sys.exit("stat-buffs: %s types not found" % sp)
        src = src[:start] + block + src[end:]; done.add("type:" + sp)
    for tgt, lvl in EVO_LEVELS.items():
        src, n = re.subn(r"(\{EVO_LEVEL, )\d+(, SPECIES_%s[,}])" % tgt, r"\g<1>%d\g<2>" % lvl, src)
        if n: done.add("evo:" + tgt)
    if src != orig:
        open(path, "w").write(src)
for tgt in EVO_LEVELS:
    if "evo:" + tgt not in done: sys.exit("stat-buffs: no level evolution into %s" % tgt)
for sp in TYPES:
    if "type:" + sp not in done: sys.exit("stat-buffs: %s not found for type change" % sp)
done = {d for d in done if ":" not in d}
missing = (set(STATS) | set(ABILITIES)) - done
if missing: sys.exit("stat-buffs: species not found: %s" % sorted(missing))

for name, adds in LEVEL_MOVES.items():
    hit = 0
    for path in sorted(glob.glob("src/data/pokemon/level_up_learnsets/gen_*.h")):
        src = open(path).read()
        m = re.search(r"(static const struct LevelUpMove %s\[\] = \{\n)(.*?)(    LEVEL_UP_END)" % name, src, re.S)
        if not m: continue
        rows = re.findall(r"LEVEL_UP_MOVE\(\s*(\d+),\s*MOVE_(\w+)\)", m.group(2))
        moves = [(int(l), mv) for l, mv in rows if (int(l), mv) not in REMOVE_MOVES.get(name, [])]
        new_mv = {mv for _, mv in adds}
        moves = [x for x in moves if x[1] not in new_mv]  # a planned move replaces any later copy
        moves += list(adds)
        moves.sort(key=lambda x: x[0])
        body = "".join("    LEVEL_UP_MOVE(%2d, MOVE_%s),\n" % (l, mv) for l, mv in moves)
        src = src[:m.start(2)] + body + src[m.end(2):]
        open(path, "w").write(src); hit += 1
    if not hit: sys.exit("stat-buffs: learnset %s not found" % name)

shops = 0
for p in sorted(glob.glob("data/maps/*/scripts.inc")):
    t = open(p).read()
    if "_Badge2:" not in t or "FLAG_BADGE02_GET" not in t: continue
    def _add(m):
        body = m.group(1)
        extra = "".join("\t.2byte %s\n" % i for i in SHOP_ITEMS if i not in body)
        return body + extra + m.group(2)
    t2 = re.sub(r"(_Badge\d+:\n(?:\t\.2byte \w+\n)+)(\tpokemartlistend)", _add, t)
    if t2 != t: open(p, "w").write(t2); shops += 1
print("stat-buffs: Leek + Thick Club added to %d shop files" % shops)

tp = "src/data/trainers.party"
t = open(tp).read(); fixed = 0
for species, old, new in TRAINER_ABILITY:
    pat = re.compile(r"(^%s\b[^\n]*\n(?:[^\n=]+\n)*?Ability: )%s$" % (re.escape(species), re.escape(old)), re.M)
    t, n = pat.subn(r"\g<1>%s" % new, t); fixed += n
# Any trainer Pokemon whose "Ability:" line names an ability its species no longer has gets the new first ability
def _key(name):
    name = re.sub(r"\s*\((M|F)\)\s*$", "", name.split(" @ ")[0].strip())
    m = re.match(r".*\(([^()]+)\)$", name)          # Nickname (Species)
    if m: name = m.group(1)
    return re.sub(r"[^A-Z0-9_]", "", name.upper().replace("-", "_").replace(" ", "_"))
ALIAS = {"CASTFORM": "CASTFORM_NORMAL", "SINISTEA": "SINISTEA_PHONY"}
_ab = lambda a: a.upper().replace(" ", "_").replace("-", "_")
parts = re.split(r"(\n\n)", t); fixed_list = []
for i, chunk in enumerate(parts):
    lines = chunk.split("\n")
    if not lines or lines[0].startswith(("=", "/", "*", "Name:")): continue
    k = _key(lines[0]); k = ALIAS.get(k, k)
    if k not in ABILITIES: continue
    for j, ln in enumerate(lines):
        if ln.startswith("Ability: ") and _ab(ln[9:].strip()) not in ABILITIES[k]:
            new = ABILITIES[k][0].replace("_", " ").title()
            fixed_list.append("%s: %s -> %s" % (k, ln[9:].strip(), new)); lines[j] = "Ability: " + new; fixed += 1
    parts[i] = "\n".join(lines)
t = "".join(parts)
for f in sorted(set(fixed_list)): print("stat-buffs: trainer ability", f, "x%d" % fixed_list.count(f))

# Trainer Pokemon re-checked for the v1.0.8 kits: the species whose new job IS the ability get it on trainer
# teams too, and moves that clash with the new kit (or with the moved stats) are swapped.
TRAINER_KIT = {
    "KECLEON":  ("Protean", {}, []),
    "SPINDA":   ("Contrary", {"Teeter Dance": ["Superpower", "Drain Punch"], "Toxic": ["Superpower", "Drain Punch"],
                              "Skill Swap": ["Superpower", "Drain Punch"], "Hypnosis": ["Drain Punch", "Superpower"]}, []),
    "LURANTIS": ("Contrary", {"Swords Dance": ["Leaf Storm"]}, []),
    "LEDIAN":   ("Iron Fist", {"Baton Pass": ["Mach Punch"], "Agility": ["Drain Punch"], "Bug Buzz": ["Ice Punch"], "Air Slash": ["Thunder Punch"]}, []),
    "DELIBIRD": ("Skill Link", {"Present": ["Icicle Spear"]}, ["Ice Shard", "Brave Bird"]),
    "CHATOT":   ("Punk Rock", {"Echoed Voice": ["Boomburst"], "Swagger": ["Nasty Plot"]}, []),
    "BEAUTIFLY": ("Tinted Lens", {}, []),
    "SEVIPER":  (None, {"Venoshock": ["Poison Jab"], "Flamethrower": ["Crunch"], "Giga Drain": ["Earthquake"]}, []),
    "LUVDISC":  (None, {"Tera Blast": ["Draining Kiss"], "Soak": ["Moonblast"], "Baby-Doll Eyes": ["Draining Kiss"]}, []),
}
kit_n = 0
parts = re.split(r"(\n\n)", t)
for i, chunk in enumerate(parts):
    lines = chunk.split("\n")
    if not lines or lines[0].startswith(("=", "/", "*", "Name:")): continue
    k = _key(lines[0])
    if k not in TRAINER_KIT: continue
    ab, swap, fill = TRAINER_KIT[k]; before = list(lines)
    if ab:
        if any(l.startswith("Ability: ") for l in lines): lines = ["Ability: " + ab if l.startswith("Ability: ") else l for l in lines]
        else: lines.insert(1, "Ability: " + ab)
    moves = [l[2:] for l in lines if l.startswith("- ")]
    if moves:
        new = []
        for m in moves:
            for c in swap.get(m, [m]):
                if c not in new and c not in moves[len(new) + 1:] or c == m:
                    new.append(c); break
            else: new.append(m)
        for f in fill:
            if len(new) < 4 and f not in new: new.append(f)
        lines = [l for l in lines if not l.startswith("- ")] + ["- " + m for m in new]
    if lines != before: kit_n += 1; parts[i] = "\n".join(lines)
t = "".join(parts)
print("stat-buffs: %d trainer Pokemon re-kitted" % kit_n)
open(tp, "w").write(t)
print("stat-buffs: %d species, %d learnsets, %d trainer abilities updated" % (len(done), len(LEVEL_MOVES), fixed))
