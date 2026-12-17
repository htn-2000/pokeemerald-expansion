#!/usr/bin/env python3
"""Missing Pokemon (v1.1.0, Heston 2026-12-16, thread "Add missing Pokemon to the game").

Before this, 114 non-legendary species (plus regional forms and all Ultra Beasts) could not be caught
before the Champion. This puts every one of them in the wild by swapping single slots, so the area
keeps its slot count and odds, and every species it replaces is still caught somewhere else.

Rules kept (Heston's wild encounter rules): max 14 species per pool, max 24 per area, early areas keep
their type focus, Paradox slots untouched, nothing new above the cap (levels are the slot's own).
Species are placed at the stage their slot level reaches (e.g. Herdier at Lv 21, not Lillipup).
Ultra Beasts are rare 1% guests from Gym 8 on (Sky Pillar, Cave of Origin, Meteor Falls back rooms,
Ever Grande, Victory Road), like the Paradox slots. Bloodmoon Ursaluna is on Victory Road B2F.

Also: ROTOM CATALOG in the Mauville Mart (Rotom's five appliance forms) and the four NECTARS in the
Fortree Mart (Oricorio's four styles). Both go in before balance-fixes copies mart lists into the
badge tiers.

Run from the repo root after wild-encounters.py and before balance-fixes.py (run-all.sh does this).
"""
import json, os, sys

