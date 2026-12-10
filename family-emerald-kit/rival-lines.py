# ??? rival lines (7 fights, one emotion each). Same text whether the player is a boy (May version)
# or a girl (Brendan version), so each line is written into both labels.
# {PLAYER} is the player's chosen name (Heston, if he names himself).
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/rival-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)
def both(path, may_label, brendan_label, body):
    swap(path, may_label, body)
    swap(path, brendan_label, body)

# Fight 1: Adventure (Route 103). Heston's wording.
R103 = "data/maps/Route103/scripts.inc"
both(R103, "Route103_Text_MayRoute103Pokemon", "Route103_Text_BrendanRoute103Pokemon", [
    "…\\p",
    "-A wind blows as you hear\\n",
    "whispers…-$"])
both(R103, "Route103_Text_MayLetsBattle", "Route103_Text_BrendanLetsBattle", [
    "-The whispers grow into a voice…\\n",
    "a familiar voice…-\\p",
    "???: Hey {PLAYER}, it's time to\\n",
    "embark on the spirit of adventure!$"])

both(R103, "Route103_Text_MayDefeated", "Route103_Text_BrendanDefeated", [
    "…Heh. Not bad for a\\n",
    "first step.$"])
both(R103, "Route103_Text_MayTimeToHeadBack", "Route103_Text_BrendanTimeToHeadBack", [
    "-The wind settles. The voice\\n",
    "fades…-\\p",
    "-But it feels like it'll be\\n",
    "back.-$"])

# Fight 2: Gluttony (Route 104 by Mr. Briney's cottage, or Rustboro City; same fight, whichever
# the player reaches first). Heston's intro wording; defeat and after-battle drafted to match.
# The Match Call registration still happens here, so the POKéNAV line is reworded too.
WHISPER = ["…\\p", "-A wind blows as you hear\\n", "whispers…-$"]
REGISTERED = ["-Your POKéNAV buzzes…-\\p", "{PLAYER} registered ???\\n", "in the POKéNAV.$"]
SANDWICH = ["???: God I love this sandwich!$"]
FOOD_ASK = ["And sushi… And burgers…\\n", "And fries!\\p", "It's time for food!\\p", "…You hungry for a battle?$"]
SAID_NO = ["???: No? More for me, then!$"]
ASK_AGAIN = ["???: Back for seconds?\\n", "Let's battle!$"]
GLUTTONY = ["GLUTTONYYYY!$"]
DEFEAT2 = ["Urp… I bit off more than\\n", "I could chew.$"]
AFTER2 = ["???: Hah… I'm stuffed.\\p",
    "The old sailor's back at his\\n", "cottage by the sea, y'know.\\p",
    "I hear he's got a boat…\\n", "and fresh fish…\\p",
    "-The voice fades, still munching…-$"]

R104 = "data/maps/Route104/scripts.inc"
both(R104, "Route104_Text_MayWeShouldRegister", "Route104_Text_BrendanWeShouldRegister", WHISPER)
both(R104, "Route104_Text_RegisteredMay", "Route104_Text_RegisteredBrendan", REGISTERED)
both(R104, "Route104_Text_MayHowsYourPokedex", "Route104_Text_BrendanHowsYourPokedex", SANDWICH)
both(R104, "Route104_Text_MayMinesDecentLetsBattle", "Route104_Text_BrendanDoingGreatLetsBattle", FOOD_ASK)
both(R104, "Route104_Text_MayHaventRaisedPokemon", "Route104_Text_BrendanNoConfidence", SAID_NO)
both(R104, "Route104_Text_MayLetsBattle", "Route104_Text_BrendanLetsBattle", ASK_AGAIN)
both(R104, "Route104_Text_MayIntro", "Route104_Text_BrendanIntro", GLUTTONY)
both(R104, "Route104_Text_MayDefeat", "Route104_Text_BrendanDefeat", DEFEAT2)
both(R104, "Route104_Text_MayPostBattle", "Route104_Text_BrendanPostBattle", AFTER2)

RUS = "data/maps/RustboroCity/scripts.inc"
both(RUS, "RustboroCity_Text_MayHiLetsRegister", "RustboroCity_Text_BrendanHiLetsRegister", WHISPER)
both(RUS, "RustboroCity_Text_RegisteredMay", "RustboroCity_Text_RegisteredBrendan", REGISTERED)
both(RUS, "RustboroCity_Text_MayPassedBrineyWantToBattle", "RustboroCity_Text_BrendanPassedBrineyWantToBattle",
    ["???: God I love this sandwich!\\p"] + FOOD_ASK)
