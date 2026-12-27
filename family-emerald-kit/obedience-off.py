#!/usr/bin/env python3
"""Every Pokemon always obeys, whatever its level and however you got it (v1.1.11). Run from the pokeemerald-expansion folder.

- battle.h: new switch B_OBEDIENCE_CHECKS, set to FALSE
- battle_util.c: with the switch off, the badge check is skipped for caught, gifted and traded Pokemon
- RustboroCity: the line about traded Pokemon not obeying without badges now says that they listen

Safe to run again.
"""


def edit(path, old, new):
    s = open(path, encoding="utf-8").read()
    if new in s:
        print(f"{path}: already in")
        return
    assert s.count(old) == 1, f"{path}: expected text not found"
    open(path, "w", encoding="utf-8").write(s.replace(old, new))
    print(f"{path}: done")


CONFIG = "#define B_OBEDIENCE_MECHANICS           GEN_LATEST"
edit("include/config/battle.h", CONFIG,
     "#define B_OBEDIENCE_CHECKS              FALSE      // If FALSE, the player's Pokémon always obey, no matter their level, origin or the player's badges.\n" + CONFIG)

CHECK = "    if (gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_RECORDED_LINK))\n        return OBEYS;\n    if (BattlerHasAi(gBattlerAttacker))\n"
edit("src/battle_util.c", CHECK, "    if (!B_OBEDIENCE_CHECKS)\n        return OBEYS;\n" + CHECK)

edit("data/maps/RustboroCity/scripts.inc",
     '\t.string "But if you don\'t have certain GYM\\n"\n\t.string "BADGES, it may not obey you…$"\n',
     '\t.string "And it listens to you just like one\\n"\n\t.string "you raised yourself.$"\n')
