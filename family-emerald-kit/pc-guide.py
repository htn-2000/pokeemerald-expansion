#!/usr/bin/env python3
"""GUIDE NPC in every Hoenn Pokemon Center (Heston approved 2026-12-03, thread
"Rebalance evolutions and badge-tiered stone shops", Part 4 of the proposal doc).

He stands left of the counter (3,2) facing down and answers questions from a menu. Answers follow your
badge count: current level cap, which stones and Mega Stones you can buy, Paradox Pokemon (from 2 badges),
legendary portals (from 5 badges, with a clue to the Scorched Slab portal until it is used). He is also a
free Move Deleter (HMs included). Move tutors stay one-time, as in vanilla.

Run from the pokeemerald-expansion folder, after legendary-portals.py (run-all.sh does this):
    python3 /path/to/pc-guide.py
"""
import json, os, struct, sys

if not os.path.exists("data/event_scripts.s"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")
INC = "data/scripts/pc_guide.inc"
if os.path.exists(INC):
    sys.exit("Guide already added (data/scripts/pc_guide.inc exists).")

CENTERS = ["OldaleTown", "PetalburgCity", "RustboroCity", "DewfordTown", "SlateportCity", "MauvilleCity",
           "VerdanturfTown", "FallarborTown", "LavaridgeTown", "FortreeCity", "LilycoveCity", "MossdeepCity",
           "SootopolisCity", "PacifidlogTown", "EverGrandeCity", "BattleFrontier"]
X, Y = 3, 2                      # left of the counter; free in all 16 centers (shared layout)
GFX = "OBJ_EVENT_GFX_MAN_2"      # same look as the Victory Road guide
PORTAL1_FLAG = "FLAG_UNUSED_0x020"   # Scorched Slab portal (legendary-portals.py), set once it is used

CAPS = [(18, "SALMAN"), (26, "BRIAN"), (34, "GANDHAR"), (42, "NATALYN"), (50, "MAX"), (56, "RAIIE"),
        (70, "MYKO & TIFF"), (78, "MEGGIE"), (100, "the POKéMON LEAGUE")]


def text(label, lines):
    """lines: list of strings; '\\p' style breaks are written by hand in each line."""
    return "%s:\n%s\n" % (label, "".join('\t.string "%s"\n' % l for l in lines))


s = ["@ GUIDE NPC in every Pokemon Center (added by pc-guide.py)\n\n"]
s.append("""PcGuide_EventScript_Guide::
\tlock
\tfaceplayer
\tmsgbox PcGuide_Text_Hello, MSGBOX_DEFAULT
PcGuide_EventScript_Menu::
\tmessage PcGuide_Text_WhatToKnow
\twaitmessage
\tdynmultipush PcGuide_Text_OptCaps, 0
\tdynmultipush PcGuide_Text_OptEvo, 1
\tdynmultipush PcGuide_Text_OptRegional, 2
\tdynmultipush PcGuide_Text_OptTutors, 3
\tdynmultipush PcGuide_Text_OptForget, 4
\tdynmultipush PcGuide_Text_OptStones, 5
\tcall_if_set FLAG_BADGE02_GET, PcGuide_EventScript_PushParadox
\tdynmultipush PcGuide_Text_OptMega, 7
\tcall_if_set FLAG_BADGE05_GET, PcGuide_EventScript_PushPortals
\tdynmultipush PcGuide_Text_OptBye, 9
\tdynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
\tswitch VAR_RESULT
\tcase 0, PcGuide_EventScript_Caps
\tcase 1, PcGuide_EventScript_Evo
\tcase 2, PcGuide_EventScript_Regional
\tcase 3, PcGuide_EventScript_Tutors
\tcase 4, PcGuide_EventScript_Forget
\tcase 5, PcGuide_EventScript_Stones
\tcase 6, PcGuide_EventScript_Paradox
\tcase 7, PcGuide_EventScript_Mega
\tcase 8, PcGuide_EventScript_Portals
\tgoto PcGuide_EventScript_Bye

PcGuide_EventScript_PushParadox::
\tdynmultipush PcGuide_Text_OptParadox, 6
\treturn

PcGuide_EventScript_PushPortals::
\tdynmultipush PcGuide_Text_OptPortals, 8
\treturn

PcGuide_EventScript_Bye::
\tmsgbox PcGuide_Text_Bye, MSGBOX_DEFAULT
\trelease
\tend

PcGuide_EventScript_Again::
\tgoto PcGuide_EventScript_Menu

""")

# Level caps: highest badge first.
c = "PcGuide_EventScript_Caps::\n"
for n in range(8, 0, -1):
    c += "\tgoto_if_set FLAG_BADGE%02d_GET, PcGuide_EventScript_Cap%d\n" % (n, n)
c += "\tgoto PcGuide_EventScript_Cap0\n"
for n, (cap, who) in enumerate(CAPS):
    c += "PcGuide_EventScript_Cap%d::\n\tmsgbox PcGuide_Text_Cap%d, MSGBOX_DEFAULT\n\tgoto PcGuide_EventScript_Again\n" % (n, n)
s.append(c + "\n")

s.append("""PcGuide_EventScript_Evo::
\tmsgbox PcGuide_Text_Evo, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again

PcGuide_EventScript_Regional::
\tmsgbox PcGuide_Text_Regional, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again

PcGuide_EventScript_Tutors::
\tmsgbox PcGuide_Text_Tutors, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again

PcGuide_EventScript_Stones::
\tmsgbox PcGuide_Text_Stones, MSGBOX_DEFAULT
\tgoto_if_set FLAG_BADGE04_GET, PcGuide_EventScript_Stones4
\tgoto_if_set FLAG_BADGE03_GET, PcGuide_EventScript_Stones3
\tgoto_if_set FLAG_BADGE02_GET, PcGuide_EventScript_Stones2
\tmsgbox PcGuide_Text_Stones0, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again
PcGuide_EventScript_Stones2::
\tmsgbox PcGuide_Text_Stones2, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again
PcGuide_EventScript_Stones3::
\tmsgbox PcGuide_Text_Stones3, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again
PcGuide_EventScript_Stones4::
\tmsgbox PcGuide_Text_Stones4, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again

PcGuide_EventScript_Paradox::
\tmsgbox PcGuide_Text_Paradox, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again

PcGuide_EventScript_Mega::
\tgoto_if_unset FLAG_BADGE05_GET, PcGuide_EventScript_Mega0
\tmsgbox PcGuide_Text_Mega, MSGBOX_DEFAULT
\tgoto_if_set FLAG_BADGE08_GET, PcGuide_EventScript_Mega8
\tgoto_if_set FLAG_BADGE07_GET, PcGuide_EventScript_Mega7
\tgoto_if_set FLAG_BADGE06_GET, PcGuide_EventScript_Mega6
\tmsgbox PcGuide_Text_Mega5, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again
PcGuide_EventScript_Mega0::
\tmsgbox PcGuide_Text_Mega0, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again
PcGuide_EventScript_Mega6::
\tmsgbox PcGuide_Text_Mega6, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again
PcGuide_EventScript_Mega7::
\tmsgbox PcGuide_Text_Mega7, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again
PcGuide_EventScript_Mega8::
\tmsgbox PcGuide_Text_Mega8, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again

PcGuide_EventScript_Portals::
\tmsgbox PcGuide_Text_Portals, MSGBOX_DEFAULT
\tgoto_if_set %s, PcGuide_EventScript_Again
\tmsgbox PcGuide_Text_PortalClue, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again

@ FORGET A MOVE: the Lilycove Move Deleter's steps, free, HMs included.
PcGuide_EventScript_Forget::
\tmsgbox PcGuide_Text_ForgetIntro, MSGBOX_YESNO
\tgoto_if_eq VAR_RESULT, NO, PcGuide_EventScript_Again
PcGuide_EventScript_ForgetChoose::
\tmsgbox PcGuide_Text_ForgetWhichMon, MSGBOX_DEFAULT
\tchooseboxmon SELECT_PC_MON_MOVE_DELETER
\twaitstate
\tgoto_if_eq VAR_0x8004, PARTY_NOTHING_CHOSEN, PcGuide_EventScript_Again
\tspecial IsSelectedMonEgg
\tgoto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_ForgetEgg
\tspecial GetNumMovesSelectedMonHas
\tgoto_if_eq VAR_RESULT, 1, PcGuide_EventScript_ForgetOnlyOne
\tmsgbox PcGuide_Text_ForgetWhichMove, MSGBOX_DEFAULT
\tfadescreen FADE_TO_BLACK
\tspecial MoveDeleterChooseMoveToForget
\tfadescreen FADE_FROM_BLACK
\tgoto_if_eq VAR_0x8005, MAX_MON_MOVES, PcGuide_EventScript_ForgetChoose
\tspecial BufferMoveDeleterNicknameAndMove
\tmsgbox PcGuide_Text_ForgetConfirm, MSGBOX_YESNO
\tgoto_if_eq VAR_RESULT, NO, PcGuide_EventScript_Again
\tspecial IsLastMonThatKnowsSurf
\tgoto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_ForgetSurf
\tspecial MoveDeleterForgetMove
\tplayfanfare MUS_MOVE_DELETED
\twaitfanfare
\tmsgbox PcGuide_Text_ForgetDone, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again
PcGuide_EventScript_ForgetEgg::
\tmsgbox PcGuide_Text_ForgetEgg, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again
PcGuide_EventScript_ForgetOnlyOne::
\tspecial BufferMoveDeleterNicknameAndMove
\tmsgbox PcGuide_Text_ForgetOnlyOne, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again
PcGuide_EventScript_ForgetSurf::
\tspecial BufferMoveDeleterNicknameAndMove
\tmsgbox PcGuide_Text_ForgetSurf, MSGBOX_DEFAULT
\tgoto PcGuide_EventScript_Again

""" % PORTAL1_FLAG)

T = []
T.append(text("PcGuide_Text_Hello", ["GUIDE: Hey there! This region plays\\n", "by a few new rules.$"]))
T.append(text("PcGuide_Text_WhatToKnow", ["What do you want to know?$"]))
for lab, opt in [("Caps", "LEVEL CAPS"), ("Evo", "EVOLUTION"), ("Regional", "REGIONAL FORMS"),
                 ("Tutors", "MOVE TUTORS"), ("Forget", "FORGET A MOVE"), ("Stones", "STONES"),
                 ("Paradox", "PARADOX POKéMON"), ("Mega", "MEGA STONES"), ("Portals", "PORTALS"),
                 ("Bye", "BYE")]:
    T.append(text("PcGuide_Text_Opt" + lab, [opt + "$"]))
T.append(text("PcGuide_Text_Bye", ["GUIDE: Good luck out there!$"]))
for n, (cap, who) in enumerate(CAPS):
    if n < 8:
        T.append(text("PcGuide_Text_Cap%d" % n, [
            "GUIDE: Your POKéMON can't grow past\\n", "Lv %d until you beat %s.\\p" % (cap, who),
            "RARE CANDY and EXP stop at the\\n", "cap too.$"]))
    else:
        T.append(text("PcGuide_Text_Cap%d" % n, [
            "GUIDE: Eight BADGES! Your cap is\\n", "Lv %d now, for VICTORY ROAD and\\l" % cap,
            "%s.$" % who]))
T.append(text("PcGuide_Text_Evo", [
    "GUIDE: Nobody here needs a trade or\\n", "a friendship check.\\p",
    "POKéMON that used to need those now\\n", "evolve by level or with a stone.\\p",
    "KADABRA, HAUNTER and friends evolve\\n", "at Lv 36. MACHOKE at Lv 32.$"]))
T.append(text("PcGuide_Text_Regional", [
    "GUIDE: Want a different look? Use a\\n", "stone instead of the level-up.\\p",
    "SUN STONE gives the ALOLAN form.\\n", "SHINY STONE, the GALARIAN form.\\l",
    "DUSK STONE, the HISUIAN form.\\p",
    "Saving one for a stone? Press B to\\n", "stop the level-up evolution.$"]))
T.append(text("PcGuide_Text_Tutors", [
    "GUIDE: Forgot a move? Open a POKéMON's\\n", "MOVES page in its summary to\\l",
    "relearn it any time.\\p",
    "Tutors around HOENN teach special\\n", "moves, once each: SLATEPORT,\\l",
    "MAUVILLE, VERDANTURF, LAVARIDGE,\\l", "FALLARBOR, FORTREE, LILYCOVE,\\l",
    "MOSSDEEP, SOOTOPOLIS, PACIFIDLOG.$"]))
T.append(text("PcGuide_Text_Stones", [
    "GUIDE: POKé MARTS sell evolution\\n", "stones for ¥1,000.\\p",
    "2 BADGES: FIRE, WATER, THUNDER, LEAF.\\n", "3 BADGES: MOON, SUN, ICE.\\l",
    "4 BADGES: SHINY, DUSK, DAWN.$"]))
T.append(text("PcGuide_Text_Stones0", ["Come back with 2 BADGES for the\\n", "first ones.$"]))
T.append(text("PcGuide_Text_Stones2", ["You can buy the FIRE, WATER,\\n", "THUNDER and LEAF STONES now.\\l",
                                       "MOON, SUN and ICE come next BADGE.$"]))
T.append(text("PcGuide_Text_Stones3", ["You can buy seven kinds now.\\n", "SHINY, DUSK and DAWN come next BADGE.$"]))
T.append(text("PcGuide_Text_Stones4", ["Every stone is on the shelves now.$"]))
T.append(text("PcGuide_Text_Paradox", [
    "GUIDE: Keep your eyes open on the\\n", "routes.\\p",
    "About 1 in 50 wild POKéMON is a\\n", "strange ancient or futuristic one.\\p",
    "The further you travel, the stronger\\n", "they get.$"]))
T.append(text("PcGuide_Text_Mega0", ["GUIDE: MEGA STONES? MAX holds the key\\n", "to that one.$"]))
T.append(text("PcGuide_Text_Mega", [
    "GUIDE: With the MEGA RING, every new\\n", "BADGE puts stronger MEGA STONES on\\l",
    "the shelves, up to the eighth.$"]))
T.append(text("PcGuide_Text_Mega5", ["Right now: your first partner's stone\\n",
                                     "and lighter ones like BEEDRILLITE.\\p",
                                     "Next BADGE: sturdier ones like\\n", "AGGRONITE.$"]))
T.append(text("PcGuide_Text_Mega6", ["Sturdier ones like AGGRONITE are in.\\n",
                                     "Next BADGE: big hitters like\\l", "GARDEVOIRITE.$"]))
T.append(text("PcGuide_Text_Mega7", ["Big hitters like GARDEVOIRITE are in.\\n",
                                     "Next BADGE: the strongest, like\\l", "METAGROSSITE.$"]))
T.append(text("PcGuide_Text_Mega8", ["Every MEGA STONE we sell is on the\\n", "shelves now.$"]))
T.append(text("PcGuide_Text_Portals", [
    "GUIDE: People have seen dark portals\\n", "around HOENN.\\p",
    "A legendary POKéMON waits inside\\n", "each one. You get one try.\\p",
    "Catch it, defeat it or run, and the\\n", "portal vanishes. Say NO and it\\l",
    "waits for you.$"]))
T.append(text("PcGuide_Text_PortalClue", [
    "A fisherman told me the SCORCHED\\n", "SLAB off ROUTE 120 hums with power.\\p",
    "You'll need SURF to get there.$"]))
T.append(text("PcGuide_Text_ForgetIntro", [
    "GUIDE: Stuck with an HM move? I can\\n", "make a POKéMON forget any move,\\l",
    "HMs included. Free of charge.\\p", "Want me to?$"]))
T.append(text("PcGuide_Text_ForgetWhichMon", ["Which POKéMON should forget a move?$"]))
T.append(text("PcGuide_Text_ForgetWhichMove", ["Which move should be forgotten?$"]))
T.append(text("PcGuide_Text_ForgetConfirm", ["Hm! {STR_VAR_1}'s {STR_VAR_2}?\\n", "Forget it for good?$"]))
T.append(text("PcGuide_Text_ForgetDone", ["Done! {STR_VAR_1} forgot\\n", "{STR_VAR_2} completely.$"]))
T.append(text("PcGuide_Text_ForgetEgg", ["That's an EGG! It doesn't know any\\n", "moves yet.$"]))
T.append(text("PcGuide_Text_ForgetOnlyOne", ["{STR_VAR_1} only knows one move.\\n", "I can't take that away.$"]))
T.append(text("PcGuide_Text_ForgetSurf", ["{STR_VAR_1} is the last of your\\n",
                                          "POKéMON that knows SURF.\\p",
                                          "Better keep it, or you'll be stuck!$"]))
s += T
open(INC, "w", encoding="utf-8").write("".join(s))
with open("data/event_scripts.s", "a", encoding="utf-8") as f:
    f.write('\t.include "data/scripts/pc_guide.inc"\n')

layouts = json.load(open("data/layouts/layouts.json"))["layouts"]
for town in CENTERS:
    mapdir = "%s_PokemonCenter_1F" % town
    p = "data/maps/%s/map.json" % mapdir
    j = json.load(open(p, encoding="utf-8"))
    taken = [(o["x"], o["y"]) for o in j.get("object_events", [])]
    assert (X, Y) not in taken and (X, Y + 1) not in taken, "%s: guide tile is taken - tell Claude." % mapdir
    L = next(l for l in layouts if l.get("id") == j["layout"])
    b = open(L["blockdata_filepath"], "rb").read()
    v = struct.unpack_from("<H", b, 2 * (Y * L["width"] + X))[0]
    assert not (v >> 10) & 3, "%s: guide tile is a wall - tell Claude." % mapdir
    j["object_events"].append({
        "graphics_id": GFX, "x": X, "y": Y, "elevation": v >> 12,
        "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 0, "movement_range_y": 0,
        "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
        "script": "PcGuide_EventScript_Guide", "flag": "0"})
    open(p, "w", encoding="utf-8").write(json.dumps(j, indent=2) + "\n")
print("Added the GUIDE to %d Pokemon Centers." % len(CENTERS))
