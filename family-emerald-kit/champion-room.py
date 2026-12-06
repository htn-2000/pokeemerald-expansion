# Champion's Room, after you beat Champion Heston. The rival no longer runs in (the twist is that
# ??? was Heston all along). Instead your family runs in one by one to congratulate you:
# Tate, Kip, Quoc, Shana, then G. Sandy. Then Prof. Birch arrives and rates your POKéDEX as before.
# Stand-in sprites until the sprite pass: Tate = Glacia, Kip = Drake, Quoc = Maxie, Shana = Archie,
# G. Sandy = Sidney.
# Where everyone ends up (you face the Champion at the top):
#     Shana  Quoc  YOU  Kip  Tate
#            Sandy Birch
# Run from the pokeemerald-expansion folder, after rename-cast.sh, rewrite-family.py and
# champion-lines.py: python3 /path/to/champion-room.py
import json, re

def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

def replace_once(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == 1, "expected exactly one match in " + path + ":\n" + old
    open(path, "w", encoding="utf-8").write(s.replace(old, new))

ROOM = "data/maps/EverGrandeCity_ChampionsRoom"
SC = ROOM + "/scripts.inc"
P = "EverGrandeCity_ChampionsRoom_"

# (key, sprite, path from the door, facing at the end, lines)
FAMILY = [
    ("TATE", "OBJ_EVENT_GFX_GLACIA", ["up"] * 4 + ["right", "right", "up", "up"], "left", [
        "TATE: MONKEY!! You actually did it!\\p",
        "I always said you'd end up on top.\\n",
        "Guess you just had to climb there\\l",
        "yourself!$"]),
    ("KIP", "OBJ_EVENT_GFX_DRAKE", ["up"] * 4 + ["right", "up", "up"], "left", [
        "KIP: Hah! CHINESE, you did it!\\p",
        "Guess all those times I knocked\\n",
        "you down finally paid off.$"]),
    ("QUOC", "OBJ_EVENT_GFX_MAXIE", ["up"] * 4 + ["left", "up", "up"], "right", [
        "QUOC: {PLAYER}…\\p",
        "I wasn't there for much of your\\n",
        "journey. I know that.\\p",
        "But I'm here now.\\n",
        "And I've never been prouder.$"]),
    ("SHANA", "OBJ_EVENT_GFX_ARCHIE", ["up"] * 4 + ["left", "left", "up", "up"], "right", [
        "SHANA: Oh, my baby…\\n",
        "Look at you!\\p",
        "We left to chase our own dreams…\\n",
        "and you went and caught yours.\\p",
        "I'm so proud of you, {PLAYER}.$"]),
    ("GSANDY", "OBJ_EVENT_GFX_SIDNEY", ["up"] * 4 + ["left", "up"], "up", [
        "G. SANDY: Ho ho! Well, would you\\n",
        "look at that!\\p",
        "All that fuss and running around,\\n",
        "and the little one beats you all\\l",
        "to it!\\p",
        "Now come home soon, dear.\\n",
        "I'll make your favorite.$"]),
]

# 1. Add the five family members to the room, hidden until they run in.
mj = ROOM + "/map.json"
j = json.load(open(mj, encoding="utf-8"))
for key, gfx, _, _, _ in FAMILY:
    j["object_events"].append({
        "local_id": "LOCALID_CHAMPIONS_ROOM_" + key, "graphics_id": gfx,
        "x": 6, "y": 12, "elevation": 3, "movement_type": "MOVEMENT_TYPE_FACE_UP",
        "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE",
        "trainer_sight_or_berry_tree_id": "0", "script": "0x0",
        "flag": "FLAG_HIDE_CHAMPIONS_ROOM_RIVAL"})
open(mj, "w", encoding="utf-8").write(json.dumps(j, indent=2) + "\n")

# 2. After the Champion's speech: family runs in instead of the rival.
run_in = ""
extra = ""
for key, _, path, face, lines in FAMILY:
    obj = "LOCALID_CHAMPIONS_ROOM_" + key
    run_in += ("\taddobject %s\n\tapplymovement %s, %sMovement_%sRunIn\n\twaitmovement 0\n"
               "\tmsgbox %sText_%sCongrats, MSGBOX_DEFAULT\n\tclosemessage\n") % (obj, obj, P, key, P, key)
    extra += "%sMovement_%sRunIn:\n" % (P, key) + "".join("\twalk_fast_%s\n" % d for d in path) \
             + "\twalk_in_place_faster_%s\n\tstep_end\n\n" % face
    extra += "%sText_%sCongrats:\n" % (P, key) + "".join('\t.string "%s"\n' % l for l in lines) + "\n"
replace_once(SC,
    "\tcheckplayergender\n"
    "\tcall_if_eq VAR_RESULT, MALE, " + P + "EventScript_PlayMayMusic\n"
    "\tcall_if_eq VAR_RESULT, FEMALE, " + P + "EventScript_PlayBrendanMusic\n"
    "\taddobject LOCALID_CHAMPIONS_ROOM_RIVAL\n"
    "\tcall " + P + "EventScript_RivalApproachPlayer\n"
    "\tcheckplayergender\n"
    "\tgoto_if_eq VAR_RESULT, MALE, " + P + "EventScript_MayAdvice\n"
    "\tgoto_if_eq VAR_RESULT, FEMALE, " + P + "EventScript_BrendanAdvice\n",
    run_in + "\tgoto " + P + "EventScript_BirchArrivesExitForHoF\n")
open(SC, "a", encoding="utf-8").write("\n" + extra)

# 3. Birch walks straight up and stands behind you; you turn around to talk to him.
s = open(SC, encoding="utf-8").read()
a = s.index(P + "Movement_BirchArrives:\n"); b = s.index("step_end", a)
s = s[:a] + P + "Movement_BirchArrives:\n" + "\twalk_up\n" * 5 + "\t" + s[b:]
open(SC, "w", encoding="utf-8").write(s)
replace_once(SC,
    "\twaitmovement 0\n\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight\n"
    "\twaitmovement 0\n\tmsgbox " + P + "Text_BirchArriveRatePokedex",
    "\twaitmovement 0\n\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown\n"
    "\twaitmovement 0\n\tmsgbox " + P + "Text_BirchArriveRatePokedex")
replace_once(SC, "\tmsgbox " + P + "Text_BirchCongratulations, MSGBOX_DEFAULT\n",
    "\tmsgbox " + P + "Text_BirchCongratulations, MSGBOX_DEFAULT\n"
    "\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp\n\twaitmovement 0\n")

# 4. Nobody follows you to the door; the brothers shout one last send-off.
replace_once(SC, "\tapplymovement LOCALID_CHAMPIONS_ROOM_RIVAL, " + P + "Movement_RivalFollows\n", "")
replace_once(SC,
    "\tcheckplayergender\n"
    "\tcall_if_eq VAR_RESULT, MALE, " + P + "EventScript_MayCongratulations\n"
    "\tcall_if_eq VAR_RESULT, FEMALE, " + P + "EventScript_BrendanCongratulations\n",
    "\tmsgbox " + P + "Text_MayCongratulations, MSGBOX_DEFAULT\n")

swap(SC, P + "Text_BirchArriveRatePokedex", [
    "PROF. BIRCH: See?\\n",
    "What did I tell you all?\\p",
    "Didn't I tell you that you don't need\\n",
    "to worry about {PLAYER}{KUN}?\\p",
    "… … … … … … … …\\n",
    "{PLAYER}{KUN}, you've finally done it.\\p",
    "When I heard that you defeated MAX\\n",
    "at the PETALBURG GYM,\\l",
    "I thought perhaps you had a chance…\\p",
    "But to think you've actually become\\n",
    "the CHAMPION!\\p",
    "Ah, yes!\\p",
    "What became of your POKéDEX?\\n",
    "Here, let me see.$"])
swap(SC, P + "Text_WallaceWaitOutside", [
    "HESTON: I'm sorry, but…\\p",
    "From here on, only those TRAINERS who\\n",
    "have become CHAMPIONS may enter.\\p",
    "Everyone else will have to wait\\n",
    "outside with PROF. BIRCH.$"])
swap(SC, P + "Text_MayCongratulations", [
    "TATE: Go get 'em, MONKEY!\\p",
    "KIP: Don't trip on the way in,\\n",
    "CHINESE!$"])

# 5. After he proclaims you CHAMPION, Heston's form fades into a ball of light, which leads you
# to the Hall of Fame and speaks in an ethereal way. Stand-in sprite: Solosis (until the sprite pass).
LIGHT_GFX = "OBJ_EVENT_GFX_SPECIES(SOLOSIS)"
j = json.load(open(mj, encoding="utf-8"))
j["object_events"].append({
    "local_id": "LOCALID_CHAMPIONS_ROOM_LIGHT", "graphics_id": LIGHT_GFX,
    "x": 6, "y": 5, "elevation": 3, "movement_type": "MOVEMENT_TYPE_FACE_DOWN",
    "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE",
    "trainer_sight_or_berry_tree_id": "0", "script": "0x0",
    "flag": "FLAG_HIDE_CHAMPIONS_ROOM_RIVAL"})
open(mj, "w", encoding="utf-8").write(json.dumps(j, indent=2) + "\n")
s = open(SC, encoding="utf-8").read()
a = s.index("\tmsgbox " + P + "Text_WallaceComeWithMe, MSGBOX_DEFAULT\n")
b = s.index("\twarp MAP_EVER_GRANDE_CITY_HALL_OF_FAME", a)
tail = s[a:b].replace("LOCALID_CHAMPIONS_ROOM_WALLACE", "LOCALID_CHAMPIONS_ROOM_LIGHT")
tail = tail.replace("\tmsgbox " + P + "Text_WallaceComeWithMe, MSGBOX_DEFAULT\n",
    "\tmsgbox " + P + "Text_WallaceComeWithMe, MSGBOX_DEFAULT\n"
    "\tmsgbox " + P + "Text_LightFades, MSGBOX_DEFAULT\n"
    "\tclosemessage\n"
    "\tplayse SE_M_MOONLIGHT\n"
    "\tdelay 30\n"
    "\tremoveobject LOCALID_CHAMPIONS_ROOM_WALLACE\n"
    "\taddobject LOCALID_CHAMPIONS_ROOM_LIGHT\n"
    "\twaitse\n"
    "\tmsgbox " + P + "Text_LightFollowMe, MSGBOX_DEFAULT\n")
s = s[:a] + tail + s[b:]
s += ("\n" + P + "Text_LightFades:\n"
      '\t.string "-HESTON\'s form begins to glow…-\\p"\n'
      '\t.string "-…and fades into a soft ball\\n"\n'
      '\t.string "of light.-$"\n'
      "\n" + P + "Text_LightFollowMe:\n"
      '\t.string "-…Follow me…-$"\n')
open(SC, "w", encoding="utf-8").write(s)
swap(SC, P + "Text_WallaceComeWithMe", [
    "HESTON: {PLAYER}…\\p",
    "No. Let me say it properly.\\p",
    "The new CHAMPION!$"])
swap(SC, P + "Text_WallaceWaitOutside", [
    "-Only those who have become\\n",
    "CHAMPIONS may pass…-\\p",
    "-…The rest must wait here…-$"])

# The Hall of Fame: the light is waiting there too, and speaks the same way.
HOF = "data/maps/EverGrandeCity_HallOfFame"
replace_once(HOF + "/map.json", '"graphics_id": "OBJ_EVENT_GFX_WALLACE"', '"graphics_id": "' + LIGHT_GFX + '"')
swap(HOF + "/scripts.inc", "EverGrandeCity_HallOfFame_Text_HereWeHonorLeagueChampions", [
    "-This room…-\\p",
    "-Here, the POKéMON that endured\\n",
    "the hardest battles are kept…-\\p",
    "-…and the CHAMPIONS are\\n",
    "remembered.-$"])
swap(HOF + "/scripts.inc", "EverGrandeCity_HallOfFame_Text_LetsRecordYouAndYourPartnersNames", [
    "-Come… Let your name be written\\n",
    "here…-\\p",
    "-…yours, and the names of the\\n",
    "partners who carried you.-$"])

print("Updated the Champion's Room.")