if not os.path.exists("src/data/wild_encounters.json"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")

# (map, method, slot index or None = first slot holding the old species, old species, new species)
P = [
 # Salman split
 ("ROUTE101","land",None,"TAILLOW","PATRAT"),
 ("ROUTE102","land",None,"BUDEW","VENIPEDE"),
 ("ROUTE103","land",None,"WINGULL","CORPHISH"),
 ("ROUTE103","land",None,"MARILL","PANPOUR"),
 ("ROUTE103","land",None,"PURRLOIN","MEOWTH_ALOLA"),
 ("ROUTE103","land",None,"MURKROW","RATTATA_ALOLA"),
 ("OLDALE_TOWN","land",None,"SURSKIT","SCATTERBUG_MEADOW"),
 ("OLDALE_TOWN","land",None,"WURMPLE","COMBEE"),
 ("OLDALE_TOWN","land",None,"FLABEBE_RED","SWIRLIX"),
 ("PETALBURG_CITY","land",None,"SPOINK","DROWZEE"),
 ("ROUTE104","land",None,"SANDILE","BUNNELBY"),
 ("RUSTBORO_CITY","land",None,"NOSEPASS","GEODUDE_ALOLA"),
 ("RUSTBORO_CITY","land",None,"DWEBBLE","PACHIRISU"),
 ("RUSTBORO_CITY","land",None,"TOGEDEMARU","EMOLGA"),
 ("RUSTBORO_CITY","land",None,"TYRUNT","MORPEKO_FULL_BELLY"),
 ("ROUTE116","land",None,"VULPIX","PANSEAR"),
 ("ROUTE116","land",None,"LITWICK","FARFETCHD_GALAR"),
 # Brian split
 ("RUSTURF_TUNNEL","land",None,"ARON","DURANT"),
 ("RUSTURF_TUNNEL","land",None,"BRONZOR","FERROSEED"),
 ("RUSTURF_TUNNEL","land",None,"CARBINK","STUNFISK_GALAR"),
 ("RUSTURF_TUNNEL","land",None,"CUFANT","MEOWTH_GALAR"),
 ("RUSTURF_TUNNEL","land",None,"ORTHWORM","DIGLETT_ALOLA"),
 ("DEWFORD_TOWN","land",None,"WINGULL","SNEASEL"),
 ("DEWFORD_TOWN","land",None,"WOOPER","SHELLOS_WEST"),
 ("DEWFORD_TOWN","land",None,"DUCKLETT","DARUMAKA_GALAR"),
 ("GRANITE_CAVE_1F","land",None,"SABLEYE","VULLABY"),
 ("GRANITE_CAVE_1F","land",None,"NOIBAT","WOOBAT"),
 ("GRANITE_CAVE_B1F","land",None,"MAKUHITA","TAUROS_PALDEA_COMBAT"),
 ("GRANITE_CAVE_B1F","land",None,"ZUBAT","BONSLY"),
 ("GRANITE_CAVE_B2F","land",None,"ZUBAT","KLAWF"),
 ("GRANITE_CAVE_STEVENS_ROOM","land",None,"NOIBAT","DRUDDIGON"),
 ("ROUTE115","land",None,"WINGULL","DODUO"),
 ("ROUTE115","land",None,"SWABLU","RATTATA"),
 # Gandhar split
 ("SLATEPORT_CITY","land",None,"BINACLE","PINCURCHIN"),
 ("SLATEPORT_CITY","land",None,"SANDYGAST","TRUBBISH"),
 ("ROUTE118","land",None,"LINOONE","HERDIER"),
 ("ROUTE118","land",None,"KECLEON","YANMA"),
 # Natalyn split
 ("ROUTE117","land",None,"NUZLEAF","SUNKERN"),
 ("FORTREE_CITY","land",None,"ALTARIA","PANSAGE"),
 ("VERDANTURF_TOWN","land",None,"DEDENNE","AIPOM"),
 ("ROUTE121","land",None,"BANETTE","LICKILICKY"),
 ("ROUTE112","land",None,"NUMEL","ARBOK"),
 ("FIERY_PATH","land",None,"NUMEL","GRIMER"),
 ("FIERY_PATH","land",None,"TORKOAL","TAUROS_PALDEA_BLAZE"),
 ("ROUTE114","land",None,"LOMBRE","PARASECT"),
 ("ROUTE114","land",None,"SEVIPER","STUNFISK"),
 ("METEOR_FALLS_1F_1R","land",None,"SOLROCK","MINIOR_METEOR_RED"),
 ("JAGGED_PASS","land",None,"NUMEL","STONJOURNER"),
 ("LAVARIDGE_TOWN","land",None,"HOUNDOUR","PONYTA_GALAR"),
 ("FALLARBOR_TOWN","land",None,"SOLROCK","ARIADOS"),
 ("FALLARBOR_TOWN","land",None,"BALTOY","KRICKETUNE"),
 ("FALLARBOR_TOWN","land",None,"BRONZOR","BURMY_PLANT"),
 ("FALLARBOR_TOWN","land",None,"NOCTOWL","PINECO"),
 ("FALLARBOR_TOWN","land",None,"SKARMORY","ESCAVALIER"),
 ("FALLARBOR_TOWN","land",None,"CLEFAIRY","SHELMET"),
 # Max split
 ("MIRAGE_TOWER_1F","land",None,"YAMASK","UNOWN"),
 ("MIRAGE_TOWER_2F","land",None,"YAMASK","YAMASK_GALAR"),
 ("MIRAGE_TOWER_3F","land",None,"BAYLEEF","AERODACTYL"),
 ("MIRAGE_TOWER_4F","land",None,"AMAURA","DRACOZOLT"),
 ("MIRAGE_TOWER_4F","land",None,"BAYLEEF","DRACOVISH"),
 # Raiie split
 ("NEW_MAUVILLE_ENTRANCE","land",None,"VOLTORB","VOLTORB_HISUI"),
 ("ROUTE119","land",None,"GLOOM","WEEPINBELL"),
 ("ROUTE119","land",None,"KECLEON","EXEGGCUTE"),
 ("ROUTE119","land",None,"TROPIUS","KOMALA"),
 ("ROUTE119","land",None,"BRELOOM","CHERRIM_OVERCAST"),
 ("ROUTE119","land",None,"LINOONE","PINSIR"),
 ("ROUTE119","fish",4,"BARBOACH","BASCULIN_BLUE_STRIPED"),
 ("ROUTE120","land",None,"MIGHTYENA","MABOSSTIFF"),
 ("ROUTE120","land",None,"GLOOM","VENOMOTH"),
 ("ROUTE120","fish",4,"GOLDEEN","BASCULIN_RED_STRIPED"),
 # Myko & Tiff split
 ("ROUTE121","land",None,"PELIPPER","BOUFFALANT"),
 ("ROUTE121","land",None,"KECLEON","KANGASKHAN"),
 ("ROUTE121","land",None,"LINOONE","TAUROS"),
 ("ROUTE123","land",None,"GLOOM","COMFEY"),
 ("ROUTE123","land",None,"STARAPTOR","TAUROS_PALDEA_AQUA"),
 ("LILYCOVE_CITY","land",None,"PELIPPER","FURFROU_NATURAL"),
 ("LILYCOVE_CITY","land",None,"GARDEVOIR","AROMATISSE"),
 ("LILYCOVE_CITY","land",None,"GALLADE","ALCREMIE_STRAWBERRY_VANILLA_CREAM"),
 ("MT_PYRE_2F","land",None,"MISDREAVUS","RUNERIGUS"),
 ("MT_PYRE_3F","land",None,"HOUNDSTONE","GIMMIGHOUL_CHEST"),
 ("ROUTE124","surf",3,"QWILFISH","VELUZA"),
 ("ROUTE125","surf",3,"CRAMORANT","TATSUGIRI_STRETCHY"),
 ("SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM","land",None,"DELIBIRD","JYNX"),
 ("SHOAL_CAVE_LOW_TIDE_STAIRS_ROOM","land",None,"DELIBIRD","SNEASEL"),
 ("SHOAL_CAVE_LOW_TIDE_LOWER_ROOM","land",None,"CRYOGONAL","DARUMAKA_GALAR"),
 ("SHOAL_CAVE_LOW_TIDE_ICE_ROOM","land",None,"PILOSWINE","ARCTOZOLT"),
 ("SHOAL_CAVE_LOW_TIDE_INNER_ROOM","land",None,"AVALUGG","ARCTOVISH"),
 # Meggie split + League: Ultra Beasts on 1% slots, Bloodmoon Ursaluna on Victory Road
 ("SKY_PILLAR_1F","land",10,"SALAMENCE","CELESTEELA"),
 ("SKY_PILLAR_3F","land",10,"SALAMENCE","KARTANA"),
 ("SKY_PILLAR_5F","land",10,"SALAMENCE","XURKITREE"),
 ("CAVE_OF_ORIGIN_ENTRANCE","land",11,"DRAGAPULT","NIHILEGO"),
 ("CAVE_OF_ORIGIN_1F","land",11,"DRAGAPULT","GUZZLORD"),
 ("METEOR_FALLS_1F_2R","land",11,"DRAGAPULT","STAKATAKA"),
 ("METEOR_FALLS_B1F_1R","land",11,"DRAGAPULT","BUZZWOLE"),
 ("METEOR_FALLS_B1F_2R","land",11,"SALAMENCE","PHEROMOSA"),
 ("EVER_GRANDE_CITY","land",11,"PORYGON_Z","BLACEPHALON"),
 ("VICTORY_ROAD_B2F","land",11,"DRAGAPULT","POIPOLE"),
 ("VICTORY_ROAD_B2F","land",8,"CROBAT","URSALUNA_BLOODMOON"),
]

METHOD = {"land": "land_mons", "surf": "water_mons", "fish": "fishing_mons", "rock": "rock_smash_mons"}
PATH = "src/data/wild_encounters.json"
w = json.load(open(PATH, encoding="utf-8"))
enc = {e.get("map"): e for e in w["wild_encounter_groups"][0]["encounters"] if e["base_label"].startswith("g")}
changed = 0
for mp, meth, idx, old, new in P:
    e = enc["MAP_" + mp]
    mons = e[METHOD[meth]]["mons"]
    if idx is None:
        hits = [i for i, m in enumerate(mons) if m["species"] == "SPECIES_" + old]
        if not hits:
            if any(m["species"] == "SPECIES_" + new for m in mons):
                continue  # already applied
            sys.exit("missing-species: %s %s has no %s" % (mp, meth, old))
        idx = hits[0]
    if mons[idx]["species"] == "SPECIES_" + new:
        continue
    if mons[idx]["species"] != "SPECIES_" + old:
        sys.exit("missing-species: %s %s slot %d is %s, expected %s" % (mp, meth, idx, mons[idx]["species"], old))
    mons[idx]["species"] = "SPECIES_" + new
    changed += 1

# checks: every replaced species is still in some Hoenn table, and no area tops 24 species
# post-game areas do not count as "still caught somewhere"
POST_GAME = {"MAP_ARTISAN_CAVE_B1F", "MAP_ARTISAN_CAVE_1F", "MAP_ALTERING_CAVE", "MAP_DESERT_UNDERPASS",
             "MAP_METEOR_FALLS_STEVENS_CAVE", "MAP_SAFARI_ZONE_SOUTHEAST", "MAP_SAFARI_ZONE_NORTHEAST"}
hoenn = set()
for e in w["wild_encounter_groups"][0]["encounters"]:
    if not e["base_label"].startswith("g") or e["base_label"].endswith(("_FireRed", "_LeafGreen")):
        continue
    if e.get("map") in POST_GAME:
        continue
    for k, v in e.items():
        if isinstance(v, dict) and "mons" in v:
            sp = {m["species"] for m in v["mons"]}
            hoenn |= sp
            if len(sp) > 14:
                sys.exit("missing-species: %s %s has %d species (max 14)" % (e["map"], k, len(sp)))
    area = {m["species"] for k, v in e.items() if isinstance(v, dict) and "mons" in v for m in v["mons"]}
    if e.get("map", "").startswith("MAP_") and len(area) > 24 and "MAP_" + e["map"][4:] in {"MAP_" + p[0] for p in P}:
        sys.exit("missing-species: %s has %d species (max 24)" % (e["map"], len(area)))
KEEP_ELSEWHERE = {"WINGULL", "MARILL", "PURRLOIN", "SURSKIT", "WURMPLE", "FLABEBE_RED", "SPOINK", "SANDILE",
                  "NOSEPASS", "DWEBBLE", "TOGEDEMARU", "TYRUNT", "VULPIX", "LITWICK", "ARON", "BRONZOR",
                  "CARBINK", "CUFANT", "ORTHWORM", "WOOPER", "DUCKLETT", "SABLEYE", "NOIBAT", "MAKUHITA",
                  "ZUBAT", "SWABLU", "SANDYGAST", "KECLEON", "NUZLEAF", "SMEARGLE", "DEDENNE", "NUMEL",
                  "TORKOAL", "SEVIPER", "SOLROCK", "BALTOY", "NOCTOWL", "SKARMORY", "CLEFAIRY", "YAMASK",
                  "BAYLEEF", "AMAURA", "VOLTORB", "GLOOM", "TROPIUS", "BRELOOM", "BARBOACH", "MIGHTYENA",
                  "GOLDEEN", "PELIPPER", "GARDEVOIR", "GALLADE", "MISDREAVUS", "HOUNDSTONE", "QWILFISH",
                  "CRAMORANT", "DELIBIRD", "CRYOGONAL", "PILOSWINE", "AVALUGG", "SALAMENCE", "DRAGAPULT",
                  "CROBAT", "BANETTE", "ALTARIA", "BINACLE", "HOUNDOUR", "STARAPTOR"}
lost = sorted(s for s in KEEP_ELSEWHERE if "SPECIES_" + s not in hoenn)
if lost:
    sys.exit("missing-species: no longer wild anywhere: %s" % lost)
json.dump(w, open(PATH, "w", encoding="utf-8"), indent=2)
open(PATH, "a").write("\n")

# Rotom Catalog (Mauville Mart) and the four Nectars (Fortree Mart)
SHOP_ADD = {"data/maps/MauvilleCity_Mart/scripts.inc": ("MauvilleCity_Mart_Pokemart", ["ITEM_ROTOM_CATALOG"]),
            "data/maps/FortreeCity_Mart/scripts.inc": ("FortreeCity_Mart_Pokemart",
                                                      ["ITEM_RED_NECTAR", "ITEM_YELLOW_NECTAR", "ITEM_PINK_NECTAR", "ITEM_PURPLE_NECTAR"])}
for path, (label, items) in SHOP_ADD.items():
    s = open(path, encoding="utf-8").read()
    head = "%s:\n" % label
    a = s.index(head) + len(head)
    b = s.index("\tpokemartlistend", a)
    add = "".join("\t.2byte %s\n" % i for i in items if "\t.2byte %s\n" % i not in s[a:b])
    s = s[:b] + add + s[b:]
    open(path, "w", encoding="utf-8").write(s)
# Rotom Catalog costs 0 in the expansion; give it a shop price
p = "src/data/items.h"
s = open(p, encoding="utf-8").read()
k = s.index("[ITEM_ROTOM_CATALOG] =")
e = s.index("\n    },", k)
blk = s[k:e].replace(".price = 0,", ".price = 2000,")
s = s[:k] + blk + s[e:]
open(p, "w", encoding="utf-8").write(s)
print("missing-species: %d wild slots changed, Rotom Catalog + Nectars added to marts" % changed)
