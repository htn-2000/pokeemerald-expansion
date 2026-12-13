#!/usr/bin/env python3
"""Gift Pokemon: perfect IVs + their own met location (v1.0.3).

Every Pokemon the game GIVES you (givemon in a script, the starter from Birch's bag,
and gift eggs) gets 31 in every IV. Each gift also gets its own new place name as
its met location, so no gift shares an area with a wild first encounter (Nuzlocke):

  Starter (Treecko/Torchic/Mudkip)   BIRCH'S BAG
  Pawniard (Kip, Slateport)          KIP'S GIFT
  Onix (Tate, Mauville)              TATE'S GIFT
  Lileep / Anorith (fossil)          DEVON LAB
  Castform (Weather Institute)       WEATHER LAB
  Wynaut egg (Lavaridge)             HOT SPRINGS   (kept after hatching)
  Beldum (Tate's letter, post-game)  TATE'S LETTER
  Johto starters (post-game)         BIRCH'S LAB
  Mauville casino claim              GAME CORNER   (casino-claim.py adds its species)

The new place names are new map sections after TRAINER_HILL with no region-map square,
so they never show on the Town Map or as a map popup. Saves stay compatible.

Run from your pokeemerald-expansion folder (run-all.sh runs it before release-1.0).
"""
import json, os, sys

if not os.path.exists("data/event_scripts.s"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")

NEW_SECS = [
    ("MAPSEC_GIFT_BIRCHS_BAG",    "BIRCH'S BAG"),
    ("MAPSEC_GIFT_KIPS_GIFT",     "KIP'S GIFT"),
    ("MAPSEC_GIFT_TATES_GIFT",    "TATE'S GIFT"),
    ("MAPSEC_GIFT_DEVON_LAB",     "DEVON LAB"),
    ("MAPSEC_GIFT_WEATHER_LAB",   "WEATHER LAB"),
    ("MAPSEC_GIFT_HOT_SPRINGS",   "HOT SPRINGS"),
    ("MAPSEC_GIFT_TATES_LETTER",  "TATE'S LETTER"),
    ("MAPSEC_GIFT_BIRCHS_LAB",    "BIRCH'S LAB"),
    ("MAPSEC_GIFT_GAME_CORNER",   "GAME CORNER"),
]
GIFT_SPECIES = [
    ("TREECKO", "BIRCHS_BAG"), ("TORCHIC", "BIRCHS_BAG"), ("MUDKIP", "BIRCHS_BAG"),
    ("PAWNIARD", "KIPS_GIFT"), ("ONIX", "TATES_GIFT"),
    ("LILEEP", "DEVON_LAB"), ("ANORITH", "DEVON_LAB"),
    ("CASTFORM_NORMAL", "WEATHER_LAB"), ("CASTFORM", "WEATHER_LAB"),
    ("BELDUM", "TATES_LETTER"),
    ("CHIKORITA", "BIRCHS_LAB"), ("CYNDAQUIL", "BIRCHS_LAB"), ("TOTODILE", "BIRCHS_LAB"),
]

def sub(path, old, new, count=1):
    s = open(path).read()
    if old not in s:
        sys.exit(f"gift-ivs-metloc: anchor not found in {path}:\n{old[:120]}")
    open(path, "w").write(s.replace(old, new, count))

# 1. map sections ---------------------------------------------------------------
J = "src/data/region_map/region_map_sections.json"
d = json.load(open(J))
ids = [m["id"] for m in d["map_sections"]]
if NEW_SECS[0][0] in ids:
    sys.exit("gift-ivs-metloc: already applied.")
for sid, name in NEW_SECS:
    d["map_sections"].append({"id": sid, "name": name})
assert len(d["map_sections"]) < 0xFD, "map sections would hit METLOC_SPECIAL_EGG"
json.dump(d, open(J, "w"), indent=2)
open(J, "a").write("\n")

# 2. C helper in script_pokemon_util.c -----------------------------------------
P = "src/script_pokemon_util.c"
table = "\n".join(f"    {{SPECIES_{sp}, MAPSEC_GIFT_{sec}}}," for sp, sec in GIFT_SPECIES)
helper = f'''
// ---- Family Emerald: gift Pokemon bonuses (gift-ivs-metloc.py) ----
struct GiftMetLoc {{ u16 species; u8 mapsec; }};
static const struct GiftMetLoc sGiftMetLocs[] = {{
{table}
    // @@CASINO_GIFT_SPECIES@@
}};

static void FamilyGiftBonuses(struct Pokemon *mon)
{{
    u32 i;
    u8 iv = MAX_PER_STAT_IVS;
    u16 species = GetMonData(mon, MON_DATA_SPECIES);
    for (i = 0; i < NUM_STATS; i++)
        SetMonData(mon, MON_DATA_HP_IV + i, &iv);
    for (i = 0; i < ARRAY_COUNT(sGiftMetLocs); i++)
    {{
        if (sGiftMetLocs[i].species == species)
        {{
            metloc_u8_t loc = sGiftMetLocs[i].mapsec;
            SetMonData(mon, MON_DATA_MET_LOCATION, &loc);
            break;
        }}
    }}
    CalculateMonStats(mon);
}}
'''
sub(P, "u8 ScriptGiveEgg(enum Species species)\n", helper + "\nu8 ScriptGiveEgg(enum Species species)\n")
# gift eggs: perfect IVs, met location HOT SPRINGS (kept through hatching, see egg_hatch.c below)
sub(P, """    CreateEgg(&mon, species, TRUE);
    isEgg = TRUE;
    SetMonData(&mon, MON_DATA_IS_EGG, &isEgg);
""", """    CreateEgg(&mon, species, TRUE);
    isEgg = TRUE;
    SetMonData(&mon, MON_DATA_IS_EGG, &isEgg);
    {
        u32 i;
        u8 iv = MAX_PER_STAT_IVS;
        metloc_u8_t loc = MAPSEC_GIFT_HOT_SPRINGS;
        for (i = 0; i < NUM_STATS; i++)
            SetMonData(&mon, MON_DATA_HP_IV + i, &iv);
        SetMonData(&mon, MON_DATA_MET_LOCATION, &loc);
    }
""")
# givemon (player side)
sub(P, """    if (side == B_SIDE_PLAYER)
        return GiveScriptedMonToPlayer(&mon, slot);
""", """    if (side == B_SIDE_PLAYER)
    {
        FamilyGiftBonuses(&mon);
        return GiveScriptedMonToPlayer(&mon, slot);
    }
""")
# starter (ScriptGiveMon)
sub(P, """        SetMonData(&mon, MON_DATA_HELD_ITEM, heldItem);
    }

    return GiveScriptedMonToPlayer(&mon, PARTY_SIZE);""", """        SetMonData(&mon, MON_DATA_HELD_ITEM, heldItem);
    }
    FamilyGiftBonuses(&mon);

    return GiveScriptedMonToPlayer(&mon, PARTY_SIZE);""")

# 3. hatching keeps a gift egg's met location -----------------------------------
sub("src/egg_hatch.c", """    metLocation = GetCurrentRegionMapSectionId();
    SetMonData(mon, MON_DATA_MET_LOCATION, &metLocation);""", """    metLocation = GetMonData(mon, MON_DATA_MET_LOCATION);
    if (metLocation < MAPSEC_GIFT_BIRCHS_BAG || metLocation >= MAPSEC_NONE)
        metLocation = GetCurrentRegionMapSectionId(); // gift eggs keep their gift location
    SetMonData(mon, MON_DATA_MET_LOCATION, &metLocation);""")

print("gift-ivs-metloc: perfect IVs for all gifts, 9 new met locations")
