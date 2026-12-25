#!/usr/bin/env python3
"""Okidogi trio in Victory Road and pseudo-legendaries in Scorched Slab (v1.1.8). Safe to run twice. Run from the repo root,
after wild-encounters, missing-species and balance-fixes."""
import json

PATH = "src/data/wild_encounters.json"
# map label: (1% slot, species that had it, new species). The other 1% slot of each floor stays as it was.
TRIO = {
    "gVictoryRoad_1F": (11, "IRON_CROWN", "OKIDOGI"),
    "gVictoryRoad_B1F": (11, "GREAT_TUSK", "MUNKIDORI"),
    "gVictoryRoad_B2F": (10, "HAXORUS", "FEZANDIPITI"),
}
# Land slots are 20/20/10/10/10/10/5/5/4/4/1/1 percent, so this gives 20, 20, 10 x4 and 5 x4.
SLAB = ["LARVITAR", "DRATINI", "DEINO", "DREEPY", "FRIGIBAX", "GOOMY", "JANGMO_O", "BAGON", "BELDUM", "GIBLE",
        "BELDUM", "GIBLE"]
SLAB_LEVEL = 20

data = json.load(open(PATH, encoding="utf-8"))
encounters = next(g for g in data["wild_encounter_groups"] if g["label"] == "gWildMonHeaders")["encounters"]
by_label = {e["base_label"]: e for e in encounters}

for label, (slot, old, new) in TRIO.items():
    mon = by_label[label]["land_mons"]["mons"][slot]
    assert mon["species"] in (f"SPECIES_{old}", f"SPECIES_{new}"), (label, mon)
    mon["species"] = f"SPECIES_{new}"

land = {"encounter_rate": 10, "mons": [
    {"min_level": SLAB_LEVEL, "max_level": SLAB_LEVEL, "species": f"SPECIES_{s}"} for s in SLAB]}
if "gScorchedSlab" in by_label:
    by_label["gScorchedSlab"]["land_mons"] = land
else:
    encounters.insert(encounters.index(by_label["gVictoryRoad_1F"]),
                      {"map": "MAP_SCORCHED_SLAB", "base_label": "gScorchedSlab", "land_mons": land})

open(PATH, "w", encoding="utf-8").write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
print("Okidogi trio in Victory Road, pseudo-legendaries in Scorched Slab.")
