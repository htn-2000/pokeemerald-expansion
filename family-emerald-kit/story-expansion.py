# Story expansion (Heston approved 2026-12-04, from the screenwriter review).
# Adds new scenes, rewrites a few lines, and adds sound cues. Everything new lives in
# data/scripts/story_expansion.inc; maps get new objects / hooks that point at it.
#
#  1. NERY: the caretaker gets her name everywhere, a line per badge when she heals you, and
#     PokeNav calls that carry family news through the middle of the game.
#  2. Cold open: a whisper as you step out of the truck. Your room: a letter from Mom and Dad
#     (two pens), a family photo, and a photo of the old trio.
#  3. Parent reveals rewritten: Shana at the Slateport museum, Quoc at Mt. Chimney.
#  4. Tate and Kip: Slateport city tour on your first arrival (before the museum), Mauville gifts
#     after Gandhar (ONIX from Tate, PAWNIARD from Kip, Lv 28), Kip waiting on Jagged Pass after
#     Quoc's reveal.
#  5. Magma Hideout: Tate, Kip, Brian and Salman arrive with you and fight grunts on each floor.
#     Quoc's desk on 4F. Shana's desk in the Aqua Hideout.
#  6. Mt. Pyre after Sootopolis: Quoc and Shana give the orbs back together (replaces the old
#     'You're grounded' line, which played in this post-Sootopolis scene by mistake).
#  7. Route 128: the music drops out for Shana's line, and you answer one Yes/No: forgive them?
#  8. Champion: a whisper at the door (the rival's Nocturne, cut to silence), Skeledirge leads,
#     Rayquaza last, and specific callbacks in the post-battle speech. Space Center nickname fix.
#  9. Ending: after the credits, the whole family at the dinner table. '...Welcome home.'
# 10. Sound: the rival's Nocturne starts when ??? appears; thunder on Anger's CRACK/SNAP; rain for
#     Sadness; a Wailord cry for the 52-hertz whale; Goin' Home over the credits (songs.json).
#
# Run from the pokeemerald-expansion folder, LAST in run-all.sh (after music/install-music.py,
# because it uses MUS_NOCTURNE20): python3 /path/to/story-expansion.py
import json, re, struct

W = 34
FLAG = {  # unused flags (0x020-0x026 are taken by other drafts)
    "TOUR_HIDE": "FLAG_UNUSED_0x030", "GIFT_HIDE": "FLAG_UNUSED_0x031", "JAGGED_HIDE": "FLAG_UNUSED_0x032",
    "ALLIES_HIDE": "FLAG_UNUSED_0x033", "INTRO_HIDE": "FLAG_UNUSED_0x034", "DINNER_HIDE": "FLAG_UNUSED_0x035",
    "DINNER_DONE": "FLAG_UNUSED_0x036",
}
VAR_TOUR = "VAR_UNUSED_0x40F7"      # 0 new, 1-4 tour stops, 5 tour done, 6 gift ready, 7 gift done
VAR_JAGGED = "VAR_UNUSED_0x40F8"    # 0 not yet, 1 Kip scene done
VAR_HIDEOUT = "VAR_UNUSED_0x40F9"   # 0 allies not met, 1 met
VAR_DINNER = "VAR_UNUSED_0x40FA"    # 0 not yet, 1 sitting down, 2 done

def rd(p): return open(p, encoding="utf-8").read()
def wr(p, s): open(p, "w", encoding="utf-8").write(s)
def once(p, old, new):
    s = rd(p); assert s.count(old) == 1, (p, old, s.count(old)); wr(p, s.replace(old, new))
def width(t): return len(re.sub(r"\{PLAYER\}", "XXXXXXX", re.sub(r"\{(?!PLAYER)[A-Z_0-9]+\}", "", t)))
def wrap(boxes):
    out = []
    for bi, box in enumerate(boxes):
        lines, cur = [], ""
        for word in box.split(" "):
            if cur and width(cur + " " + word) > W: lines.append(cur); cur = word
            else: cur = (cur + " " + word) if cur else word
        lines.append(cur)
        for li, l in enumerate(lines):
            if li < len(lines) - 1: out.append(l + ("\\n" if li == 0 else "\\l"))
            else: out.append(l + ("$" if bi == len(boxes) - 1 else "\\p"))
    return out
