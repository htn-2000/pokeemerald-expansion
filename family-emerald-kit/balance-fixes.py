# Balancing pass + crash fix (Heston, 2026-12-01). Safe to run more than once.
#  1. Level caps: 18/26/34/42/50/56/70/78/100 (stretched 2026-12-06 for v1.0.8, see team_drafts.py STRETCH; before that 48/53/68/74/94; Natalyn 38 -> 42, Heston 2026-12-06, v1.0.8; originally all lowered by 1) (badges 1-8, then the League).
#  2. Every ripe berry tree gives 99 berries.
#  4. The catching-tutorial battle menu now says JODY instead of WALLY.
#  3. Crash fix: JODY (catching tutorial) used the FireRed Cooltrainer sprite, which resets the game when it walks.
#     She now uses Emerald's own Cooltrainer F sprite (OBJ_EVENT_GFX_WOMAN_5), same as gym trainer JODY.
# Run from the pokeemerald-expansion folder AFTER the other scripts (run-all.sh does this):
#   python3 /path/to/emerald-setup/balance-fixes.py
import re

def read(p): return open(p, encoding="utf-8").read()
def write(p, s): open(p, "w", encoding="utf-8").write(s)

# 1. Level caps (the first table in src/caps.c is the level cap list).
CAPS = [("FLAG_BADGE01_GET", 18), ("FLAG_BADGE02_GET", 26), ("FLAG_BADGE03_GET", 34), ("FLAG_BADGE04_GET", 42),
        ("FLAG_BADGE05_GET", 50), ("FLAG_BADGE06_GET", 56), ("FLAG_BADGE07_GET", 70), ("FLAG_BADGE08_GET", 78),
        ("FLAG_IS_CHAMPION", 100)]
p = "src/caps.c"
s = read(p)
start = s.index("sLevelCapFlagMap")
end = s.index("};", start)
block = s[start:end]
for flag, lv in CAPS:
    block, n = re.subn(r"\{%s, \d+\}" % flag, "{%s, %d}" % (flag, lv), block)
    assert n == 1, "level cap for %s not found" % flag
write(p, s[:start] + block + s[end:])

# 2. 99 berries from every ripe tree.
p = "src/berry.c"
s = read(p)
old = "    return gSaveBlock1Ptr->berryTrees[id].berryYield;\n"
new = "    return gSaveBlock1Ptr->berryTrees[id].berryYield ? 99 : 0; // balance-fixes.py: every tree gives 99\n"
if new not in s:
    assert s.count(old) == 1, "berry count function not found"
    write(p, s.replace(old, new))

# 3. JODY's sprite.
for m in ["PetalburgCity", "PetalburgCity_Gym"]:
    p = "data/maps/%s/map.json" % m
    write(p, read(p).replace('"OBJ_EVENT_GFX_COOLTRAINER_F"', '"OBJ_EVENT_GFX_WOMAN_5"'))

# 4. The catching-tutorial battle menu said "What will WALLY do?".
p = "src/battle_message.c"
write(p, read(p).replace('const u8 gText_BattleWallyName[] = _("WALLY");', 'const u8 gText_BattleWallyName[] = _("JODY");'))

# 5. Max's advice called Salman "her".
p = "data/maps/PetalburgCity_Gym/scripts.inc"
write(p, read(p).replace('"After her, go on to other POKéMON\\n"', '"After him, go on to other POKéMON\\n"'))

# 6. The rival's battle name showed MAY / BRENDAN / WALLY. Every "???" rival fight is now named ???.
p = "src/data/trainers.party"
s = read(p)
s = re.sub(r"(=== TRAINER_\w+ ===\n)Name: [^\n]*(\n(?:[^\n]*\n){0,2}?Pic: Rival (?:Adventure|Gluttony|Sadness|Envy|Anger|Isolation|Ambition)\n)",
           r"\1Name: ???\2", s)
write(p, s)

# 7. Engine fix: a scripted "no intro" trainer battle started from a step trigger (Petalburg Woods grunt and
#    similar story fights) showed a blue error screen ("Trying to apply movement for local id 0 ...") in
#    debug builds, because the engine tried to animate a trainer who was never talked to.
p = "src/battle_setup.c"
s = read(p)
old = "    PUSH       (EventSnippet_RevealTrainer)\n\n    bool32 isTrainerDefeated"
new = ("    {\n"
       "        u8 revealObjId; // balance-fixes.py: only reveal a trainer object that exists\n"
       "        if (!TryGetObjectEventIdByLocalIdAndMap(gSpecialVar_LastTalked, gSaveBlock1Ptr->location.mapNum, gSaveBlock1Ptr->location.mapGroup, &revealObjId))\n"
       "            PUSH(EventSnippet_RevealTrainer)\n"
       "    }\n\n    bool32 isTrainerDefeated")
if "only reveal a trainer object that exists" not in s:
    assert s.count(old) == 1, "trainer reveal step not found"
    write(p, s.replace(old, new))

# 8. After the Gluttony fight the rival says "-The voice fades...-" but stayed standing there, and talking
#    again replayed the lines. The rival now vanishes after that last line (Rustboro and Route 104 copies).
for p, label, obj, flag in [
        ("data/maps/RustboroCity/scripts.inc", "RustboroCity_EventScript_MayBrineyHint", "LOCALID_RUSTBORO_RIVAL", "FLAG_HIDE_RUSTBORO_CITY_RIVAL"),
        ("data/maps/RustboroCity/scripts.inc", "RustboroCity_EventScript_BrendanBrineyHint", "LOCALID_RUSTBORO_RIVAL", "FLAG_HIDE_RUSTBORO_CITY_RIVAL"),
        ("data/maps/Route104/scripts.inc", "Route104_EventScript_MayDefeated", "LOCALID_ROUTE104_RIVAL", "FLAG_HIDE_ROUTE_104_RIVAL"),
        ("data/maps/Route104/scripts.inc", "Route104_EventScript_BrendanDefeated", "LOCALID_ROUTE104_RIVAL", "FLAG_HIDE_ROUTE_104_RIVAL")]:
    s = read(p)
    m = re.search(re.escape(label) + r"::\n(?:\t[^\n]*\n)*?\treleaseall\n", s)
    assert m, label + " not found"
    block = m.group(0)
    if "removeobject" not in block:
        newblock = block.replace("\treleaseall\n", "\tfadescreen FADE_TO_BLACK\n\tremoveobject %s\n\tsetflag %s\n\tfadescreen FADE_FROM_BLACK\n\treleaseall\n" % (obj, flag))
        write(p, s.replace(block, newblock))

# 9. Route 116: Destinee (behind the Cut trees) guards an Eviolite on the ground right behind her (tile 24,6),
#    so players can see there's something worth coming back for.
#    Replay 2026-12-02: a 29th object never showed up, because Emerald only draws 16 objects at once and this
#    corner already has 15 (berry trees, Cut trees, trainers). So the Eviolite now takes over the old Ether
#    item ball (same Cut area, 5 tiles west), which moves to Destinee and keeps its own flag. The Ether is gone.
import json
p = "data/maps/Route116/map.json"
d = json.loads(read(p))
d["object_events"] = [o for o in d["object_events"] if o.get("flag") != "FLAG_UNUSED_0x024"]
for o in d["object_events"]:
    if o.get("flag") == "FLAG_ITEM_ROUTE_116_ETHER":
        o["x"], o["y"], o["trainer_sight_or_berry_tree_id"] = 24, 6, "ITEM_EVIOLITE"
assert any(o["trainer_sight_or_berry_tree_id"] == "ITEM_EVIOLITE" for o in d["object_events"])
write(p, json.dumps(d, indent=2) + "\n")

# 10. Route 110: Prof. Birch asked "And where might my ??? be?" and "You two are running separately",
#     left over from his kid being the rival. The rival lines are gone; he just greets you.
p = "data/maps/Route110/scripts.inc"
s = read(p)
s = s.replace('\t.string "Imagine seeing you here!\\p"\n\t.string "And where might my {RIVAL} be?$"',
              '\t.string "Imagine seeing you here!$"')
s = s.replace('\t.string "Oh, I see!\\n"\n\t.string "You two are running separately.\\l"\n\t.string "Well, that\'s fine.\\p"\n', '')
s = s.replace('\t.string "Please keep an eye out for my {RIVAL}.\\n"\n\t.string "… … … … … …\\p"',
              '\t.string "Take good care of your POKéMON\\n"\n\t.string "out there.\\p"')
assert "{RIVAL}" not in s and "running separately" not in s, "Route 110 Birch text not found"
write(p, s)

# 11. Mauville after the Envy fight: the passer-by still said the old UNCLE lines ("you must be the TRAINER
#     who kept an eye out for WALLY... visit us in VERDANTURF"), and a PokeNav call later registered a
#     separate WALLY contact. The passer-by now just says goodbye, and the WALLY call/registration is cut.
p = "data/maps/MauvilleCity/scripts.inc"
s = read(p)
old_uncle = re.search(r"MauvilleCity_Text_UncleVisitUsSometime:\n(?:\t\.string [^\n]*\n)+", s)
assert old_uncle, "uncle text not found"
s = s.replace(old_uncle.group(0),
    'MauvilleCity_Text_UncleVisitUsSometime:\n'
    '\t.string "MAN: Well, don\'t just stand there,\\n"\n'
    '\t.string "kid. Go enjoy the party!$"\n')
old_call = ("\tpokenavcall MauvilleCity_Text_WallyPokenavCall\n\twaitmessage\n\tdelay 30\n"
            "\tplayfanfare MUS_REGISTER_MATCH_CALL\n\tmsgbox MauvilleCity_Text_RegisteredWally, MSGBOX_DEFAULT\n"
            "\twaitfanfare\n\tclosemessage\n\tdelay 30\n\tsetflag FLAG_ENABLE_WALLY_MATCH_CALL\n")
if old_call in s:
    s = s.replace(old_call, "")
assert "pokenavcall MauvilleCity_Text_WallyPokenavCall" not in s
write(p, s)

# 12. Meteor Falls: the Magma member who steals the Meteorite is now TOMAS (Heston 2026-12-02), so Team
#     Magma has a named face before Quoc's reveal at Mt. Chimney. Tomas's walking sprite (from install-sprites) replaces
#     the lead grunt, his lines carry his name, and at Mt. Chimney he recognizes the kid from Meteor Falls.
p = "data/maps/MeteorFalls_1F_1R/map.json"
s = read(p)
s = s.replace('"local_id": "LOCALID_METEOR_FALLS_MAGMA_GRUNT_1",\n      "graphics_id": "OBJ_EVENT_GFX_MAGMA_MEMBER_M"',
              '"local_id": "LOCALID_METEOR_FALLS_MAGMA_GRUNT_1",\n      "graphics_id": "OBJ_EVENT_GFX_TOMAS"')
assert '"local_id": "LOCALID_METEOR_FALLS_MAGMA_GRUNT_1",\n      "graphics_id": "OBJ_EVENT_GFX_TOMAS"' in s
write(p, s)
p = "data/maps/MeteorFalls_1F_1R/scripts.inc"
s = read(p)
for label, first in [("WithThisMeteorite", "Hehehe!"), ("DontExpectMercyFromMagma", "Heh?"), ("BeSeeingYouTeamAqua", "Hehehe!")]:
    old = 'MeteorFalls_1F_1R_Text_%s:\n\t.string "%s' % (label, first)
    new = 'MeteorFalls_1F_1R_Text_%s:\n\t.string "TOMAS: %s' % (label, first)
    s = s.replace(old, new)
    assert new in s, label
write(p, s)
p = "data/maps/MtChimney/scripts.inc"
s = read(p)
s = s.replace('MtChimney_Text_TabithaIntro:\n\t.string "Hehehe! A kid, all the way up\\n"\n\t.string "here?\\p"',
              'MtChimney_Text_TabithaIntro:\n\t.string "Hehehe! You again? The kid from\\n"\n\t.string "METEOR FALLS?\\p"')
assert "The kid from" in s, "Mt. Chimney Tomas intro not found"
write(p, s)

# 13. Badge texts name the new level cap each badge unlocks (Heston 2026-12-02). Caps after badges 1-8:
#     26/34/38/48/53/68/74/94. The old "obey up to Level 30/50/70" lines are replaced by the cap line.
def cap_line(n, who=""):
    return ('\t.string "%sYour POKéMON can now grow\\n"\n\t.string "up to Level %d.\\p"\n' % (who, n))
