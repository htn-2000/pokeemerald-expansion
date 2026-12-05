# Rough-draft testing aid (2026-12-01): the player starts with ONE Rare Candy that is never used up.
# Your settings already stop Rare Candies at the current level cap (B_RARE_CANDY_CAP TRUE in apply-settings.sh),
# so it levels a Pokemon up to the cap and no further. Remove this script for the real release.
# Run from the pokeemerald-expansion folder: python3 /path/to/infinite-candy.py
import re

def edit(path, old, new, count=1):
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == count, "%s: expected %d match(es) of %r" % (path, count, old)
    open(path, "w", encoding="utf-8").write(s.replace(old, new))

# 1. Give one Rare Candy the moment the player steps off the moving truck in Littleroot (both genders).
#    (An earlier version added it in src/new_game.c; the expansion's new-game setup drops it, so that line is removed.)
src = open("src/new_game.c", encoding="utf-8").read()
src = src.replace("    AddBagItem(ITEM_RARE_CANDY, 1); // rough-draft testing: never used up\n", "")
open("src/new_game.c", "w", encoding="utf-8").write(src)
p = "data/maps/LittlerootTown/scripts.inc"
s = open(p, encoding="utf-8").read()
if "ITEM_RARE_CANDY" not in s:
    for g in ["Male", "Female"]:
        old = "LittlerootTown_EventScript_StepOffTruck%s::\n\tlockall\n" % g
        assert s.count(old) == 1, old
        s = s.replace(old, old + "\tadditem ITEM_RARE_CANDY  @ rough-draft testing: never used up\n")
    open(p, "w", encoding="utf-8").write(s)

# 2. Using it never removes it from the bag.
p = "src/party_menu.c"
s = open(p, encoding="utf-8").read()
start = s.index("void ItemUseCB_RareCandy(u8 taskId, TaskFunc task)")
end = s.index("\n}\n", start)
body = s[start:end]
n = body.count("RemoveBagItem(gSpecialVar_ItemId, 1);")
assert n >= 1 or "if (gSpecialVar_ItemId != ITEM_RARE_CANDY)" in body, "Rare Candy removal not found"
if "if (gSpecialVar_ItemId != ITEM_RARE_CANDY)" not in body:
    body = body.replace("RemoveBagItem(gSpecialVar_ItemId, 1);",
                        "if (gSpecialVar_ItemId != ITEM_RARE_CANDY) RemoveBagItem(gSpecialVar_ItemId, 1);")
open(p, "w", encoding="utf-8").write(s[:start] + body + s[end:])
print("Infinite Rare Candy: you get it when you step off the truck in Littleroot.")
