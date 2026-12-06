# Sootopolis crisis (Groudon vs Kyogre, Rayquaza):
# - PROF. BIRCH takes Steven's place walking you through the city (Birch's sprite).
# - ARIZ takes Wallace's place at the Cave of Origin and Sky Pillar, and gives HM WATERFALL afterward
#   (Phoebe's sprite stands in, since Ariz has her Elite Four slot). Ariz is very quiet: mostly "…",
#   short lines, with glimpses of the old friendship.
# This keeps Champion HESTON out of sight until the League.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/sootopolis-birch-ariz.py
import re

W = 34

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

def swap(path, label, boxes):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    body = wrap(boxes)
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

def regfx(mapname, old, new):
    p = "data/maps/%s/map.json" % mapname
    s = open(p, encoding="utf-8").read()
    o = '"graphics_id": "%s"' % old
    assert o in s, p + ": " + old + " not found"
    open(p, "w", encoding="utf-8").write(s.replace(o, '"graphics_id": "%s"' % new))

# --- Sprites ---
regfx("SootopolisCity", "OBJ_EVENT_GFX_STEVEN", "OBJ_EVENT_GFX_PROF_BIRCH")
for mp in ["SootopolisCity", "CaveOfOrigin_B1F", "SkyPillar_Outside"]:
    regfx(mp, "OBJ_EVENT_GFX_WALLACE", "OBJ_EVENT_GFX_PHOEBE")

S = "data/maps/SootopolisCity/scripts.inc"
T = "SootopolisCity_Text_"

# --- PROF. BIRCH (Steven's lines) ---
swap(S, T + "InvolvedWithCrisisComeWithMe", [
    "PROF. BIRCH: {PLAYER}{KUN}! Thank goodness you're here!",
    "GROUDON and KYOGRE… Two super-ancient POKéMON, awake and fighting!",
    "I came to study them, but… this is beyond any research.",
    "…You're here because you want to help, aren't you?",
    "Then there's someone you should meet. Come with me!"])
swap(S, T + "DoesThisMakeYourFearPokemon", [
    "PROF. BIRCH: Listen, {PLAYER}{KUN}.",
    "Seeing GROUDON and KYOGRE like this… Does it make you afraid of POKéMON?",
    "…Ha! What am I saying? You already know better than that."])
swap(S, T + "HereWereAreHelpWallace", [
    "PROF. BIRCH: Here we are!",
    "Inside, you'll find a young man named ARIZ. I believe you two know each other?",
    "I think you have what's needed to help him…"])
swap(S, T + "KnowWhatsNeededToHelpHim", [
    "PROF. BIRCH: Go on. I think you have what's needed to help him…"])
swap(S, T + "NeverBeenToSkyPillar", [
    "PROF. BIRCH: The SKY PILLAR… Even I've never been there. Fascinating!"])
swap(S, T + "SoThatsRayquaza", [
    "PROF. BIRCH: So that's RAYQUAZA… The other two fled from it in fear!",
    "I've waited my whole career to see something like this!"])
swap(S, T + "MaxieArchieLeft", [
    "PROF. BIRCH: It looks like your parents have gone somewhere.",
    "Perhaps they went to MT. PYRE to return those ORBS…"])

# --- ARIZ (Wallace's lines) ---
swap(S, T + "LeadSuperiorTrainerToCave", [
    "A person with a strong will and superior talent…",
    "A TRAINER who has knowledge and experience of many kinds of POKéMON…",
    "If such a person were to appear, ARIZ told me to lead that TRAINER to this CAVE."])
C = "data/maps/CaveOfOrigin_B1F/scripts.inc"
CB = "CaveOfOrigin_B1F_Text_"
swap(C, CB + "WallaceStory", [
    "ARIZ: …",
    "…{PLAYER}.",
    "…It's been a while.",
    "… … … … … …",
    "GROUDON and KYOGRE… Super-ancient POKéMON.",
    "…There's a third. RAYQUAZA.",
    "Long ago, it calmed the other two.",
    "…I don't know where it is."])
swap(C, CB + "WhereIsRayquaza", ["ARIZ: …Do you know where RAYQUAZA is?"])
swap(C, CB + "ButWereInCaveOfOrigin", ["ARIZ: …", "…We're already here.", "…Think harder."])
swap(C, CB + "OldLadyDidntMentionThat", [
    "ARIZ: …MT. PYRE?", "…The old lady didn't say anything.", "…Think again."])
swap(C, CB + "CantYouRememberSomehow", ["ARIZ: … … …", "…Try to remember."])
swap(C, CB + "WellHeadToSkyPillar", ["ARIZ: …The SKY PILLAR.", "…That's it.", "…Let's go. Now."])

O = "data/maps/SkyPillar_Outside/scripts.inc"
OB = "SkyPillar_Outside_Text_"
swap(O, OB + "OpenedDoorToSkyPillar", [
    "ARIZ: …Sorry. Left you behind.", "…Old habit.", "…The door's open. Let's go."])
swap(O, OB + "EarthquakeNotMomentToWaste", ["ARIZ: …Earthquake.", "…Hurry."])
swap(O, OB + "SituationGettingWorse", ["ARIZ: …It's getting worse."])
swap(O, OB + "GotToGoBackForSootopolis", [
    "ARIZ: …The weather's spreading.",
    "…RAYQUAZA is up there.",
    "…I have to get back to SOOTOPOLIS. MEGGIE's there.",
    "…{PLAYER}.",
    "…You've got this. You always did."])

swap(S, T + "HaventYouScaledSkyPillar", [
    "ARIZ: …You haven't climbed the SKY PILLAR yet?", "…You can make it."])
swap(S, T + "AquaMagmaDidntMeanHarm", [
    "ARIZ: …{PLAYER}.", "…Your parents. …They didn't mean harm.", "…Go talk to them."])
swap(S, T + "ThankYouForHelpAcceptThis", [
    "ARIZ: … … …", "…You did it.", "…HOENN's safe. Because of you.", "…Here. Take this."])
swap(S, T + "ExplainWaterfallGoToGym", [
    "ARIZ: …It's WATERFALL.",
    "…You'll need the RAIN BADGE to use it.",
    "…MEGGIE has it. She's waiting."])
swap(S, T + "DazzledByMentor", ["ARIZ: …MEGGIE's at the GYM.", "…She hasn't changed."])

print("Sootopolis now has PROF. BIRCH and ARIZ.")