BADGE_CAPS = [
    ("RustboroCity_Gym", "RustboroCity_Gym_Text_StoneBadgeInfoTakeThis", 26, "", None),
    ("DewfordTown_Gym", "DewfordTown_Gym_Text_KnuckleBadgeInfoTakeThis", 34, "",
     '\t.string "The KNUCKLE BADGE makes all POKéMON\\n"\n\t.string "up to Level 30, even those you get in\\l"\n\t.string "trades, obey without question.\\p"\n'),
    ("MauvilleCity_Gym", "MauvilleCity_Gym_Text_ExplainDynamoBadgeTakeThis", 42, "", None),
    ("LavaridgeTown_Gym_1F", "LavaridgeTown_Gym_1F_Text_ExplainHeatBadgeTakeThis", 50, "",
     '\t.string "If you have a HEAT BADGE, all POKéMON\\n"\n\t.string "up to Level 50, even those you get in\\l"\n\t.string "trades from other people, will obey\\l"\n\t.string "you completely.\\p"\n'),
    ("PetalburgCity_Gym", "PetalburgCity_Gym_Text_ExplainBalanceBadgeTakeThis", 56, "MAX: ", None),
    ("FortreeCity_Gym", "FortreeCity_Gym_Text_ExplainFeatherBadgeTakeThis", 70, "",
     '\t.string "With the FEATHER BADGE, all POKéMON up\\n"\n\t.string "to LV 70, even those received through\\l"\n\t.string "trades, will obey your every command.\\p"\n'),
    ("MossdeepCity_Gym", "MossdeepCity_Gym_Text_ExplainMindBadgeTakeThis", 78, "MYKO: ", None),
    ("SootopolisCity_Gym_1F", "SootopolisCity_Gym_1F_Text_ExplainRainBadgeTakeThis", 100, "",
     '\t.string "Having the RAIN BADGE shall assure you\\n"\n\t.string "the full obedience of all your POKéMON\\l"\n\t.string "to your every command.\\p"\n'),
]
for mapname, label, cap, who, old in BADGE_CAPS:
    p = "data/maps/%s/scripts.inc" % mapname
    s = read(p)
    head = label + ":\n"
    assert head in s, label
    if "up to Level %d.\\p" % cap in s.split(head, 1)[1].split("\n\n", 1)[0]:
        continue  # already applied
    line = cap_line(cap, who)
    if old:
        assert old in s, label + " obedience text not found"
        s = s.replace(old, line, 1)
    else:
        s = s.replace(head, head + line, 1)
        if who:  # the speaker tag now sits on the cap line; drop it from the next line
            s = s.replace(head + line + '\t.string "' + who, head + line + '\t.string "', 1)
    write(p, s)

# 14. Max gives the MEGA RING after his badge (Heston's plan: Megas from Gym 5 on). It was planned but never
#     scripted. He hands it over right after TM42, as something the player's parents asked him to pass on.
p = "data/maps/PetalburgCity_Gym/scripts.inc"
s = read(p)
if "ITEM_MEGA_RING" not in s:
    old = "\tsetflag FLAG_RECEIVED_TM_FACADE\n\tmsgbox PetalburgCity_Gym_Text_ExplainFacade, MSGBOX_DEFAULT\n\treturn\n"
    assert old in s, "Max GiveFacade script not found"
    s = s.replace(old,
        "\tsetflag FLAG_RECEIVED_TM_FACADE\n\tmsgbox PetalburgCity_Gym_Text_ExplainFacade, MSGBOX_DEFAULT\n"
        "\tmsgbox PetalburgCity_Gym_Text_MaxMegaRingIntro, MSGBOX_DEFAULT\n"
        "\tgiveitem ITEM_MEGA_RING\n"
        "\tmsgbox PetalburgCity_Gym_Text_MaxExplainMegaRing, MSGBOX_DEFAULT\n"
        "\treturn\n")
    s += ('\nPetalburgCity_Gym_Text_MaxMegaRingIntro:\n'
          '\t.string "MAX: One more thing.\\n"\n'
          '\t.string "Your parents asked me to give\\l"\n'
          '\t.string "you this when you were ready.$"\n'
          '\nPetalburgCity_Gym_Text_MaxExplainMegaRing:\n'
          '\t.string "MAX: A MEGA RING. Hold the right\\n"\n'
          '\t.string "MEGA STONE and your POKéMON can\\l"\n'
          '\t.string "MEGA EVOLVE in battle.\\p"\n'
          '\t.string "POKé MARTS sell MEGA STONES now.\\n"\n'
          '\t.string "Each new BADGE adds stronger ones.\\p"\n'
          '\t.string "Use it well.$"\n')
    write(p, s)

# 15. Badge-tiered shop (Heston 2026-12-03, thread "Rebalance evolutions and badge-tiered stone shops"; replaces
#     "every Mega Stone after Max"). Evolution stones 1,000 each from badge 2, Mega Stones MEGA_STONE_PRICE each
#     from badge 5, each badge adding a tier. No Mega Latias, Latios or Mewtwo; boss legendaries and Pokemon you
#     cannot catch get no stone on the shelf.
MEGA_STONE_PRICE = 10000
# v1.1.0 (missing-species.py makes these catchable): SCOLIPITE badge 5 (Heston 2026-12-16: Scolipede good
# early-mid), VICTREEBELITE / AERODACTYLITE / PINSIRITE badge 7, KANGASKHANITE badge 8.
STONE_PRICE = 1000
STONE_TIERS = {
    2: ["FIRE_STONE", "WATER_STONE", "THUNDER_STONE", "LEAF_STONE"],
    3: ["MOON_STONE", "SUN_STONE", "ICE_STONE"],
    4: ["SHINY_STONE", "DUSK_STONE", "DAWN_STONE"],
    # v1.1.0: Ultra Beasts are wild from Gym 8 on and other balls catch them at 0.1x, so BEAST BALLS (1,000)
    # go on the same shelves from badge 7.
    7: ["BEAST_BALL"],
}
MEGA_TIERS = {
    5: ["SCEPTILITE", "BLAZIKENITE", "SWAMPERTITE", "SCOLIPITE", "BEEDRILLITE", "PIDGEOTITE", "STARAPTITE", "AUDINITE",
        "MANECTITE", "HOUNDOOMINITE", "CAMERUPTITE", "SHARPEDONITE", "GLALITITE", "ABOMASITE", "CHIMECHITE",
        "PYROARITE", "MEOWSTICITE", "MALAMARITE", "BARBARACITE", "DRAGALGITE", "EELEKTROSSITE", "CRABOMINITE"],
    6: ["SABLENITE", "FROSLASSITE", "AMPHAROSITE", "ALTARIANITE", "STEELIXITE", "AGGRONITE", "SKARMORITE",
        "SCRAFTINITE", "FALINKSITE", "HAWLUCHANITE", "SCOVILLAINITE", "GLIMMORANITE"],
    7: ["VENUSAURITE", "CHARIZARDITE_X", "CHARIZARDITE_Y", "BLASTOISINITE", "MEGANIUMITE", "FERALIGITE",
        "EMBOARITE", "CHESNAUGHTITE", "DELPHOXITE", "GRENINJITE", "GARDEVOIRITE", "GALLADITE", "LUCARIONITE",
        "LUCARIONITE_Z", "LOPUNNITE", "HERACRONITE", "SCIZORITE", "ABSOLITE", "ABSOLITE_Z", "CLEFABLITE",
        "RAICHUNITE_X", "RAICHUNITE_Y", "GYARADOSITE", "EXCADRITE", "STARMINITE", "BANETTITE", "CHANDELURITE",
        "DRAMPANITE", "TATSUGIRINITE", "VICTREEBELITE", "AERODACTYLITE", "PINSIRITE"],
    8: ["ALAKAZITE", "GENGARITE", "MAWILITE", "MEDICHAMITE", "TYRANITARITE", "SALAMENCITE", "METAGROSSITE",
        "GARCHOMPITE", "GARCHOMPITE_Z", "DRAGONINITE", "BAXCALIBRITE", "SLOWBRONITE", "GOLURKITE", "GOLISOPITE", "KANGASKHANITE"],
}
TIERS = {}
for d in (STONE_TIERS, MEGA_TIERS):
    for badge, names in d.items():
        TIERS.setdefault(badge, []).extend("ITEM_" + n for n in names)
MEGAS = {"ITEM_" + n for names in MEGA_TIERS.values() for n in names}
STONES = {"ITEM_" + n for names in STONE_TIERS.values() for n in names}
p = "src/data/items.h"
s = read(p)
found = set()
def _price(m):
    body = m.group(2)
    if m.group(1) in MEGAS or m.group(1) in STONES:
        found.add(m.group(1))
        body = re.sub(r"\.price = [^,]+,", ".price = %d," % (MEGA_STONE_PRICE if m.group(1) in MEGAS else STONE_PRICE),
                      body, count=1)
    return "[%s] =%s" % (m.group(1), body)
s = re.sub(r"\[(ITEM_\w+)\] =(\s*\{.*?\n    \},)", _price, s, flags=re.S)
assert found == MEGAS | STONES, "Items not found in items.h: %s" % sorted((MEGAS | STONES) - found)
write(p, s)
MARTS = ["FallarborTown", "FortreeCity", "LavaridgeTown", "MauvilleCity", "MossdeepCity", "OldaleTown",
         "PetalburgCity", "RustboroCity", "SlateportCity", "SootopolisCity", "VerdanturfTown"]
# Heston 2026-12-02: also the Lilycove Department Store (3F right clerk, the battle items counter) and the
# Pokemon League mart, so every place that sells battle items has them.
SHOPS = [("data/maps/%s_Mart/scripts.inc" % town, None) for town in MARTS] + [
    ("data/maps/LilycoveCity_DepartmentStore_3F/scripts.inc", "LilycoveCity_DepartmentStore_3F_Pokemart_StatBoosters"),
    ("data/maps/EverGrandeCity_PokemonLeague_1F/scripts.inc", None)]
for p, only in SHOPS:
    s = read(p)
    if "_Tiered::" in s:
        continue
    for label in re.findall(r"\tpokemart (\w+)\n", s):
        if only and label != only:
            continue
        items = re.search(r"%s:\n((?:\t\.2byte \w+\n)+)\tpokemartlistend" % label, s)
        assert items, label
        s = s.replace("\tpokemart %s\n" % label, "\tcall %s_Tiered\n" % label, 1)
        add = "\n%s_Tiered::\n" % label
        for badge in sorted(TIERS, reverse=True):
            add += "\tgoto_if_set FLAG_BADGE%02d_GET, %s_EventScript_Badge%d\n" % (badge, label, badge)
        add += "\tpokemart %s\n\treturn\n" % label
        extra = ""
        for badge in sorted(TIERS):
            extra += "".join("\t.2byte %s\n" % k for k in TIERS[badge])
            add += ("\n%s_EventScript_Badge%d::\n\tpokemart %s_Badge%d\n\treturn\n"
                    "\n\t.align 2\n%s_Badge%d:\n%s%s\tpokemartlistend\n"
                    % (label, badge, label, badge, label, badge, items.group(1), extra))
        s += add
    write(p, s)

# 16. Routes 118 and 120: STEVEN said "We met in the cave near DEWFORD", but that was SALMAN (Heston 2026-12-02:
#     Salman takes both scenes). Salman uses the Roxanne stand-in sprite, as in Granite Cave. Mr. Stone funds his
#     trip, which is why he has the DEVON SCOPE.
def swap_text(path, label, lines):
    s = read(path)
    m = re.search(r"%s:\n(?:\t\.string [^\n]*\n)+" % label, s)
    assert m, label
    s = s.replace(m.group(0), "%s:\n%s" % (label, "".join('\t.string "%s"\n' % l for l in lines)))
    write(path, s)
for mp in ("Route118", "Route120"):
    p = "data/maps/%s/map.json" % mp
    s = read(p)
    s = re.sub(r'("local_id": "LOCALID_ROUTE1(?:18|20)_STEVEN",\n\s*"graphics_id": )"OBJ_EVENT_GFX_STEVEN"',
               r'\1"OBJ_EVENT_GFX_ROXANNE"', s)
    write(p, s)
R118 = "data/maps/Route118/scripts.inc"
swap_text(R118, "Route118_Text_StevenQuestions", [
    "SALMAN: {PLAYER}! Ahlan!\\p",
    "We meet again! Not in a cave this\\n", "time, alhamdulillah.\\p",
    "Have you met many kinds of POKéMON\\n", "since GRANITE CAVE?\\p",
    "Back home, a falconer trusts one\\n", "bird with everything.\\p",
    "Here, I see TRAINERS raise all sorts\\n", "of POKéMON. Both ways are good.\\p",
    "As a TRAINER, what do you think?\\p",
    "Ha, take your time. MR. STONE is\\n", "waiting for my report, so I must go.\\p",
    "Ma'a salama, my friend!$"])
