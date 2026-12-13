#!/usr/bin/env python3
"""DRAFT - Legendary portals (not applied yet).

Four dark portals. Talk to one: "An intense power emanates from inside the
portal... Would you like to engage what's inside?"  YES starts a battle with a
legendary rolled from that portal's pool. Caught, fainted, fled or lost, the
portal is gone for good. NO leaves it there for later.

  Portal                         Level  Pool
  Scorched Slab (Route 120)      50     A  (between Gym 5 and Gym 6)
  Cave of Origin 1F              65     B  (shared with Sky Pillar, never the same pick)
  Sky Pillar 1F                  65     B
  Victory Road B1F               75     C

The pick is rolled the first time you talk to a portal and then saved, so
soft-resetting does not re-roll it.
Stand-in sprite: Spiritomb (follower sprite) until the sprite pass; the portal
art is in sprites/inbox/portal/.

Run from your pokeemerald-expansion folder:  python3 /path/to/legendary-portals.py
Undo with:  git checkout data/ include/  &&  rm data/scripts/legendary_portals.inc
"""
import json, os, struct, sys

# ---- pools (edit freely) ----------------------------------------------------
POOL_A = ["RAIKOU", "UXIE", "MESPRIT", "AZELF", "COBALION", "TERRAKION", "VIRIZION", "REGIELEKI"]
POOL_B = ["LATIAS", "LATIOS", "ZAPDOS", "CRESSELIA", "TORNADUS_INCARNATE", "THUNDURUS_INCARNATE",
          "LANDORUS_INCARNATE", "TAPU_KOKO", "TAPU_LELE", "TAPU_BULU", "TAPU_FINI", "JIRACHI",
          "WO_CHIEN", "CHIEN_PAO", "TING_LU", "CHI_YU"]
POOL_C = ["MEWTWO", "LUGIA", "HO_OH", "GIRATINA_ALTERED", "RESHIRAM", "ZEKROM", "XERNEAS_NEUTRAL",
          "YVELTAL", "SOLGALEO", "LUNALA", "ZACIAN_HERO", "KORAIDON"]
# Left out on purpose (your trainers use them): Entei, Suicune, Heatran, Galarian Moltres,
# Palkia, Dialga, Rayquaza, Melmetal, Kubfu, Articuno, Glastrier, Marshadow, Diancie,
# Kyogre/Groudon (Sootopolis story), Regirock/Regice/Registeel (Braille side reward).

GFX = "OBJ_EVENT_GFX_SPECIES(SPIRITOMB)"   # stand-in; install-portal.py swaps in OBJ_EVENT_GFX_PORTAL
# key, map folder, x, y, pool, level, pick var, hide flag
PORTALS = [
    ("SlabPortal",   "ScorchedSlab",    7,  9,  "A", 50, "VAR_UNUSED_0x404E", "FLAG_UNUSED_0x020"),
    ("OriginPortal", "CaveOfOrigin_1F", 16, 14, "B", 65, "VAR_UNUSED_0x4083", "FLAG_UNUSED_0x021"),
    ("PillarPortal", "SkyPillar_1F",    1,  4,  "B", 65, "VAR_UNUSED_0x408B", "FLAG_UNUSED_0x022"),
    ("VictoryPortal","VictoryRoad_B1F", 31, 15, "C", 75, "VAR_UNUSED_0x4091", "FLAG_UNUSED_0x023"),
]
POOLS = {"A": POOL_A, "B": POOL_B, "C": POOL_C}
# -----------------------------------------------------------------------------

