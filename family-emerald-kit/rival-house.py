# The neighbor's house in Littleroot (Prof. Birch's family). No rival lives there any more.
# Birch's wife is an old family friend who sends you upstairs to grab something your parents left.
# Upstairs is empty: as soon as you arrive, you hear a quiet whisper (Heston's lines).
# Covers both houses (May's house if you play a boy, Brendan's if you play a girl).
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/rival-house.py
import re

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

# --- Downstairs: Birch's wife (the text is shared by both houses) ---
H1 = "data/maps/LittlerootTown_MaysHouse_1F/scripts.inc"
swap(H1, "RivalsHouse_1F_Text_OhYoureTheNewNeighbor", [
    "Oh! {PLAYER}{KUN}, is that you?\\p",
    "Look how big you've gotten!\\n",
    "Your parents and I go way back,\\l",
    "you know.\\p",
    "Oh, before I forget!\\n",
    "They left something for you\\l",
    "upstairs.\\p",
    "Would you go up and grab it,\\n",
    "dear?$"])
swap(H1, "RivalsHouse_1F_Text_LikeChildLikeFather", [
    "Go on up, dear.\\n",
    "It should be right upstairs.$"])
swap(H1, "RivalsHouse_1F_Text_TooBusyToNoticeVisit", [
    "Hm? Nothing up there?\\p",
    "That's odd… I could've sworn…\\p",
    "…Never mind, dear.\\n",
    "Maybe I'm just getting old.$"])
swap(H1, "RivalsHouse_1F_Text_WentOutToRoute103", [
    "My husband's out doing field work\\n",
    "again.\\p",
    "PROF. BIRCH can't sit still for\\n",
    "a minute, that man!$"])

# --- Upstairs: the whisper ---
H2 = "data/maps/LittlerootTown_MaysHouse_2F/scripts.inc"
WHISPER = ["-The room is empty…\\n", "…but someone is whispering.-\\p",
           "???: …\\p", "…You seem familiar.\\p", "…\\p",
           "Nothing is up here.\\n", "You should head back downstairs.$"]
swap(H2, "RivalsHouse_2F_Text_MayWhoAreYou", WHISPER)
swap(H2, "RivalsHouse_2F_Text_BrendanWhoAreYou", WHISPER)
swap(H2, "RivalsHouse_2F_Text_ItsRivalsPokeBall", ["There's nothing here…$"])

for house, who, upper in [("MaysHouse", "May", "MAYS"), ("BrendansHouse", "Brendan", "BRENDANS")]:
    p = "data/maps/LittlerootTown_%s_2F/scripts.inc" % house
    pre = "LittlerootTown_%s_2F" % house
    # 1. The whisper plays the moment you arrive upstairs (instead of when you check the Poke Ball).
    replace_once(p,
        "\tmap_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, %s_OnWarp\n\t.byte 0\n" % pre,
        "\tmap_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, %s_OnWarp\n"
        "\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, %s_OnFrame\n\t.byte 0\n\n"
        "%s_OnFrame:\n"
        "\tmap_script_2 VAR_LITTLEROOT_RIVAL_STATE, 2, %s_EventScript_Whisper\n"
        "\t.2byte 0\n\n"
        "%s_EventScript_Whisper::\n"
        "\tlockall\n"
        "\tdelay 30\n"
        "\tmsgbox RivalsHouse_2F_Text_%sWhoAreYou, MSGBOX_DEFAULT\n"
        "\tclosemessage\n"
        "\tsetvar VAR_LITTLEROOT_RIVAL_STATE, 3\n"
        "\tsetvar VAR_LITTLEROOT_TOWN_STATE, 1\n"
        "\treleaseall\n"
        "\tend\n" % (pre, pre, pre, pre, pre, who))
    # 2. The room is empty: hide the rival's Poke Ball.
    replace_once(p,
        "%s_OnTransition:\n" % pre,
        "%s_OnTransition:\n\tsetflag FLAG_HIDE_LITTLEROOT_TOWN_%s_HOUSE_2F_POKE_BALL\n" % (pre, upper))