R120 = "data/maps/Route120/scripts.inc"
swap_text(R120, "Route120_Text_StevenGreeting", [
    "SALMAN: Hm? {PLAYER}! Ahlan!\\n", "It's been a while.\\p",
    "There's something here that you can't\\n", "see, right?\\p",
    "MR. STONE lent me this device from\\n", "DEVON for my studies.\\p",
    "Rather than describing it,\\n", "I should just show you.\\p",
    "{PLAYER}, are your POKéMON ready for\\n", "battle?$"])
swap_text(R120, "Route120_Text_StevenIllWaitHere", ["SALMAN: No?\\p", "No problem. I'll wait here.$"])
swap_text(R120, "Route120_Text_StevenReadyForBattle", ["SALMAN: {PLAYER}, are your POKéMON\\n", "ready for battle?$"])
swap_text(R120, "Route120_Text_StevenShowMeYourPower", ["SALMAN: {PLAYER}, show me what you've\\n", "learned since GRANITE CAVE!$"])
swap_text(R120, "Route120_Text_StevenUsedDevonScope", [
    "SALMAN used the DEVON SCOPE.\\p", "An invisible POKéMON became completely\\n", "visible!\\p",
    "The startled POKéMON attacked!$"])
swap_text(R120, "Route120_Text_StevenGiveDevonScope", [
    "SALMAN: Wonderful!\\n", "Your POKéMON have grown so much\\l", "since GRANITE CAVE.\\p",
    "Take this DEVON SCOPE. I'll tell\\n", "MR. STONE it's in good hands.\\p",
    "Who knows, there may be other\\n", "hidden POKéMON.$"])
swap_text(R120, "Route120_Text_StevenGoodbye", [
    "SALMAN: {PLAYER}.\\p", "I'm glad I was able to support\\n", "you again. Mashallah!\\p",
    "Ma'a salama!$"])
assert "STEVEN" not in read(R118).split("Route118_Text_StevenQuestions:")[1].split("\n\n")[0]

# 17. Mossdeep gym gives TM50 MOONBLAST (Heston 2026-12-02). TM50 was Overheat, which nothing
#     gives any more (Natalyn gives Calm Mind). Teachable learnsets regenerate from tms_hms.h.
p = "include/constants/tms_hms.h"
s = read(p)
if "F(OVERHEAT)" in s:
    write(p, s.replace("F(OVERHEAT)", "F(MOONBLAST)"))
p = "src/data/items.h"
s = read(p)
if "[ITEM_TM_OVERHEAT] =" in s:
    i = s.index("[ITEM_TM_OVERHEAT] =")
    j = s.index("),", s.index(".description", i)) + 2
    s = s[:i] + s[i:j].replace("[ITEM_TM_OVERHEAT]", "[ITEM_TM_MOONBLAST]").replace(
        '"Enables full-power\\n"\n            "attack, but harshly\\n"\n            "lowers Sp. Atk."',
        '"A moonlit Fairy\\n"\n            "attack that may\\n"\n            "lower Sp. Atk."') + s[j:]
    write(p, s)
    assert "moonlit Fairy" in read(p)
MG = "data/maps/MossdeepCity_Gym/scripts.inc"
write(MG, read(MG).replace("giveitem ITEM_TM_CALM_MIND", "giveitem ITEM_TM_MOONBLAST"))
swap_text(MG, "MossdeepCity_Gym_Text_ExplainCalmMind", [
    "MYKO: That TM50 contains…\\n", "TIFF: MOONBLAST!\\p",
    "MYKO: It's a strong FAIRY move…\\n", "TIFF: That can lower SP. ATK, too!\\p",
    "MYKO: It's perfect for…\\n", "TIFF: Taking down DRAGONS!\\p",
    "… … … … … …$"])

# 18. Route 128 after Seafloor Cavern: PROF. BIRCH (not STEVEN) arrives, matching the Sootopolis
#     crisis where Birch replaces Steven.
p = "data/maps/Route128/map.json"
write(p, read(p).replace('"graphics_id": "OBJ_EVENT_GFX_STEVEN"', '"graphics_id": "OBJ_EVENT_GFX_PROF_BIRCH"'))
swap_text("data/maps/Route128/scripts.inc", "Route128_Text_StevenWhatIsHappening",
          ["PROF. BIRCH: {PLAYER}{KUN}!\\n", "What is happening?$"])

# 19. Sootopolis: Quoc & Shana's crisis and post-Rayquaza lines rewritten to fit their arcs
#     (Heston 2026-12-02). Quoc: softened jokester dad after the Space Center. Shana: worried,
#     then proud but a little sad.
SC = "data/maps/SootopolisCity/scripts.inc"
swap_text(SC, "SootopolisCity_Text_GroudonPleaseStop", [
    "QUOC: {PLAYER}! Stay behind me!\\p",
    "GROUDON! Enough! I know what\\n", "you can do now!\\p",
    "I started this mess…\\n", "Your old man will clean it up.\\l", "Somehow.$"])
swap_text(SC, "SootopolisCity_Text_AfterAllOurScheming", [
    "QUOC: Hah… So there was a third one\\n", "all along.\\p",
    "All that scheming… All those years\\n", "away from home…\\p",
    "And one POKéMON fixes everything\\n", "in a minute.\\p",
    "Fu… Fuhahaha!\\n", "Your old man really is a fool!\\p",
    "Hey, don't look at me like that.\\n", "I'm laughing so I don't cry!$"])
swap_text(SC, "SootopolisCity_Text_KyogreCalmDown", [
    "SHANA: KYOGRE, please! Look!\\n", "It's the RED ORB! Calm down!\\p",
    "… … … … … …\\p",
    "It won't listen…\\p",
    "{PLAYER}, sweetie, stay away from\\n", "the water. Please. Not you too.$"])
swap_text(SC, "SootopolisCity_Text_TryingMeaninglessToPokemon", [
    "SHANA: KYOGRE and GROUDON are gone…\\n", "and the sky is clear again.\\p",
    "All that planning… and it was never\\n", "ours to control.\\p",
    "Haha… I don't know if I should\\n", "laugh or cry.\\p",
    "You saved HOENN, sweetie.\\n", "I'm so proud of you…\\p",
    "…Even if it means your mother\\n", "was wrong.$"])

# 20. Post-game / small dialogue fixes (Heston 2026-12-02):
#     a) Max's PokeNav call on the boat, in Max's short, reserved voice.
swap_text("data/maps/Route105/scripts.inc", "Route104_Text_DadPokenavCall", [
    "… … … … … …\\n", "… … … … … Beep!\\p",
    "MAX: {PLAYER}.\\p",
    "… … … … … …\\p",
    "MR. STONE gave me this number.\\n", "I told your parents I'd check in.\\p",
    "…Sounds like you're doing fine.\\p",
    "Take care.\\p",
    "… … … … … …\\n", "… … … … … Click!$"])
#     b) Post-game Victory Road rematch (old WALLY_VR_2 slot) is STEVEN, a champion from
#        another world: name, trainer pic, overworld sprite and lines.
TP = "src/data/trainers.party"
s = read(TP)
s = re.sub(r"(=== TRAINER_WALLY_VR_2 ===\n)Name: WALLY\n(Class: [^\n]*\n)Pic: Wally\n",
           r"\1Name: STEVEN\n\2Pic: Steven\n", s)
write(TP, s)
VR = "data/maps/VictoryRoad_1F/map.json"
s = read(VR)
s = re.sub(r'"graphics_id": "OBJ_EVENT_GFX_[A-Z_0-9]+",((?:\n[^\n{}]*){1,12}?"script": "VictoryRoad_1F_EventScript_ExitWally")',
           r'"graphics_id": "OBJ_EVENT_GFX_STEVEN",\1', s)
write(VR, s)
VS = "data/maps/VictoryRoad_1F/scripts.inc"
swap_text(VS, "VictoryRoad_1F_Text_WallyIntro", [
    "STEVEN: So you're the CHAMPION\\n", "of this HOENN.\\p",
    "Where I come from, that title\\n", "belongs to me.\\p",
    "I crossed a long way to see who\\n", "stands in my place here.\\p",
    "Show me what kind of CHAMPION\\n", "you are!$"])
swap_text(VS, "VictoryRoad_1F_Text_WallyDefeat", [
    "I see…\\n", "This world chose well.$"])
swap_text(VS, "VictoryRoad_1F_Text_WallyPostBattle", [
    "STEVEN: In my world, I stand where\\n", "you stand now.\\p",
    "Here, it belongs to you.\\n", "Take good care of it, CHAMPION.$"])
#     c) Birch's National Dex line no longer mentions the rival ("{PLAYER} and ???").
BL = "data/maps/LittlerootTown_ProfessorBirchsLab/scripts.inc"
s = read(BL)
s = s.replace('\t.string "{PLAYER}{KUN} and {RIVAL}, I\'ve had the two\\n"\n\t.string "of you help me study POKéMON.\\p"\n',
              '\t.string "{PLAYER}{KUN}, you\'ve been such a big\\n"\n\t.string "help to my POKéMON studies.\\p"\n')
write(BL, s)

# 21. Lab, National Dex upgrade (replay 2026-12-02): the old rival still spoke ("MAY: Eheheh! It's so cool
#     that even my POKeDEX is getting updated!") although nobody stands there. Birch now upgrades only yours.
s = read(BL)
for old in ("\tapplymovement LOCALID_BIRCHS_LAB_RIVAL, Common_Movement_WalkInPlaceFasterRight\n"
            "\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft\n\twaitmovement 0\n"
            "\tcheckplayergender\n"
            "\tcall_if_eq VAR_RESULT, MALE, LittlerootTown_ProfessorBirchsLab_EventScript_MayUpgradeComment\n"
            "\tcall_if_eq VAR_RESULT, FEMALE, LittlerootTown_ProfessorBirchsLab_EventScript_BrendanUpgradeComment\n",
            "\tapplymovement LOCALID_BIRCHS_LAB_RIVAL, Common_Movement_WalkInPlaceFasterUp\n"
            "\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp\n\twaitmovement 0\n"
            "\tmsgbox LittlerootTown_ProfessorBirchsLab_Text_OkayAllDone"):
    if old in s:
        s = s.replace(old, "\tmsgbox LittlerootTown_ProfessorBirchsLab_Text_OkayAllDone" if "OkayAllDone" in old else "", 1)
assert "EventScript_MayUpgradeComment\n\tplayse" not in s
write(BL, s)

# 22. Escape Rope (Heston 2026-12-02): back to the original game. It is a normal item again
#     (used up when you use it) and costs 550 in marts, instead of a free key item.
IC = "include/config/item.h"
s = read(IC)
s = re.sub(r"(#define I_KEY_ESCAPE_ROPE\s+)GEN_LATEST", r"\1GEN_7     ", s)
assert re.search(r"#define I_KEY_ESCAPE_ROPE\s+GEN_7", s)
write(IC, s)
IT = "src/data/items.h"
s = read(IT)
i = s.index("[ITEM_ESCAPE_ROPE] =")
j = s.index(".price = (I_PRICE >= GEN_7) ? 1000 : 550,", i)
assert j - i < 600
s = s[:j] + ".price = 550," + s[j + len(".price = (I_PRICE >= GEN_7) ? 1000 : 550,"):]
write(IT, s)

# 23. Route 102 (Heston's playthrough 2026-12-02): nobody can walk around the trainers any more.
#     a) A tree fills the grass gap under the lone tree next to Bug Catcher RICK (tiles 23-24, rows 15-17).
#     b) Youngster ALLEN stands below the route sign (16,2) looking down the path.
#     c) Lass TIANA stands at the west end (1,6) and always looks down across the exit.
import struct as _st
_p = "data/layouts/Route102/map.bin"
_b = bytearray(open(_p, "rb").read())
for (_x, _y, _v) in ((23, 15, 0x5dc), (24, 15, 0x5dd), (23, 16, 0x5d6), (24, 16, 0x5d7), (23, 17, 0x5e6), (24, 17, 0x5e7)):
    _st.pack_into("<H", _b, 2 * (_x + _y * 50), _v)
open(_p, "wb").write(_b)
_p = "data/maps/Route102/map.json"
_j = json.load(open(_p, encoding="utf-8"))
_moved = 0
for _o in _j["object_events"]:
    if _o["script"] == "Route102_EventScript_Allen":
        _o["x"], _o["y"], _o["movement_type"] = 16, 2, "MOVEMENT_TYPE_FACE_DOWN"; _moved += 1
    if _o["script"] == "Route102_EventScript_Tiana":
        _o["x"], _o["y"], _o["movement_type"] = 1, 6, "MOVEMENT_TYPE_FACE_DOWN"; _moved += 1
