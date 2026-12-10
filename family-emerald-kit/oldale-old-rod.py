#!/usr/bin/env python3
"""DRAFT - a Fisherman in Oldale Town gives the OLD ROD (not applied yet).

He stands just inside Oldale by the path to Route 102. The Dewford fisherman
checks the same flag, so once you have the rod he just asks how fishing is going.
Run from your pokeemerald-expansion folder:  python3 /path/to/oldale-old-rod.py
Undo with:  git checkout data/maps/OldaleTown/
"""
import json, os, sys
M = "data/maps/OldaleTown"
if not os.path.exists(M + "/map.json"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")
j = json.load(open(M + "/map.json", encoding="utf-8"))
if any(o.get("local_id") == "LOCALID_OLDALE_FISHERMAN" for o in j["object_events"]):
    sys.exit("Already added.")
j["object_events"].append({
    "local_id": "LOCALID_OLDALE_FISHERMAN", "graphics_id": "OBJ_EVENT_GFX_FISHERMAN",
    "x": 3, "y": 9, "elevation": 3, "movement_type": "MOVEMENT_TYPE_FACE_DOWN",
    "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE",
    "trainer_sight_or_berry_tree_id": "0", "script": "OldaleTown_EventScript_OldRodFisherman",
    "flag": "0"})
open(M + "/map.json", "w", encoding="utf-8").write(json.dumps(j, indent=2) + "\n")
with open(M + "/scripts.inc", "a", encoding="utf-8") as f:
    f.write("""
OldaleTown_EventScript_OldRodFisherman::
\tlock
\tfaceplayer
\tgoto_if_set FLAG_RECEIVED_OLD_ROD, OldaleTown_EventScript_FisherAfter
\tmsgbox OldaleTown_Text_FisherGive, MSGBOX_DEFAULT
\tgiveitem ITEM_OLD_ROD
\tgoto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
\tsetflag FLAG_RECEIVED_OLD_ROD
\tmsgbox OldaleTown_Text_FisherAdvice, MSGBOX_DEFAULT
\trelease
\tend

OldaleTown_EventScript_FisherAfter::
\tmsgbox OldaleTown_Text_FisherAfter, MSGBOX_DEFAULT
\trelease
\tend

OldaleTown_Text_FisherGive:
\t.string "Heading out with your first POKéMON?\\n"
\t.string "Then you'll want one of these!$"

OldaleTown_Text_FisherAdvice:
\t.string "Face any water and use the OLD ROD.\\p"
\t.string "Every pond and beach has its own\\n"
\t.string "POKéMON biting. Try them all!$"

OldaleTown_Text_FisherAfter:
\t.string "Caught anything good yet?\\n"
\t.string "Keep casting!$"
""")
print("Added the Oldale fisherman.")
