#!/usr/bin/env python3
"""Easier catching (Heston 2026-12-24, v1.1.2 and v2.0.1).

1. False Swipe is a level 1 move for many more Pokemon, so the move relearner always offers it.
2. Starters, pseudo-legendaries, legendaries, mythicals, Ultra Beasts and Paradox Pokemon are
   about 2.5 times easier to catch (the real chance per ball, not just the number in the data).
3. A Safari Zone game lasts 1,000 steps instead of 500.

Run from the pokeemerald-expansion folder:  python3 /path/to/catching.py
"""
import glob, json, os, re, sys

if not os.path.exists("src/data/pokemon/species_info.h"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")

def read(p): return open(p, encoding="utf-8").read()
def write(p, t): open(p, "w", encoding="utf-8").write(t)

SAFARI = "src/safari_zone.c"
if "gSafariZoneStepCounter = 1000;" in read(SAFARI):
    sys.exit("catching.py was already applied.")

# ---- species data -----------------------------------------------------------
FILES = sorted(glob.glob("src/data/pokemon/species_info/*.h"))
SPLIT = re.compile(r"(?m)^(?=[ \t]*\[SPECIES_\w+\][ \t]*=|#define \w+)")
HEAD = re.compile(r"\s*(?:\[SPECIES_(\w+)\]|#define (\w+))")
blocks = {f: SPLIT.split(read(f)) for f in FILES}

def name_of(block):
    m = HEAD.match(block)
    return (m[1] or m[2]) if m else None

# ---- 1. False Swipe ---------------------------------------------------------
# Every Pokemon that can learn it in the official games (all_learnables.json), plus these
# clawed, bladed, beaked or fist-fighting families, picked so each part of the game has some.
EXTRA = """TREECKO ZIGZAGOON ZIGZAGOON_GALAR BIDOOF STARLY TAILLOW FLETCHLING POOCHYENA SENTRET YUNGOOS
SHINX TOTODILE BUIZEL TEDDIURSA DRILBUR MACHOP MANKEY TYROGUE RIOLU MIENFOO SCRAGGY RUFFLET ZORUA
ZORUA_HISUI GLAMEOW PURRLOIN SPRIGATITO CHIMCHAR LITTEN SCORBUNNY NYMBLE DWEBBLE KABUTO DURANT
KLAWF ROCKRUFF FARFETCHD_GALAR MEOWTH_ALOLA SANDSHREW_ALOLA CHARCADET SMEARGLE""".split()

evolves = {}
learnset = {}
for parts in blocks.values():
    for b in parts:
        n = name_of(b)
        if not n:
            continue
        evolves[n] = re.findall(r"\{EVO_\w+,[^{}]*?SPECIES_(\w+)", b)
        m = re.search(r"\.levelUpLearnset\s*=\s*(s\w+LevelUpLearnset)", b)
        if m:
            learnset[n] = m[1]

official = [s for s, mv in json.loads(read("src/data/pokemon/all_learnables.json")).items()
            if "MOVE_FALSE_SWIPE" in mv]
want, todo = set(), official + EXTRA
missing = []
while todo:
    s = todo.pop()
    if s in want:
        continue
    want.add(s)
    todo += evolves.get(s, [])
arrays = set()
for s in want:
    if s in learnset:
        arrays.add(learnset[s])
    else:  # species written as forms, such as AEGISLASH_SHIELD, or through a macro
        forms = {v for k, v in learnset.items() if k.startswith(s + "_")}
        arrays |= forms
        if not forms: missing.append(s)

LS = "src/data/pokemon/level_up_learnsets/gen_9.h"
text = read(LS)
arrays |= {m[1] for m in re.finditer(r"(s\w+LevelUpLearnset)\[\] = \{([^;]*)\};", text) if "MOVE_FALSE_SWIPE" in m[2]}
added = moved = 0
def patch(m):
    global added, moved
    if m[2] not in arrays:
        return m[0]
    lines = m[3].split("\n")
    kept = [l for l in lines if "MOVE_FALSE_SWIPE)" not in l]
    if len(kept) == len(lines): added += 1
    else: moved += 1
    # First of the level 1 moves: a wild Pokemon with four other moves never keeps it.
    i = next(i for i, l in enumerate(kept) if re.search(r"LEVEL_UP_MOVE\(\s*[1-9]|LEVEL_UP_END", l))
    kept.insert(i, "    LEVEL_UP_MOVE( 1, MOVE_FALSE_SWIPE),")
    return m[1] + "\n".join(kept) + m[4]
text = re.sub(r"(static const struct LevelUpMove (s\w+LevelUpLearnset)\[\] = \{)([^;]*)(\};)", patch, text)
write(LS, text)

# ---- 2. Catch rates ---------------------------------------------------------
# The game rounds down a lot at tiny catch rates, so these are chosen from the real odds.
RATE = {3: 7, 5: 10, 6: 15, 10: 23, 30: 75, 45: 112, 50: 120}
def new_rate(r): return RATE.get(r, min(255, round(r * 2.5)))

STARTERS = """BULBASAUR CHARMANDER SQUIRTLE CHIKORITA CYNDAQUIL TOTODILE TREECKO TORCHIC MUDKIP TURTWIG
CHIMCHAR PIPLUP SNIVY TEPIG OSHAWOTT CHESPIN FENNEKIN FROAKIE ROWLET LITTEN POPPLIO GROOKEY SCORBUNNY
SOBBLE SPRIGATITO FUECOCO QUAXLY""".split()
PSEUDOS = "DRATINI LARVITAR BAGON BELDUM GIBLE DEINO GOOMY JANGMO_O DREEPY FRIGIBAX".split()
line, todo = set(), STARTERS + PSEUDOS
while todo:
    s = todo.pop()
    if s not in line:
        line.add(s)
        todo += evolves.get(s, [])
unknown = [s for s in STARTERS + PSEUDOS + EXTRA if s not in evolves]
if unknown:
    sys.exit(f"Species not found: {unknown}")
FORMS = r"(?:_(?:MEGA|GMAX|MEGA_[XYZ]|HISUI|ASH|BATTLE_BOND|TOTEM|PARTNER))?$"
line_re = re.compile("(?:" + "|".join(sorted(line, key=len, reverse=True)) + ")" + FORMS)
FLAG = re.compile(r"\.is(?:RestrictedLegendary|SubLegendary|Mythical|UltraBeast|Paradox)\s*=\s*TRUE")
changed = {}
for f, parts in blocks.items():
    for i, b in enumerate(parts):
        n = name_of(b)
        if n and (FLAG.search(b) or line_re.match(n)):
            def sub(m):
                changed[n] = (int(m[2]), new_rate(int(m[2])))
                return m[1] + str(changed[n][1])
            parts[i] = re.sub(r"(\.catchRate\s*=\s*)(\d+)", sub, b)
    write(f, "".join(parts))

# ---- 3. Safari Zone ---------------------------------------------------------
def swap(path, old, new):
    t = read(path)
    if t.count(old) != 1:
        sys.exit(f"{path}: expected one {old!r}, found {t.count(old)}")
    write(path, t.replace(old, new))
swap(SAFARI, "gSafariZoneStepCounter = 500;", "gSafariZoneStepCounter = 1000;")
swap("data/scripts/safari_zone.inc", '"walked 500 steps.\\p"', '"walked 1,000 steps.\\p"')

print(f"False Swipe at level 1: {added} learnsets added, {moved} moved to level 1 ({added + moved} in all).")
if missing: print("  no learnset found for:", *sorted(missing))
print(f"Catch rates raised for {len(changed)} species entries. Safari Zone: 1,000 steps.")
if "-v" in sys.argv:
    print(sorted(arrays)); print(changed)