assert _moved == 2
open(_p, "w", encoding="utf-8").write(json.dumps(_j, indent=2) + "\n")

# 24. Fishing never fails (Heston's playthrough 2026-12-02): every cast with any rod gets a bite, and
#     the catch can't slip away. After "Oh! A bite!" you just press A (no timing game).
_p = "src/fishing.c"
s = read(_p)
_old = "    #define FISHING_OLD_ROD_ODDS 25\n    #define FISHING_GOOD_ROD_ODDS 50\n    #define FISHING_SUPER_ROD_ODDS 75\n"
assert _old in s or "FISHING_OLD_ROD_ODDS 100\n    #define FISHING_GOOD_ROD_ODDS 100" in s
s = s.replace(_old, "    #define FISHING_OLD_ROD_ODDS 100\n    #define FISHING_GOOD_ROD_ODDS 100\n    #define FISHING_SUPER_ROD_ODDS 100\n")
write(_p, s)
_p = "include/config/fishing.h"
s = read(_p)
s = re.sub(r"(#define I_FISHING_MINIGAME\s+)GEN_3 ", r"\1GEN_2 ", s)
assert re.search(r"#define I_FISHING_MINIGAME\s+GEN_2", s)
write(_p, s)

# 25. Route 104 (Heston's playthrough 2026-12-02): the beach can't be skipped.
#     a) A row of four trees closes the strip above the tall grass (tiles 20-27, rows 52-54), so the only
#        way north is down the east stairs, across the beach and up the stairs by Mr. Briney's cottage.
#     b) Youngster TOMMY stands at the bottom of the east stairs (27,71) looking at them.
#     c) Fisherman MYKO faces inland (east) and sees the whole width of the beach.
_p = "data/layouts/Route104/map.bin"
_b = bytearray(open(_p, "rb").read())
_top, _mid, _base = (0x31ce, 0x31cf), (0x5d4, 0x5d5), (0x5e4, 0x5e5)
for _i in range(8):
    _x = 20 + _i
    _st.pack_into("<H", _b, 2 * (_x + 52 * 40), _top[_i % 2])
    _st.pack_into("<H", _b, 2 * (_x + 53 * 40), 0x5d6 if _i == 0 else 0x5d7 if _i == 7 else _mid[_i % 2])
    _st.pack_into("<H", _b, 2 * (_x + 54 * 40), 0x5e6 if _i == 0 else 0x5e7 if _i == 7 else _base[_i % 2])
open(_p, "wb").write(_b)
_p = "data/maps/Route104/map.json"
_j = json.load(open(_p, encoding="utf-8"))
_moved = 0
for _o in _j["object_events"]:
    if _o["script"] == "Route104_EventScript_Billy":
        _o.update(x=27, y=71, movement_type="MOVEMENT_TYPE_FACE_RIGHT", movement_range_x=0, movement_range_y=0,
                  trainer_sight_or_berry_tree_id="2"); _moved += 1
    if _o["script"] == "Route104_EventScript_Darian":
        _o.update(movement_type="MOVEMENT_TYPE_FACE_RIGHT", trainer_sight_or_berry_tree_id="4"); _moved += 1
assert _moved == 2
open(_p, "w", encoding="utf-8").write(json.dumps(_j, indent=2) + "\n")

# 26. Route 104 (Heston's playthrough 2026-12-02): Lady TIFF. He first asked for (11,45), then to fix her
#     position so she can't be walked around: she stands at (13,41) beside the mouth of the path to
#     Petalburg Woods, always facing west, and sees both tiles of the path (sight 3).
_j = json.load(open(_p, encoding="utf-8"))
_moved = 0
for _o in _j["object_events"]:
    if _o["script"] == "Route104_EventScript_Cindy":
        _o.update(x=13, y=41, movement_type="MOVEMENT_TYPE_FACE_LEFT", movement_range_x=0, movement_range_y=0,
                  trainer_sight_or_berry_tree_id="3"); _moved += 1
assert _moved == 1
open(_p, "w", encoding="utf-8").write(json.dumps(_j, indent=2) + "\n")

# 27. Petalburg Woods (Heston's playthrough 2026-12-02): Bug Catcher LYLE stands on the path at (10,35),
#     just above the bottom tree row, looking east along it. Sight 9 covers the whole opening that every
#     player coming in from the south has to cross, so he can't be dodged.
_p = "data/maps/PetalburgWoods/map.json"
_j = json.load(open(_p, encoding="utf-8"))
_moved = 0
for _o in _j["object_events"]:
    if _o["script"] == "PetalburgWoods_EventScript_Lyle":
        _o.update(x=10, y=35, movement_type="MOVEMENT_TYPE_FACE_RIGHT", movement_range_x=0, movement_range_y=0,
                  trainer_sight_or_berry_tree_id="9"); _moved += 1
    # 28. Bug Catcher JAMES (4,14) always faces east, no turning. His sight of 3 spans the whole corridor.
    if _o["script"] == "PetalburgWoods_EventScript_James":
        _o.update(movement_type="MOVEMENT_TYPE_FACE_RIGHT", movement_range_x=0, movement_range_y=0); _moved += 1
assert _moved == 2
open(_p, "w", encoding="utf-8").write(json.dumps(_j, indent=2) + "\n")

# 29. Route 104 north (Heston's playthrough 2026-12-02): Rich Boy WINSTON stands one tile south (21,26),
#     on the grass above the fence, and always faces north (no more spinning). Sight 4 reaches the water's
#     edge, so the whole strip of land is watched.
# 30. Route 104 north: Lass HALEY stands at the foot of the bridge (32,22), always facing west. Both tiles
#     that lead onto the bridge are in her sight (sight 5).
_p = "data/maps/Route104/map.json"
_j = json.load(open(_p, encoding="utf-8"))
_moved = 0
for _o in _j["object_events"]:
    if _o["script"] == "Route104_EventScript_Winston":
        _o.update(x=21, y=26, movement_type="MOVEMENT_TYPE_FACE_UP", movement_range_x=0, movement_range_y=0,
                  trainer_sight_or_berry_tree_id="4"); _moved += 1
    if _o["script"] == "Route104_EventScript_Haley":
        _o.update(x=32, y=22, movement_type="MOVEMENT_TYPE_FACE_LEFT", movement_range_x=0, movement_range_y=0,
                  trainer_sight_or_berry_tree_id="5"); _moved += 1
    # 31. Fisherman IVAN stands at the pond's north edge (32,8), always facing north (he used to face the
    #     water with no sight at all). Sight 2 is all the open ground in front of him.
    if _o["script"] == "Route104_EventScript_Ivan":
        _o.update(x=32, y=8, movement_type="MOVEMENT_TYPE_FACE_UP", movement_range_x=0, movement_range_y=0,
                  trainer_sight_or_berry_tree_id="2"); _moved += 1
assert _moved == 3
open(_p, "w", encoding="utf-8").write(json.dumps(_j, indent=2) + "\n")

# 32. Rustboro Gym (Heston's playthrough 2026-12-02): no gym trainer can be skipped any more.
#     JOSH stands at (5,12) looking west along the row every route north has to cross.
#     TOMMY stands at the east end of the long corridor (8,8) looking west down its whole length.
#     MARC looks east across the two-tile gap in front of the leader's floor.
_p = "data/maps/RustboroCity_Gym/map.json"
_j = json.load(open(_p, encoding="utf-8"))
_new = {"RustboroCity_Gym_EventScript_Josh": (5, 12, "4"), "RustboroCity_Gym_EventScript_Tommy": (8, 8, "7"),
        "RustboroCity_Gym_EventScript_Marc": (1, 6, "1")}
_moved = 0
for _o in _j["object_events"]:
    if _o["script"] in _new:
        _x, _y, _s = _new[_o["script"]]
        _o.update(x=_x, y=_y, movement_type="MOVEMENT_TYPE_FACE_LEFT" if _x > 1 else "MOVEMENT_TYPE_FACE_RIGHT",
                  movement_range_x=0, movement_range_y=0, trainer_sight_or_berry_tree_id=_s); _moved += 1
assert _moved == 3
open(_p, "w", encoding="utf-8").write(json.dumps(_j, indent=2) + "\n")

# 33. Route 116 (Heston's playthrough 2026-12-02): no dodging; the player picks the upper or the lower route.
#     Youngster JOEY guards the upper route: (9,4), always facing south, sight 3 = the whole 4-tile gap.
#     Bug Catcher JOSE guards the start of the lower route: (14,16), always facing south, sight 3.
#     Lady KAREN guards the lower route further on: (22,13), always facing south, sight 6 = the full width.
#     Youngster JOHNSON (36,13, facing south) and Hiker CLARK (36,17, facing north) face each other with
#     sight 3: the three tiles between them are seen by both, so walking through is a double battle.
#     Talking to one of them from the side is still a single battle.
_p = "data/maps/Route116/map.json"
_j = json.load(open(_p, encoding="utf-8"))
_new = {"Route116_EventScript_Joey": (9, 4, "3"), "Route116_EventScript_Jose": (14, 16, "3"),
        "Route116_EventScript_Karen": (22, 13, "6"), "Route116_EventScript_Johnson": (36, 13, "3"),
        "Route116_EventScript_Clark": (36, 17, "3")}
_moved = 0
for _o in _j["object_events"]:
    if _o["script"] in _new:
        _x, _y, _s = _new[_o["script"]]
        _o.update(x=_x, y=_y, movement_range_x=0, movement_range_y=0, trainer_sight_or_berry_tree_id=_s,
                  movement_type="MOVEMENT_TYPE_FACE_UP" if _o["script"].endswith("Clark") else "MOVEMENT_TYPE_FACE_DOWN")
        _moved += 1
    # The item ball Lady SARAH guards (34,7) holds Leftovers instead of a Potion (Heston's choice).
    if _o.get("trainer_sight_or_berry_tree_id") == "ITEM_POTION" and _o["script"] == "Common_EventScript_FindItem":
        _o["trainer_sight_or_berry_tree_id"] = "ITEM_LEFTOVERS"; _moved += 1
    # 34. Battle Girl DESTINEE really guards the Eviolite: she faces west and watches the one tile next to it.
    if _o["script"] == "Route116_EventScript_Janice":
        _o.update(movement_type="MOVEMENT_TYPE_FACE_LEFT", movement_range_x=0, movement_range_y=0,
                  trainer_sight_or_berry_tree_id="1"); _moved += 1
assert _moved == 7
#     The cut tree at (24,9) was the way around her from below. It becomes a solid tree, so the only way to
#     the Eviolite is north past School Kid JERRY (who watches column 28) and then past DESTINEE. The berry
#     patch behind the Eviolite opens up once it is picked up.
_n = len(_j["object_events"])
_j["object_events"] = [_o for _o in _j["object_events"]
                       if not (_o["graphics_id"] == "OBJ_EVENT_GFX_CUTTABLE_TREE" and (_o["x"], _o["y"]) == (24, 9))]
assert len(_j["object_events"]) == _n - 1
open(_p, "w", encoding="utf-8").write(json.dumps(_j, indent=2) + "\n")
_p = "data/layouts/Route116/map.bin"
_b = bytearray(open(_p, "rb").read())
assert _st.unpack_from("<H", _b, 2 * (24 + 9 * 100))[0] & 0x3ff == 0x001
_st.pack_into("<H", _b, 2 * (24 + 9 * 100), 0x0417)
open(_p, "wb").write(_b)

# 35. Route 106 beach north of Dewford (Heston's playthrough 2026-12-02).
#     Fisherman NED (65,14) always faces south with sight 5: that column runs from him to the bottom of the
#     map, and everyone arriving from Dewford has to cross it to go anywhere.
#     Fisherman ELLIOT moves 2 tiles south to (51,16), still facing east, sight 4: he watches every tile that
#     leads into the south-west corner of the beach.
_p = "data/maps/Route106/map.json"
_j = json.load(open(_p, encoding="utf-8"))
_moved = 0
for _o in _j["object_events"]:
    if _o["script"] == "Route106_EventScript_Ned":
        _o.update(movement_type="MOVEMENT_TYPE_FACE_DOWN", movement_range_x=0, movement_range_y=0,
                  trainer_sight_or_berry_tree_id="5"); _moved += 1
    if _o["script"] == "Route106_EventScript_Elliot":
        _o.update(x=51, y=16, movement_type="MOVEMENT_TYPE_FACE_RIGHT", movement_range_x=0, movement_range_y=0,
                  trainer_sight_or_berry_tree_id="4"); _moved += 1
