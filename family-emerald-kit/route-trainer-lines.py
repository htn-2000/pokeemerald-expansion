# Custom lines for the renamed route trainers (friends, Route 104 cameos, the Winstrates).
# PLACEHOLDER DRAFT (2026-12-02): Heston is giving a personality note for each person,
# and these get rewritten person by person. Teams are in friends-sets-draft.py,
# winstrate-sets-draft.py and route104-cameos-draft.py; Name lines are in rename-cast.sh.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/route-trainer-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    for l in body:  # a text box line holds about 36 characters ({PLAYER} counts as 7)
        assert len(re.sub(r"\\[npl]|\$|\{PLAYER\}", "", l)) + (7 if "{PLAYER}" in l else 0) <= 36, l
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

T = "data/text/trainers.inc"
def lines(prefix, path, **texts):
    for k, body in texts.items():
        swap(path, prefix + k, body)

# ---- Route 104: Fisherman MYKO (Darian's spot, 3 Magikarp) ----
# Heston (2026-12-02): in this cameo Myko is happy-go-lucky, down to earth, light-hearted.
lines("Route104_Text_Darian", T,
    Intro=["Oh hey, {PLAYER}! Just chilling,\\n",
           "catching some MAGIKARP.\\p",
           "Wanna see 'em splash around?$"],
    Defeat=["Haha! Yeah, that's fair.\\n",
            "They're just babies.$"],
    PostBattle=["No big deal. Good day to fish\\n",
                "anyway.\\p",
                "My little bro TOMMY's got some\\n",
                "too. Go easy on him, yeah?$"])

# ---- Route 104: Lady TIFF (Cindy's spot, Tandemaus; registers in the PokéNav) ----
# Heston (2026-12-02): high energy, smart, loves her boyfriend MYKO.
lines("Route104_Text_Cindy", T,
    Intro=["Hi hi, {PLAYER}! MYKO's been\\n",
           "fishing for HOURS.\\p",
           "I already did the math. He has\\n",
           "a 0% chance of catching dinner.\\p",
           "So! Battle me while we wait!$"],
    Defeat=["Aww, my poor TANDEMAUS!\\n",
            "I'll recalculate!$"],
    PostBattle=["MYKO's so cute when he's\\n",
                "focused. Don't tell him I said\\l",
                "that!$"],
    Register1=["Hi again, {PLAYER}! Let's swap\\n",
               "POKéNAV numbers. More battles!$"],
    Register2=["That was fun! Let's swap\\n",
               "POKéNAV numbers. More battles!$"],
    RematchIntro=["Round two! I made a whole\\n",
                  "strategy this time!$"],
    RematchDefeat=["Okay, the strategy needs work.$"],
    PostRematch=["MYKO and I are getting PHO\\n",
                 "later. You should come!$"])

# ---- Route 116: School Kid KAREN (keeps her slot; team in friends-sets-draft.py F10) ----
# Heston (2026-12-02): whimsical, stubborn, strong sense of justice, wants to be a princess.
lines("Route116_Text_Karen", T,
    Intro=["Halt! You stand before PRINCESS\\n",
           "KAREN and her royal guard!\\p",
           "Justice will be served!$"],
    Defeat=["Hmph! This is NOT how the\\n",
            "story is supposed to go!$"],
    PostBattle=["A real princess never gives up.\\n",
                "I'll win next time. I decree it!$"],
    Register1=["A POKéNAV? Excellent! I hereby\\n",
               "appoint you my royal contact!$"],
    Register2=["A POKéNAV? Excellent! I hereby\\n",
               "appoint you my royal contact!$"],
    RematchIntro=["The royal guard has trained!\\n",
                  "Prepare for justice!$"],
    RematchDefeat=["Unacceptable! …But fair.$"],
    PostRematch=["Fine. You may keep your title.\\n",
                 "For now.$"])