both(RUS, "RustboroCity_Text_MayOhHaventRaisedPokemonEnough", "RustboroCity_Text_BrendanNoConfidenceInPokemon", SAID_NO)
both(RUS, "RustboroCity_Text_MayWantToBattle", "RustboroCity_Text_BrendanWantToBattle", ASK_AGAIN)
both(RUS, "RustboroCity_Text_MayImNotGoingToLose", "RustboroCity_Text_BrendanIWontGoEasy", GLUTTONY)
both(RUS, "RustboroCity_Text_MayDefeat", "RustboroCity_Text_BrendanDefeat", DEFEAT2)
both(RUS, "RustboroCity_Text_MayMrBrineyHint", "RustboroCity_Text_BrendanMrBrineyHint", AFTER2)

# Fight 3: Sadness (Route 110, north of Slateport). Heston's intro wording; the rest drafted to match.
# The rival still hands over the ITEMFINDER after this fight.
R110 = "data/maps/Route110/scripts.inc"
both(R110, "Route110_Text_MayLetsBattle", "Route110_Text_BrendanLetsBattle", [
    "…\\p",
    "-A wind blows as you hear\\n", "whimpers…-\\p",
    "???: …you know, it's unfair…\\p",
    "…why do I have to be the\\n", "strong one?…\\p",
    "…why can't I just say good bye\\n", "like the rest of you?$"])
both(R110, "Route110_Text_MayDefeated", "Route110_Text_BrendanDefeated", [
    "…Sniff. I'm fine.\\n", "I'm always fine.$"])
both(R110, "Route110_Text_MayTakeThis", "Route110_Text_BrendanTakeThis", [
    "???: …Here. Someone left this\\n", "behind for you.$"])
both(R110, "Route110_Text_MayExplainItemfinder", "Route110_Text_BrendanExplainItemfinder", [
    "It finds things that are hidden.\\n", "It makes a sound when it's close.\\p",
    "…Keep looking, {PLAYER}.\\n", "Things get lost so easily…\\p",
    "-The whimpers fade into the\\n", "wind…-$"])

# Fight 4: Envy (Mauville City, the old Wally scene). Heston's intro wording; the rest drafted to match.
# Wally's uncle is still standing there, so he becomes a passer-by ("MAN") out celebrating,
# who can't hear the rival. (Uncle's later Verdanturf scenes are untouched for now.)
MAU = "data/maps/MauvilleCity/scripts.inc"
swap(MAU, "MauvilleCity_Text_UncleHesTooPeppy", [
    "MAN: What a night! Everybody's\\n", "out celebrating!$"])
swap(MAU, "MauvilleCity_Text_WallyWantToChallengeGym", [
    "…\\p", "-A wind blows as you hear\\n", "whispers…-$"])
swap(MAU, "MauvilleCity_Text_UncleYourePushingIt", [
    "MAN: Ha ha! Cheers, everyone!\\n", "What a night!$"])
swap(MAU, "MauvilleCity_Text_WallyWeCanBeatAnyone", [
    "???: …Just look at them.\\p", "Look at all of them celebrating.$"])
swap(MAU, "MauvilleCity_Text_WallyWillYouBattleMe", [
    "You and I… we have to stick\\n", "around.\\p",
    "We have to be the ones that\\n", "stay behind.\\p",
    "We have to watch as the lights\\n", "go out.\\p",
    "…You feel it too, don't you?$"])
swap(MAU, "MauvilleCity_Text_WallyMyUncleWontKnowImStrong", [
    "???: …No? Then go.\\n", "Everyone always does.$"])
swap(MAU, "MauvilleCity_Text_UncleCanYouBattleWally", [
    "MAN: Ha ha! Come on, kid, don't\\n", "just stand there. Celebrate!$"])
swap(MAU, "MauvilleCity_Text_WallyPleaseBattleMe", [
    "???: …You came back.\\n", "You feel it too, don't you?$"])
swap(MAU, "MauvilleCity_Text_WallyHereICome", [
    "I wish we had what they did.$"])
swap(MAU, "MauvilleCity_Text_WallyDefeat", [
    "…Even this.\\n", "Even this goes to someone else.$"])
swap(MAU, "MauvilleCity_Text_WallyIllGoBackToVerdanturf", [
    "???: …Must be nice.$"])
swap(MAU, "MauvilleCity_Text_ThankYouNotEnoughToBattle", [
    "Go on, then. Join them.\\p", "I'll be here.\\n", "Like always.$"])