assert _moved == 2
open(_p, "w", encoding="utf-8").write(json.dumps(_j, indent=2) + "\n")

# 36. Dewford Gym layout (Heston's playthrough 2026-12-03). Every trainer now stands on the one path to the
#     leader, so none can be skipped:
#     - Battle Girl LILITH -> (8,18) facing south, sight 4: sees down the dead-end corridor to (8,22) on the
#       main hall row, which everyone crosses right after the entrance.
#     - Two tiles blocked at (10,21) and (11,21): the window wall in columns 9-10 is moved one row down and a
#       statue stands at (11,21) (its top is drawn on (11,20), which stays walkable). The way north is now only
#       through (12,22)-(12,21)-(12,20). Battle Girl LAURA (12,25, facing north) gets sight 5 to cover it.
#     - Black Belt TAKAO -> (10,3) facing south, sight 2: sees (10,4) and (10,5) on the last hall before the leader.
#     - Statue block at (9,9) (top drawn on (9,8)); Battle Girl JOCELYN -> (15,6) facing west, sight 3: sees (12,6).
#     - Black Belt CRISTIAN is not moved; his sight goes 3 -> 5 so it reaches (12,8), the only way up now.
_p = "data/layouts/DewfordTown_Gym/map.bin"
_b = bytearray(open(_p, "rb").read())
def _dg(x, y, old, new):
    assert _st.unpack_from("<H", _b, 2 * (x + y * 18))[0] == old, (x, y)
    _st.pack_into("<H", _b, 2 * (x + y * 18), new)
_dg(9, 19, 0x061e, 0x060f); _dg(10, 19, 0x061d, 0x060c)     # old window top -> plain wall
_dg(9, 20, 0x0626, 0x061e); _dg(10, 20, 0x0625, 0x061d)     # window top, one row lower
_dg(9, 21, 0x020b, 0x0626); _dg(10, 21, 0x0202, 0x0625)     # window bottom (solid)
_dg(11, 20, 0x0209, 0x021f); _dg(11, 21, 0x0203, 0x0627)    # statue: top (walkable), base (solid)
_dg(9, 8, 0x0202, 0x121f); _dg(9, 9, 0x020a, 0x0627)        # statue: top (walkable), base (solid)
open(_p, "wb").write(_b)
_p = "data/maps/DewfordTown_Gym/map.json"
_j = json.load(open(_p, encoding="utf-8"))
_new = {"Lilith": dict(x=8, y=18, movement_type="MOVEMENT_TYPE_FACE_DOWN", trainer_sight_or_berry_tree_id="4"),
        "Laura": dict(trainer_sight_or_berry_tree_id="5"),
        "Takao": dict(x=10, y=3, movement_type="MOVEMENT_TYPE_FACE_DOWN", trainer_sight_or_berry_tree_id="2"),
        "Jocelyn": dict(x=15, y=6, movement_type="MOVEMENT_TYPE_FACE_LEFT", trainer_sight_or_berry_tree_id="3"),
        "Cristian": dict(trainer_sight_or_berry_tree_id="5")}
_moved = 0
for _o in _j["object_events"]:
    _k = _o["script"].replace("DewfordTown_Gym_EventScript_", "")
    if _k in _new:
        _o.update(movement_range_x=0, movement_range_y=0, **_new[_k]); _moved += 1
assert _moved == 5
open(_p, "w", encoding="utf-8").write(json.dumps(_j, indent=2) + "\n")

# 37. No gym trainer or evil-team grunt on the way to a leader or boss can be walked around
#     (Heston 2026-12-03). Each entry: map -> trainer script name -> (x, y, facing, sight). Every spot was
#     found by a path search that removes the trainer's sight tiles and checks the leader/boss can no longer be
#     reached (Mauville with both switch states, Fortree with the rotating gates simulated, Lavaridge across both
#     floors, hideouts across all rooms). Fortree's Darius is already forced where he stands.
#     Lavaridge trainers stay buried (they see 1 tile in all four directions) and get an ash mound under them.
#     Seafloor Room 3: TRACEY used to share sight tiles with a grunt, which made her fight a double battle
#     with only half her team; she now guards the door alone.
_NOSKIP = {'MauvilleCity_Gym': {'Vivian': (2, 17, 'RIGHT', 5),
                      'Kirk': (6, 15, 'LEFT', 6),
                      'Ben': (2, 9, 'RIGHT', 3),
                      'Angelo': (5, 8, 'LEFT', 1),
                      'Shawn': (6, 5, 'LEFT', 2)},
 'FortreeCity_Gym': {'Jared': (4, 14, 'DOWN', 4), 'Ashley': (7, 18, 'UP', 2), 'Humberto': (8, 21, 'DOWN', 1)},
 'LavaridgeTown_Gym_1F': {'Cole': (9, 13, None, 1),
                          'Gerald': (1, 13, None, 1),
                          'Axle': (8, 3, None, 1),
                          'Danielle': (11, 12, None, 1)},
 'LavaridgeTown_Gym_B1F': {'Jeff': (7, 16, None, 1),
                           'Eli': (6, 2, None, 1),
                           'Keegan': (11, 8, None, 1),
                           'Jace': (8, 8, None, 1)},
 'Route119_WeatherInstitute_1F': {'Grunt1': (18, 2, 'LEFT', 1), 'Grunt4': (10, 3, 'DOWN', 4)},
 'Route119_WeatherInstitute_2F': {'Grunt2': (15, 4, 'DOWN', 6),
                                  'Grunt3': (10, 10, 'UP', 4),
                                  'Grunt5': (19, 2, 'LEFT', 2)},
 'MagmaHideout_2F_1R': {'Grunt14': (8, 5, 'UP', 2), 'Grunt5': (12, 14, 'LEFT', 3), 'Grunt4': (18, 20, 'RIGHT', 3)},
 'AquaHideout_1F': {'Grunt1': (24, 2, 'LEFT', 2)},
 'AquaHideout_B1F': {'Grunt3': (6, 5, 'LEFT', 5), 'Grunt5': (22, 17, 'LEFT', 3)},
 'AquaHideout_B2F': {'Grunt4': (23, 11, 'UP', 5)},
 'SeafloorCavern_Room1': {'Grunt1': (7, 6, 'RIGHT', 3), 'Grunt2': (5, 13, 'LEFT', 1)},
 'SeafloorCavern_Room3': {'Shelly': (9, 2, 'LEFT', 1), 'Grunt5': (5, 5, 'RIGHT', 6)},
 'MossdeepCity_SpaceCenter_1F': {'Grunt3': (9, 9, 'UP', 6),
                                 'Grunt1': (9, 2, 'DOWN', 6),
                                 'Grunt4': (15, 3, 'LEFT', 5)}}
for _map, _trs in _NOSKIP.items():
    _p = "data/maps/%s/map.json" % _map
    _j = json.load(open(_p, encoding="utf-8"))
    _n = 0
    for _o in _j["object_events"]:
        for _k, (_x, _y, _d, _s) in _trs.items():
            if _o["script"].endswith("EventScript_" + _k):
                _o.update(x=_x, y=_y, movement_range_x=0, movement_range_y=0, trainer_sight_or_berry_tree_id=str(_s))
                if _d:
                    _o["movement_type"] = "MOVEMENT_TYPE_FACE_" + _d
                _n += 1
    assert _n == len(_trs), (_map, _n)
    open(_p, "w", encoding="utf-8").write(json.dumps(_j, indent=2) + "\n")
for _map, _w, _mound in (("LavaridgeTown_Gym_1F", 17, 0x213), ("LavaridgeTown_Gym_B1F", 17, 0x239)):
    _p = "data/layouts/%s/map.bin" % _map
    _b = bytearray(open(_p, "rb").read())
    for _x, _y, _d, _s in _NOSKIP[_map].values():
        _v = _st.unpack_from("<H", _b, 2 * (_x + _y * _w))[0]
        assert not (_v >> 10) & 3
        _st.pack_into("<H", _b, 2 * (_x + _y * _w), (_v & 0xf000) | _mound)
    open(_p, "wb").write(_b)

# 38. Optional grunts must guard an item (Heston 2026-12-04). Magma Hideout 3F_2R Grunt10 guarded nothing:
#     he now stands at (10,9) facing west with sight 4, so the PP Max at (5,9) can only be reached through
#     his sight. Seafloor Cavern Room 4 Grunts 3 and 4 guarded nothing: Grunt3 now always faces west
#     (sight 3) and a new item ball (Ability Capsule) sits at (3,10), in the pocket the two grunts close off.
_p = "data/maps/MagmaHideout_3F_2R/map.json"
_j = json.load(open(_p, encoding="utf-8"))
for _o in _j["object_events"]:
    if _o["script"].endswith("EventScript_Grunt10"):
        _o["x"], _o["y"] = 10, 9
        _o["movement_type"] = "MOVEMENT_TYPE_FACE_LEFT"
        _o["trainer_sight_or_berry_tree_id"] = "4"
json.dump(_j, open(_p, "w", encoding="utf-8"), indent=2); open(_p, "a").write("\n")
_p = "data/maps/SeafloorCavern_Room4/map.json"
_j = json.load(open(_p, encoding="utf-8"))
_el = 3
for _o in _j["object_events"]:
    if _o["script"].endswith("EventScript_Grunt3"):
        _o["movement_type"] = "MOVEMENT_TYPE_FACE_LEFT"
        _o["trainer_sight_or_berry_tree_id"] = "3"
        _el = _o["elevation"]
if not any(_o.get("flag") == "FLAG_UNUSED_0x025" for _o in _j["object_events"]):
    _j["object_events"].append({"graphics_id": "OBJ_EVENT_GFX_ITEM_BALL", "x": 3, "y": 10, "elevation": _el,
        "movement_type": "MOVEMENT_TYPE_LOOK_AROUND", "movement_range_x": 1, "movement_range_y": 1,
        "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "ITEM_ABILITY_CAPSULE",
        "script": "Common_EventScript_FindItem", "flag": "FLAG_UNUSED_0x025"})
json.dump(_j, open(_p, "w", encoding="utf-8"), indent=2); open(_p, "a").write("\n")

# 39. Petalburg Gym door prompts name the room's theme and nothing else (Heston 2026-12-04):
#     "This is the SPEED ROOM. Do you want to go through?" The player picks by the word alone.
_SIGNS = {"Speed": "SPEED", "Accuracy": "ACCURACY", "Confusion": "CONFUSION", "Defense": "DEFENSE",
          "Recovery": "RECOVERY", "Strength": "STRENGTH", "OHKO": "ONE-HIT"}
_p = "data/maps/PetalburgCity_Gym/scripts.inc"
_s = open(_p, encoding="utf-8").read()
for _k, _n in _SIGNS.items():
    _m = re.search(r"(PetalburgCity_Gym_Text_Enter%sRoom:\n)(?:\t\.string [^\n]*\n)+" % _k, _s)
    assert _m, _k
    _s = _s[:_m.start()] + _m.group(1) + (
        '\t.string "This is the %s ROOM.\\n"\n\t.string "Do you want to go through?$"\n' % _n) + _s[_m.end():]
open(_p, "w", encoding="utf-8").write(_s)

# 40. Rare Candy pickups are pointless next to the never-used-up Rare Candy, so each one becomes
#     something useful (Heston 2026-12-04, "Swap them"). Flags keep their old names.
_BALLS = {"GraniteCave_B2F": "ITEM_ADAMANT_MINT", "Route110": "ITEM_MODEST_MINT", "Route114": "ITEM_TIMID_MINT",
          "MagmaHideout_1F": "ITEM_CHOICE_BAND", "Route119": "ITEM_ABILITY_CAPSULE", "Route127": "ITEM_PP_MAX",
          "Route132": "ITEM_CAREFUL_MINT", "ShoalCave_LowTideInnerRoom": "ITEM_NEVER_MELT_ICE"}
_HIDDEN = {"PetalburgCity": ["ITEM_PP_UP"], "Route108": ["ITEM_MYSTIC_WATER"], "Route111": ["ITEM_JOLLY_MINT"],
           "Route120": ["ITEM_PP_UP", "ITEM_BOLD_MINT"], "MtPyre_Summit": ["ITEM_CALM_MINT"],
           "Route123": ["ITEM_IMPISH_MINT"], "SafariZone_Northeast": ["ITEM_ABILITY_PATCH"]}
