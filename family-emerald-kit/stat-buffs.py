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
        have = {mv for _, mv in moves}
        moves += [(l, mv) for l, mv in adds if mv not in have]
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
open(tp, "w").write(t)
print("stat-buffs: %d species, %d learnsets, %d trainer abilities updated" % (len(done), len(LEVEL_MOVES), fixed))