# ---- Route 116: DESTINEE (Lass Janice's spot, behind the Cut trees; added in the replay pass 2026-12-02) ----
# Heston (2026-12-02): Linh's friend since college; loud, high energy, boisterous, loves jokes and
# crazy talk, down for anything.
lines("Route116_Text_Janice", T,
    Intro=["YOOO, {PLAYER}! No way!\\n",
           "You hacked through a tree just\\l",
           "to find me? I LOVE that!\\p",
           "Okay okay okay. Battle! Now!\\n",
           "Loser does ten cartwheels!$"],
    Defeat=["WHAT?! Okay, that was awesome!\\n",
            "Cartwheels it is!$"],
    PostBattle=["LINH and I go way back to\\n",
                "college. Tell her I said HEYYY!\\p",
                "Whatever's next, I'm so down.\\n",
                "Seriously. Anything!$"])

# ---- Route 110: MICHELLE (Pokéfan Isabel's spot) ----
# Heston (2026-12-02): an old neighbor, big Pokémon fan, loves board games and came to one
# of his board game nights. They've been meaning to catch up ever since.
lines("Route110_Text_Isabel", T,
    Intro=["{PLAYER}? From next door?!\\p",
           "We keep saying we'll catch up.\\n",
           "Battle first, then we talk!$"],
    Defeated=["Okay, you win this round!$"],
    PostBattle=["That was more fun than the last\\n",
                "board game night!\\p",
                "…Don't tell anyone I said that.$"],
    Register=["We can't go this long without\\n",
              "catching up again. POKéNAV me!$"],
    RematchIntro=["Ready for a rematch?\\n",
                  "Best two out of three!$"],
    RematchDefeated=["Ugh! You rolled better again!$"],
    RematchPostBattle=["Next board game night, I'm\\n",
                       "bringing my POKéMON too.$"])

# ---- Route 113: EVELYN (Picnicker Sophie's spot; team in friends-sets-draft.py F13) ----
# Heston (2026-12-02): feisty Mexican woman, loves a good time, fun and games; sells
# CASA MAESTRI tequila.
lines("Route113_Text_Sophie", T,
    Intro=["Oye, {PLAYER}! You look like\\n",
           "you need some fun!\\p",
           "Battle first, then a round of\\n",
           "CASA MAESTRI. Vamos!$"],
    Defeat=["Ay, no! Okay, okay, you win.\\n",
            "Salud to you!$"],
    PostBattle=["Life's too short for boring.\\n",
                "Games, friends, good tequila.\\p",
                "That's the recipe!$"])

# ---- Route 111 (north): THAO (Picnicker Celia's spot; team in friends-sets-draft.py F14) ----
# Heston (2026-12-02): directs operations at a hospital, runs a boba tea house on the side;
# diligent, down to earth.
lines("Route111_Text_Celia", T,
    Intro=["{PLAYER}! I finally got a day\\n",
           "off from the hospital.\\p",
           "Let's make this battle quick and\\n",
           "efficient!$"],
    Defeat=["Well run. I respect a good\\n",
            "operation.$"],
    PostBattle=["Stop by my boba shop sometime.\\n",
                "First drink's on the house.\\p",
                "SINISTCHA helps with the tea.$"])

# ---- Route 117: AUDREY (Breeder Lydia's spot) ----
# Heston (2026-12-02): worked in operations at ETOILE, the school where Heston worked in
# finance; friends ever since. They both know Paolo and Linh (Route 118) from working there.
# She still works there, kind of hates the job but won't leave, and complains a lot about
# her boss and her HR leader.
lines("Route117_Text_Lydia", T,
    Intro=["{PLAYER}! You got out of ETOILE.\\n",
           "Lucky.\\p",
           "My boss called me on my day off.\\n",
           "TWICE. I need to hit something.$"],
    Defeat=["Great. Now I'm losing on my\\n",
            "day off too.$"],
    PostBattle=["Should I quit? …Nah. Who'd keep\\n",
                "that place running?\\p",
                "PAOLO and LINH are out on\\n",
                "ROUTE 118. Ask them about HR.$"],
    Register=["Register me. I need someone to\\n",
              "vent to after work.$"],
    RematchIntro=["HR sent ANOTHER email.\\n",
                  "Battle me. Please.$"],
    RematchDefeat=["Even worse than my\\n",
                   "performance review.$"],
    PostRematch=["Same job, same boss, same HR.\\n",
                 "At least my EEVEE gets me.$"])