for _map in sorted(set(_BALLS) | set(_HIDDEN)):
    _p = "data/maps/%s/map.json" % _map
    _j = json.load(open(_p, encoding="utf-8"))
    for _o in _j["object_events"]:
        if _o.get("trainer_sight_or_berry_tree_id") == "ITEM_RARE_CANDY" and _map in _BALLS:
            _o["trainer_sight_or_berry_tree_id"] = _BALLS[_map]
    _new = list(_HIDDEN.get(_map, []))
    for _b in _j.get("bg_events", []):
        if _b.get("item") == "ITEM_RARE_CANDY" and _new:
            _b["item"] = _new.pop(0)
    json.dump(_j, open(_p, "w", encoding="utf-8"), indent=2); open(_p, "a").write("\n")
for _p in ["data/maps/Route110_TrickHouseEnd/scripts.inc", "data/maps/Route110_TrickHouseEntrance/scripts.inc"]:
    _s = open(_p, encoding="utf-8").read()
    open(_p, "w", encoding="utf-8").write(_s.replace("giveitem ITEM_RARE_CANDY", "giveitem ITEM_PP_UP"))

# 41. Dewford Gym: Sailor BRENDEN stood in the east dead end and could be skipped (Heston 2026-12-04:
#     make him unskippable). He now stands at (10,15) facing east with sight 2, watching the one-tile
#     corridor every route north has to use.
_p = "data/maps/DewfordTown_Gym/map.json"
_j = json.load(open(_p, encoding="utf-8"))
for _o in _j["object_events"]:
    if _o["script"].endswith("EventScript_Brenden"):
        _o["x"], _o["y"] = 10, 15
        _o["movement_type"] = "MOVEMENT_TYPE_FACE_RIGHT"
        _o["trainer_sight_or_berry_tree_id"] = "2"
json.dump(_j, open(_p, "w", encoding="utf-8"), indent=2); open(_p, "a").write("\n")

# 42. Optional-trainer rewards (Heston 2026-12-04, "All the rewards are good"). Each listed trainer hands
#     over the item right after you beat them (once, as part of the battle script, so no flags are used).
_REWARDS = [
    ("Route104", "Darian", "ITEM_MYSTIC_WATER", 1), ("Route104", "Cindy", "ITEM_SILK_SCARF", 1),
    ("Route104", "Billy", "ITEM_ORAN_BERRY", 5),
    ("Route116", "Jerry", "ITEM_QUICK_CLAW", 1), ("Route116", "Dawson", "ITEM_ROCKY_HELMET", 1),
    ("Route110", "Jaclyn", "ITEM_CHOICE_SCARF", 1), ("Route103", "Rhett", "ITEM_SCOPE_LENS", 1),
    ("Route117", "Lydia", "ITEM_EXPERT_BELT", 1), ("Route117", "Isaac", "ITEM_LUCKY_EGG", 1),
    ("Route112", "Brice", "ITEM_HARD_STONE", 1), ("Route113", "Lung", "ITEM_WIDE_LENS", 1),
    ("Route114", "Kai", "ITEM_MUSCLE_BAND", 1), ("Route114", "Charlotte", "ITEM_WISE_GLASSES", 1),
    ("Route115", "Helene", "ITEM_CHOICE_BAND", 1), ("JaggedPass", "Julio", "ITEM_AIR_BALLOON", 3),
    ("Route111", "Dusty", "ITEM_SAFETY_GOGGLES", 1), ("Route111", "Becky", "ITEM_SMOOTH_ROCK", 1),
    ("Route111", "Celia", "ITEM_BIG_ROOT", 1),
    ("Route105", "Dominik", "ITEM_MYSTIC_WATER", 1), ("Route107", "Darrin", "ITEM_SEA_INCENSE", 1),
    ("Route108", "Jerome", "ITEM_WAVE_INCENSE", 1), ("AbandonedShip_Corridors_B1F", "Duncan", "ITEM_CHOICE_SPECS", 1),
    ("Route118", "Perry", "ITEM_SHARP_BEAK", 1), ("Route119", "Donald", "ITEM_SILVER_POWDER", 1),
    ("Route119", "Takashi", "ITEM_HEAVY_DUTY_BOOTS", 1), ("Route120", "Chip", "ITEM_WEAKNESS_POLICY", 1),
    ("MtPyre_6F", "Valerie", "ITEM_SPELL_TAG", 1), ("MtPyre_5F", "Atsushi", "ITEM_REAPER_CLOTH", 1),
    ("Route123", "Wendy", "ITEM_ASSAULT_VEST", 1), ("Route123", "Cameron", "ITEM_METRONOME", 1),
    ("Route124", "Roy", "ITEM_NEVER_MELT_ICE", 1), ("Route124", "Lila", "ITEM_NEVER_MELT_ICE", 1),
    ("Route125", "Stan", "ITEM_SHELL_BELL", 1), ("Route126", "Leonardo", "ITEM_LIFE_ORB", 1),
    ("Route127", "Koji", "ITEM_BLACK_BELT", 1),
    ("Route128", "Wayne", "ITEM_SITRUS_BERRY", 5), ("Route128", "Wayne", "ITEM_LUCKY_EGG", 1),
    ("Route132", "Jonathan", "ITEM_ABILITY_PATCH", 1), ("Route134", "Kelvin", "ITEM_PP_MAX", 1),
    ("MeteorFalls_1F_2R", "Nicolas", "ITEM_DRAGON_FANG", 1),
    # v1.0.9 (Heston 2026-12-09, "a couple more" ability items from optional trainers, spread through the game)
    ("Route110", "Abigail", "ITEM_ABILITY_CAPSULE", 1), ("Route111", "Branden", "ITEM_ABILITY_CAPSULE", 1),
    ("Route123", "Braxton", "ITEM_ABILITY_PATCH", 1),
]
for _map, _who, _item, _n in _REWARDS:
    _give = "\tgiveitem %s%s\n" % (_item, ", %d" % _n if _n > 1 else "")
    _p = "data/maps/%s/scripts.inc" % _map
    _s = open(_p, encoding="utf-8").read()
    _lab = "%s_EventScript_%s::\n" % (_map, _who)
    if _lab not in _s:                         # vanilla keeps a few trainers' scripts in a neighbouring map's file
        import glob as _glob
        _hit = [f for f in _glob.glob("data/maps/*/scripts.inc") if "_Frlg" not in f and "_EventScript_%s::\n" % _who in open(f, encoding="utf-8").read()]
        assert len(_hit) == 1, (_map, _who, _hit)
        _p = _hit[0]; _s = open(_p, encoding="utf-8").read()
        _lab = re.search(r"\w+_EventScript_%s::\n" % _who, _s).group(0)
        _map = _lab.split("_EventScript_")[0]
    _i = _s.index(_lab)
    _m = re.compile(r"\t(trainerbattle_single|trainerbattle_double) ([^\n]*)\n").search(_s, _i)
    assert _m and _m.start() - _i < 200, (_map, _who)
    _args = [a.strip() for a in _m.group(2).split(",")]
    _need = 3 if _m.group(1) == "trainerbattle_single" else 4
    if len(_args) > _need:                     # already has an after-battle script: give the item first
        _after = _args[_need] + "::\n"
        _k = _s.index(_after) + len(_after)
        _s = _s[:_k] + _give + _s[_k:]
    else:
        _new = "%s_EventScript_%sReward" % (_map, _who)
        _s = _s[:_m.end() - 1] + ", " + _new + _s[_m.end() - 1:]
        _s += "\n%s::\n%s\trelease\n\tend\n" % (_new, _give)
    open(_p, "w", encoding="utf-8").write(_s)
# Seashore House: a Shell Bell on top of the Soda Pop for beating all three.
_p = "data/maps/Route109_SeashoreHouse/scripts.inc"
_s = open(_p, encoding="utf-8").read()
assert "\tgiveitem ITEM_SODA_POP, 6\n" in _s
open(_p, "w", encoding="utf-8").write(_s.replace("\tgiveitem ITEM_SODA_POP, 6\n", "\tgiveitem ITEM_SODA_POP, 6\n\tgiveitem ITEM_SHELL_BELL\n", 1))
# Winstrate house: Focus Sash instead of the Macho Brace (useless with EVs off).
_p = "data/maps/Route111_WinstrateFamilysHouse/scripts.inc"
_s = open(_p, encoding="utf-8").read()
open(_p, "w", encoding="utf-8").write(_s.replace("giveitem ITEM_MACHO_BRACE", "giveitem ITEM_FOCUS_SASH").replace("MACHO BRACE", "FOCUS SASH"))

# 43. WYNN (Route 128 Fisherman slot) had sight 0, so players only met him by talking. Sight 4 now.
_p = "data/maps/Route128/map.json"
_j = json.load(open(_p, encoding="utf-8"))
for _o in _j["object_events"]:
    if _o["script"].endswith("EventScript_Wayne"):
        _o["trainer_sight_or_berry_tree_id"] = "4"
json.dump(_j, open(_p, "w", encoding="utf-8"), indent=2); open(_p, "a").write("\n")

# 44. Old Rod on Routes 105 and 108 was Lv 40-43; it now matches Route 107's Old Rod levels (12-14, 13-15).
_p = "src/data/wild_encounters.json"
_j = json.load(open(_p, encoding="utf-8"))
_enc = {e.get("map"): e for e in _j["wild_encounter_groups"][0]["encounters"] if "fishing_mons" in e}
_src = _enc["MAP_ROUTE107"]["fishing_mons"]["mons"]
for _mp in ("MAP_ROUTE105", "MAP_ROUTE108"):
    for _k in (0, 1):
        _enc[_mp]["fishing_mons"]["mons"][_k]["min_level"] = _src[_k]["min_level"]
        _enc[_mp]["fishing_mons"]["mons"][_k]["max_level"] = _src[_k]["max_level"]
json.dump(_j, open(_p, "w", encoding="utf-8"), indent=2); open(_p, "a").write("\n")

# 45. Player quality-of-life settings (Heston 2026-12-04 picked these): reusable TMs, IVs shown as numbers on
#     the summary screen (press A on the stats page), item descriptions on pickup, battle text twice as fast,
#     TM and pre-evolution moves at the move relearner. Item descriptions use ALWAYS, because the
#     first-time-only mode changes the save layout and would break existing saves.
def _define(path, name, value):
    _t = open(path, encoding="utf-8").read()
    _t2, _k = re.subn(r"(#define %s\s+)\S+" % name, lambda m: m.group(1) + value, _t, count=1)
    assert _k == 1, name
    open(path, "w", encoding="utf-8").write(_t2)
_define("include/config/item.h", "I_REUSABLE_TMS", "TRUE")
_define("include/config/summary_screen.h", "P_SUMMARY_SCREEN_IV_EV_INFO", "TRUE")
_define("include/config/summary_screen.h", "P_SUMMARY_SCREEN_IV_ONLY", "TRUE")
_define("include/config/summary_screen.h", "P_SUMMARY_SCREEN_IV_EV_VALUES", "TRUE")
_define("include/config/summary_screen.h", "P_PRE_EVO_MOVES", "TRUE")
_define("include/config/summary_screen.h", "P_TM_MOVES_RELEARNER", "TRUE")
_define("include/config/overworld.h", "OW_SHOW_ITEM_DESCRIPTIONS", "OW_ITEM_DESCRIPTIONS_ALWAYS")
_define("include/config/battle.h", "B_WAIT_TIME_MULTIPLIER", "8")

# 46. Double prize money from every trainer (Heston 2026-12-04: players are asked to buy Mega Stones,
#     evolution stones and Bottle Caps). Applied where the reward is computed, so Amulet Coin stacks on top.
_p = "src/battle_script_commands.c"
_s = open(_p, encoding="utf-8").read()
if "DOUBLE_PRIZE_MONEY" not in _s:
    _k = _s.index("    return moneyReward;\n")
    _s = _s[:_k] + "    moneyReward *= 2; // DOUBLE_PRIZE_MONEY (balance-fixes #46)\n" + _s[_k:]
    open(_p, "w", encoding="utf-8").write(_s)

# 47. Bottle Caps (Heston 2026-12-04): sold for 5,000 wherever evolution stones are sold (from badge 2), and
#     the Pokemon Center GUIDE takes one to max all six IVs of a party Pokemon (HYPER TRAINING).
BOTTLE_CAP_PRICE = 5000
_p = "src/data/items.h"
_s = open(_p, encoding="utf-8").read()
_m = re.search(r"\[ITEM_BOTTLE_CAP\] =\s*\{.*?\.price = ([^\n]*),\n", _s, re.S)
assert _m
_s = _s[:_m.start(1)] + str(BOTTLE_CAP_PRICE) + _s[_m.end(1):]
open(_p, "w", encoding="utf-8").write(_s)
for _p, _only in SHOPS:
    _s = open(_p, encoding="utf-8").read()
    if "ITEM_BOTTLE_CAP" in _s:
        continue
    _s, _k = re.subn(r"(_Badge\d+:\n(?:\t\.2byte \w+\n)+)(\tpokemartlistend)", r"\1\t.2byte ITEM_BOTTLE_CAP\n\2", _s)
    assert _k, _p
    open(_p, "w", encoding="utf-8").write(_s)