swap(MAU, "MauvilleCity_Text_UncleNoNeedToBeDown", [
    "MAN: Hm? Who were you talking\\n", "to, kid?\\p", "…Must've been the wind.$"])

# Fight 5: Anger (Route 119). Heston's intro wording; the rest drafted to match.
# The rival still hands over HM02 FLY after this fight.
R119 = "data/maps/Route119/scripts.inc"
both(R119, "Route119_Text_MayIntro", "Route119_Text_BrendanIntro", [
    "…\\p", "-CRACK-\\p", "…\\p", "-SNAP-\\p", "…\\p",
    "???: I give… I give…\\p",
    "Just so they can all be free…\\p",
    "WHO POURS INTO MY CUP?\\p",
    "WHO NOTICES WHEN I'VE POURED\\n", "OUT MY LAST DROP?\\p",
    "I GIVE MY LAST DROP…\\n", "THEY LOOK AT ME.\\p",
    "THEY COMPLAIN THAT THEIR CUP\\n", "ISN'T AS FULL AS IT COULD BE.\\p",
    "WHEN MINE IS EMPTY.$"])
both(R119, "Route119_Text_MayDefeat", "Route119_Text_BrendanDefeat", [
    "…Even you…\\n", "would take what's left.$"])
both(R119, "Route119_Text_MayPresentForYou", "Route119_Text_BrendanIllGiveYouThis", [
    "???: …Here. Take it.\\n", "Everyone always takes.$"])
both(R119, "Route119_Text_MayExplainFly", "Route119_Text_BrendanExplainFly", [
    "With FLY, your POKéMON can carry\\n", "you to any town you've visited.\\p",
    "You'll need FORTREE's GYM BADGE\\n", "to use it.\\p",
    "…Go home sometime, {PLAYER}.\\n", "Someone should.\\p",
    "-CRACK-\\p", "…\\p", "-SNAP-\\p", "…\\p", "-crack-\\p",
    "…\\p", "…\\p", "…\\p", "…-snap-$"])

# Fight 6: Isolation (Lilycove City). Heston's intro wording (52 = the 52-hertz whale nobody hears);
# the rest drafted to match. A Yes/No box comes before the battle, so his last three lines play
# right after "Yes", and a question goes before the box.
LIL = "data/maps/LilycoveCity/scripts.inc"
both(LIL, "LilycoveCity_Text_MayShoppingLetsBattle", "LilycoveCity_Text_BrendanShoppingLetsBattle", [
    "…\\p", "…\\p", "…\\p",
    "…52.\\p", "…52 I feel you.\\p",
    "…A creature like you…\\p", "A creature like me…\\p",
    "…52.\\p", "…Oh I hear 52.\\p",
    "…Can you hear me?$"])
both(LIL, "LilycoveCity_Text_MayWontBeBeaten", "LilycoveCity_Text_BrendanWontBeBeaten", [
    "…And the worst part of all.\\p",
    "Is to be heard in a room.\\p",
    "Where nobody wants to be.$"])
both(LIL, "LilycoveCity_Text_MayNotRaisingPokemon", "LilycoveCity_Text_BrendanNoConfidence", [
    "???: …Of course.\\n", "No one ever answers.$"])
both(LIL, "LilycoveCity_Text_MayBattleMe", "LilycoveCity_Text_BrendanBattleMe", [
    "???: …Still here?\\n", "Can you hear me?$"])
both(LIL, "LilycoveCity_Text_MayDefeat", "LilycoveCity_Text_BrendanDefeat", [
    "…You heard me.\\n", "…Didn't you?$"])
both(LIL, "LilycoveCity_Text_MayGoingBackToLittleroot", "LilycoveCity_Text_BrendanGoingBackToLittleroot", [
    "???: …Funny. A whole city full\\n", "of people…\\p",
    "…and I've never felt more\\n", "alone.$"])
FADE52 = ["-The sea goes quiet…-\\p",
    "-Somewhere far out, something\\n", "sings at 52 hertz…-\\p",
    "-…and nothing sings back.-$"]
for v in ["YouGoingToCollectBadges", "YouGoingToPokemonLeague", "YouGoingToBattleFrontier"]:
    both(LIL, "LilycoveCity_Text_May" + v, "LilycoveCity_Text_Brendan" + v, FADE52)

