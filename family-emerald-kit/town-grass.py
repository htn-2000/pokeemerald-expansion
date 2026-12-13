#!/usr/bin/env python3
"""DRAFT - tall grass patches in 13 towns (not applied yet).

Paints a small tall-grass patch (x, y, width, height) into each town's map.
Every patch sits on plain grass/sand that nobody has to walk through, away from
doors, people and signs. Move or resize them later in Porymap if you like.
Skipped: Mauville (your call), Littleroot (you have no Pokemon yet there) and
Pacifidlog (it is all water and logs; it already has Surf/fishing).
Fallarbor used the volcanic-ash grass from Route 113 until v1.0.8; it is normal tall grass now.

The Pokemon for these patches are in wild-encounters.py; run both.
Run from your pokeemerald-expansion folder:  python3 /path/to/town-grass.py
Undo with:  git checkout data/layouts/
"""
import json, os, struct, sys

PATCHES = {   # town: (x, y, width, height, tall-grass tile)
    "OldaleTown": (2, 12, 3, 3, 0xd),
    "PetalburgCity": (10, 21, 5, 2, 0xd),
    "RustboroCity": (25, 26, 1, 2, 0xd),   # fenced yard west of the grey house (Heston 2026-12-02)
    "DewfordTown": (2, 13, 2, 4, 0xd),     # 2 wide x 4 tall, fenced in (Heston 2026-12-02), see FENCE
    "SlateportCity": (12, 16, 6, 4, 0xd),
    "VerdanturfTown": (5, 8, 6, 2, 0xd),
    "FallarborTown": (2, 12, 5, 2, 0xd),     # normal tall grass; the Route 113 ash grass (0x20a) read as decoration (Heston 2026-12-06)
    "LavaridgeTown": (8, 11, 6, 1, 0xd),
    "FortreeCity": (2, 8, 3, 3, 0xd),
    "LilycoveCity": (45, 21, 6, 3, 0xd),
    "MossdeepCity": (61, 23, 5, 3, 0xd),
    "SootopolisCity": (45, 41, 4, 4, 0xd),
    "EverGrandeCity": (18, 18, 6, 1, 0xd)
}

# Single extra tiles. Rustboro: the two tree-top tiles next to the yard patch become "tree top over tall grass".
EXTRA = {"RustboroCity": {(26, 26): 0x1c6, (27, 26): 0x1c7}}

# Whole tiles written as they are (solid fence pieces and the plain-grass gate). Dewford: a grey post fence
# around the patch, sides on columns 1 and 4, bottom rail on row 17, and the gate at (2,12) on the north side,
# facing the Pokemon Center.
_SOLID = 0x400
FENCE = {"DewfordTown": dict(
    [((2, 12), 0x3001), ((3, 12), _SOLID | 0x148), ((4, 12), _SOLID | 0x14a)] +
    [((1, y), _SOLID | 0x140) for y in range(12, 17)] + [((4, y), _SOLID | 0x142) for y in range(13, 17)] +
    [((2, 17), _SOLID | 0x149), ((3, 17), _SOLID | 0x149), ((4, 17), _SOLID | 0x14a)])}

if not os.path.exists("data/layouts/layouts.json"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")
layouts = {l["id"]: l for l in json.load(open("data/layouts/layouts.json"))["layouts"] if "id" in l}
for town, (x, y, w, h, tile) in PATCHES.items():
    L = layouts[json.load(open(f"data/maps/{town}/map.json"))["layout"]]
    path, width = L["blockdata_filepath"], L["width"]
    data = bytearray(open(path, "rb").read())
    for j in range(h):
        for i in range(w):
            off = 2 * ((y + j) * width + x + i)
            old = struct.unpack_from("<H", data, off)[0]
            if (old >> 10) & 3:
                sys.exit(f"{town} ({x+i},{y+j}) is not walkable in your map - it changed; tell Claude.")
            struct.pack_into("<H", data, off, (old & 0xFC00) | tile)
    for (ex, ey), etile in EXTRA.get(town, {}).items():
        off = 2 * (ey * width + ex)
        old = struct.unpack_from("<H", data, off)[0]
        if (old >> 10) & 3:
            sys.exit(f"{town} ({ex},{ey}) is not walkable in your map - it changed; tell Claude.")
        struct.pack_into("<H", data, off, (old & 0xFC00) | etile)
    for (fx, fy), value in FENCE.get(town, {}).items():
        struct.pack_into("<H", data, 2 * (fy * width + fx), value)
    open(path, "wb").write(data)
    print(f"{town}: {w}x{h} grass at ({x},{y})" + (f" plus {len(EXTRA[town])} more tiles" if town in EXTRA else ""))
