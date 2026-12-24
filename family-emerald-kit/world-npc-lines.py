# World NPCs rewritten around the story arcs (Heston 2026-12-02). Lines stay static, so each one is chosen
# for where the NPC stands and what the player has just been through by the time they normally walk past.
# Four threads:
#   SELF   - after each rival fight, an NPC nearby talks about that emotion (adventure, gluttony, sadness,
#            envy, anger, isolation, ambition) without naming the rival.
#   FAMILY - the world's view of Team Magma / Team Aqua and the two bosses (your parents).
#   TRIO   - Max, Meggie and Ariz, the old friends. Seeded in Petalburg, built in Mossdeep and Sootopolis,
#            closed peacefully by Ariz after his E4 fight (ariz-lines.py). People moved on; nobody did
#            anything wrong.
#   ADMINS - see grunt-lines.py.
# Only flavor NPCs are changed: no item givers, no Yes/No questions, no {STR_VAR} text.
# Run from the pokeemerald-expansion folder, after rename-cast.sh and before balance-fixes.py:
#   python3 /path/to/world-npc-lines.py
import re

W = 34  # max characters per text line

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

def say(mapname, short, boxes):
    path = "data/maps/%s/scripts.inc" % mapname
    label = "%s_Text_%s" % (mapname, short)
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    body = wrap(boxes)
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

# =============== Segment 1: Littleroot to Rustboro (Adventure at Rt 103, Gluttony at Rt 104) ===============
# SELF (adventure): Oldale, the first town out of Littleroot.
say("OldaleTown_House2", "YoullGoFurtherWithStrongPokemon", [
    "Setting out, are you?",
    "The first step out the door is the hardest one.",
    "Every step after that, you're just finding out who you are."])
say("PetalburgCity_House1", "TravelingIsWonderful", [
    "Traveling is wonderful! When I was young, I roamed the seas and the mountains!",
    "I wanted to see everything. I never once stopped to ask what I was looking for.",
    "…Do you know what you're looking for?"])
# TRIO seed: Petalburg is Max's town.
say("PetalburgCity", "AreYouRookieTrainer", [
    "Hiya! Hey… you've got a familiar face.",
    "Weren't you one of those kids who used to tag along with MAX?",
    "There were four of you. Always together. Haven't seen that in a long time."])
# SELF (gluttony): Rt 104 flower shop and Rustboro, right after the rival's Gluttony fight.
say("Route104", "FlowerShopSellingSaplings", [
    "I went overboard shopping again.",
    "I always think one more will finally make me happy.",
    "Now where am I supposed to put them all?"])
say("RustboroCity", "HaveYouChallengedGym", [
    "Have you taken the GYM challenge?",
    "Once you get one BADGE, you want the next. And the next.",
    "Some TRAINERS collect so much, they forget to enjoy any of it."])

# =============== Segment 2: Dewford (Brian), still digesting Gluttony ===============
say("DewfordTown", "TinyIslandCommunity", [
    "Out here, we catch what we need and throw the rest back.",
    "City folks always want more. More fish, more money, more BADGES.",
    "You ever ask yourself what would be enough?"])
say("DewfordTown_PokemonCenter_1F", "StoneCavern", [
    "There's a stone cavern at the edge of town.",
    "A young man from far away has been studying the stones in there.",
    "Says he crossed an ocean to find something worth the trip."])

# =============== Segment 3: Slateport, Rt 110 (Sadness), Mauville (Envy) ===============
# FAMILY: the Aqua grunts waiting outside the museum, just before Shana's reveal. The BOSS is "she".
say("SlateportCity", "BossIsBrilliant", [
    "Our BOSS is brilliant.",
    "What would she want with a MUSEUM, though?"])
say("SlateportCity", "WhatsNewSchemeIWonder", [
    "What's the new scheme, I wonder?",
    "The BOSS never raises her voice. She just goes quiet.",
    "That's way scarier. I'd better not mess this up…"])
# SELF (sadness): Rt 110, right where the rival's Sadness fight happens.
say("Route110", "WalkOnTheLowRoad", [
    "I don't have a BIKE, so I'll take the low road.",
    "Slow is fine. Some days, slow is all you've got in you.",
    "That's okay. You still get there."])
# SELF (envy): Mauville, where the rival's Envy fight happens.
say("MauvilleCity", "AllSortsOfPeopleComeThrough", [
    "The roads of this town go every which way, so all sorts of people come through.",
    "Every one of them is staring at someone else's bike, someone else's BADGES.",
    "Funny… Nobody ever looks at their own."])
# SELF (sadness, after the fact): Rt 117 flower lady.
say("Route117", "ArentTheseFlowersPretty", [
    "I planted these for someone I lost.",
    "They don't make it hurt less. That's not what they're for.",
    "But every spring, something comes back."])
# SELF (envy): Verdanturf.
say("VerdanturfTown", "MakeBattleTentDebut", [
    "My best friend made his BATTLE TENT debut before me.",
    "I was so jealous, I couldn't even say congratulations.",
    "…I should call him. I'd want him to call me."])

# =============== Segment 4: Rt 111-114, Fallarbor, Mt. Chimney (Quoc reveal), Lavaridge ===============
# SELF (envy).
say("Route113", "FunWalkingThroughAsh", [
    "You can see your footprints in the ash. Look back at them!",
    "Way more fun than staring at someone else's."])
say("FallarborTown_PokemonCenter_1F", "PlantHardyTrees", [
    "In FALLARBOR, we plant trees that only grow in volcanic ash.",
    "They'd never survive anywhere else. They don't have to.",
    "They just have to be what they are."])