# Fight 7: Ambition (Victory Road entrance, old Wally VR_1 fight). Heston's intro wording; the rest
# drafted to match. (The post-game VR_2 rematch slot is Steven's and is left alone here.)
VR = "data/maps/VictoryRoad_1F/scripts.inc"
swap(VR, "VictoryRoad_1F_Text_WallyNotGoingToLoseAnymore", [
    "…\\p", "…\\p", "…\\p",
    "???: …When it's all said and\\n", "done…\\p",
    "It will be MY name on the wall.\\p",
    "It will be MY generation that\\n", "stretches.\\p",
    "For every adventure…\\n", "and every desire to consume…\\p",
    "For every tear…\\n", "For every yearn…\\p",
    "For every snap…\\n", "And for every second alone.\\p",
    "Nothing will get in the way.\\p",
    "I will WIN.$"])
swap(VR, "VictoryRoad_1F_Text_WallyEntranceDefeat", [
    "…How?\\n", "…Why do you feel so familiar?$"])
swap(VR, "VictoryRoad_1F_Text_WallyPostEntranceBattle", [
    "???: …Go on. The LEAGUE is\\n", "waiting.\\p",
    "…And so am I.$"])

# Oldale Town, on the way back from Route 103 (the old "let's go back to the lab" scene). Heston's wording.
OLD = "data/maps/OldaleTown/scripts.inc"
both(OLD, "OldaleTown_Text_MayLetsGoBack", "OldaleTown_Text_BrendanLetsGoBack", [
    "-A whisper brushes past your ear…-\\p",
    "???: …This way.\\p",
    "-You feel an urge to head back\\n", "to the lab…-$"])

# POKéNAV: calling ??? (registered at Rustboro / Route 104). A new whisper unlocks as you progress.
# The contact shows as "???" ("A FAMILIAR VOICE"). Changing the built-in May/Brendan name also makes
# every {RIVAL} in the game read "???".
def swap2(path, label, body):
    t = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r"::\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(t)) == 1, label + " not found exactly once"
    t = pat.sub(lambda m: label + "::\n" + "".join('\t.string "%s"\n' % l for l in body), t)
    open(path, "w", encoding="utf-8").write(t)
CALLS = [
    ["???: …The old sailor still goes\\n", "out to sea…\\p", "…Some people never let go of\\n", "what they love.$"],
    ["???: …SLATEPORT has no GYM…\\p", "…A city that big, with nothing\\n", "at its center.$"],
    ["???: …The CUTTER's little brother\\n", "lives in MAUVILLE…\\p", "…Rocks in your way?\\n", "He can help you smash them.$"],
    ["???: …Someone dug through solid\\n", "rock just to be closer to\\l", "someone…\\p", "…Must be nice.$"],
    ["???: …North of the desert, an old\\n", "woman lets travelers rest…\\p", "…Rest. When was the last time…?$"],
    ["???: …A tower in the desert…\\n", "There, then gone…\\p", "…Like everything else.$"],
    ["???: …It never stops raining on\\n", "ROUTE 119…\\p", "…Good. Nobody can tell.$"],
    ["???: …MT. PYRE… where the ones who\\n", "are gone are remembered…\\p", "…Who would remember me…?$"],
    ["???: …Bad people are gathering\\n", "near JAGGED PASS…\\p", "…Be careful…$"],
    ["???: …A cavern under the sea…\\p", "…Some things are better left\\n", "buried.$"],
    ["???: …No boat?\\p", "…A POKéMON can take you below\\n", "the waves…$"],
    ["???: …The sea blocks your way?\\p", "…Sink below it.\\n", "Follow the trenches…\\p", "…then rise.$"],
    ["???: …Three ancient POKéMON…\\n", "older than anyone…\\p", "…Imagine that kind of power…$"],
    ["???: …SOOTOPOLIS…\\n", "You're almost there…\\p", "…So am I.$"],
    ["???: …Everyone knows your name\\n", "now…\\p", "…Our name.$"],
]
MC = "data/text/match_call.inc"
for i, body in enumerate(CALLS, 1):
    swap2(MC, "MatchCall_Text_May%d" % i, body)
    swap2(MC, "MatchCall_Text_Brendan%d" % i, body)
def replace_once2(path, old, new):
    t = open(path, encoding="utf-8").read()
    assert t.count(old) == 1, old
    open(path, "w", encoding="utf-8").write(t.replace(old, new))
replace_once2("src/pokenav_match_call_data.c", '_("RAD NEIGHBOR")', '_("A FAMILIAR VOICE")')
replace_once2("src/strings.c", 'gText_ExpandedPlaceholder_Brendan[] = _("BRENDAN");', 'gText_ExpandedPlaceholder_Brendan[] = _("???");')
replace_once2("src/strings.c", 'gText_ExpandedPlaceholder_May[] = _("MAY");', 'gText_ExpandedPlaceholder_May[] = _("???");')

print("Updated the ??? rival's lines.")