if not os.path.exists("data/event_scripts.s"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")
INC = "data/scripts/legendary_portals.inc"
if os.path.exists(INC):
    sys.exit("Portals already added (data/scripts/legendary_portals.inc exists).")

layouts = json.load(open("data/layouts/layouts.json"))["layouts"]
def elevation_below(mapdir, x, y):
    """Elevation of the tile the player stands on to face the portal."""
    mj = json.load(open(f"data/maps/{mapdir}/map.json"))
    L = next(l for l in layouts if l.get("id") == mj["layout"])
    b = open(L["blockdata_filepath"], "rb").read()
    for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        v = struct.unpack_from("<H", b, 2 * ((y + dy) * L["width"] + x + dx))[0]
        if not (v >> 10) & 3:
            return v >> 12
    sys.exit(f"{mapdir} ({x},{y}) has no walkable tile next to it - tell Claude.")

out = ["@ Legendary portals (added by legendary-portals.py)\n"]
for key, mapdir, x, y, pool, lvl, var, flag in PORTALS:
    sp = POOLS[pool]
    others = [p[6] for p in PORTALS if p[4] == pool and p[6] != var]
    s = f"LegendaryPortal_EventScript_{key}::\n\tlock\n"
    s += "\tmsgbox LegendaryPortal_Text_Intro, MSGBOX_YESNO\n"
    s += "\tgoto_if_eq VAR_RESULT, NO, LegendaryPortal_EventScript_Decline\n"
    s += f"\tgoto_if_ne {var}, 0, LegendaryPortal_{key}_Fight\n"
    s += f"LegendaryPortal_{key}_Roll:\n\trandom {len(sp)}\n\taddvar VAR_RESULT, 1\n"
    for o in others:  # Sky Pillar and Cave of Origin never give the same one
        s += f"\tgoto_if_eq VAR_RESULT, {o}, LegendaryPortal_{key}_Roll\n"
    s += f"\tcopyvar {var}, VAR_RESULT\n"
    s += f"LegendaryPortal_{key}_Fight:\n\tsetflag {flag}\n"
    s += "\tmsgbox LegendaryPortal_Text_Enter, MSGBOX_DEFAULT\n\tclosemessage\n"
    s += f"\tswitch {var}\n"
    for i, mon in enumerate(sp, 1):
        s += f"\tcase {i}, LegendaryPortal_{key}_{mon}\n"
    s += f"\tgoto LegendaryPortal_{key}_{sp[0]}\n"
    for mon in sp:
        s += (f"LegendaryPortal_{key}_{mon}:\n\tsetwildbattle SPECIES_{mon}, {lvl}\n"
              "\tgoto LegendaryPortal_EventScript_Battle\n")
    out.append(s + "\n")
out.append("""LegendaryPortal_EventScript_Battle::
\tdowildbattle
\tremoveobject VAR_LAST_TALKED
\tmsgbox LegendaryPortal_Text_Gone, MSGBOX_DEFAULT
\trelease
\tend

LegendaryPortal_EventScript_Decline::
\tmsgbox LegendaryPortal_Text_Decline, MSGBOX_DEFAULT
\trelease
\tend

LegendaryPortal_Text_Intro:
\t.string "An intense power emanates from\\n"
\t.string "inside the portal…\\p"
\t.string "Would you like to engage\\n"
\t.string "what's inside?$"

LegendaryPortal_Text_Enter:
\t.string "Something is coming through!$"

LegendaryPortal_Text_Gone:
\t.string "The portal faded into nothing…$"

LegendaryPortal_Text_Decline:
\t.string "You stepped back from the portal.$"
""")
open(INC, "w", encoding="utf-8").write("".join(out))
with open("data/event_scripts.s", "a", encoding="utf-8") as f:
    f.write('\t.include "data/scripts/legendary_portals.inc"\n')

for key, mapdir, x, y, pool, lvl, var, flag in PORTALS:
    p = f"data/maps/{mapdir}/map.json"
    j = json.load(open(p, encoding="utf-8"))
    j.setdefault("object_events", []).append({
        "graphics_id": GFX, "x": x, "y": y, "elevation": elevation_below(mapdir, x, y),
        "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 0, "movement_range_y": 0,
        "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
        "script": f"LegendaryPortal_EventScript_{key}", "flag": flag})
    open(p, "w", encoding="utf-8").write(json.dumps(j, indent=2) + "\n")
print("Added 4 legendary portals. Now run: make -j$(nproc)")