say("LavaridgeTown", "BatheInHotSpringsEveryDay", [
    "I bathe in the hot springs every day.",
    "I used to want to be exactly like NATALYN.",
    "Now I just want to be someone she'd want to battle."])
# FAMILY: right after learning your dad runs Team Magma.
say("LavaridgeTown", "OhYouLikeHotSprings", [
    "Oh, you like hot springs, do you?",
    "You look like you've had a hard few days, dear.",
    "Families are complicated. Soak a while. It'll keep."])

# =============== Segment 5: Petalburg revisit (Max) ===============
# TRIO: the people of Petalburg noticed.
say("PetalburgCity_PokemonCenter_1F", "OranBerryRegainedHP", [
    "MAX doesn't come in here much anymore.",
    "He used to bring a whole crew of kids along. You were one of them, weren't you?",
    "…People grow up. That's all. Nobody's fault."])

# =============== Segment 6: Rt 118-119 (Anger), Fortree (Raiie) ===============
# SELF (anger).
say("Route119", "TallGrassSnaresBikeTires", [
    "Tch… The tall grass keeps snaring my BIKE tires.",
    "I yelled at the grass for ten whole minutes.",
    "…The grass won."])
say("FortreeCity", "EveryoneHealthyAndLively", [
    "I spent thirty years angry at someone who never even knew it.",
    "Then I moved up into the trees, and one morning I just… set it down.",
    "Felt thirty years younger. Anger's heavy, kid.",
    "You don't have to carry it to prove anything."])
say("FortreeCity", "ThisTimeIllBeatWinona", [
    "Last time I lost to RAIIE, I threw my BADGE case across the room.",
    "My POKéMON looked so scared of me.",
    "This time I'm going in calm. I owe them that."])

# =============== Segment 7: Lilycove (Isolation), Mt. Pyre, Mossdeep (Myko & Tiff) ===============
# SELF (isolation).
say("LilycoveCity_House4", "MysteriesAtBottomOfSea", [
    "They say there's a WAILORD out there that sings at a pitch no other WAILORD can hear.",
    "It's been singing for years, all alone.",
    "…I hope someone hears it someday."])
say("LilycoveCity_PokemonCenter_1F", "HowManyKindsOfPokemon", [
    "I moved to LILYCOVE to start over where nobody knew me.",
    "Turns out that's lonelier than it sounds.",
    "Now I say hi to the nurse every morning. It helps more than you'd think."])
say("MtPyre_1F", "ComeToPayRespects", [
    "People think the ones resting here are alone.",
    "But someone climbs up every single day to talk to them.",
    "Nobody is ever as alone as they feel."])
say("MossdeepCity_PokemonCenter_1F", "GymLeaderDuoFormidable", [
    "The GYM LEADERS here are a couple. They finish each other's moves mid-battle.",
    "Being alone is easier. Being together is stronger."])
# FAMILY: by now everyone has heard the rumor.
say("LilycoveCity_PokemonCenter_1F", "HeardAboutRottenScoundrels", [
    "I've heard about those TEAMS that steal POKéMON and METEORITES.",
    "Word is the two bosses raised three boys together. TOGETHER!",
    "Can you imagine the dinner table?"])
say("LilycoveCity", "IfWorldBecomesOurs", [
    "If this whole world becomes TEAM AQUA's, it'll be a happier place for POKéMON.",
    "The BOSS says it'll be a world where her kid can grow up safe.",
    "…Did her kid ever ask for that, though?"])
# TRIO: on to Meggie.
say("MossdeepCity", "SootopolisNewGymLeader", [
    "Ahh… The waves feel great on my feet.",
    "Speaking of waves, SOOTOPOLIS has a GYM LEADER named MEGGIE.",
    "I hear she grew up with a tight group of friends on the mainland.",
    "Wonder where they all ended up."])

# =============== Segment 8: Space Center (Quoc), Seafloor (Shana), Sootopolis (Meggie) ===============
# FAMILY: land and sea.
say("MossdeepCity", "LifeNeedsSeaToLive", [
    "All life needs the sea, even though it lives on the land.",
    "Land and sea, fighting over which one matters more…",
    "Like a kid asked to pick one parent. You need both."])
say("SootopolisCity", "TwoPokemonArentAngry", [
    "I just get this sense that those two POKéMON aren't angry.",
    "They can't control their power, that's all.",
    "Like two people who love the same thing and can't agree how to protect it."])
# TRIO: Meggie's town.
say("SootopolisCity", "NoOrdinaryTourist", [
    "Hm! You came all the way to SOOTOPOLIS? You're no ordinary tourist.",
    "…You look like someone MEGGIE used to talk about. Her old crew from the mainland."])
say("SootopolisCity_PokemonCenter_1F", "AlwaysBeFriendsWithPokemon", [
    "MEGGIE told me once that friends don't have to stay in your life to stay in your heart.",
    "I didn't get it until I moved here. Now I do."])

# =============== Segment 9: Victory Road (Ambition), Ever Grande ===============
say("EverGrandeCity_PokemonCenter_1F", "LeagueAfterVictoryRoad", [
    "The POKéMON LEAGUE is just past VICTORY ROAD.",
    "If you've come this far, what choice do you have but to keep going?",
    "…That's what I always told myself. I never asked if I wanted to."])
say("EverGrandeCity_PokemonCenter_1F", "BelieveInYourPokemon", [
    "Everyone who walks through here wants to be the best.",
    "Ask them what they'll do the day after they win…",
    "Most of them go quiet.",
    "Make sure you're climbing for something, not just climbing."])

print("Rewrote the world NPC lines around the story arcs.")