# ---- Route 111: the Winstrates (JACOB, SAMI, HOA, MICHELLE) ----
# Heston (2026-12-02): not a family. A friend group: JACOB, SAMI and HOA share a group house;
# MICHELLE is more of a visitor who tags along.
R111 = "data/maps/Route111/scripts.inc"
swap(R111, "Route111_Text_BattleOurFamily", [
    "Hey! Where are you headed?\\p",
    "This is our group house! How\\n",
    "about taking on all four of us,\\l",
    "one after another?$"])
# JACOB (Heston 2026-12-02): laid back, very chill, always down to party, drink a little and grab
# a good bite; runs his own business as an architect; loves the outdoors.
lines("Route111_Text_Victor", R111,
    Intro=["Nice. No pressure, just vibes.\\n",
           "Let's go!$"],
    Defeat=["Ha! All good, all good.\\n",
            "You've got skills.$"],
    PostBattle=["Hey, everyone! {PLAYER}'s here!\\n",
                "Come battle, then we eat!$"])
lines("Route111_Text_Victoria", R111,
    Intro=["You beat JACOB? Nice!\\p",
           "My turn, though. No mercy!$"],
    Defeat=["Okay, wow. I take it back.$"],
    PostBattle=["Heads up, you two!\\n",
                "This one's really strong!$"])
lines("Route111_Text_Vivi", R111,
    Intro=["You beat both of them?!\\p",
           "My PIKACHU family will show you!$"],
    Defeat=["No way! Not my PIKACHU!$"],
    PostBattle=["…Fine. MICHELLE, get 'em!$"])
lines("Route111_Text_Vicky", R111,
    Intro=["Okay, you made HOA sad.\\p",
           "Time for the rain to fall.\\n",
           "Get ready!$"],
    Defeat=["Huh. Even in the rain…\\n",
            "You're the real deal.$"],
    PostBattle=["I don't even live here. I just\\n",
                "came for the snacks.$"])
H = "data/maps/Route111_WinstrateFamilysHouse/scripts.inc"
P = "Route111_WinstrateFamilysHouse_Text_"
swap(H, P + "MySonIsStrongerThanYou", [  # JACOB
    "Four in a row, and you beat us\\n",
    "all. Respect.\\p",
    "Stick around. We're grilling\\n",
    "later, drinks are cold.$"])
swap(H, P + "LikeYouToHaveMachoBrace", [  # SAMI
    "We train with this MACHO BRACE.\\p",
    "You beat all of us, so you\\n",
    "probably don't need it…\\p",
    "But take it anyway!$"])
swap(H, P + "PassionateAboutBattles", [
    "We get pretty loud about\\n",
    "battles in this house.$"])
swap(H, P + "StrongerFamilyMembers", [  # HOA
    "Next time my PIKACHU are gonna\\n",
    "win. Just you wait!$"])
swap(H, P + "GrandsonStrong", [  # MICHELLE
    "I'm just visiting, but I'm\\n",
    "glad I tagged along today.\\p",
    "Not many people get through\\n",
    "all four of us.\\p",
    "Keep that up and you'll make it\\n",
    "to the POKéMON LEAGUE.$"])
swap(H, P + "GrandsonStrongShort", [
    "Go on. The LEAGUE's waiting.$"])

# ---- Route 118: PAOLO (Bird Keeper Chester's spot: Lv 1 Cyndaquil, Croconaw, Blaziken) ----
# Heston (2026-12-02): teacher (worked with Heston at ETOILE), active and outdoorsy (climbing,
# hiking), happy-go-lucky, very pragmatic, loves his wife LINH (also on Route 118).
# Called Heston MONEY MAN when he worked in finance.
lines("Route118_Text_Chester", T,
    Intro=["MONEY MAN! What's up!\\p",
           "LINH and I came out to hike\\n",
           "and climb. Good day for it!\\p",
           "See my little buddy at the\\n",
           "front? Be careful!$"],
    Defeat=["Ha! You passed. Gold star,\\n",
            "MONEY MAN!$"],
    PostBattle=["A Lv. 1 CYNDAQUIL with a FOCUS\\n",
                "SASH. Why not? It works!\\p",
                "Go say hi to LINH. She'll\\n",
                "probably beat you, though.$"])

