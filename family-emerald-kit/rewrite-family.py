#!/usr/bin/env python3
"""Story change: the player's parents (QUOC and SHANA) are away, a CARETAKER
raises the player in Littleroot, and MAX (Petalburg Gym) is a family friend
instead of the player's dad.
Run from ~/decomps/pokeemerald-expansion with:  python3 /path/to/rewrite-family.py
Run rename-cast.sh first. Safe to run once; it stops if a label is missing."""
import re, sys

H1 = "data/maps/LittlerootTown_BrendansHouse_1F/scripts.inc"
TOWN = "data/maps/LittlerootTown/scripts.inc"
RIV1 = "data/maps/LittlerootTown_MaysHouse_1F/scripts.inc"
RIV2 = "data/maps/LittlerootTown_MaysHouse_2F/scripts.inc"
LAB = "data/maps/LittlerootTown_ProfessorBirchsLab/scripts.inc"
CHAMP = "data/maps/EverGrandeCity_ChampionsRoom/scripts.inc"
GYM = "data/maps/PetalburgCity_Gym/scripts.inc"
MC = "data/text/match_call.inc"
R105 = "data/maps/Route105/scripts.inc"
FAN = "data/maps/LilycoveCity_PokemonTrainerFanClub/scripts.inc"

BRENDAN = ("Hey!\\nYou…\\pWho are you?\\pOh, you're {PLAYER}, aren't you?\\n"
  "Moved in next door, right?\\pI didn't know that you're a girl.\\p"
  "Dad, PROF. BIRCH, said that our new\\nnext-door neighbor was an old\\l"
  "friend's kid, so I assumed you'd be a guy.\\pMy name's BRENDAN.\\nSo, hi, neighbor!\\p"
  "Huh? Hey, {PLAYER}, don't you have\\na POKéMON?\\pDo you want me to go catch you one?\\p"
  "Aw, darn, I forgot…\\pI'm supposed to go help my dad catch\\nsome wild POKéMON.\\p"
  "Some other time, okay?$")

PRE_REMATCH_HEAD = ("MAX: {PLAYER}…\\nI had a feeling that you would come.\\p"
  "I would never refuse to accept\\na challenge from you.\\p"
  "You do understand, don't you?\\pInside a GYM, it doesn't matter that\\n"
  "I watched you grow up.\\p")