# 3. The rival never moves back into the bedroom after Lilycove.
LIL = "data/maps/LilycoveCity/scripts.inc"
replace_once(LIL, "\tclearflag FLAG_HIDE_LITTLEROOT_TOWN_MAYS_HOUSE_RIVAL_BEDROOM\n", "")
replace_once(LIL, "\tclearflag FLAG_HIDE_LITTLEROOT_TOWN_BRENDANS_HOUSE_RIVAL_BEDROOM\n", "")

# --- Birch's Lab: no rival here. Birch himself sends you to Route 103, then gives you the
# POKéDEX and 5 POKé BALLS, with a quick catching how-to. ---
LAB = "data/maps/LittlerootTown_ProfessorBirchsLab/scripts.inc"
L = "LittlerootTown_ProfessorBirchsLab_"
replace_once(LAB,
    "\tclosemessage\n"
    "\tapplymovement LOCALID_BIRCHS_LAB_RIVAL, " + L + "Movement_RivalApproachPlayer\n"
    "\twaitmovement 0\n"
    "\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight\n"
    "\twaitmovement 0\n"
    "\tcheckplayergender\n"
    "\tcall_if_eq VAR_RESULT, MALE, " + L + "EventScript_MayGivePokeBalls\n"
    "\tcall_if_eq VAR_RESULT, FEMALE, " + L + "EventScript_BrendanGivePokeBalls\n",
    "\tcall " + L + "EventScript_MayGivePokeBalls\n")
# The rival no longer waits in the lab after Route 103.
replace_once("data/maps/Route103/scripts.inc", "\tclearflag FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_RIVAL\n", "")

swap(LAB, L + "Text_MightBeGoodIdeaToGoSeeRival", [
    "PROF. BIRCH: If you work at POKéMON\\n",
    "and gain experience, I think you'll make\\l",
    "an extremely good TRAINER.\\p",
    "Why not head out to ROUTE 103\\n",
    "and get some practice?$"])
swap(LAB, L + "Text_GetRivalToTeachYou", [
    "PROF. BIRCH: Great!\\n",
    "Go on, then. Have fun out there!$"])
swap(LAB, L + "Text_DontBeThatWay", [
    "PROF. BIRCH: Oh, don't be that way.\\n",
    "A little practice will do you good!$"])
swap(LAB, L + "Text_HeardYouBeatRivalTakePokedex", [
    "PROF. BIRCH: Oh, hi, {PLAYER}{KUN}!\\n",
    "Back from ROUTE 103 already?\\p",
    "…Hm? You look like you've just\\n",
    "seen a ghost!\\p",
    "Ha ha! Well, your POKéMON certainly\\n",
    "looks tougher.\\p",
    "Here, {PLAYER}{KUN}, I ordered this for my\\n",
    "research, but I think you should have\\l",
    "this POKéDEX.$"])
swap(LAB, L + "Text_ExplainPokedex", [
    "PROF. BIRCH: The POKéDEX is a high-tech\\n",
    "tool that automatically makes a record\\l",
    "of any POKéMON you meet or catch.$"])
swap(LAB, L + "Text_MayGotPokedexTooTakeThese", [
    "PROF. BIRCH: Oh, and you'll need\\n",
    "these, too!$"])
swap(LAB, L + "Text_CatchCutePokemonWithPokeBalls", [
    "PROF. BIRCH: Those are POKé BALLS.\\p",
    "Weaken a wild POKéMON in battle,\\n",
    "then throw one to catch it.\\p",
    "The weaker it is, the better\\n",
    "your chances!$"])
swap(LAB, L + "Text_OhYourBagsFull", ["PROF. BIRCH: Oh? Your BAG's full.$"])
swap(LAB, L + "Text_BirchRivalGoneHome", [
    "PROF. BIRCH: If you or your POKéMON\\n",
    "get tired, you should get some rest\\l",
    "at home.$"])
swap(LAB, L + "Text_BirchEnjoysRivalsHelpToo", [
    "PROF. BIRCH is studying the habitats\\n",
    "and distribution of POKéMON.\\p",
    "He's always out in the field.\\n",
    "I can barely keep up!$"])

print("Updated the neighbor's house and Birch's Lab.")
