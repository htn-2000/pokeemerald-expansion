#!/usr/bin/env python3
"""Rattata and Raticate buff, regular and Alolan forms. Run from the pokeemerald-expansion folder.

- both Rattata forms evolve at level 18 (was 20)
- Raticate: Attack 81 -> 101, Speed 97 -> 107
- Alolan Raticate: Attack 71 -> 91, Speed 77 -> 87
- the regular line learns Hyper Fang at level 16 (the Alolan line already did)

Safe to run again.
"""
import re
from pathlib import Path

SPECIES = Path("src/data/pokemon/species_info/gen_1_families.h")
LEARNSETS = Path("src/data/pokemon/level_up_learnsets/gen_9.h")


def sub_once(pattern, repl, text):
    text, n = re.subn(pattern, repl, text, count=1, flags=re.S)
    assert n == 1, pattern
    return text


text = SPECIES.read_text()
for species, attack, speed in (("RATICATE", 101, 107), ("RATICATE_ALOLA", 91, 87)):
    text = sub_once(r"\{EVO_LEVEL, \d+, SPECIES_%s\}" % species, "{EVO_LEVEL, 18, SPECIES_%s}" % species, text)
    for stat, value in (("Attack", attack), ("Speed", speed)):
        text = sub_once(r"(\[SPECIES_%s\] =\n    \{(?:(?!\n    \},).)*?\.base%s +=) \d+," % (species, stat),
                        r"\g<1> %d," % value, text)
SPECIES.write_text(text)

text = LEARNSETS.read_text()
HYPER_FANG = "    LEVEL_UP_MOVE(16, MOVE_HYPER_FANG),\n"
for name in ("Rattata", "Raticate"):
    block = re.search(r"s%sLevelUpLearnset\[\] = \{.*?\n\};" % name, text, re.S)
    if HYPER_FANG not in block[0]:
        new = sub_once(r"(    LEVEL_UP_MOVE\(16, MOVE_TAKE_DOWN\),\n)", r"\g<1>" + HYPER_FANG, block[0])
        text = text[:block.start()] + new + text[block.end():]
LEARNSETS.write_text(text)
print("Rattata and Raticate: done")