# Whole lines replaced, by label.
NEW = {
 (H1, "PlayersHouse_1F_Text_MoversPokemonGoSetClock"):
  "The mover's POKéMON do all the work\\nof moving us in and cleaning up after.\\l"
  "This is so convenient!\\p{PLAYER}, your room is upstairs.\\nGo check it out, dear!\\p"
  "Your parents left you a new clock\\nbefore they went away.\\lDon't forget to set it!$",
 (H1, "PlayersHouse_1F_Text_MaybeDadWillBeOn"):
  "CARETAKER: Look! It's PETALBURG GYM!\\nMaybe MAX will be on!$",
 (H1, "PlayersHouse_1F_Text_ItsOverWeMissedHim"):
  "CARETAKER: Oh… It's over.\\pI think MAX was on, but we missed him.\\nToo bad.$",
 (H1, "PlayersHouse_1F_Text_GoIntroduceYourselfNextDoor"):
  "Oh, yes.\\nAn old friend of your parents\\llives in town.\\pPROF. BIRCH is his name.\\p"
  "He lives right next door, so you should\\ngo over and introduce yourself.$",
 (H1, "PlayersHouse_1F_Text_GotDadsBadgeHeresSomethingFromMom"):
  "CARETAKER: Oh? Did MAX give you that\\nBADGE?\\pThen it's time you had this.\\n"
  "Your parents left it behind for you.$",
 (H1, "PlayersHouse_1F_Text_IsThatAPokenav"):
  "CARETAKER: What is that, honey?\\nA POKéNAV?\\lSomeone from DEVON gave it to you?\\p"
  "Well, honey, how about registering\\nme, so you can call home?\\p… … …$",
 (H1, "PlayersHouse_1F_Text_RegisteredMom"):
  "Registered CARETAKER\\nin the POKéNAV.$",
 (H1, "PlayersHouse_1F_Text_TicketFromBrineyCameForYou"):
  "MAX: …{PLAYER}.\\pBeen a while.\\p"
  "I told your parents I'd check in.\\nSo, here I am.\\p"
  "This came for you. From someone\\nnamed MR. BRINEY.$",
 (H1, "PlayersHouse_1F_Text_BetterGetBackToGym"):
  "I'd better get back to PETALBURG GYM.\\pThank you for looking after\\n{PLAYER} and the house.$",
 (H1, "PlayersHouse_1F_Text_DadShouldStayLonger"):
  "CARETAKER: That MAX…\\pHe drops by for the first time in a\\n"
  "while, but all he talks about is POKéMON.\\pHe should relax and stay a little longer.$",
 (TOWN, "LittlerootTown_Text_WearTheseRunningShoes"):
  "CARETAKER: {PLAYER}! {PLAYER}! Did you\\nintroduce yourself to PROF. BIRCH?\\p"
  "Oh! What an adorable POKéMON!\\nYou got it from PROF. BIRCH. How nice!\\p"
  "Your parents would be so proud.\\nYou look good together with POKéMON!\\p"
  "Here, honey! Your parents left these\\nRUNNING SHOES behind for you.\\p"
  "If you're going out on an adventure,\\nthey'll put a zip in your step!$",
 (TOWN, "LittlerootTown_Text_ComeHomeIfAnythingHappens"):
  "… … … … … … … …\\n… … … … … … … …\\pTo think that you have your very own\\n"
  "POKéMON now…\\lIf only your parents could see you.\\p…But please be careful.\\n"
  "If anything happens, you can come home.\\pGo on, go get them, honey!$",
 (RIV1, "RivalsHouse_1F_Text_ShouldGoHomeEverySoOften"):
  "I think it's wonderful for people to\\ntravel with POKéMON.\\p"
  "But you should go home every so often\\nto let your caretaker know you're okay.\\p"
  "She might not say it, but I'm sure she\\nworries about you, {PLAYER}{KUN}.$",
 (RIV1, "RivalsHouse_1F_Text_BrendanWhoAreYou"): BRENDAN,
 (RIV2, "RivalsHouse_2F_Text_BrendanWhoAreYou"): BRENDAN,
 (LAB, "LittlerootTown_ProfessorBirchsLab_Text_LikeYouToHavePokemon"):
  "PROF. BIRCH: So, {PLAYER}{KUN}.\\pI used to hear so much about you from\\n"
  "your parents.\\pI've heard that you don't have your\\nown POKéMON yet.\\p"
  "But the way you battled earlier,\\nyou pulled it off with aplomb!\\p"
  "I guess you have your parents' blood\\nin your veins after all!\\p"
  "Oh, yes. As thanks for rescuing me,\\nI'd like you to have the POKéMON you\\l"
  "used earlier.\\p{PLAYER} received the {STR_VAR_1}!$",
 (CHAMP, "EverGrandeCity_ChampionsRoom_Text_BirchArriveRatePokedex"):
  "PROF. BIRCH: See?\\nWhat did I tell you, {RIVAL}?\\p"
  "Didn't I tell you that you don't need\\nto worry about {PLAYER}{KUN}?\\p"
  "… … … … … … … …\\n{PLAYER}{KUN}, you've finally done it.\\p"
  "When I heard that you defeated MAX\\nat the PETALBURG GYM,\\l"
  "I thought perhaps you had a chance…\\pBut to think you've actually become\\n"
  "the CHAMPION!\\pAh, yes!\\pWhat became of your POKéDEX?\\nHere, let me see.$",
 (GYM, "PetalburgCity_Gym_Text_DadYoureHereWithYourPokemon"):
  "MAX: Hm? {PLAYER}.\\p"
  "Your parents asked me to keep an eye\\non you.\\p"
  "A POKéMON, huh? We used to talk\\nabout this, back then.\\p"
  "Come back with four BADGES.\\nThen we'll battle.$",
 (GYM, "PetalburgCity_Gym_Text_NormanIntro"):
  "MAX: Hm…\\nSo, you did get four GYM BADGES.\\p"
  "Fine, as I promised, we will have\\na POKéMON battle.\\p{PLAYER}…\\p"
  "I'm so happy that I can have a real\\nbattle with my old friends' child.\\p"
  "But, a battle is a battle!\\pI will do everything in my power as\\n"
  "a GYM LEADER to win.\\p{PLAYER}, you'd better give it your\\nbest shot, too!$",
 (GYM, "PetalburgCity_Gym_Text_DadHappyAndSad"):
  "MAX: As the GYM LEADER, I can't\\nexpress how upset I am…\\p"
  "But as your family's friend, it makes\\nme happy and a little sad. It's odd…$",
 (GYM, "PetalburgCity_Gym_Text_LetMeBorrowPlayer"):
  "MAX, you don't mind, do you?\\pLet me borrow {PLAYER}{KUN} for\\na minute or two.$",
 (GYM, "PetalburgCity_Gym_Text_DadGoingToKeepTraining"):
  "MAX: {PLAYER}, you should go home\\nevery so often.\\p"
  "I'm going to stay here and redouble\\nmy training.\\p"
  "It would bother me as a TRAINER to\\nnot avenge my loss to you, {PLAYER}!$",
 (GYM, "PetalburgCity_Gym_Text_GymGuidePostVictory"):
  "{PLAYER}! Whoa! You've overcome even\\nthe great MAX!\\pLike, whoa!\\nWhat a stunning turn of events!$",
 (GYM, "PetalburgCity_Gym_Text_BerkePostBattle"):
  "MAX really is strong.\\nHe's a TRAINER worth my respect.\\p"
  "And, I sense the same glow coming\\nfrom you as from MAX.\\p"
  "I hope that you'll stage a terrific\\nbattle with him!$",
 (GYM, "PetalburgCity_Gym_Text_JodyPostBattle"):
  "The way you use your POKéMON…\\nIt's like MAX's style.\\p"
  "Go on through! The GYM LEADER\\nis waiting!$",
 (GYM, "PetalburgCity_Gym_Text_NormanPreRematch"):
  PRE_REMATCH_HEAD + "…No, because I watched you grow up,\\n"
  "we owe it to each other to do the best\\lwe can. Isn't that right, {PLAYER}?$",
 (GYM, "PetalburgCity_Gym_Text_NormanRematchNeedTwoMons"):
  PRE_REMATCH_HEAD + "Hm? Wait a second, {PLAYER}.\\p"
  "Do you only have one POKéMON that is\\ncapable of battle?\\p"
  "Sorry, but you'll have to come back\\nwith at least two POKéMON.$",
 (MC, "MatchCall_Text_Mom1"):
  "CARETAKER: You and your parents…\\nEveryone is captivated by POKéMON.\\p"
  "What is the charm of POKéMON?\\pMe?\\nI adore POKéMON that help me with\\lmy everyday chores.$",
 (MC, "MatchCall_Text_Mom2"):
  "CARETAKER: Hi, {PLAYER}!\\nMAX keeps himself locked\\laway in the PETALBURG GYM.\\p"
  "He drops by every so often.\\nBut he goes back to the GYM when\\l"
  "he's eaten everything he can.\\pI'm guessing that losing to you\\nwas a big blow to his pride!$",
 (MC, "MatchCall_Text_Norman2"):
  "MAX: Hm… Little by little, but also\\nvery surely, you're getting\\ltougher, {PLAYER}.\\p"
  "The stronger you get, the farther\\nand higher you soar.\\p"
  "I wish your parents could see it.$",
 (MC, "MatchCall_Text_Norman4"):
  "MAX: {PLAYER}! You'd better go home\\nevery so often.\\p"
  "I'm going to remain here and\\nredouble my training.\\p"
  "The way of battling is deep\\nand unforgiving!$",
 (MC, "MatchCall_Text_MrStone5"):
  "MR. STONE: Hello, hello, {PLAYER}{KUN}!\\p"
  "I heard from someone in PETALBURG\\nthat MAX looks out for you!\\p"
  "No wonder you're such a capable\\nbeing!$",
 (MC, "MatchCall_Text_MrStone6"):
  "MR. STONE: What's that?\\pYou battled MAX and\\ndefeated him?\\p"
  "That's astounding!\\pI had no idea that I befriended\\nsomeone so special! Wahaha!$",
 (R105, "Route104_Text_RegisteredDadInPokenav"):
  "Registered MAX\\nin the POKéNAV.$",
 (FAN, "LilycoveCity_PokemonTrainerFanClub_Text_YouveSurpassedYourFather"):
  "You've surpassed MAX in\\nevery regard!\\p"
  "I'm telling you, so there's no question\\nabout it at all!$",
 (FAN, "LilycoveCity_PokemonTrainerFanClub_Text_YourFatherNeverGaveUpSoKeepOnBattling"):
  "Even when things turned bleak,\\nMAX never gave up.\\pThis I know to be true.\\p"
  "You never give up even if you lose!\\nSo keep on battling!$",
 (FAN, "LilycoveCity_PokemonTrainerFanClub_Text_LongWayToGoComparedToNorman"):
  "MAX battled with more power,\\ncharisma, and showmanship than you.\\p"
  "Even though people may say that\\nyou're strong…\\p"
  "You've still got a long way to go\\ncompared to him.$",
}

