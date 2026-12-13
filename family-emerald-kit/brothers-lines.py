# Tate (Elite Four #3, Ground; Glacia's slot) and Kip (Elite Four #4, Steel; Drake's slot): Heston's brothers.
# Tate: cool, city loving, high flying; calls him MONKEY. Kip: rough and tumble, blunt, hard headed; calls him CHINESE.
# Both encouraging but total jokesters. Kip also partnered with the player at the Space Center.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/brothers-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

TATE = "data/maps/EverGrandeCity_GlaciasRoom/scripts.inc"
swap(TATE, "EverGrandeCity_GlaciasRoom_Text_IntroSpeech", [
    "Yo, MONKEY! Took you long enough.\\p",
    "I flew in from the city just for\\n",
    "this. You know I hate dirt.\\p",
    "And yet, GROUND types. Ironic, huh?\\n",
    "Somebody's gotta keep you humble.\\p",
    "Don't cry when I bury you, MONKEY!$"])
swap(TATE, "EverGrandeCity_GlaciasRoom_Text_Defeat", [
    "Okay, okay… Not bad, MONKEY.$"])
swap(TATE, "EverGrandeCity_GlaciasRoom_Text_PostBattleSpeech", [
    "For real though, I'm proud of you,\\n",
    "big bro.\\p",
    "KIP's up next. Good luck with that\\n",
    "hard head of his.$"])

KIP = "data/maps/EverGrandeCity_DrakesRoom/scripts.inc"
swap(KIP, "EverGrandeCity_DrakesRoom_Text_IntroSpeech", [
    "Finally, CHINESE.\\n",
    "Thought you got lost.\\p",
    "I had your back at the SPACE CENTER.\\n",
    "Today? No favors.\\p",
    "You want the CHAMPION, you go\\n",
    "through me. Simple.\\p",
    "Quit stalling. Let's go!$"])
swap(KIP, "EverGrandeCity_DrakesRoom_Text_Defeat", [
    "Tch. Lucky shot, CHINESE.$"])
swap(KIP, "EverGrandeCity_DrakesRoom_Text_PostBattleSpeech", [
    "…Fine. You earned it.\\p",
    "Don't let it go to your head.\\n",
    "It's big enough already.\\p",
    "The last one's waiting.\\n",
    "Go show 'em who you are, CHINESE.$"])
# Lavaridge Town, after Natalyn's badge: Tate drops by with the GO-GOGGLES (replaces the rival's scene).
# Same text whether the player is a boy (May version) or a girl (Brendan version).
LAV = "data/maps/LavaridgeTown/scripts.inc"
TATE_GIVE = [
    "TATE: Yo, MONKEY! Over here!\\p",
    "Look at you, swinging through\\n", "the GYMS like it's nothing!\\p",
    "Thought you'd need these for the\\n", "desert. Can't have sand in those\\l", "monkey eyes!$"]
TATE_EXPLAIN = [
    "TATE: GO-GOGGLES. Sand won't\\n", "bother you in the desert near\\l", "ROUTE 111 with those on.\\p",
    "Me? I'm heading back to the city.\\n", "Too much dirt out here for me.\\p",
    "Keep climbing, MONKEY.\\n", "I'll see you at the top!$"]
for who in ["May", "Brendan"]:
    swap(LAV, "LavaridgeTown_Text_%sNiceBadgesTakeThis" % who, TATE_GIVE)
    swap(LAV, "LavaridgeTown_Text_%sExplainGoGogglesChallengeDad" % who, TATE_EXPLAIN)

# Tate uses Glacia's overworld sprite as a stand-in (he took her Elite Four slot), and walks off
# instead of riding away on the rival's bike.
def replace_once(path, old, new):
    t = open(path, encoding="utf-8").read()
    assert t.count(old) == 1, "expected exactly one match in " + path + ":\n" + old
    open(path, "w", encoding="utf-8").write(t.replace(old, new))
replace_once("data/maps/LavaridgeTown/map.json",
    '"local_id": "LOCALID_LAVARIDGE_RIVAL",\n      "graphics_id": "OBJ_EVENT_GFX_VAR_0"',
    '"local_id": "LOCALID_LAVARIDGE_RIVAL",\n      "graphics_id": "OBJ_EVENT_GFX_GLACIA"')
