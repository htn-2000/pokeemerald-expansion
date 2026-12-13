# Catching tutorial on your first visit to Max's gym (Petalburg). Wally is gone: JODY, a local girl,
# asks Max for help catching her first POKéMON (a GLAMEOW), and you tag along to watch.
# She's the same JODY you battle in Max's gym later, loyal to him ever since.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/jody-tutorial.py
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

GYM = "data/maps/PetalburgCity_Gym/scripts.inc"
G = "PetalburgCity_Gym_Text_"
swap(GYM, G + "WallyIdLikeAPokemon", [
    "Um… Excuse me…\\n",
    "I'd like to get a POKéMON, please…$"])
swap(GYM, G + "DadOhYoureWallyRight", [
    "MAX: Hm? You're… one of the kids\\n",
    "from down the street. JODY, right?$"])
swap(GYM, G + "WallyIveNeverCaughtAPokemon", [
    "JODY: My mom says I can have a\\n",
    "POKéMON if I catch it myself.\\p",
    "But I've never caught a POKéMON\\n",
    "before. I don't know how…$"])
swap(GYM, G + "DadPlayerGoWithWally", [
    "MAX: {PLAYER}, you heard that,\\n",
    "right?\\p",
    "Go with JODY and make sure she\\n",
    "safely catches a POKéMON.$"])
swap(GYM, G + "IllLoanYouMyZigzagoon", [
    "Here, JODY. I'll loan you my POKéMON.\\p",
    "JODY received a ZIGZAGOON!$"])
swap(GYM, G + "WallyThankYouAndDadGivesPokeBall", [
    "JODY: Whoa!\\n",
    "A real POKéMON!\\p",
    "MAX: Hm. Take a POKé BALL, too.\\n",
    "Go for it.\\p",
    "JODY received a POKé BALL!$"])
swap(GYM, G + "WallyOhWowThankYou", [
    "JODY: Wow!\\n",
    "Thank you, mister!$"])
swap(GYM, G + "WallyThankYouBye", [
    "JODY: Yeah, it worked!\\n",
    "Here's your POKéMON back.\\p",
    "{PLAYER}, thanks for coming\\n",
    "with me!\\p",
    "I promise I'll take really good\\n",
    "care of my GLAMEOW.\\p",
    "Oh! My mom's waiting for me,\\n",
    "so I have to go!\\p",
    "Bye, {PLAYER}!$"])

R102 = "data/maps/Route102/scripts.inc"
swap(R102, "Route102_Text_WatchMeCatchPokemon", [
    "JODY: {PLAYER}…\\n",
    "POKéMON hide in tall grass like this,\\l",
    "don't they?\\p",
    "Please watch me and see if I can\\n",
    "catch one properly.\\p",
    "…Whoa!$"])
swap(R102, "Route102_Text_WallyIDidIt", [
    "JODY: I did it… It's my…\\n",
    "My POKéMON!$"])

# In the catching battle itself: "JODY threw a POKé BALL!" instead of "WALLY threw…"
replace_once("src/battle_message.c",
    'textStart = StringCopy(textStart, COMPOUND_STRING("WALLY"));',
    'textStart = StringCopy(textStart, COMPOUND_STRING("JODY"));')
# The battle menu prompt: "What will JODY do?" (Heston's playthrough 2026-12-02)
replace_once("src/battle_message.c",
    'const u8 gText_WhatWillWallyDo[] = _("What will\\nWALLY do?");',
    'const u8 gText_WhatWillWallyDo[] = _("What will\\nJODY do?");')
# The POKéMON she catches is a GLAMEOW instead of a RALTS.
replace_once("src/battle_setup.c",
    "CreateMaleMon(&gParties[B_TRAINER_OPPONENT_A][0], SPECIES_RALTS, 5);",
    "CreateMaleMon(&gParties[B_TRAINER_OPPONENT_A][0], SPECIES_GLAMEOW, 5);")