def text(label, boxes): return label + ":\n" + "".join('\t.string "%s"\n' % l for l in wrap(boxes)) + "\n"
def swap(p, label, boxes):
    s = rd(p); pat = re.compile(r"^" + label + r"(::?)\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label
    s = pat.sub(lambda m: label + m.group(1) + "\n" + "".join('\t.string "%s"\n' % l for l in wrap(boxes)), s); wr(p, s)
def mp(m): return "data/maps/%s/scripts.inc" % m
def mj(m): return "data/maps/%s/map.json" % m

LAYOUTS = json.load(open("data/layouts/layouts.json"))["layouts"]
def elev(m, x, y):
    lay = [l for l in LAYOUTS if l.get("id") == json.load(open(mj(m)))["layout"]][0]
    b = open(lay["blockdata_filepath"], "rb").read()
    e = struct.unpack_from("<H", b, 2 * (y * lay["width"] + x))[0] >> 12
    return 3 if e in (0, 15) else e
def add_obj(m, lid, gfx, x, y, face, script="0x0", flag="0", front=False):
    j = json.load(open(mj(m)))
    mv = face if face.startswith("MOVEMENT_TYPE_") else "MOVEMENT_TYPE_FACE_" + face
    o = {"local_id": lid, "graphics_id": gfx, "x": x, "y": y, "elevation": elev(m, x, y),
        "movement_type": mv, "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE",
        "trainer_sight_or_berry_tree_id": "0", "script": script, "flag": flag}
    if front: j["object_events"].insert(0, o)
    else: j["object_events"].append(o)
    json.dump(j, open(mj(m), "w"), indent=2); open(mj(m), "a").write("\n")
def add_bg(m, x, y, script):
    j = json.load(open(mj(m)))
    j["bg_events"].append({"type": "sign", "x": x, "y": y, "elevation": 0,
        "player_facing_dir": "BG_EVENT_PLAYER_FACING_ANY", "script": script})
    json.dump(j, open(mj(m), "w"), indent=2); open(mj(m), "a").write("\n")
def add_coord(m, x, y, var, val, script):
    j = json.load(open(mj(m)))
    j["coord_events"].append({"type": "trigger", "x": x, "y": y, "elevation": elev(m, x, y),
        "var": var, "var_value": str(val), "script": script})
    json.dump(j, open(mj(m), "w"), indent=2); open(mj(m), "a").write("\n")
def header(m):
    s = rd(mp(m)); h = re.search(r"^%s_MapScripts::\n((?:\tmap_script .*\n)*)\t\.byte 0\n" % m, s, re.M)
    assert h, m; return s, h
def on_transition(m, label):
    """label must end with 'return'."""
    s, h = header(m)
    t = re.search(r"map_script MAP_SCRIPT_ON_TRANSITION, (\w+)", h.group(1))
    if t:
        once(mp(m), "\n%s:\n" % t.group(1) if ("\n%s:\n" % t.group(1)) in s else "\n%s::\n" % t.group(1),
             ("\n%s:\n" % t.group(1) if ("\n%s:\n" % t.group(1)) in s else "\n%s::\n" % t.group(1)) + "\tcall %s\n" % label)
    else:
        wrap_label = "Story_%s_OnTransition" % m
        s = s.replace(h.group(0), h.group(0).replace("\t.byte 0\n", "\tmap_script MAP_SCRIPT_ON_TRANSITION, %s\n\t.byte 0\n" % wrap_label), 1)
        s += "\n%s:\n\tcall %s\n\tend\n" % (wrap_label, label); wr(mp(m), s)
def on_frame(m, var, val, label, first=False):
    s, h = header(m)
    t = re.search(r"map_script MAP_SCRIPT_ON_FRAME_TABLE, (\w+)", h.group(1))
    entry = "\tmap_script_2 %s, %s, %s\n" % (var, val, label)
    if t:
        tbl = re.search(r"^%s::?\n((?:\tmap_script_2 .*\n)*)\t\.2byte 0\n" % t.group(1), s, re.M)
        assert tbl, m
        new = tbl.group(0).replace(tbl.group(1), entry + tbl.group(1)) if first else tbl.group(0).replace("\t.2byte 0\n", entry + "\t.2byte 0\n")
        s = s.replace(tbl.group(0), new, 1); wr(mp(m), s)
    else:
        tl = "Story_%s_OnFrame" % m
        s = s.replace(h.group(0), h.group(0).replace("\t.byte 0\n", "\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, %s\n\t.byte 0\n" % tl), 1)
        s += "\n%s:\n%s\t.2byte 0\n" % (tl, entry); wr(mp(m), s)

OUT = []   # assembled into data/scripts/story_expansion.inc
def S(x): OUT.append(x)
def say(label, boxes): S(text(label, boxes))

# =====================================================================================
# 1. NERY
# =====================================================================================
import glob
for p in glob.glob("data/**/*.inc", recursive=True) + ["data/event_scripts.s"]:
    s = rd(p)
    if "CARETAKER" in s or "your caretaker" in s:
        wr(p, s.replace("CARETAKER", "NERY").replace("your caretaker", "NERY"))
for p in ["src/strings.c", "src/pokenav_match_call_data.c", "src/data/speaker_names.h"]:
    s = rd(p); wr(p, s.replace('"CARETAKER"', '"NERY"'))

# Per-badge line when Nery heals you at home.
once("data/scripts/players_house.inc",
     "PlayersHouse_1F_EventScript_MomHealsParty::\n\tmsgbox PlayersHouse_1F_Text_YouShouldRestABit, MSGBOX_DEFAULT\n",
     "PlayersHouse_1F_EventScript_MomHealsParty::\n\tcall Story_EventScript_NeryBadgeLine\n")
S("Story_EventScript_NeryBadgeLine::\n" + "".join(
    "\tgoto_if_set FLAG_BADGE0%d_GET, Story_EventScript_NeryBadge%d\n" % (b, b) for b in range(8, 1, -1)) +
  "\tmsgbox PlayersHouse_1F_Text_YouShouldRestABit, MSGBOX_DEFAULT\n\treturn\n\n")
NERY_BADGE = {
    2: ["NERY: Look at you, all sunburnt from DEWFORD! Sit. Rest. I'll take care of your POKéMON."],
    3: ["NERY: Your mother used to come home smelling like the sea, too.", "…Rest a bit, honey."],
    4: ["NERY: I heard about MT. CHIMNEY.", "…I'm not going to ask. Just rest."],
    5: ["NERY: MAX called. He said you've changed.", "I told him that's what kids do. Rest, honey."],
    6: ["NERY: Your brothers used to fight over that chair. Now nobody sits in it.", "Sit. Rest."],
    7: ["NERY: Seven BADGES… I still have your first drawing on the fridge.", "Rest up, honey."],
    8: ["NERY: Whatever happens at the LEAGUE, this house will be here.", "So will I."],
}
for b, boxes in NERY_BADGE.items():
    S("Story_EventScript_NeryBadge%d::\n\tmsgbox Story_Text_NeryBadge%d, MSGBOX_DEFAULT\n\treturn\n\n" % (b, b))
    say("Story_Text_NeryBadge%d" % b, boxes)

# PokeNav calls: family news through the middle of the game (last available call wins).
CALLS = [
    ("NeryMuseum", "FLAG_BADGE03_GET", ["NERY: {PLAYER}! Your mother called.",
        "She didn't say where she was. She just asked if you were eating.", "…Are you eating, honey?"]),
    ("NeryChimney", "FLAG_BADGE04_GET", ["NERY: Your father sent money for the house.",
        "No note. Just money. That's your father.", "…He asked how you were, though. In his way."]),
    ("Mom2", "FLAG_DEFEATED_PETALBURG_GYM", None),
    ("NeryKip", "FLAG_BADGE06_GET", ["NERY: KIP dropped by!",
        "He ate everything in the fridge and fixed the fence without being asked.", "He says you're doing fine. From him, that's a speech."]),
    ("NeryTate", "FLAG_BADGE07_GET", ["NERY: TATE sent a postcard from some big city.",
        "It just says, “Tell MONKEY to keep climbing.”", "I put it on the fridge next to your drawing."]),
    ("NeryBoth", "FLAG_BADGE08_GET", ["NERY: {PLAYER}… Your mother and father both called.",
        "On the same day! First time in years.", "…And neither one said a bad word about the other, honey."]),
]
MC = "data/text/match_call.inc"
mc = rd(MC)
for name, flag, boxes in CALLS:
    if boxes: mc += "\n" + text("MatchCall_Text_%s:" % name, boxes).replace("::\n", "::\n", 1)
wr(MC, mc)
once("include/strings.h", "extern const u8 MatchCall_Text_Mom1[];\n",
     "extern const u8 MatchCall_Text_Mom1[];\n" + "".join("extern const u8 MatchCall_Text_%s[];\n" % n for n, f, b in CALLS if b))
once("src/pokenav_match_call_data.c",
     "    { MatchCall_Text_Mom2, FLAG_DEFEATED_PETALBURG_GYM, NO_FLAG_TO_SET },\n    { MatchCall_Text_Mom3, FLAG_SYS_GAME_CLEAR,         NO_FLAG_TO_SET },\n",
     "".join("    { MatchCall_Text_%s, %s, NO_FLAG_TO_SET },\n" % (n, f) for n, f, b in CALLS) +
     "    { MatchCall_Text_Mom3, FLAG_SYS_GAME_CLEAR,         NO_FLAG_TO_SET },\n")
# v1.1.1: the PokeNav entry used its own three-call list, so the list above never played
once("src/pokenav_match_call_data.c",
     "    .textData = (const match_call_text_data_t[]) {\n        { MatchCall_Text_Mom1, ALWAYS_AVAILABLE,            NO_FLAG_TO_SET },\n"
     "        { MatchCall_Text_Mom2, FLAG_DEFEATED_PETALBURG_GYM, NO_FLAG_TO_SET },\n"
     "        { MatchCall_Text_Mom3, FLAG_SYS_GAME_CLEAR,         NO_FLAG_TO_SET },\n"
     "        MATCH_CALL_TEXT_END\n    }\n",
     "    .textData = sMomTextScripts\n")

# =====================================================================================
# 2. Cold open + your room
# =====================================================================================
once(mp("InsideOfTruck"), "InsideOfTruck_EventScript_SetIntroFlags::\n\tlockall\n",
     "InsideOfTruck_EventScript_SetIntroFlags::\n\tlockall\n\tcall Story_EventScript_TruckWhisper\n")
S("Story_EventScript_TruckWhisper::\n\tplayse SE_M_GUST\n\tmsgbox Story_Text_TruckWhisper, MSGBOX_DEFAULT\n\tclosemessage\n\treturn\n\n")
say("Story_Text_TruckWhisper", ["…", "-A wind blows in through the open door…-", "???: …Welcome back."])

for house, letter_old, fam, trio in [("BrendansHouse", (1, 1), (2, 1), (4, 1)), ("MaysHouse", (7, 1), (6, 1), (4, 1))]:
    m = "LittlerootTown_%s_2F" % house
    j = json.load(open(mj(m)))
    for b in j["bg_events"]:
        if b.get("script") == "PlayersHouse_2F_EventScript_Notebook": b["script"] = "Story_EventScript_ParentsLetter"
    json.dump(j, open(mj(m), "w"), indent=2); open(mj(m), "a").write("\n")
    add_bg(m, fam[0], fam[1], "Story_EventScript_FamilyPhoto")
    add_bg(m, trio[0], trio[1], "Story_EventScript_TrioPhoto")
for name, boxes in [
    ("ParentsLetter", ["It's a letter.", "“Our dear {PLAYER}, work is taking us away again.",
        "We're sorry we can't be there when you move back in. Be good. Eat something.", "Love, Mom and Dad.”",
        "…The handwriting changes halfway through. Two different pens."]),
    ("FamilyPhoto", ["A family photo. Mom, Dad, TATE, KIP and you.",
        "Everyone is laughing except Dad, who is trying very hard not to."]),
    ("TrioPhoto", ["Four kids in front of PETALBURG GYM: you, MAX, MEGGIE and ARIZ.",
        "On the back: “Friends forever.” The ink has faded."])]:
    S("Story_EventScript_%s::\n\tmsgbox Story_Text_%s, MSGBOX_SIGN\n\tend\n\n" % (name, name)); say("Story_Text_" + name, boxes)

# =====================================================================================
# 3. Parent reveals
# =====================================================================================
swap(mp("SlateportCity_OceanicMuseum_2F"), "SlateportCity_OceanicMuseum_2F_Text_ArchieWarning", [
    "We are TEAM AQUA, and we love the sea! And I am TEAM AQUA's leader, SHANA!",
    "What makes you interfere with… …Wait. {PLAYER}? Is that really you?", "… … … … … …",
    "Oh, sweetie. You weren't supposed to find out like this.",
    "Yes. This is what my long work trips are really about.",
    "All life comes from the sea. I'm trying to give it more room… for your future, too.",
    "But this is grown-up business, and it's dangerous.", "Please don't follow me. Not even you, sweetheart."])
swap(mp("MtChimney"), "MtChimney_Text_MaxieIntro", [
    "QUOC: Hm? Who are… … … … {PLAYER}?!", "…Hrmph. So SHANA was telling the truth.",
    "Yes. This is where my work trips take me. I lead TEAM MAGMA.", "Don't look at me like that.",
    "Land is where families grow. More land, more room for… for kids like you.",
    "And for that, I need the power sleeping in this mountain.", "…I didn't want you to see this.",
    "But since you're here, you can watch your old man work!"])

# =====================================================================================
# 4. Tate and Kip
# =====================================================================================
TATE_GFX, KIP_GFX = "OBJ_EVENT_GFX_GLACIA", "OBJ_EVENT_GFX_DRAKE"
# --- One brother per city (Heston 2026-12-04): Kip shows you SLATEPORT, Tate shows you MAUVILLE. ---
# VAR_TOUR: 0 = new, 1-4 = Slateport stops, 5 = Slateport done, 6-8 = Mauville stops, 9 = done.
# Each brother gives his gift at the end of his tour (Lv 20 so the player levels it as they like).
def gift(species, lvl, tag):
    return ("Story_EventScript_Give%(t)s::\n\tgivemon SPECIES_%(s)s, %(l)d\n"
            "\tgoto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, Story_EventScript_%(t)sParty\n"
            "\tgoto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, Story_EventScript_%(t)sPC\n"
            "\tmsgbox Story_Text_%(t)sNoRoom, MSGBOX_DEFAULT\n\treturn\n\n"
            "Story_EventScript_%(t)sParty::\n\tcall Story_EventScript_%(t)sFanfare\n"
            "\tmsgbox gText_NicknameThisPokemon, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, Story_Return\n"
            "\tcall Common_EventScript_GetGiftMonPartySlot\n\tcall Common_EventScript_NameReceivedPartyMon\n\treturn\n\n"
            "Story_EventScript_%(t)sPC::\n\tmsgbox Story_Text_%(t)sPCLine, MSGBOX_DEFAULT\n\tcall Story_EventScript_%(t)sFanfare\n"
            "\tmsgbox gText_NicknameThisPokemon, MSGBOX_YESNO\n\tcall_if_eq VAR_RESULT, YES, Common_EventScript_NameReceivedBoxMon\n"
            "\tcall Common_EventScript_TransferredToPC\n\treturn\n\n"
            "Story_EventScript_%(t)sFanfare::\n\tbufferspeciesname STR_VAR_2, SPECIES_%(s)s\n\tplayfanfare MUS_OBTAIN_ITEM\n"
            "\tmessage Story_Text_ObtainedGiftMon\n\twaitmessage\n\twaitfanfare\n\tbufferspeciesname STR_VAR_1, SPECIES_%(s)s\n\treturn\n\n"
            ) % {"t": tag, "s": species, "l": lvl}
S(gift("PAWNIARD", 20, "Pawniard") + gift("ONIX", 20, "Onix"))
# Party full: the gift goes to the PC with a line from the brother. Party AND boxes full (near impossible this early): no gift.
say("Story_Text_PawniardPCLine", ["KIP: Your party's packed, huh? Figures. You never could travel light.",
    "I'll send it to your PC. Don't leave it in there forever."])
say("Story_Text_PawniardNoRoom", ["KIP: …No room anywhere? Not even your BOXES?",
    "Unbelievable, CHINESE. Guess this one stays with me."])
say("Story_Text_OnixPCLine", ["TATE: Whoa, full house! Look at you, Mr. Popular.",
    "I'll beam it to your PC. Go say hi to it sometime, MONKEY."])
say("Story_Text_OnixNoRoom", ["TATE: Party full AND your BOXES are full? MONKEY, that's a lot of friends.",
    "Guess this one stays with me. It likes the city anyway."])
S("Story_Text_ObtainedGiftMon:\n\t.string \"{PLAYER} received the {STR_VAR_2}!$\"\n\n")
S("Story_Return::\n\treturn\n\n")

def city_tour(m, MAP, city, guide, lid, gfx, hideflag, base, stops, lines, gift_tag, gift_lines, outro):
    """Guide stands left of the player at each stop. base = VAR_TOUR value that starts this tour."""
    add_obj(m, lid, gfx, stops[0][0][0] - 1, stops[0][0][1], "RIGHT", flag=hideflag, front=True)
    n = len(stops)
    place = "Story_%s_PlaceGuide::\n" % city
    for i in range(1, n + 1):
        place += "\tcall_if_eq %s, %d, Story_%s_Place%d\n" % (VAR_TOUR, base + i, city, i)
    place += "\treturn\n\n"
    for i, ((x, y), f) in enumerate(stops, 1):
        place += ("Story_%s_Place%d::\n\tsetobjectxyperm %s, %d, %d\n\tsetobjectmovementtype %s, MOVEMENT_TYPE_FACE_RIGHT\n\treturn\n\n"
                  % (city, i, lid, x - 1, y, lid))
    S(place)
    on_transition(m, "Story_%s_PlaceGuide" % city)
    on_frame(m, VAR_TOUR, base, "Story_%s_TourStart" % city, first=True)
    for i in range(1, n + 1): on_frame(m, VAR_TOUR, base + i, "Story_%s_Stop%d" % (city, i), first=True)
    S("Story_%s_TourStart::\n\tlockall\n\tsetvar %s, %d\n\tclearflag %s\n\twarpsilent %s, %d, %d\n\twaitstate\n\treleaseall\n\tend\n\n"
      % (city, VAR_TOUR, base + 1, hideflag, MAP, stops[0][0][0], stops[0][0][1]))
    for i in range(1, n + 1):
        (x, y), f = stops[i - 1]
        s = ("Story_%s_Stop%d::\n\tlockall\n\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFaster%s\n\twaitmovement 0\n"
             % (city, i, f.capitalize()))
        if i == 1:
            s += "\tplayse SE_PIN\n\tapplymovement %s, Common_Movement_ExclamationMark\n\twaitmovement 0\n" % lid
        s += "\tmsgbox Story_Text_%sTour%d, MSGBOX_DEFAULT\n\tclosemessage\n" % (city, i)
        if i < n:
            nx, ny = stops[i][0]
            s += "\tsetvar %s, %d\n\twarpsilent %s, %d, %d\n\twaitstate\n\treleaseall\n\tend\n\n" % (VAR_TOUR, base + i + 1, MAP, nx, ny)
        else:
            s += ("\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft\n\twaitmovement 0\n"
                  "\tmsgbox Story_Text_%sGift, MSGBOX_DEFAULT\n\tcall Story_EventScript_Give%s\n"
                  "\tmsgbox Story_Text_%sOutro, MSGBOX_DEFAULT\n\tclosemessage\n"
                  "\tfadescreen FADE_TO_BLACK\n\tremoveobject %s\n\tsetflag %s\n\tsetvar %s, %d\n"
                  "\tfadescreen FADE_FROM_BLACK\n\treleaseall\n\tend\n\n") % (city, gift_tag, city, lid, hideflag, VAR_TOUR, base + n + 1)
        S(s); say("Story_Text_%sTour%d" % (city, i), lines[i - 1])
    say("Story_Text_%sGift" % city, gift_lines)
    say("Story_Text_%sOutro" % city, outro)

# Kip: rough and tumble, blunt, hard headed, calls you CHINESE.
city_tour("SlateportCity", "MAP_SLATEPORT_CITY", "Slateport", "KIP", "LOCALID_STORY_SLATEPORT_KIP", KIP_GFX,
    FLAG["TOUR_HIDE"], 0,
    [((20, 52), "LEFT"), ((16, 53), "UP"), ((26, 40), "UP"), ((29, 28), "UP")],
    [["KIP: Yo. CHINESE. Over here.",
      "Heard you were back in HOENN. Back in LITTLEROOT, even. NERY told me. Had to see for myself.",
      "…You look older. Still skinny.",
      "TATE's off being fancy somewhere, so you're stuck with me. Come on. I'll show you around."],
     ["KIP: SLATEPORT MARKET. Dad used to bring us here every Sunday. Back when he was home on Sundays.",
      "He'd buy fish for Mom, even though he hates fish.",
      "And she'd make him steak, even though she hates steak.",
      "Then they'd argue about it the whole way home. …Good times."],
     ["KIP: STERN's SHIPYARD. Guy builds subs to explore the bottom of the sea.",
      "Mom used to say the sea is where everything starts. Dad said the land is where everything lives.",
      "Same fight, every dinner.",
      "…You know, they used to… … …", "Forget it. Not my story to tell. Ask TATE. He likes talking."],
     ["KIP: That's the OCEANIC MUSEUM. Mom loved that place.", "…Huh. Look at that line.",
      "TEAM AQUA. They've been all over the news lately.", "… … …"]],
    "Pawniard",
    ["KIP: Here. Before I forget.", "Mine's a PAWNIARD. Same as my first one.",
     "Stubborn. Hard-headed. It'll fit right in with you."],
    ["KIP: Don't go easy on it. It hates that.",
     "…And if you go in there today, keep your eyes open, CHINESE.",
     "TATE's in MAUVILLE this week. Go find him. He'll talk your ear off."])

# Tate: cool, city loving, high flying, calls you MONKEY.
city_tour("MauvilleCity", "MAP_MAUVILLE_CITY", "Mauville", "TATE", "LOCALID_STORY_MAUVILLE_TATE", TATE_GFX,
    FLAG["GIFT_HIDE"], 5,
    [((17, 15), "LEFT"), ((8, 14), "UP"), ((35, 6), "UP")],
    [["TATE: MONKEY! Down here!",
      "Look at you. KIP said you got old. He lied. Same old big brother.",
      "Bet he dragged you around SLATEPORT and grunted the whole time.",
      "Welcome to MAUVILLE! Best city in HOENN. Everything under one roof.",
      "Come on. Let me show you the good stuff."],
     ["TATE: The GAME CORNER. Mom made you promise never to let me in here.",
      "…So naturally, it's the first stop.",
      "Dad used to win us dolls here. Mom pretended to be mad, then put every one on the shelf.",
      "They're all still in a box somewhere in LITTLEROOT. She never threw a single one away."],
     ["TATE: RYDEL's CYCLES. Got my first bike here. Rode it straight into a fountain.",
      "…Okay. Real talk for a second, MONKEY.",
      "Mom and Dad? It's a long story. You were away for the worst of it. I'll fill you in soon.",
      "For now, just know they both love us. Even when it doesn't look like it."]],
    "Onix",
    ["TATE: Almost forgot. Got you something.",
     "This ONIX hatched at our old place, way back. One day it'll be a STEELIX.",
     "Tough as steel. Like my big brother."],
    ["TATE: Take care of it, MONKEY. It's family now.",
     "Now go get that BADGE. GANDHAR won't go easy on you. …Probably.",
     "See you around. Higher up than this, next time."])

# --- Kip on Jagged Pass, right after Quoc's reveal ---
add_obj("JaggedPass", "LOCALID_STORY_JAGGED_KIP", KIP_GFX, 15, 8, "UP", flag=FLAG["JAGGED_HIDE"])
S("Story_Jagged_ShowKip::\n\tgoto_if_unset FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY, Story_Return\n\tgoto_if_ne %s, 0, Story_Return\n"
  "\tclearflag %s\n\treturn\n\n" % (VAR_JAGGED, FLAG["JAGGED_HIDE"]))
on_transition("JaggedPass", "Story_Jagged_ShowKip")
for x in (13, 14): add_coord("JaggedPass", x, 7, VAR_JAGGED, 0, "Story_Jagged_Kip")
S("Story_Jagged_Kip::\n\tgoto_if_unset FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY, Story_End\n\tlockall\n"
  "\tplayse SE_PIN\n\tapplymovement LOCALID_STORY_JAGGED_KIP, Common_Movement_ExclamationMark\n\twaitmovement 0\n"
  "\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight\n\twaitmovement 0\n"
  "\tmsgbox Story_Text_JaggedKip, MSGBOX_DEFAULT\n\tclosemessage\n"
  "\tfadescreen FADE_TO_BLACK\n\tremoveobject LOCALID_STORY_JAGGED_KIP\n\tsetflag %s\n\tsetvar %s, 1\n"
  "\tfadescreen FADE_FROM_BLACK\n\treleaseall\n\tend\n\nStory_End::\n\tend\n\n" % (FLAG["JAGGED_HIDE"], VAR_JAGGED))
say("Story_Text_JaggedKip", ["KIP: Yo. CHINESE.", "So now you know. Mom's AQUA, Dad's MAGMA. Family business, I guess.",
    "…Yeah, I knew. TATE too. We figured you'd find out on your own. You always do.",
    "If the old man ever tries something big, call me. I'll be there.", "Now quit standing around. Go get your BADGES."])

# =====================================================================================
# 5. Magma Hideout allies + the parents' desks
# =====================================================================================
SAL_GFX, BRI_GFX = "OBJ_EVENT_GFX_ROXANNE", "OBJ_EVENT_GFX_BRAWLY"
for lid, gfx, x, y, face in [("TATE", TATE_GFX, 9, 33, "RIGHT"), ("KIP", KIP_GFX, 11, 33, "LEFT"),
                             ("SALMAN", SAL_GFX, 9, 32, "DOWN"), ("BRIAN", BRI_GFX, 11, 32, "DOWN")]:
    add_obj("MagmaHideout_1F", "LOCALID_STORY_HIDEOUT_INTRO_" + lid, gfx, x, y, face, flag=FLAG["INTRO_HIDE"])
on_frame("MagmaHideout_1F", VAR_HIDEOUT, 0, "Story_Hideout_Intro")
S("Story_Hideout_Intro::\n\tlockall\n\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp\n\twaitmovement 0\n\tplaybgm MUS_VS_KIP, FALSE\n"  # Heston: the cavalry arrives to Kip's Mars
  "\tmsgbox Story_Text_HideoutIntro, MSGBOX_DEFAULT\n\tclosemessage\n\tfadescreen FADE_TO_BLACK\n" +
  "".join("\tremoveobject LOCALID_STORY_HIDEOUT_INTRO_%s\n" % l for l in ("TATE", "KIP", "SALMAN", "BRIAN")) +
  "\tsetflag %s\n\tclearflag %s\n" % (FLAG["INTRO_HIDE"], FLAG["ALLIES_HIDE"]) +
  "".join("\taddobject LOCALID_STORY_HIDEOUT_1F_%s\n" % p for p in ("ALLY", "ALLYMON", "FOEMON", "FOE")) +
  "\tsetvar %s, 1\n\tfadescreen FADE_FROM_BLACK\n\treleaseall\n\tend\n\n" % VAR_HIDEOUT)
say("Story_Text_HideoutIntro", ["TATE: MONKEY! Wait up!", "KIP: You weren't gonna go in there alone, were you?",
    "SALMAN: Assalamu alaikum, my friend! TATE called us. We came as fast as we could.",
    "BRIAN: Never go into a fight without support. We'll hold the flanks.",
    "BRIAN: You go find your father.", "TATE: Spread out! MONKEY, straight up the middle!"])
# (floor, ally tag, ally gfx, ally mon, foe mon, x, y of the ally; the pair fights to the right)
FIGHTS = [("1F", SAL_GFX, "ARCHEN", "MIGHTYENA", 15, 10, "SALMAN",
           ["SALMAN: Yalla, my friend! Go on!", "A falcon never lets go of its prey. I've got this one!"]),
          ("2F_1R", BRI_GFX, "MACHOKE", "HOUNDOOM", 12, 9, "BRIAN",
           ["BRIAN: Don't wait on me! Keep moving forward.", "I'll hold this flank. Go!"]),
          ("3F_1R", TATE_GFX, "EXCADRILL", "CAMERUPT", 14, 5, "TATE",
           ["TATE: Yo, MONKEY! Dad's up ahead.", "…Go talk some sense into him. I got this clown."]),
          ("4F", KIP_GFX, "KINGAMBIT", "WEEZING", 41, 17, "KIP",
           ["KIP: Go, CHINESE! Dad's through there.", "…Give him one for me."])]
FOE_LINES = ["Not now, kid! This one's a monster!", "Who ARE these people?! The BOSS never said anything about this!",
             "Ugh! Is the BOSS's whole family here?!", "I signed up to dig holes, not fight your brother!"]
for i, (fl, gfx, amon, fmon, x, y, tag, lines) in enumerate(FIGHTS):
    m = "MagmaHideout_" + fl; p = "LOCALID_STORY_HIDEOUT_%s_" % fl
    add_obj(m, p + "ALLY", gfx, x, y, "RIGHT", "Story_Hideout_%s" % tag, FLAG["ALLIES_HIDE"])
    add_obj(m, p + "ALLYMON", "OBJ_EVENT_GFX_SPECIES(%s)" % amon, x + 1, y, "MOVEMENT_TYPE_JOG_IN_PLACE_RIGHT", "0x0", FLAG["ALLIES_HIDE"])
    add_obj(m, p + "FOEMON", "OBJ_EVENT_GFX_SPECIES(%s)" % fmon, x + 2, y, "MOVEMENT_TYPE_JOG_IN_PLACE_LEFT", "0x0", FLAG["ALLIES_HIDE"])
    add_obj(m, p + "FOE", "OBJ_EVENT_GFX_MAGMA_MEMBER_M", x + 3, y, "LEFT", "Story_Hideout_Foe%d" % i, FLAG["ALLIES_HIDE"])
    S("Story_Hideout_%s::\n\tmsgbox Story_Text_Hideout%s, MSGBOX_NPC\n\tend\n\n" % (tag, tag)); say("Story_Text_Hideout" + tag, lines)
    S("Story_Hideout_Foe%d::\n\tmsgbox Story_Text_HideoutFoe%d, MSGBOX_SIGN\n\tend\n\n" % (i, i))
    say("Story_Text_HideoutFoe%d" % i, ["MAGMA GRUNT: " + FOE_LINES[i]])
once(mp("MagmaHideout_4F"), "\tsetflag FLAG_GROUDON_AWAKENED_MAGMA_HIDEOUT\n",
     "\tsetflag FLAG_GROUDON_AWAKENED_MAGMA_HIDEOUT\n\tsetflag %s\n" % FLAG["ALLIES_HIDE"] +
     "".join("\tremoveobject LOCALID_STORY_HIDEOUT_4F_%s\n" % p for p in ("ALLY", "ALLYMON", "FOEMON", "FOE")))
add_bg("MagmaHideout_4F", 14, 23, "Story_EventScript_QuocDesk")
add_bg("AquaHideout_B2F", 22, 13, "Story_EventScript_ShanaDesk")
S("Story_EventScript_QuocDesk::\n\tmsgbox Story_Text_QuocDesk, MSGBOX_SIGN\n\tend\n\n"
  "Story_EventScript_ShanaDesk::\n\tmsgbox Story_Text_ShanaDesk, MSGBOX_SIGN\n\tend\n\n")
say("Story_Text_QuocDesk", ["It's QUOC's desk. Maps of HOENN, covered in red marker.",
    "A photo of you is taped to the monitor. Underneath, in marker: “MY KID.”",
    "There's a sticky note, too: “Call home.” It's been crossed out and rewritten many times."])
say("Story_Text_ShanaDesk", ["It's SHANA's desk. It's covered in letters.",
    "Every one starts “Dear {PLAYER},”… None of them were ever sent.",
    "The top one just says: “I'm sorry I wasn't there for your first POKéMON.”"])

# =====================================================================================
# 6. Mt. Pyre: the parents return the orbs together (after Sootopolis)
# =====================================================================================
swap(mp("MtPyre_Summit"), "MtPyre_Summit_Text_MaxieSilence", [
    "QUOC: {PLAYER}…", "We just gave the ORBS back. Both of us.", "SHANA: We're sorry, sweetie. For all of it.",
    "QUOC: Your mother and I have some talking to do.", "SHANA: The real kind. Not the dinner-table kind.",
    "QUOC: Go on. You've got a LEAGUE to get to.", "SHANA: We'll be there. I promise. This time, we'll be there.",
    "QUOC: …And {PLAYER}? You're still grounded.", "SHANA: QUOC.", "QUOC: …Kidding."])
swap(mp("MtPyre_Summit"), "MtPyre_Summit_Text_ThoseTwoMenReturnedOrbs", [
    "The two who took the ORBS came back together to return them.",
    "A man and a woman… They walked down the mountain side by side.", "Perhaps they are not so evil after all…"])

# =====================================================================================
# 7. Route 128: silence, and one choice
# =====================================================================================
once(mp("Route128"), "\tmsgbox Route128_Text_ArchieIOnlyWanted, MSGBOX_DEFAULT\n",
     "\tfadeoutbgm 1\n\tmsgbox Route128_Text_ArchieIOnlyWanted, MSGBOX_DEFAULT\n"
     "\tmsgbox Story_Text_R128Forgive, MSGBOX_YESNO\n\tcall_if_eq VAR_RESULT, YES, Story_R128_Yes\n"
     "\tcall_if_eq VAR_RESULT, NO, Story_R128_No\n\tfadedefaultbgm\n")
S("Story_R128_Yes::\n\tmsgbox Story_Text_R128Yes, MSGBOX_DEFAULT\n\treturn\n\n"
  "Story_R128_No::\n\tmsgbox Story_Text_R128No, MSGBOX_DEFAULT\n\treturn\n\n")
say("Story_Text_R128Forgive", ["-Forgive her?-"])
say("Story_Text_R128Yes", ["SHANA: …Thank you, sweetie.", "That's more than I deserve."])
say("Story_Text_R128No", ["SHANA: …That's fair.", "I'll earn it. I promise."])

# =====================================================================================
# 8. Champion + Space Center
# =====================================================================================
CR = mp("EverGrandeCity_ChampionsRoom")
once(CR, "EverGrandeCity_ChampionsRoom_EventScript_Wallace::\n\tplaybgm MUS_ENCOUNTER_CHAMPION, FALSE\n",
     "EverGrandeCity_ChampionsRoom_EventScript_Wallace::\n\tplayse SE_M_GUST\n\tplaybgm MUS_NOCTURNE20, FALSE\n"
     "\tmsgbox Story_Text_ChampionWhisper, MSGBOX_DEFAULT\n\tclosemessage\n\tfadeoutbgm 2\n\tdelay 30\n")
say("Story_Text_ChampionWhisper", ["…", "-A wind blows through the CHAMPION's room…-",
    "-The whispers are coming from right in front of you.-"])
swap(CR, "EverGrandeCity_ChampionsRoom_Text_PostBattleSpeech", [
    "HESTON: Every emotion you faced… you didn't run from any of them.",
    "You carried them all this way, and you let them make you stronger.",
    "A falcon from across the sea. A teacher on the mat.",
    "A brother at your side, and one waiting at the top.",
    "A father who finally laughed. A mother who let go.", "And an old friend who finally said something.",
    "You're not the person who started this journey anymore.", "You're better.",
    "And so, I now proclaim you to be the new HOENN region…"])
# Team order: Skeledirge leads (the rival's first Pokemon), Rayquaza last.
tp = "src/data/trainers.party"; t = rd(tp)
m = re.search(r"(=== TRAINER_WALLACE ===\n(?:[^\n]+\n)*?\n)((?:(?:[^=\n][^\n]*\n)+\n?)+?)(?==== )", t)
blk = m.group(2)
mons = [b for b in re.split(r"\n\n+", blk.strip("\n")) if b.strip()]
def sp(b): return b.split("\n")[0].split(" @")[0].strip()
order = ["Skeledirge", "Snorlax", "Great Tusk", "Dialga", "Alakazam", "Rayquaza"]
assert sorted(sp(b) for b in mons) == sorted(order), [sp(b) for b in mons]
newblk = "\n\n".join(sorted(mons, key=lambda b: order.index(sp(b)))) + "\n\n"
t = t[:m.start(2)] + newblk + t[m.end(2):]; wr(tp, t)
# Nicknames: Kip says CHINESE, Tate says MONKEY; Dad is "Dad" until Quoc puts them together.
SC2 = mp("MossdeepCity_SpaceCenter_2F")
swap(SC2, "MossdeepCity_SpaceCenter_2F_Text_StevenWhyStealRocketFuel", ["KIP: Dad, why do you even need rocket fuel?"])
s = rd(mp("MossdeepCity_SpaceCenter_1F"))
s = s.replace('"I\'m not letting that CHINESE blow\\n"', '"I\'m not letting the old man blow\\n"')
wr(mp("MossdeepCity_SpaceCenter_1F"), s)

# =====================================================================================
# 9. Ending: the dinner table (after the credits, first time downstairs)
# =====================================================================================
# Brendan's house (boy) and May's house (girl) are mirror images: x' = 10 - x.
SEATS = {"QUOC": ("OBJ_EVENT_GFX_MAXIE", 5, 6, "LEFT"), "TATE": (TATE_GFX, 5, 7, "LEFT"),
         "SHANA": ("OBJ_EVENT_GFX_ARCHIE", 2, 6, "RIGHT"), "KIP": (KIP_GFX, 2, 7, "RIGHT"),
         "GSANDY": ("OBJ_EVENT_GFX_SIDNEY", 3, 5, "DOWN")}
for house, mirror in [("BrendansHouse", False), ("MaysHouse", True)]:
    m = "LittlerootTown_%s_1F" % house
    def mx(x): return 10 - x if mirror else x
    def mf(f): return {"LEFT": "RIGHT", "RIGHT": "LEFT"}.get(f, f) if mirror else f
    for who, (gfx, x, y, f) in SEATS.items():
        add_obj(m, "LOCALID_STORY_DINNER_%s_%s" % ("M" if mirror else "B", who), gfx, mx(x), y, mf(f), flag=FLAG["DINNER_HIDE"])
    pre = "Story_Dinner%s" % ("M" if mirror else "B")
    S(("%(p)s_Setup::\n\tgoto_if_ne %(v)s, 1, Story_Return\n\tclearflag %(h)s\n\tsetflag FLAG_HIDE_PLAYERS_HOUSE_DAD\n"
       "\tsetobjectxyperm LOCALID_PLAYERS_HOUSE_1F_MOM, %(nx)d, 5\n\tsetobjectmovementtype LOCALID_PLAYERS_HOUSE_1F_MOM, MOVEMENT_TYPE_FACE_DOWN\n\treturn\n\n"
       "%(p)s_Start::\n\tlockall\n\tsetvar %(v)s, 1\n\twarpsilent MAP_LITTLEROOT_TOWN_%(H)s_1F, %(px)d, 8\n\twaitstate\n\treleaseall\n\tend\n\n"
       "%(p)s_Scene::\n\tlockall\n\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp\n\twaitmovement 0\n"
       "\tcall Story_EventScript_DinnerTalk\n"
       "\tfadescreen FADE_TO_BLACK\n\tsetflag %(h)s\n\tsetflag %(d)s\n\tclearflag FLAG_HIDE_PLAYERS_HOUSE_DAD\n\tsetvar %(v)s, 2\n"
       "\tmsgbox Story_Text_NextMorning, MSGBOX_DEFAULT\n\tclosemessage\n"
       "\twarpsilent MAP_LITTLEROOT_TOWN_%(H)s_2F, %(sx)d, 1\n\twaitstate\n\treleaseall\n\tend\n\n")
      % {"p": pre, "v": VAR_DINNER, "h": FLAG["DINNER_HIDE"], "d": FLAG["DINNER_DONE"], "nx": mx(4), "px": mx(4),
         "H": house.replace("House", "_HOUSE").upper().replace("BRENDANS_HOUSE", "BRENDANS_HOUSE").replace("MAYS_HOUSE", "MAYS_HOUSE"),
         "sx": 1 if mirror else 7})
    on_transition(m, pre + "_Setup")
    # The S.S. Ticket scene (VAR_LITTLEROOT_HOUSES_STATE_MAY == 3) now waits until after dinner.
    once(mp(m), "\tmap_script_2 VAR_LITTLEROOT_HOUSES_STATE_MAY, 3, PlayersHouse_1F_EventScript_GetSSTicketAndSeeLatiTV\n",
         "\tmap_script_2 %s, 1, %s_Scene\n" % (VAR_DINNER, pre) +
         "\tmap_script_2 VAR_LITTLEROOT_HOUSES_STATE_MAY, 3, %s_Gate\n" % pre)
    # Only in the player's own house (Brendan's = boy, May's = girl); the neighbor's house keeps vanilla.
    S("%s_Gate::\n\tcheckplayergender\n\tgoto_if_eq VAR_RESULT, %s, PlayersHouse_1F_EventScript_GetSSTicketAndSeeLatiTV\n"
      "\tgoto_if_unset %s, %s_Start\n\tgoto PlayersHouse_1F_EventScript_GetSSTicketAndSeeLatiTV\n\tend\n\n"
      % (pre, "MALE" if mirror else "FEMALE", FLAG["DINNER_DONE"], pre))
S("Story_EventScript_DinnerTalk::\n\tmsgbox Story_Text_Dinner1, MSGBOX_DEFAULT\n\tclosemessage\n\tdelay 30\n"
  "\tmsgbox Story_Text_Dinner2, MSGBOX_DEFAULT\n\tclosemessage\n\tdelay 40\n\tplayse SE_M_GUST\n"
  "\tmsgbox Story_Text_Dinner3, MSGBOX_DEFAULT\n\tclosemessage\n\tdelay 60\n\treturn\n\n")
say("Story_Text_Dinner1", ["NERY: There you are! Sit, sit. Everyone's here.",
    "-For the first time in years, every chair at the table is full.-",
    "TATE: Champion sleeps in, huh, MONKEY?", "KIP: He earned it. …Don't tell him I said that.",
    "SHANA: I made fish, sweetie.", "QUOC: And I made steak.", "SHANA: …Of course you did.",
    "QUOC: The land feeds the family, SHANA.", "SHANA: The sea feeds the land, QUOC.",
    "NERY: Surf and turf, then! Nobody floods or erupts anything at my table.",
    "QUOC: …Hahaha! Fair enough."])
say("Story_Text_Dinner2", ["G. SANDY: Ho ho! Now THIS is a simple life. A full table!",
    "SHANA: {PLAYER}… eat something. You look skinny.", "QUOC: Hey! That's my line!",
    "G. SANDY: Ho ho! You both got that line from ME.", "-Everyone laughs.-"])
say("Story_Text_Dinner3", ["-Somewhere, very softly, a familiar voice…-", "???: …Welcome home."])
say("Story_Text_NextMorning", ["-The next morning…-"])

# =====================================================================================
# 10. Sound cues
# =====================================================================================
# The rival's Nocturne starts the moment ??? appears (it used to start at the battle).
for m in ["Route103", "Route104", "RustboroCity", "Route110", "Route119", "LilycoveCity",
          "LittlerootTown_BrendansHouse_2F", "LittlerootTown_MaysHouse_2F"]:
    s = rd(mp(m)); n = s.count("MUS_ENCOUNTER_MAY") + s.count("MUS_ENCOUNTER_BRENDAN"); assert n, m
    wr(mp(m), s.replace("MUS_ENCOUNTER_MAY", "MUS_NOCTURNE20").replace("MUS_ENCOUNTER_BRENDAN", "MUS_NOCTURNE20"))
once(mp("MauvilleCity"), "\tmsgbox MauvilleCity_Text_WallyWantToChallengeGym, MSGBOX_DEFAULT\n",
     "\tplaybgm MUS_NOCTURNE20, FALSE\n\tmsgbox MauvilleCity_Text_WallyWantToChallengeGym, MSGBOX_DEFAULT\n")
once(mp("VictoryRoad_1F"), "\tmsgbox VictoryRoad_1F_Text_WallyNotGoingToLoseAnymore, MSGBOX_DEFAULT\n",
     "\tplaybgm MUS_NOCTURNE20, FALSE\n\tmsgbox VictoryRoad_1F_Text_WallyNotGoingToLoseAnymore, MSGBOX_DEFAULT\n")
# Anger (Route 119): thunder on each CRACK and SNAP. Heston's words are kept; the box is just split.
R119 = mp("Route119"); s = rd(R119)
body = re.search(r"^Route119_Text_MayIntro:\n((?:\t\.string .*\n)+)", s, re.M).group(1)
lines = re.findall(r'\t\.string "(.*)"\n', body)
assert lines[:6] == ["…\\p", "-CRACK-\\p", "…\\p", "-SNAP-\\p", "…\\p", "???: I give… I give…\\p"], lines[:6]
rest = lines[5:]
S("Story_EventScript_AngerIntro::\n\tmsgbox Story_Text_AngerDots, MSGBOX_DEFAULT\n\tplayse SE_THUNDER\n"
  "\tmsgbox Story_Text_AngerCrack, MSGBOX_DEFAULT\n\tmsgbox Story_Text_AngerDots, MSGBOX_DEFAULT\n\tplayse SE_THUNDER\n"
  "\tmsgbox Story_Text_AngerSnap, MSGBOX_DEFAULT\n\tmsgbox Story_Text_AngerDots, MSGBOX_DEFAULT\n"
  "\tmsgbox Story_Text_AngerRest, MSGBOX_DEFAULT\n\treturn\n\n"
  "Story_Text_AngerDots:\n\t.string \"…$\"\n\nStory_Text_AngerCrack:\n\t.string \"-CRACK-$\"\n\n"
  "Story_Text_AngerSnap:\n\t.string \"-SNAP-$\"\n\nStory_Text_AngerRest:\n" + "".join('\t.string "%s"\n' % l for l in rest) + "\n")
for who in ("May", "Brendan"):
    once(R119, "\tmsgbox Route119_Text_%sIntro, MSGBOX_DEFAULT\n" % who, "\tcall Story_EventScript_AngerIntro\n")
# Sadness (Route 110): light rain for the scene only.
R110 = mp("Route110")
for who in ("May", "Brendan"):
    once(R110, "\tmsgbox Route110_Text_%sLetsBattle, MSGBOX_DEFAULT\n" % who,
         "\tsetweather WEATHER_RAIN\n\tdoweather\n\tmsgbox Route110_Text_%sLetsBattle, MSGBOX_DEFAULT\n" % who)
    once(R110, "\tmsgbox Route110_Text_%sExplainItemfinder, MSGBOX_DEFAULT\n" % who,
         "\tmsgbox Route110_Text_%sExplainItemfinder, MSGBOX_DEFAULT\n\tresetweather\n\tdoweather\n" % who)
# Isolation (Lilycove): the music drops out, and the 52-hertz whale sings.
LIL = mp("LilycoveCity")
for who in ("May", "Brendan"):
    for v in ("YouGoingToCollectBadges", "YouGoingToPokemonLeague", "YouGoingToBattleFrontier"):
        once(LIL, "\tmsgbox LilycoveCity_Text_%s%s, MSGBOX_DEFAULT\n" % (who, v), "\tcall Story_EventScript_Whale52\n")
S("Story_EventScript_Whale52::\n\tfadeoutbgm 1\n\tmsgbox Story_Text_SeaQuiet, MSGBOX_DEFAULT\n\tclosemessage\n\tdelay 30\n"
  "\tplaymoncry SPECIES_WAILORD, CRY_MODE_WEAK\n\tmsgbox Story_Text_Sings52, MSGBOX_DEFAULT\n\twaitmoncry\n"
  "\tmsgbox Story_Text_NothingBack, MSGBOX_DEFAULT\n\tclosemessage\n\tdelay 60\n\tfadedefaultbgm\n\treturn\n\n")
S("Story_Text_SeaQuiet:\n\t.string \"-The sea goes quiet…-$\"\n\n"
  "Story_Text_Sings52:\n\t.string \"-Somewhere far out, something\\n\"\n\t.string \"sings at 52 hertz…-$\"\n\n"
  "Story_Text_NothingBack:\n\t.string \"-…and nothing sings back.-$\"\n\n")

# =====================================================================================
# Flags that start set (hidden objects), and the new script file
# =====================================================================================
once("data/scripts/new_game.inc", "EventScript_ResetAllMapFlags::\n",
     "EventScript_ResetAllMapFlags::\n" + "".join("\tsetflag %s\n" % FLAG[k] for k in
     ("TOUR_HIDE", "GIFT_HIDE", "JAGGED_HIDE", "ALLIES_HIDE", "DINNER_HIDE")))
wr("data/scripts/story_expansion.inc", "@ Story expansion (story-expansion.py). Generated; edit the script, not this file.\n\n" + "".join(OUT))
once("data/event_scripts.s", '\t.include "data/scripts/players_house.inc"\n',
     '\t.include "data/scripts/players_house.inc"\n\t.include "data/scripts/story_expansion.inc"\n')
print("Story expansion applied.")
