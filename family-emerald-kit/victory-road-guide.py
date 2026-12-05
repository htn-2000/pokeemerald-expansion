# Ever Grande City: a Gym Guy (the "champ to be" advice man from every gym) stands just
# outside the Victory Road entrance and explains that every trainer inside is a strategy puzzle.
# Spot: tile (17,43), beside the one-tile path up to the cave mouth, facing the path.
# He stops you the first time you step onto (18,43), the only way to the entrance, then never again
# (VAR_UNUSED_0x409B goes 0 -> 1). You can still talk to him afterward.
# Run from the pokeemerald-expansion folder: python3 /path/to/victory-road-guide.py
import re, json

W = 34

def width(t):
    return len(re.sub(r"\{PLAYER\}", "XXXXXXX", re.sub(r"\{(?!PLAYER)[A-Z_]+\}", "", t)))

def wrap(boxes):
    out = []
    for bi, box in enumerate(boxes):
        lines, cur = [], ""
        for word in box.split(" "):
            if cur and width(cur + " " + word) > W:
                lines.append(cur); cur = word
            else:
                cur = (cur + " " + word) if cur else word
        lines.append(cur)
        for li, l in enumerate(lines):
            if li < len(lines) - 1:
                out.append(l + ("\\n" if li == 0 else "\\l"))
            else:
                out.append(l + ("$" if bi == len(boxes) - 1 else "\\p"))
    return out

MAP = "data/maps/EverGrandeCity/map.json"
SCR = "data/maps/EverGrandeCity/scripts.inc"
LABEL = "EverGrandeCity_EventScript_VictoryRoadGuide"

m = json.load(open(MAP, encoding="utf-8"))
assert not any(o.get("script") == LABEL for o in m["object_events"]), "guide already added"
m["object_events"].append({
    "graphics_id": "OBJ_EVENT_GFX_MAN_2",
    "x": 17, "y": 43, "elevation": 5,
    "movement_type": "MOVEMENT_TYPE_FACE_RIGHT",
    "movement_range_x": 0, "movement_range_y": 0,
    "trainer_type": "TRAINER_TYPE_NONE",
    "trainer_sight_or_berry_tree_id": "0",
    "script": LABEL,
    "flag": "0",
    "local_id": "LOCALID_EVER_GRANDE_VR_GUIDE"})
m.setdefault("coord_events", []).append({
    "type": "trigger", "x": 18, "y": 43, "elevation": 5,
    "var": "VAR_UNUSED_0x409B", "var_value": "0",
    "script": "EverGrandeCity_EventScript_VictoryRoadGuideStop"})
open(MAP, "w", encoding="utf-8").write(json.dumps(m, indent=2, ensure_ascii=False) + "\n")

text = wrap([
    "Hey there, champ to be!",
    "You've got all 8 BADGES now and it's time for the challenge…",
    "be-before the challenge… yup.",
    "Here's the deal: Every TRAINER in here represents some sort of strategy.",
    "Some are going to be easier to deal with, some are going to be harder.",
    "I would recommend using some of that good ol' documentation so you don't go in here blind.",
    "Or go blind - why not? It's your call, champ!",
    "Best of luck!"])
s = open(SCR, encoding="utf-8").read()
s += ("\n" + LABEL + "::\n\tmsgbox EverGrandeCity_Text_VictoryRoadGuide, MSGBOX_NPC\n\tend\n\n"
      "EverGrandeCity_EventScript_VictoryRoadGuideStop::\n"
      "\tlockall\n"
      "\tplayse SE_PIN\n"
      "\tapplymovement LOCALID_EVER_GRANDE_VR_GUIDE, Common_Movement_ExclamationMark\n"
      "\twaitmovement 0\n"
      "\tturnobject LOCALID_EVER_GRANDE_VR_GUIDE, DIR_EAST\n"
      "\tturnobject LOCALID_PLAYER, DIR_WEST\n"
      "\tmsgbox EverGrandeCity_Text_VictoryRoadGuide, MSGBOX_DEFAULT\n"
      "\tclosemessage\n"
      "\tsetvar VAR_UNUSED_0x409B, 1\n"
      "\treleaseall\n"
      "\tend\n\n"
      "EverGrandeCity_Text_VictoryRoadGuide:\n" + "".join('\t.string "%s"\n' % l for l in text))
open(SCR, "w", encoding="utf-8").write(s)
print("Victory Road guide added outside the cave.")