# Her gym battle later: she remembers.
swap(GYM, G + "JodyIntro", [
    "MAX helped me catch my very first\\n",
    "friend, my GLAMEOW.\\p",
    "You were there too, remember?\\p",
    "I owe MAX everything, so I'm not\\n",
    "going easy on you!$"])

# She looks like a Cooltrainer (Heston's pick, 2026-12-01), in the tutorial, on the street and as gym trainer JODY.
for m in ["PetalburgCity_Gym", "PetalburgCity"]:
    p = "data/maps/%s/map.json" % m
    replace_once(p, '"graphics_id": "OBJ_EVENT_GFX_WALLY"', '"graphics_id": "OBJ_EVENT_GFX_WOMAN_5"')
# (Emerald's own Cooltrainer F is OBJ_EVENT_GFX_WOMAN_5, which the gym trainer JODY already uses.
#  OBJ_EVENT_GFX_COOLTRAINER_F is the FireRed sprite and crashes the game when it walks.)

# Wally's house in Petalburg becomes JODY's house. Her dad still gives you HM03 SURF after Max's badge.
HOUSE = "data/maps/PetalburgCity_WallysHouse/scripts.inc"
H = "PetalburgCity_WallysHouse_Text_"
swap(HOUSE, H + "ThanksForPlayingWithWally", [
    "You're…\\n",
    "Ah, you must be {PLAYER}{KUN}, right?\\p",
    "Thank you for going with JODY\\n",
    "the other day.\\p",
    "She's been begging us for a POKéMON\\n",
    "for ages, but we always worried.\\p",
    "Now she won't go anywhere without\\n",
    "her GLAMEOW!$"])
swap(HOUSE, H + "WonderHowWallyIsDoing", [
    "JODY's off training at MAX's GYM\\n",
    "every day now.$"])
swap(HOUSE, H + "PleaseExcuseUs", [
    "{PLAYER}{KUN}! Please excuse us for\\n",
    "dragging you here this way.\\p",
    "JODY hasn't stopped talking about\\n",
    "you since you helped her catch\\l",
    "her GLAMEOW.\\p",
    "She even started training at MAX's\\n",
    "GYM. She says she wants to be just\\l",
    "like him!\\p",
    "It made me, her father, very happy.\\p",
    "This isn't a bribe or anything, but\\n",
    "I'd really like you to have this.$"])
swap(HOUSE, H + "WallyIsComingHomeSoon", [
    "JODY says she's going to beat you\\n",
    "someday. Watch out!$"])
swap(HOUSE, H + "YouMetWallyInEverGrandeCity", [
    "JODY's still training hard at\\n",
    "the GYM. She's very loyal to MAX.$"])
swap(HOUSE, H + "WallyWasReallyHappy", [
    "JODY was so happy when she came\\n",
    "home with her GLAMEOW.\\p",
    "It's been ages since I've seen\\n",
    "her smile like that.$"])
swap(HOUSE, H + "WallyLeftWithoutTelling", [
    "JODY trains at MAX's GYM from\\n",
    "morning until night now.\\p",
    "I just hope she remembers to come\\n",
    "home for dinner!$"])

# Petalburg street: Jody's mom wanders outside until the tutorial, looking for her.
PET = "data/maps/PetalburgCity/scripts.inc"
swap(PET, "PetalburgCity_Text_WhereIsWally", [
    "Where has our JODY gone?\\p",
    "She ran off talking about getting\\n",
    "a POKéMON again…$"])
swap(PET, "PetalburgCity_Text_WallyHouseSign", ["JODY'S HOUSE$"])

# Trick House quiz: "Which of these POKéMON did JODY borrow from MAX?" (answer is still ZIGZAGOON).
replace_once("data/maps/Route110_TrickHousePuzzle5/scripts.inc",
    '"Which of these POKéMON did WALLY\\n"', '"Which of these POKéMON did JODY\\n"')

print("Updated the catching tutorial (JODY).")