# Simple swaps inside whole files (speaker tags).
SWAPS = {
 H1: [("MOM: ", "CARETAKER: "), ("DAD: ", "MAX: ")],
 TOWN: [("MOM: ", "CARETAKER: ")],
 "data/maps/LittlerootTown_BrendansHouse_2F/scripts.inc": [("MOM: ", "CARETAKER: ")],
 "data/scripts/players_house.inc": [("MOM: ", "CARETAKER: "), ("DAD: ", "MAX: ")],
 "data/event_scripts.s": [("MOM: ", "CARETAKER: ")],
 GYM: [("DAD: ", "MAX: "), ("from DAD!", "from MAX!"),
       ("Since your dad became the LEADER,", "Since MAX became the LEADER,")],
 "data/maps/LavaridgeTown/scripts.inc": [("your dad in PETALBURG GYM.", "MAX in PETALBURG GYM."),
       ("Unlike you, {PLAYER}, your dad looks like", "Unlike you, {PLAYER}, MAX looks like")],
 "data/maps/Route119/scripts.inc": [("I bet your mom's worried about you,", "I bet your caretaker's worried,")],
 "data/maps/Route110_TrickHousePuzzle5/scripts.inc": [("borrow from your father?", "borrow from MAX?")],
 MC: [("MOM: ", "CARETAKER: "), ("DAD: ", "MAX: ")],
 R105: [("DAD: ", "MAX: ")],
 "src/strings.c": [('_("DAD")', '_("MAX")'), ('_("MOM")', '_("CARETAKER")'),
                   ("DAD's advice", "MAX's advice")],
 "src/pokenav_match_call_data.c": [('COMPOUND_STRING("DAD")', 'COMPOUND_STRING("MAX")'),
                                   ('COMPOUND_STRING("MOM")', 'COMPOUND_STRING("CARETAKER")')],
 "src/data/speaker_names.h": [('COMPOUND_STRING("MOM")', 'COMPOUND_STRING("CARETAKER")')],
}

def to_lines(text):
    parts = re.split(r'(?<=\\[nlp])', text)
    return ''.join('\t.string "%s"\n' % p for p in parts if p)

files = {}
def get(path):
    if path not in files:
        files[path] = open(path, encoding="utf-8").read()
    return files[path]

for (path, label), text in NEW.items():
    src = get(path)
    m = re.search(r'^%s::?\n((?:[ \t]*\.string[^\n]*\n)+)' % re.escape(label), src, re.M)
    if not m:
        sys.exit("Could not find %s in %s (already run, or file changed?)" % (label, path))
    files[path] = src[:m.start(1)] + to_lines(text) + src[m.end(1):]

for path, pairs in SWAPS.items():
    src = get(path)
    for a, b in pairs:
        src = src.replace(a, b)
    files[path] = src

for path, src in files.items():
    open(path, "w", encoding="utf-8").write(src)
print("Rewrote %d lines of dialogue in %d files." % (len(NEW), len(files)))