# ---- Route 118 (west): BRETT (Guitarist Dalton's spot; team in friends-sets-draft.py F12) ----
# Heston (2026-12-02): cool, passionate, into politics; they played in orchestra in high school.
lines("Route118_Text_Dalton", T,
    Intro=["{PLAYER}! Last time I saw you,\\n",
           "we were tuning up in orchestra.\\p",
           "Now let's see if you can keep\\n",
           "tempo with my team!$"],
    Defeat=["Ha! You won fair and square.\\n",
            "I'd still demand a recount.$"],
    PostBattle=["A good battle's like a good\\n",
                "debate. Passion, then respect.\\p",
                "Don't forget to vote, by the way!$"],
    Register=["Register me! If there's a rally\\n",
              "or a battle, I'm there.$"],
    RematchIntro=["Round two. I've been\\n",
                  "campaigning hard for this one!$"],
    RematchDefeat=["The people have spoken…\\n",
                   "and they picked you.$"],
    PostRematch=["Still the best section mate\\n",
                 "I ever had. Keep it up!$"])

# ---- Route 118: LINH (Aroma Lady Rose's spot; registers in the PokéNav) ----
# Heston (2026-12-02): Paolo's wife. Doesn't know much about Pokémon, full of whimsy,
# loves people and cute things, loves her bunnies, works as a recruiter.
lines("Route118_Text_Rose", T,
    Intro=["{PLAYER}! Hiii!\\p",
           "PAOLO says I need to battle more.\\n",
           "I picked the cutest ones!\\p",
           "…How does this work again?$"],
    Defeat=["Oh no! Was that bad? It looked\\n",
            "bad.$"],
    PostBattle=["You're so good at this! If you\\n",
                "ever want a new job, call me.\\p",
                "I'm a recruiter, you know! I'd\\n",
                "place you in a heartbeat.$"],
    Register=["Let's add each other! I love\\n",
              "meeting people out here!$"],
    RematchIntro=["I've been practicing! Well,\\n",
                  "mostly cuddling them. Battle?$"],
    RematchDefeat=["Aww! It's okay, my sweeties.\\n",
                   "You did great!$"],
    PostRematch=["My bunnies at home would love\\n",
                 "these guys. So fluffy!$"])

# ---- Route 121: HOLLY (Pokéfan Vanessa's spot) ----
# Heston (2026-12-02): met at pickleball and played a lot together; she's a psychiatrist.
# These days they hunt for good food spots and play board games.
lines("Route121_Text_Vanessa", T,
    Intro=["{PLAYER}! I haven't seen you\\n",
           "since pickleball!\\p",
           "Let's play. I'll even let you\\n",
           "serve first.$"],
    Defeat=["Game, set, match. Fine, you\\n",
            "win this one.$"],
    PostBattle=["Doctor's note: you need a break.\\n",
                "Good food and a board game.\\p",
                "I heard there's a new spot in\\n",
                "LILYCOVE. My treat next time?$"])

# ---- Route 123: BROOKLYNN (Cooltrainer Wendy's spot) ----
# Heston (2026-12-02): a friend from a long time ago who popped up out of nowhere to join
# the cast. Has a kid and a family now. Good times.
lines("Route123_Text_Wendy", T,
    Intro=["{PLAYER}?! Wow, it's been\\n",
           "YEARS!\\p",
           "Surprise! Bet you didn't think\\n",
           "you'd see me out here.\\p",
           "The kid's napping, so I've got\\n",
           "time for one battle. Let's go!$"],
    Defeat=["Ha! Still got it, huh? Good\\n",
            "times.$"],
    PostBattle=["Life's busy with the family now,\\n",
                "but I wouldn't change a thing.\\p",
                "Don't be a stranger this time,\\n",
                "okay?$"])