_p = "data/scripts/pc_guide.inc"
_s = open(_p, encoding="utf-8").read()
if "PcGuide_EventScript_Hyper" not in _s:
    _a = "\tdynmultipush PcGuide_Text_OptForget, 4\n"
    _b = "\tcase 4, PcGuide_EventScript_Forget\n"
    assert _a in _s and _b in _s
    _s = _s.replace(_a, _a + "\tdynmultipush PcGuide_Text_OptHyper, 10\n", 1)
    _s = _s.replace(_b, _b + "\tcase 10, PcGuide_EventScript_Hyper\n", 1)
    _s += """
PcGuide_EventScript_Hyper::
	msgbox PcGuide_Text_HyperIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PcGuide_EventScript_Again
	checkitem ITEM_BOTTLE_CAP
	goto_if_eq VAR_RESULT, FALSE, PcGuide_EventScript_HyperNoCap
	msgbox PcGuide_Text_HyperWhich, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, PcGuide_EventScript_Again
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, PcGuide_EventScript_HyperEgg
	canhypertrain 0, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	canhypertrain 1, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	canhypertrain 2, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	canhypertrain 3, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	canhypertrain 4, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	canhypertrain 5, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	msgbox PcGuide_Text_HyperAlreadyPerfect, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_HyperDo::
	hypertrain 0, VAR_0x8004
	hypertrain 1, VAR_0x8004
	hypertrain 2, VAR_0x8004
	hypertrain 3, VAR_0x8004
	hypertrain 4, VAR_0x8004
	hypertrain 5, VAR_0x8004
	removeitem ITEM_BOTTLE_CAP
	playfanfare MUS_LEVEL_UP
	waitfanfare
	msgbox PcGuide_Text_HyperDone, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_HyperNoCap::
	msgbox PcGuide_Text_HyperNoCap, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_HyperEgg::
	msgbox PcGuide_Text_HyperEgg, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_Text_OptHyper:
	.string "HYPER TRAINING$"

PcGuide_Text_HyperIntro:
	.string "GUIDE: Bring me a BOTTLE CAP and I'll\\n"
	.string "bring out a POKéMON's full potential.\\p"
	.string "All six stats, one cap. POKé MARTS\\n"
	.string "sell them once you have two BADGES.\\p"
	.string "Want me to?$"

PcGuide_Text_HyperWhich:
	.string "Which POKéMON should I train?$"

PcGuide_Text_HyperNoCap:
	.string "GUIDE: You don't have a BOTTLE CAP.\\n"
	.string "Come back when you do.$"

PcGuide_Text_HyperEgg:
	.string "GUIDE: I can't train an EGG.$"

PcGuide_Text_HyperAlreadyPerfect:
	.string "GUIDE: That one is already at its\\n"
	.string "full potential. Keep your cap.$"

PcGuide_Text_HyperDone:
	.string "GUIDE: Done! Every stat is at its\\n"
	.string "peak now.$"
"""
    open(_p, "w", encoding="utf-8").write(_s)

# 48. Route 106: Fisherman ELLIOT is forced on the way into Granite Cave (Heston 2026-12-04). He faced
#     east from (51,16), so walking in along the lower row missed him. He now stands at (49,17) facing
#     west with sight 1, watching (48,17), the only tile in front of the cave door.
_p = "data/maps/Route106/map.json"
_j = json.load(open(_p, encoding="utf-8"))
for _o in _j["object_events"]:
    if _o["script"].endswith("EventScript_Elliot"):
        _o["x"], _o["y"] = 49, 17
        _o["movement_type"] = "MOVEMENT_TYPE_FACE_LEFT"
        _o["trainer_sight_or_berry_tree_id"] = "1"
json.dump(_j, open(_p, "w", encoding="utf-8"), indent=2); open(_p, "a").write("\n")

# 49. Route 116: the nook behind the cut tree at (28,11) gets a visible NUGGET at (25,9)
#     (Heston 2026-12-04). Uses FLAG_UNUSED_0x026.
_p = "data/maps/Route116/map.json"
_j = json.load(open(_p, encoding="utf-8"))
if not any(_o.get("flag") == "FLAG_UNUSED_0x026" for _o in _j["object_events"]):
    _j["object_events"].append({"graphics_id": "OBJ_EVENT_GFX_ITEM_BALL", "x": 25, "y": 9, "elevation": 3,
        "movement_type": "MOVEMENT_TYPE_LOOK_AROUND", "movement_range_x": 1, "movement_range_y": 1,
        "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "ITEM_NUGGET",
        "script": "Common_EventScript_FindItem", "flag": "FLAG_UNUSED_0x026"})
json.dump(_j, open(_p, "w", encoding="utf-8"), indent=2); open(_p, "a").write("\n")

# ---- Final sweep before 1.0 (2026-12-05) ----
def swap_text2(path, label, lines):
    """Like swap_text, but also takes labels that end in '::'."""
    s = read(path)
    m = re.search(r"(%s::?\n)(?:\t\.string [^\n]*\n)+" % label, s)
    assert m, label
    s = s.replace(m.group(0), m.group(1) + "".join('\t.string "%s"\n' % l for l in lines))
    write(path, s)
_MC = "data/text/match_call.inc"

# 50. The phone call on Space Center 2F about the green POKeMON over PACIFIDLOG still came from a friendly
#     "MAY:" / "BRENDAN:". It is now a whisper from ??? (wording by Claude, Heston may reword).
for _l in ("MatchCall_Text_MayRayquazaCall", "MatchCall_Text_BrendanRayquazaCall"):
    swap_text2(_MC, _l, [
        "… … … … … …\\n", "… … … … … Beep!\\p",
        "…PACIFIDLOG…\\p",
        "…Something green crossed the sky\\n", "above the sea.\\p",
        "…Higher than anything I have ever\\n", "reached for.\\p",
        "…Remember it. You will need it.\\p",
        "… … … … … …\\n", "… … … … … Click!$"])

# 51. Mr. Stone's phone calls still sent the letter to STEVEN. It goes to SALMAN.
_s = read(_MC)
for _a, _b in (("to STEVEN in DEWFORD.", "to SALMAN in DEWFORD."), ("Ah, so you've met STEVEN!", "Ah, so you've met SALMAN!")):
    assert _a in _s, _a
    _s = _s.replace(_a, _b)
# 52. Trainer's School kids on the phone called SALMAN "her".
for _a, _b in (("But I don't dislike her or anything.", "But I don't dislike him or anything."),
               ("SALMAN let me battle with her\\n", "SALMAN let me battle with him\\n"),
               ("would even let me challenge her!", "would even let me challenge him!"),
               ("more I admire her!", "more I admire him!")):
    assert _a in _s, _a
    _s = _s.replace(_a, _b)
write(_MC, _s)

# 53. Champion HESTON was named before the League in three places. MEGGIE's phone call is rewritten in her
#     voice (wording by Claude); the two SOOTOPOLIS townspeople now say "the CHAMPION".
swap_text2(_MC, "MatchCall_Text_Juan_Preparing", [
    "MEGGIE: Oh, {PLAYER}. Hey.\\p",
    "That battle took me back a ways.\\p",
    "To when the three of us used to\\n", "train until dark.\\p",
    "Go on to the LEAGUE.\\n", "I'm rooting for you from here.$"])
swap_text2("data/maps/SootopolisCity_House3/scripts.inc", "SootopolisCity_House3_Text_JuanHasManyFansDoYou", [
    "You're a POKéMON TRAINER, aren't you?\\p",
    "SOOTOPOLIS's MEGGIE has many fans.\\n", "Even more than the CHAMPION!\\p",
    "Do you have any?$"])
swap_text2("data/maps/SootopolisCity_PokemonCenter_1F/scripts.inc", "SootopolisCity_PokemonCenter_1F_Text_WallaceToughestInHoenn", [
    "The CHAMPION is rumored to be the\\n", "toughest TRAINER in all of HOENN.\\p",
    "Nobody around here even knows the\\n", "CHAMPION's name.\\p",
    "And the ELITE FOUR stand between you\\n", "and finding out.\\p",
    "How strong could they be?$"])

# 54. Rustboro Gym: a gym trainer called SALMAN "her".
swap_text2("data/maps/RustboroCity_Gym/scripts.inc", "RustboroCity_Gym_Text_MarcPostBattle", [
    "I have to hand it to our LEADER.\\p",
    "It took smarts and sense for him to\\n", "pick the ROCK type so early on.$"])

# 55. Space Center tag battle: the partner was still announced as "STEVEN". He is KIP.
_p = "src/data/battle_partners.party"
_s = read(_p)
assert "=== PARTNER_STEVEN ===\nName: STEVEN\n" in _s
write(_p, _s.replace("=== PARTNER_STEVEN ===\nName: STEVEN\n", "=== PARTNER_STEVEN ===\nName: KIP\n"))

# 56. Lilycove Trainer Fan Club gossip still used the old names.
_p = "src/field_specials.c"
_s = read(_p)
for _v, _a, _b in (("Wallace", "WALLACE", "KIP"), ("Steven", "STEVEN", "SALMAN"), ("Brawly", "BRAWLY", "BRIAN"),
                   ("Winona", "WINONA", "RAIIE"), ("Phoebe", "PHOEBE", "ARIZ"), ("Glacia", "GLACIA", "TATE")):
    _x = 'static const u8 sText_%s[] = _("%s");' % (_v, _a)
    assert _x in _s, _x
    _s = _s.replace(_x, 'static const u8 sText_%s[] = _("%s");' % (_v, _b))
write(_p, _s)
# (57: Seafloor Cavern grunt's Crawdaunt lost Guillotine, a one-hit KO move, for Swords Dance; changed in
#  grunts-draft.json and grunt-sets-draft.py.)

# 58. Champion HESTON carries 2 Full Restores instead of 4 (Heston 2026-12-06, v1.0.7). His Dialga holds an
#     Adamant Orb instead of Choice Specs (leader-sets-draft.py).
_p = "src/data/trainers.party"
_s = read(_p)
_a = "=== TRAINER_WALLACE ===\nName: HESTON\nClass: Champion\nPic: Champion Wallace\nGender: Male\nMusic: Male\nItems: Full Restore / Full Restore / Full Restore / Full Restore\n"
assert _a in _s, "Champion items block not found"
write(_p, _s.replace(_a, _a.replace("Full Restore / Full Restore / Full Restore / Full Restore", "Full Restore / Full Restore")))


# 59. Mauville road blocks (Heston 2026-12-06, v1.0.8): Routes 117 and 111 belong to the Natalyn split, but
#     both were open before GANDHAR. His riding club and his POKeMON now close both roads until his badge.
#     West exit (4 tiles wide): four objects stand on (1,7)-(1,10). North exit (7 tiles wide): three objects
#     on row 1 plus a trigger on every tile of row 2 that walks the player back. Everything is hidden by
#     FLAG_BADGE03_GET; the triggers switch off through VAR_UNUSED_0x409D, set the first time one is stepped
#     on with the badge (so saves that already have the badge are fine).
import json as _json
_p = "data/maps/MauvilleCity/map.json"
_m = _json.loads(read(_p))
assert not any("RoadBlock" in o.get("script", "") for o in _m["object_events"]), "road blocks already added"
def _blk(gfx, x, y, face, script):
    return {"graphics_id": gfx, "x": x, "y": y, "elevation": 3, "movement_type": "MOVEMENT_TYPE_FACE_" + face,
            "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE",
            "trainer_sight_or_berry_tree_id": "0", "script": script, "flag": "FLAG_BADGE03_GET"}
_E, _V, _R = "OBJ_EVENT_GFX_SPECIES(ELECTRODE)", "OBJ_EVENT_GFX_SPECIES(VOLTORB)", "OBJ_EVENT_GFX_CYCLING_TRIATHLETE_M"
_m["object_events"] += [
    _blk(_E, 1, 7, "RIGHT", "MauvilleCity_EventScript_RoadBlockElectrode"),
    _blk(_R, 1, 8, "RIGHT", "MauvilleCity_EventScript_RoadBlockRiderWest"),
    _blk(_V, 1, 9, "RIGHT", "MauvilleCity_EventScript_RoadBlockVoltorb"),
    _blk(_E, 1, 10, "RIGHT", "MauvilleCity_EventScript_RoadBlockElectrode"),
    _blk(_V, 14, 1, "DOWN", "MauvilleCity_EventScript_RoadBlockVoltorb"),
    _blk(_R, 16, 1, "DOWN", "MauvilleCity_EventScript_RoadBlockRiderNorth"),
    _blk(_E, 18, 1, "DOWN", "MauvilleCity_EventScript_RoadBlockElectrode")]