replace_once(LAV, "\tremoveobject LOCALID_LAVARIDGE_RIVAL\n\taddobject LOCALID_LAVARIDGE_RIVAL_ON_BIKE\n", "")
t = open(LAV, encoding="utf-8").read()
t = t.replace("LOCALID_LAVARIDGE_RIVAL_ON_BIKE, LavaridgeTown_Movement_RivalExit", "LOCALID_LAVARIDGE_RIVAL, LavaridgeTown_Movement_RivalExit")
t = t.replace("\tremoveobject LOCALID_LAVARIDGE_RIVAL_ON_BIKE\n\tsetvar VAR_LAVARIDGE_TOWN_STATE, 2", "\tremoveobject LOCALID_LAVARIDGE_RIVAL\n\tsetvar VAR_LAVARIDGE_TOWN_STATE, 2")
for mv in ["RivalExit1", "RivalExit2"]:
    a = t.index("LavaridgeTown_Movement_%s:\n" % mv); b = t.index("step_end", a)
    t = t[:a] + t[a:b].replace("walk_fast_", "walk_") + t[b:]
open(LAV, "w", encoding="utf-8").write(t)

# Space Center (Mossdeep): Kip stands in for Steven as your partner, using Drake's overworld sprite
# (Kip took Drake's Elite Four slot). In battle he keeps Steven's back sprite until the sprite pass.
for m in ["MossdeepCity_SpaceCenter_1F", "MossdeepCity_SpaceCenter_2F"]:
    replace_once("data/maps/%s/map.json" % m, '"graphics_id": "OBJ_EVENT_GFX_STEVEN"', '"graphics_id": "OBJ_EVENT_GFX_DRAKE"')

# Steven's house in Mossdeep becomes TATE's hideout (Glacia sprite stands in for Tate).
# Tate gives HM DIVE after the Space Center. The post-game letter and Beldum gift come from Tate too.
def wrap(boxes, W=34):
    def width(t):
        return len(re.sub(r"\{PLAYER\}", "XXXXXXX", re.sub(r"\{(?!PLAYER)[A-Z_]+\}", "", t)))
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

SH = "data/maps/MossdeepCity_StevensHouse/scripts.inc"
SP = "MossdeepCity_StevensHouse_Text_"
replace_once("data/maps/MossdeepCity_StevensHouse/map.json",
    '"graphics_id": "OBJ_EVENT_GFX_STEVEN"', '"graphics_id": "OBJ_EVENT_GFX_GLACIA"')
swap(SH, SP + "YouveEarnedHMDive", wrap([
    "TATE: Yo, MONKEY! Welcome to my hideout.",
    "Not much to look at, I know. I'm usually up in the clouds or out in the city.",
    "KIP told me you two showed Dad who's boss. Nice.",
    # Why the parents lead opposite teams (Heston 2026-12-02, story seams #3).
    "…You're wondering about Mom and Dad, huh? Why they're on opposite teams?",
    "They used to work together, you know. Same office, same big dream: a better world for us kids.",
    "Dad figured more land meant more room for families to grow. Mom figured the sea is where all life comes from.",
    "They argued about it over dinner for years. Then they each took their side to work. Literally.",
    "Neither one would back down. …Stubborn runs in the family, MONKEY.",
    "Here. It's the HIDDEN MACHINE DIVE.",
    "Don't get used to it. I'm not giving you stuff every time."]))
swap(SH, SP + "ExplainDive", wrap([
    "TATE: When you're SURFING, look for dark patches of water.",
    "Use DIVE there and you'll drop to the seafloor. Use it again to come back up.",
    "Some places won't let you surface, though. Don't get stuck down there, MONKEY."]))
swap(SH, SP + "UnderwateCavernBetweenMossdeepSootopolis", wrap([
    "TATE: Word is there's an underwater cavern between MOSSDEEP and SOOTOPOLIS.",
    "Mom's crew is down there. …Go check on her, MONKEY."]))
swap(SH, SP + "CollectionOfRareRocks", wrap([
    "It's a stack of city maps and flight magazines. TATE's been everywhere."]))
swap(SH, SP + "LetterFromSteven", wrap([
    "It's a letter.",
    "… … … … … …",
    "To MONKEY…",
    "I'm off to see some new cities. Won't be back for a while.",
    "Take the POKé BALL on the desk. It's a BELDUM. Take care of it.",
    "See you at the top.",
    "TATE"]))

print("Updated Tate's and Kip's lines.")