# ---- Route 128: TRISTAN (Cooltrainer Ruben's spot, Garchomp ace) ----
# Heston (2026-12-02): KIP's friend from high school; Tristan, WYNN and Kip were best buds.
# He's off to the military now.
lines("Route128_Text_Ruben", T,
    Intro=["Whoa, KIP's big brother?!\\n",
           "Man, it's been a minute!\\p",
           "I ship out for the military\\n",
           "soon. One last battle first!$"],
    Defeat=["No way… Even my GARCHOMP?\\n",
            "KIP's gonna love this.$"],
    PostBattle=["Me, KIP and WYNN were always\\n",
                "inseparable back in school.\\p",
                "Tell KIP I said hey, and to\\n",
                "write me. Look out for him!$"])

# ---- Route 132: JACOB returns (Cooltrainer Jonathan's spot; team in friends-sets-draft.py F11) ----
lines("Route132_Text_Jonathan", T,
    Intro=["Yo! JACOB, from ROUTE 111!\\p",
           "Took a break from the firm to\\n",
           "get some sun out on the water.\\p",
           "Back home was my chill team.\\n",
           "This is the real one. Ready?$"],
    Defeat=["Ha… Okay, that's a wrap.\\n",
            "You built that win right.$"],
    PostBattle=["No hard feelings. Next round's\\n",
                "on me, and I know a good spot\\l",
                "for food in SLATEPORT.$"])

# ---- Route 128: WYNN (Fisherman Wayne's spot; team in friends-sets-draft.py F9) ----
# Heston (2026-12-02): KIP's high school best bud along with TRISTAN; studying construction
# management in college; always down for a bite of whatever.
lines("Route128_Text_Wayne", T,
    Intro=["Yo, it's KIP's big brother!\\p",
           "I'm on a break from my\\n",
           "construction management class.\\p",
           "Fish aren't biting, though.\\n",
           "Maybe you will!$"],
    Defeat=["Ha! Okay, that one got away.$"],
    PostBattle=["Did TRISTAN find you? He ships\\n",
                "out soon. Wild, right?\\p",
                "Anyway, I'm starving. Down for\\n",
                "a bite? Literally anything.$"])

swap(R111, "Route111_Text_WinstrateHouseSign", [
    "“Friends first, battles second!”\\n",
    "THE GROUP HOUSE$"])
swap(R111, "Route111_Text_WinstrateFamilyDestroyedMe", [
    "I challenged the friends in that\\n",
    "group house. Four in a row?\\p",
    "They destroyed me.$"])

# ---- Trainer classes and battle pictures to match each person (Heston 2026-12-02) ----
# Class and Pic lines change (rematch copies _2.._5 too); walking sprites are swapped below.
# The Winstrates keep their class; Jacob on Route 132 joins them as WINSTRATE JACOB.
# ---- Route 112: Camper JIMMY and Picnicker IRENE (Larry's and Carol's spots; teams in natalyn-split-trainers-draft.py) ----
# Heston (2026-12-06): JIMMY = architect, car enthusiast, always down for motocross, autocross, any trip or adventure.
# IRENE = JIMMY's girlfriend, engineer, quiet; the two of them are always down to explore and have a good time.
lines("Route112_Text_Larry", T,
    Intro=["Yo, {PLAYER}! Road trip!\\n",
           "IRENE and I are chasing a\\l",
           "motocross race up the mountain.\\p",
           "Got time for a pit stop battle?$"],
    Defeat=["Whoa! You took that corner\\n",
            "way faster than me!$"],
    PostBattle=["I design buildings all week, but\\n",
                "weekends are for engines and\\l",
                "open roads.\\p",
                "Autocross, motocross, a random\\n",
                "trip… I'm down for all of it!$"])
lines("Route112_Text_Carol", T,
    Intro=["…Oh. Hi.\\n",
           "JIMMY's off looking at bikes.\\p",
           "I tuned my team's weather like\\n",
           "an engine. Want to test it?$"],
    Defeat=["…Hm. My numbers were off.$"],
    PostBattle=["JIMMY plans the trips. I fix the\\n",
                "car when it breaks down.\\p",
                "…It breaks down a lot. Still the\\n",
                "best part of the adventure.$"])