_m["coord_events"] = (_m.get("coord_events") or []) + [
    {"type": "trigger", "x": _x, "y": 2, "elevation": 3, "var": "VAR_UNUSED_0x409D", "var_value": "0",
     "script": "MauvilleCity_EventScript_RoadBlockNorthStop"} for _x in range(13, 20)]
write(_p, _json.dumps(_m, indent=2, ensure_ascii=False) + "\n")
_p = "data/maps/MauvilleCity/scripts.inc"
write(_p, read(_p) + """
MauvilleCity_EventScript_RoadBlockRiderWest::
	msgbox MauvilleCity_Text_Route117Closed, MSGBOX_NPC
	end

MauvilleCity_EventScript_RoadBlockRiderNorth::
	msgbox MauvilleCity_Text_Route111Closed, MSGBOX_NPC
	end

MauvilleCity_EventScript_RoadBlockElectrode::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ELECTRODE, CRY_MODE_NORMAL
	msgbox MauvilleCity_Text_RoadBlockElectrode, MSGBOX_DEFAULT
	waitmoncry
	release
	end

MauvilleCity_EventScript_RoadBlockVoltorb::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_VOLTORB, CRY_MODE_NORMAL
	msgbox MauvilleCity_Text_RoadBlockVoltorb, MSGBOX_DEFAULT
	waitmoncry
	release
	end

MauvilleCity_EventScript_RoadBlockNorthStop::
	lockall
	goto_if_set FLAG_BADGE03_GET, MauvilleCity_EventScript_RoadBlockOpen
	msgbox MauvilleCity_Text_Route111Closed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, MauvilleCity_Movement_RoadBlockStepBack
	waitmovement 0
	releaseall
	end

MauvilleCity_EventScript_RoadBlockOpen::
	setvar VAR_UNUSED_0x409D, 1
	releaseall
	end

MauvilleCity_Movement_RoadBlockStepBack:
	walk_down
	step_end

MauvilleCity_Text_Route117Closed:
	.string "RIDER: Whoa, hold it!\\p"
	.string "GANDHAR's riding club has ROUTE 117\\n"
	.string "closed for a race today.\\p"
	.string "Boss's rule: nobody gets through\\n"
	.string "until they've beaten him at the GYM.\\p"
	.string "…What? He likes an audience.$"

MauvilleCity_Text_Route111Closed:
	.string "RIDER: Sorry, ROUTE 111 is closed.\\p"
	.string "GANDHAR's crew is tuning bikes all\\n"
	.string "over the road up there.\\p"
	.string "Beat the boss at the GYM and we'll\\n"
	.string "clear out. He'd love the battle.$"

MauvilleCity_Text_RoadBlockElectrode:
	.string "ELECTRODE: Bzzzt!\\p"
	.string "It's one of GANDHAR's POKéMON.\\n"
	.string "It won't budge an inch.$"

MauvilleCity_Text_RoadBlockVoltorb:
	.string "VOLTORB: Bzzt…\\p"
	.string "It's guarding the road for GANDHAR.\\n"
	.string "Better not poke it.$"
""")

# 60. Route 118 (Heston 2026-12-06, v1.0.8): LINH stood on the Mauville bank, which is open before GANDHAR,
#     with a Lv 48-50 team. She now stands across the water near her husband PAOLO, at (57,3) facing east
#     (sight 2), closing the three-tile lane up to Route 119. Her sight never overlaps PAOLO's.
#     The Mauville bank is Gandhar split now: DEANDRE, WADE and BRETT are Lv 27-29 (drafts).
_p = "data/maps/Route118/map.json"
_m = _json.loads(read(_p))
_o = [o for o in _m["object_events"] if o["script"] == "Route118_EventScript_Rose"]
assert len(_o) == 1 and (_o[0]["x"], _o[0]["y"]) == (7, 12), "LINH is not where expected"
_o[0].update({"x": 57, "y": 3, "movement_type": "MOVEMENT_TYPE_FACE_RIGHT", "trainer_sight_or_berry_tree_id": "2"})
write(_p, _json.dumps(_m, indent=2, ensure_ascii=False) + "\n")


# 61. Rustboro road block (Heston 2026-12-06, v1.0.8, his pick on a card): Route 116 (Lv 19-23 trainers) was
#     open before SALMAN (cap 18). A hiker and two of SALMAN's ARCHEN stand at the east exit on (38,8)-(38,12)
#     and a trigger on every tile of (37,8)-(37,12) walks the player back, until the Stone Badge.
#     Hidden by FLAG_BADGE01_GET; triggers switch off through VAR_UNUSED_0x40A1 (save-safe, like #59).
_p = "data/maps/RustboroCity/map.json"
_m = _json.loads(read(_p))
assert not any("RoadBlock" in o.get("script", "") for o in _m["object_events"]), "Rustboro road block already added"
for _g, _y, _sc in (("OBJ_EVENT_GFX_SPECIES(ARCHEN)", 8, "RustboroCity_EventScript_RoadBlockArchen"),
                    ("OBJ_EVENT_GFX_HIKER", 10, "RustboroCity_EventScript_RoadBlockHiker"),
                    ("OBJ_EVENT_GFX_SPECIES(ARCHEN)", 12, "RustboroCity_EventScript_RoadBlockArchen")):
    _o = _blk(_g, 38, _y, "LEFT", _sc); _o["flag"] = "FLAG_BADGE01_GET"
    _m["object_events"].append(_o)
_m["coord_events"] = (_m.get("coord_events") or []) + [
    {"type": "trigger", "x": 37, "y": _y, "elevation": 3, "var": "VAR_UNUSED_0x40A1", "var_value": "0",
     "script": "RustboroCity_EventScript_RoadBlockStop"} for _y in range(8, 13)]
write(_p, _json.dumps(_m, indent=2, ensure_ascii=False) + "\n")
_p = "data/maps/RustboroCity/scripts.inc"
write(_p, read(_p) + """
RustboroCity_EventScript_RoadBlockHiker::
	msgbox RustboroCity_Text_Route116Closed, MSGBOX_NPC
	end

RustboroCity_EventScript_RoadBlockArchen::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ARCHEN, CRY_MODE_NORMAL
	msgbox RustboroCity_Text_RoadBlockArchen, MSGBOX_DEFAULT
	waitmoncry
	release
	end

RustboroCity_EventScript_RoadBlockStop::
	lockall
	goto_if_set FLAG_BADGE01_GET, RustboroCity_EventScript_RoadBlockOpen
	msgbox RustboroCity_Text_Route116Closed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, RustboroCity_Movement_RoadBlockStepBack
	waitmovement 0
	releaseall
	end

RustboroCity_EventScript_RoadBlockOpen::
	setvar VAR_UNUSED_0x40A1, 1
	releaseall
	end

RustboroCity_Movement_RoadBlockStepBack:
	walk_left
	step_end

RustboroCity_Text_Route116Closed:
	.string "HIKER: Hold on a second!\\p"
	.string "SALMAN is surveying the rocks along\\n"
	.string "ROUTE 116 and wants the road clear.\\p"
	.string "He said to send new TRAINERS to his\\n"
	.string "GYM first.\\p"
	.string "Earn the STONE BADGE and the road\\n"
	.string "is all yours.$"

RustboroCity_Text_RoadBlockArchen:
	.string "ARCHEN: Kraaa!\\p"
	.string "It's one of SALMAN's ARCHEN.\\n"
	.string "It's watching the road like a hawk.$"
""")


# 62. Natalyn's level cap is 42, not 38 (Heston 2026-12-06, v1.0.8; set in #1 and #13). Her split now ramps:
#     early routes 34-36, Routes 113/114/115 36-38, Mt. Chimney / Jagged Pass / her gym 37-40 (drafts).
#     Wild grass follows: +2 on Routes 113/114, Fallarbor and Meteor Falls (entrance), +4 on Jagged Pass and
#     Lavaridge. Route 117 and Verdanturf are closed until GANDHAR's badge now (#59), so their grass rises
#     from Gandhar-split levels (20-25) to 26-31.
_p = "src/data/wild_encounters.json"
_w = _json.loads(read(_p))
_UP = {"MAP_ROUTE113": 2, "MAP_ROUTE114": 2, "MAP_FALLARBOR_TOWN": 2, "MAP_METEOR_FALLS_1F_1R": 2,
       "MAP_JAGGED_PASS": 4, "MAP_LAVARIDGE_TOWN": 4, "MAP_ROUTE117": 6, "MAP_VERDANTURF_TOWN": 6}
_n = 0
for _e in _w["wild_encounter_groups"][0]["encounters"]:
    _d = _UP.get(_e.get("map"))
    if not _d:
        continue
    for _k in ("land_mons", "rock_smash_mons"):
        for _mon in (_e.get(_k) or {}).get("mons", []):
            _mon["min_level"] += _d; _mon["max_level"] += _d
        _n += _k in _e
assert _n >= len(_UP), "wild tables for the Natalyn split not found"
write(_p, _json.dumps(_w, indent=2) + "\n")

# 63. Cap stretch (Heston 2026-12-06, v1.0.8): caps are 18/26/34/42/50/56/70/78/100 (set in #1 and #13).
#     Trainer levels are lifted in team_drafts.py (STRETCH + split-stages.json). Wild Pokemon follow so the
#     grass keeps pace: every Hoenn slot whose top level is 40-57 gets +3, 58 and up gets +4.
_w = _json.loads(read(_p))
_n = 0
for _e in _w["wild_encounter_groups"][0]["encounters"]:
    if _e["base_label"].endswith(("_FireRed", "_LeafGreen")):
        continue
    for _k, _v in _e.items():
        if not (isinstance(_v, dict) and "mons" in _v):
            continue
        for _mon in _v["mons"]:
            _d = 4 if _mon["max_level"] >= 58 else 3 if _mon["max_level"] >= 40 else 0
            _mon["min_level"] += _d; _mon["max_level"] += _d; _n += bool(_d)
assert _n > 500, "cap stretch: wild tables not found"
write(_p, _json.dumps(_w, indent=2) + "\n")

# 64. Trainers lean toward super effective moves (Heston 2026-12-06, v1.0.8). The AI stays mostly random
#     (no damage calcs added): for every trainer, each damaging move that is super effective on the target
#     gets +1 score 60% of the time, so a trainer with one such move picks it about 7 turns in 10 and still
#     throws in status and setup moves. Edit SUPER_EFFECTIVE_LEAN to make it stronger or weaker (0 = off).
SUPER_EFFECTIVE_LEAN = 60
_p = "src/battle_ai_main.c"
_s = read(_p)
if "AI_FamilySuperEffectiveLean" not in _s:
    _old = "    [0] = AI_CheckBadMove,"
    assert _s.count(_old) == 1, "AI table entry for Check Bad Move not found"
    _s = _s.replace(_old, "    [0] = AI_FamilySuperEffectiveLean,")
    _proto = "static s32 AI_CheckBadMove(enum BattlerId battlerAtk, enum BattlerId battlerDef, enum Move move, s32 score);\n"
    assert _s.count(_proto) == 1
    _s = _s.replace(_proto, _proto + "static s32 AI_FamilySuperEffectiveLean(enum BattlerId battlerAtk, enum BattlerId battlerDef, enum Move move, s32 score);\n")
    _s += """
// Family Emerald: Check Bad Move, plus a mild lean toward super effective attacks (balance-fixes.py #64).
static s32 AI_FamilySuperEffectiveLean(enum BattlerId battlerAtk, enum BattlerId battlerDef, enum Move move, s32 score)
{
    s32 newScore = AI_CheckBadMove(battlerAtk, battlerDef, move, score);

    if (newScore >= score
     && (gBattleTypeFlags & BATTLE_TYPE_TRAINER)
     && !IsTargetingPartner(battlerAtk, battlerDef)
     && !IsBattleMoveStatus(move)
     && GetMovePower(move) > 1
     && gAiLogicData->effectiveness[battlerAtk][battlerDef][gAiThinkingStruct->movesetIndex] >= UQ_4_12(2.0)
     && (Random() % 100) < %d)
        newScore += 1;
    return newScore;
}
""".replace("%d", str(SUPER_EFFECTIVE_LEAN))
    write(_p, _s)

print("Balance fixes applied: caps 18/26/34/42/50/56/70/78/100, 99 berries per tree, JODY crash fixed.")