CLASS = {
    "TRAINER_CINDY":    ("Cooltrainer", "Cooltrainer F"),     # Tiff: smart, plans strategies
    "TRAINER_JANICE":   ("Battle Girl", "Battle Girl"),       # Destinee: loud, high energy, down for anything
    "TRAINER_LYDIA":    ("Expert",      "Expert F"),          # Audrey: seasoned operations pro (grumbling included)
    "TRAINER_CHESTER":  ("Pkmn Ranger", "Pokemon Ranger M"),  # Paolo: climber, hiker, outdoorsy
    "TRAINER_ROSE":     ("Parasol Lady","Parasol Lady"),      # Linh: whimsical, loves cute things
    "TRAINER_VANESSA":  ("Psychic",     "Psychic F"),         # Holly: psychiatrist
    "TRAINER_WENDY":    ("Pokefan",     "Pokefan F"),         # Brooklynn: mom with a family now
    "TRAINER_KAREN":    ("Lady",        "Lady"),              # Karen: wants to be a princess
    "TRAINER_JONATHAN": ("Winstrate",   "Pokefan M"),         # Jacob's real team, still a Winstrate
    "TRAINER_SOPHIE":   ("Battle Girl", "Battle Girl"),       # Evelyn: feisty, loves a good time
    "TRAINER_CELIA":    ("Aroma Lady",  "Aroma Lady"),        # Thao: runs a boba tea house
}
# Kept as they were: Myko and Wynn (Fisherman, their lines are fishing jokes), Tommy (Youngster),
# Michelle on Route 110 (Pokefan, big Pokémon fan), Tristan (Cooltrainer), Brett (Guitarist).
P = "src/data/trainers.party"
s = open(P, encoding="utf-8").read()
for base, (cls, pic) in CLASS.items():
    pat = re.compile(r"^(=== " + base + r"(?:_\d)? ===\n(?:.*\n)*?)Class: .*\nPic: .*\n", re.M)
    s, n = pat.subn(lambda m: m.group(1) + "Class: %s\nPic: %s\n" % (cls, pic), s)
    assert n >= 1, base + " not found"
open(P, "w", encoding="utf-8").write(s)

# Walking sprites to match the new classes. Hoenn sprites only (FRLG ones crash on Hoenn maps).
# Emerald has no Ranger sprite, so its Pokémon Rangers walk as CAMPER; Battle Girls use GIRL_3, Ladies WOMAN_2.
# Tiff keeps her custom sprite (install-sprites.py); Linh's WOMAN_2 already matches Parasol Lady.
import json
WALK = [
    ("Route116", "Route116_EventScript_Janice",   "GIRL_3"),     # Destinee, Battle Girl
    ("Route117", "Route117_EventScript_Lydia",    "EXPERT_F"),   # Audrey, Expert
    ("Route118", "Route118_EventScript_Chester",  "CAMPER"),     # Paolo, Pkmn Ranger
    ("Route121", "Route121_EventScript_Vanessa",  "LASS"),       # Holly, Psychic (Emerald's female Psychics)
    ("Route123", "Route123_EventScript_Wendy",    "POKEFAN_F"),  # Brooklynn, Pokefan
    ("Route116", "Route116_EventScript_Karen",    "WOMAN_2"),    # Karen, Lady
    ("Route132", "Route132_EventScript_Jonathan", "MAN_1"),      # Jacob, same look as on Route 111
    ("Route113", "Route113_EventScript_Sophie",   "GIRL_3"),     # Evelyn, Battle Girl
    ("Route111", "Route111_EventScript_Celia",    "WOMAN_2"),    # Thao, Aroma Lady
]
for mapname, script, gfx in WALK:
    mp = "data/maps/%s/map.json" % mapname
    d = json.load(open(mp, encoding="utf-8"))
    hits = [o for o in d["object_events"] if o.get("script") == script]
    assert len(hits) == 1, mapname + ": " + script + " not found exactly once"
    hits[0]["graphics_id"] = "OBJ_EVENT_GFX_" + gfx
    open(mp, "w", encoding="utf-8").write(json.dumps(d, indent=2, ensure_ascii=False) + "\n")

print("Updated route trainer lines.")
