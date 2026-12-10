# Sky Pillar: TEAM MAGMA's last stand (Heston 2026-12-05, v1.0.2).
# - Space Center: QUOC no longer has his pride moment; he loses to you and KIP and runs. KIP calls in everyone.
# - Seafloor: QUOC no longer waits in SOOTOPOLIS during the crisis (he's at Sky Pillar); he reappears there
#   after Rayquaza, with his existing post-crisis lines.
# - Sky Pillar cave, outside and 1F-5F: MAGMA grunts everywhere, friends fighting them (WINSTRATES in the cave;
#   DESTINEE, PAOLO, LINH, AUDREY outside; SALMAN, BRIAN 1F; GANDHAR, NATALYN 2F; MAX, RAIIE, MEGGIE 3F;
#   MYKO & TIFF 5F). LINH and MYKO & TIFF heal you. Every friend faces a grunt, and each grunt has its own line. 8 grunt fights, each guarding a choke tile so none can be dodged.
# - Top: ARIZ holds off TOMAS (cutscene, Heston's pick), QUOC blocks the path to RAYQUAZA. Final 6-Pokemon fight
#   (Lv 69-70 like Shana's), then his laugh / pride moment, he steps aside, original Rayquaza scene plays.
# - Everyone shows only while VAR_SOOTOPOLIS_CITY_STATE is 3 or 4 (FLAG_UNUSED_0x038 = hidden), so the
#   post-game cracked floors and Mach Bike routes are untouched. All objects stand on tiles that are plain
#   floor in both the story and post-game layouts.
# - Trainer ids: QUOC + 7 grunts = new ids 855-862 (inside MAX_TRAINERS_COUNT 864, save-safe); 1 grunt reuses
#   the never-placed TRAINER_GRUNT_UNUSED. Other ids: FLAG_UNUSED_0x038, VAR_UNUSED_0x40FC (top scene done).
# Run from the pokeemerald-expansion folder after story-expansion.py.
import json, re, struct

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
def text(label, boxes):
    return label + ":\n" + "".join('\t.string "%s"\n' % l for l in wrap(boxes)) + "\n"
def rd(p): return open(p, encoding="utf-8").read()
def wr(p, s): open(p, "w", encoding="utf-8").write(s)
def swap(path, label, boxes):
    s = rd(path)
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    wr(path, pat.sub(lambda m: text(label, boxes).rstrip("\n") + "\n", s))
def sub_once(path, old, new):
    s = rd(path); assert s.count(old) == 1, path + ": " + old[:60]; wr(path, s.replace(old, new))

# ======================================================================= trainers
# v1.0.8 cap stretch: Meggie's cap is 78 and Sky Pillar is the last stop before her gym, so every level below is +5
# (grunts 73-74, QUOC 74-75).
def mon(sp, lv, item, ab, moves): return (sp, lv + 5, item, ab, moves)
QUOC = ("TRAINER_QUOC_SKY_PILLAR", "QUOC", "Magma Leader", "Magma Leader Maxie", "Male", "Magma",
        "Basic Trainer / Ace Pokemon", [
    mon("Landorus-Therian", 69, "Yache Berry", "Intimidate", ["Earthquake", "Stone Edge", "U-turn", "Stealth Rock"]),
    mon("Roaring Moon", 69, "Booster Energy", "Protosynthesis", ["Dragon Dance", "Knock Off", "Acrobatics", "Earthquake"]),
    mon("Moltres-Galar", 69, "Black Glasses", "Berserk", ["Fiery Wrath", "Hurricane", "Nasty Plot", "Agility"]),
    mon("Hydreigon", 69, "Expert Belt", "Levitate", ["Draco Meteor", "Dark Pulse", "Flamethrower", "Earth Power"]),
    mon("Heatran", 70, "Air Balloon", "Flash Fire", ["Flamethrower", "Earth Power", "Flash Cannon", "Taunt"]),
    mon("Tyranitar", 70, "Tyranitarite", "Sand Stream", ["Stone Edge", "Crunch", "Earthquake", "Dragon Dance"])])

# grunt fights: (id, gender, map, (x,y), facing, sight, intro, defeat, post, party)
FIGHTS = [
 ("TRAINER_GRUNT_UNUSED", "M", "Entrance", (6, 9), "DOWN", 2,
  ["The BOSS said nobody climbs today! Not even his kid!"], ["Ugh… The BOSS is gonna be mad."],
  ["Your friends are tough… Who ARE these people?!"],
  [mon("Mightyena", 68, None, "Intimidate", ["Crunch", "Play Rough", "Sucker Punch", "Ice Fang"]),
   mon("Magcargo", 68, None, "Flame Body", ["Lava Plume", "Earth Power", "Shell Smash", "Stealth Rock"]),
   mon("Salazzle", 69, "Poison Barb", "Corrosion", ["Sludge Bomb", "Flamethrower", "Nasty Plot", "Dragon Pulse"])]),
 ("TRAINER_GRUNT_SKY_PILLAR_1", "F", "Entrance", (6, 4), "DOWN", 2,
  ["Your friends are holding the cave? Fine! I'll hold YOU!"], ["I can't hold anything…"],
  ["Go on… The BOSS is waiting at the top."],
  [mon("Swalot", 68, None, "Liquid Ooze", ["Sludge Bomb", "Earthquake", "Ice Beam", "Yawn"]),
   mon("Sandaconda", 68, None, "Sand Spit", ["Earthquake", "Coil", "Rock Slide", "Glare"]),
   mon("Arcanine-Hisui", 69, "Charcoal", "Intimidate", ["Flare Blitz", "Rock Slide", "Extreme Speed", "Crunch"])]),
 ("TRAINER_GRUNT_SKY_PILLAR_2", "M", "Outside", (12, 6), "RIGHT", 2,
  ["Nobody goes through this door! BOSS's orders!"], ["The door… is yours…"],
  ["Your dad's been up there for hours. Just staring at the sky."],
  [mon("Crobat", 68, None, "Inner Focus", ["Cross Poison", "Air Slash", "U-turn", "Taunt"]),
   mon("Torkoal", 68, None, "Drought", ["Lava Plume", "Stealth Rock", "Yawn", "Earth Power"]),
   mon("Coalossal", 69, "Hard Stone", "Steam Engine", ["Stone Edge", "Flare Blitz", "Rapid Spin", "Spikes"])]),
 ("TRAINER_GRUNT_SKY_PILLAR_3", "F", "1F", (10, 4), "UP", 2,
  ["A thousand-year-old tower, and I'm stuck guarding the stairs!"], ["The stairs… are yours…"],
  ["Who are all these LEADERS? Did you invite the whole region?!"],
  [mon("Weezing", 68, None, "Levitate", ["Sludge Bomb", "Flamethrower", "Will-O-Wisp", "Explosion"]),
   mon("Houndoom", 68, None, "Flash Fire", ["Flamethrower", "Dark Pulse", "Nasty Plot", "Sludge Bomb"]),
   mon("Rhyperior", 69, "Soft Sand", "Solid Rock", ["Earthquake", "Stone Edge", "Megahorn", "Rock Polish"])]),
 ("TRAINER_GRUNT_SKY_PILLAR_4", "M", "2F", (3, 4), "UP", 2,
  ["GROUDON's going to win this! Stand aside!"], ["Guess GROUDON's on its own…"],
  ["Even if we win… Will the BOSS be happy?"],
  [mon("Skuntank", 68, None, "Aftermath", ["Sucker Punch", "Poison Jab", "Crunch", "Explosion"]),
   mon("Magmortar", 68, None, "Flame Body", ["Flamethrower", "Thunderbolt", "Focus Blast", "Will-O-Wisp"]),
   mon("Excadrill", 69, "Soft Sand", "Mold Breaker", ["Earthquake", "Iron Head", "Rock Slide", "Swords Dance"])]),
 ("TRAINER_GRUNT_SKY_PILLAR_5", "F", "3F", (7, 4), "UP", 2,
  ["You beat us at the SPACE CENTER. Not here!"], ["Not here either…"],
  ["MR. TOMAS went up ahead. Somebody in a hood was chasing him."],
  [mon("Hippowdon", 68, None, "Sand Stream", ["Earthquake", "Slack Off", "Stealth Rock", "Crunch"]),
   mon("Garganacl", 68, None, "Purifying Salt", ["Salt Cure", "Stone Edge", "Earthquake", "Protect"]),
   mon("Armarouge", 69, "Charcoal", "Flash Fire", ["Armor Cannon", "Psyshock", "Energy Ball", "Calm Mind"])]),
 ("TRAINER_GRUNT_SKY_PILLAR_6", "M", "4F", (0, 2), "RIGHT", 3,
  ["Two floors left, kid! You'll never make it!"], ["You made it past me, at least…"],
  ["The BOSS said this was our last stand. …Feels like it."],
  [mon("Golem", 68, None, "Sturdy", ["Earthquake", "Stone Edge", "Explosion", "Sucker Punch"]),
   mon("Turtonator", 68, None, "Shell Armor", ["Flamethrower", "Draco Meteor", "Shell Trap", "Body Press"]),
   mon("Krookodile", 69, None, "Intimidate", ["Earthquake", "Knock Off", "Stone Edge", "Bulk Up"]),
   mon("Centiskorch", 69, "Charcoal", "Flash Fire", ["Fire Lash", "Leech Life", "Knock Off", "Coil"])]),
 ("TRAINER_GRUNT_SKY_PILLAR_7", "F", "5F", (12, 2), "LEFT", 2,
  ["This is it! The last line before the BOSS! For TEAM MAGMA!"], ["TEAM MAGMA… forever…"],
  ["Go on. He's waiting for you. …He always was."],
  [mon("Donphan", 69, None, "Sturdy", ["Earthquake", "Ice Shard", "Knock Off", "Rapid Spin"]),
   mon("Typhlosion-Hisui", 69, None, "Blaze", ["Shadow Ball", "Flamethrower", "Focus Blast", "Will-O-Wisp"]),
   mon("Drapion", 69, None, "Battle Armor", ["Knock Off", "Poison Jab", "Earthquake", "Swords Dance"]),
   mon("Camerupt", 70, "Charcoal", "Solid Rock", ["Earth Power", "Fire Blast", "Rock Slide", "Yawn"])]),
]
NEW_IDS = [QUOC[0]] + [f[0] for f in FIGHTS if f[0] != "TRAINER_GRUNT_UNUSED"]
FIRST_ID = 855

p = "include/constants/opponents.h"
s = rd(p)
assert "TRAINER_QUOC_SKY_PILLAR" not in s, "sky-pillar.py already applied"
assert "#define TRAINERS_COUNT_EMERALD     %d" % FIRST_ID in s
defs = "".join("#define %-35s %d\n" % (t, FIRST_ID + i) for i, t in enumerate(NEW_IDS))
s = s.replace("#define TRAINER_MAY_PLACEHOLDER             854\n", "#define TRAINER_MAY_PLACEHOLDER             854\n" + defs)
s = s.replace("#define TRAINERS_COUNT_EMERALD     %d" % FIRST_ID, "#define TRAINERS_COUNT_EMERALD     %d" % (FIRST_ID + len(NEW_IDS)))
wr(p, s)

def party_block(tid, name, cls, pic, gender, music, ai, party):
    b = "=== %s ===\nName: %s\nClass: %s\nPic: %s\nGender: %s\nMusic: %s\nDouble Battle: No\nAI: %s\n\n" % (
        tid, name, cls, pic, gender, music, ai)
    for sp, lv, item, ab, moves in party:
        b += sp + (" @ " + item if item else "") + "\nAbility: %s\nLevel: %d\n" % (ab, lv)
        b += "IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe\n" + "".join("- %s\n" % m for m in moves) + "\n"
    return b
def grunt_block(f):
    g = f[1]
    return party_block(f[0], "GRUNT", "Team Magma", "Magma Grunt " + g, "Male" if g == "M" else "Female",
                       "Magma", "Check Bad Move", f[9])
p = "src/data/trainers.party"
s = rd(p)
m = re.search(r"^=== TRAINER_GRUNT_UNUSED ===\n.*?(?=^=== )", s, re.M | re.S)   # never placed in Emerald
assert m
s = s[:m.start()] + grunt_block(FIGHTS[0]) + s[m.end():]
m = re.search(r"^=== TRAINER_MAY_PLACEHOLDER ===\n.*?(?=^=== |\Z)", s, re.M | re.S)
assert m
blocks = party_block(*QUOC) + "".join(grunt_block(f) for f in FIGHTS if f[0] != "TRAINER_GRUNT_UNUSED")
s = s[:m.end()].rstrip("\n") + "\n\n" + blocks + s[m.end():]
wr(p, s)

# ======================================================================= map helpers
layouts = {l["id"]: l for l in json.load(open("data/layouts/layouts.json"))["layouts"] if "id" in l}
def block(lid, x, y):
    l = layouts[lid]
    return struct.unpack_from("<H", open(l["blockdata_filepath"], "rb").read(), 2 * (y * l["width"] + x))[0]
def elevation(floor, x, y):
    if floor in ("Entrance", "Outside"):
        lids = ["LAYOUT_SKY_PILLAR_" + floor.upper()]
    elif floor == "Top":
        lids = ["LAYOUT_SKY_PILLAR_TOP_CLEAN"]
    else:
        lids = ["LAYOUT_SKY_PILLAR_%s_CLEAN" % floor, "LAYOUT_SKY_PILLAR_%s" % floor]
    vs = [block(l, x, y) for l in lids]
    for l, v in zip(lids, vs):
        assert (v >> 10) & 3 == 0, "%s (%d,%d) is not walkable" % (l, x, y)
    assert len(set(vs)) == 1, "%s (%d,%d) differs between story and post-game layouts" % (floor, x, y)
    return vs[0] >> 12

MAPS = {}
def mp(floor): return "data/maps/SkyPillar_%s/" % floor
def obj(floor, gfx, x, y, facing, script, trainer=None, local=None):
    o = {}
    if local: o["local_id"] = local
    o.update({"graphics_id": "OBJ_EVENT_GFX_" + gfx, "x": x, "y": y, "elevation": elevation(floor, x, y),
              "movement_type": "MOVEMENT_TYPE_FACE_" + facing, "movement_range_x": 0, "movement_range_y": 0,
              "trainer_type": "TRAINER_TYPE_NORMAL" if trainer else "TRAINER_TYPE_NONE",
              "trainer_sight_or_berry_tree_id": str(trainer or 0), "script": script, "flag": "FLAG_UNUSED_0x038"})
    MAPS.setdefault(floor, {"objs": [], "code": ""})["objs"].append(o)
def code(floor, c):
    MAPS.setdefault(floor, {"objs": [], "code": ""})["code"] += c

# ======================================================================= grunt fights
for i, f in enumerate(FIGHTS):
    tid, g, floor, (x, y), facing, sight = f[:6]
    lab = "SkyPillar_%s_EventScript_MagmaGrunt%d" % (floor, i + 1)
    t = "SkyPillar_%s_Text_MagmaGrunt%d" % (floor, i + 1)
    obj(floor, "MAGMA_MEMBER_" + g, x, y, facing, lab, trainer=sight)
    code(floor, "%s::\n\ttrainerbattle_single %s, %sIntro, %sDefeat\n\tmsgbox %sPostBattle, MSGBOX_AUTOCLOSE\n\tend\n\n"
         % (lab, tid, t, t, t) + text(t + "Intro", f[6]) + text(t + "Defeat", f[7]) + text(t + "PostBattle", f[8]))

# ======================================================================= friends fighting grunts
# (floor, gfx, friend xy, facing, name, lines, heal-after lines or None, grunt gender); the grunt stands on
# the next tile in the facing direction, facing back.
D = {"RIGHT": (1, 0, "LEFT"), "LEFT": (-1, 0, "RIGHT"), "DOWN": (0, 1, "UP"), "UP": (0, -1, "DOWN")}
FRIENDS = [
 ("Entrance", "JACOB", (8, 8), "DOWN", "Jacob",
  ["JACOB: Yo! Heard there was a party. Didn't think it'd be this many red hoods.", "…We've got the cave. Go!"], None, "M"),
 ("Entrance", "SAMI", (8, 2), "DOWN", "Sami", ["SAMI: KIP called the whole house! Go on, we'll hold the door!"], None, "F"),
 ("Entrance", "HOA", (11, 2), "RIGHT", "Hoa", ["HOA: These MAGMA guys owe me money anyway.", "…Kidding. Mostly. Go!"], None, "M"),
 ("Entrance", "WINSTRATE_MICHELLE", (14, 2), "DOWN", "Michelle",
  ["MICHELLE: I tagged along again! Is this a board game night?", "…No? Okay, GO!"], None, "F"),
 ("Outside", "DESTINEE", (9, 8), "RIGHT", "Destinee",
  ["DESTINEE: WOOO! Is THIS what you do on weekends?!", "Go, go, GO! I've got this one!"], None, "M"),
 ("Outside", "PAOLO", (9, 10), "RIGHT", "Paolo",
  ["PAOLO: MONEY MAN! A tower climb AND a fight? Best field trip ever.", "Go, we've got the door!"], None, "M"),
 ("Outside", "LINH", (10, 12), "RIGHT", "Linh",
  ["LINH: Oh! Hi! Your POKéMON look so tired. Let me fix that!"],
  ["LINH: Okay! Now go be a hero.", "PAOLO, don't climb anything!"], "F"),
 ("Outside", "AUDREY", (17, 8), "RIGHT", "Audrey",
  ["AUDREY: I took a sick day for this. If HR asks, I was never here.", "…Go!"], None, "F"),
 ("1F", "ROXANNE", (1, 3), "RIGHT", "Salman",
  ["SALMAN: My friend! These stones have stood for a thousand years.", "They will not fall today. Go!"], None, "M"),
 ("1F", "BRAWLY", (12, 11), "RIGHT", "Brian",
  ["BRIAN: “Lead me, follow me, or get out of my way.”", "…Patton. Today, you lead. Go!"], None, "M"),
 ("2F", "WATTSON", (12, 3), "RIGHT", "Gandhar",
  ["GANDHAR: Ha! Rode the bike all the way out here. Worth it.", "Go on, I'll keep these guys busy."], None, "M"),
 ("2F", "FLANNERY", (0, 3), "RIGHT", "Natalyn",
  ["NATALYN: Hewwo Princess! The party's upstairs, right?", "GO GO GO!"], None, "F"),
 ("3F", "NORMAN", (12, 4), "RIGHT", "Max",
  ["MAX: …Go.", "I promised your parents I'd look out for you.", "…This counts."], None, "M"),
 ("3F", "WINONA", (0, 2), "RIGHT", "Raiie",
  ["RAIIE: Told you. I've got your back. Like always.", "Go."], None, "F"),
 ("3F", "JUAN", (12, 2), "RIGHT", "Meggie",
  ["MEGGIE: Hey! ARIZ ran up ahead. Just like old times, huh?", "…Go on. He'll need you."], None, "M"),
]
GRUNT_LINES = {'Jacob': 'Who invited the party guy?! This is a serious operation!', 'Sami': "There's a whole HOUSE of them?! How many roommates do you people have?!", 'Hoa': "I don't owe her money! …Do I?", 'Michelle': "She keeps asking if I want to play a board game. I'm in the middle of a FIGHT!", 'Destinee': "Why is she so LOUD?! I can't even hear my own POKéMON!", 'Paolo': "He keeps saying he's a teacher. Is this a field trip?!", 'Linh': 'She asked if my POKéMON wanted a snack. …It kind of does.', 'Audrey': "She's been complaining about her boss this whole fight. …Honestly? Same.", 'Salman': 'This guy came all the way from SAUDI ARABIA for this?! Who does that?!', 'Brian': "He keeps quoting generals at me! Stop it! I can't concentrate!", 'Gandhar': 'He parked a motorcycle INSIDE the tower! Is that even allowed?!', 'Natalyn': "She called me a princess… I don't know how to feel about that.", 'Max': "He hasn't said a word in ten minutes. It's terrifying.", 'Raiie': "Every time I attack, he just blocks it. Like he's done this a thousand times.", 'Meggie': 'She says the hooded guy ran past here like a kid on a field trip. Who IS he?!'}
for floor, gfx, (x, y), facing, name, lines, heal, gg in FRIENDS:
    dx, dy, back = D[facing]
    lab = "SkyPillar_%s_EventScript_%s" % (floor, name)
    t = "SkyPillar_%s_Text_%s" % (floor, name)
    obj(floor, gfx, x, y, facing, lab)
    obj(floor, "MAGMA_MEMBER_" + gg, x + dx, y + dy, back, lab + "Grunt")
    code(floor, "%sGrunt::\n\tlock\n\tmsgbox %sGrunt, MSGBOX_DEFAULT\n\trelease\n\tend\n\n" % (lab, t)
         + text(t + "Grunt", ["Out of my way, kid! Can't you see I'm busy?!", GRUNT_LINES[name]]))
    if heal:
        code(floor, "%s::\n\tlock\n\tfaceplayer\n\tmsgbox %s, MSGBOX_DEFAULT\n\tcall SkyPillar_EventScript_FriendHeal\n"
             "\tmsgbox %sAfter, MSGBOX_DEFAULT\n\trelease\n\tend\n\n" % (lab, t, t) + text(t, lines) + text(t + "After", heal))
    else:
        code(floor, "%s::\n\tlock\n\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n\n" % (lab, t) + text(t, lines))

# MYKO & TIFF on 5F (medics, no grunt): they heal you before the top.
obj("5F", "TATE", 13, 7, "LEFT", "SkyPillar_5F_EventScript_MykoTiff")
obj("5F", "LIZA", 13, 8, "LEFT", "SkyPillar_5F_EventScript_MykoTiff")
obj("5F", "MAGMA_MEMBER_M", 12, 7, "RIGHT", "SkyPillar_5F_EventScript_MykoGrunt")
obj("5F", "MAGMA_MEMBER_F", 12, 8, "RIGHT", "SkyPillar_5F_EventScript_TiffGrunt")
code("5F", "SkyPillar_5F_EventScript_MykoGrunt::\n\tlock\n\tmsgbox SkyPillar_5F_Text_MykoGrunt, MSGBOX_DEFAULT\n\trelease\n\tend\n\n"
     "SkyPillar_5F_EventScript_TiffGrunt::\n\tlock\n\tmsgbox SkyPillar_5F_Text_TiffGrunt, MSGBOX_DEFAULT\n\trelease\n\tend\n\n"
     + text("SkyPillar_5F_Text_MykoGrunt", ["Out of my way, kid! Can't you see I'm busy?!", "These two keep healing MY POKéMON too… Whose side are they on?!"])
     + text("SkyPillar_5F_Text_TiffGrunt", ["She told me to drink more water and sleep eight hours.", "…I haven't slept in three days. TEAM MAGMA doesn't do weekends."]))
code("5F", "SkyPillar_5F_EventScript_MykoTiff::\n\tlock\n\tmsgbox SkyPillar_5F_Text_Tiff, MSGBOX_DEFAULT\n"
     "\tcall SkyPillar_EventScript_FriendHeal\n\tmsgbox SkyPillar_5F_Text_Myko, MSGBOX_DEFAULT\n\trelease\n\tend\n\n"
     + text("SkyPillar_5F_Text_Tiff", ["TIFF: There you are! Hold still. Doctor's orders!"])
     + text("SkyPillar_5F_Text_Myko", ["MYKO: All patched up. Go get your dad.", "…Then PHO."]))

# shared scripts (in the cave's file)
code("Entrance", """SkyPillar_EventScript_MagmaStandVisibility::
	setflag FLAG_UNUSED_0x038
	call_if_eq VAR_SOOTOPOLIS_CITY_STATE, 3, SkyPillar_EventScript_ShowMagmaStand
	call_if_eq VAR_SOOTOPOLIS_CITY_STATE, 4, SkyPillar_EventScript_ShowMagmaStand
	return

SkyPillar_EventScript_ShowMagmaStand::
	clearflag FLAG_UNUSED_0x038
	return

SkyPillar_EventScript_FriendHeal::
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	return

SkyPillar_EventScript_BusyMagmaGrunt::
	lock
	msgbox SkyPillar_Text_BusyMagmaGrunt, MSGBOX_DEFAULT
	release
	end

""" + text("SkyPillar_Text_BusyMagmaGrunt", ["Out of my way, kid! Can't you see I'm busy?!"]))

# ======================================================================= the top
obj("Top", "PHOEBE", 18, 11, "LEFT", "SkyPillar_Top_EventScript_Ariz")
obj("Top", "TOMAS", 16, 11, "RIGHT", "SkyPillar_Top_EventScript_Tomas")
obj("Top", "MAXIE", 14, 10, "DOWN", "SkyPillar_Top_EventScript_Quoc", trainer=2, local="LOCALID_SKY_PILLAR_QUOC")
code("Top", """SkyPillar_Top_OnFrame:
	map_script_2 VAR_UNUSED_0x40FC, 0, SkyPillar_Top_EventScript_MagmaStandoff
	.2byte 0

SkyPillar_Top_EventScript_MagmaStandoff::
	lockall
	setvar VAR_UNUSED_0x40FC, 1
	goto_if_ne VAR_SOOTOPOLIS_CITY_STATE, 4, SkyPillar_Top_EventScript_MagmaStandoffEnd
	delay 20
	msgbox SkyPillar_Top_Text_ArizIveGotTomas, MSGBOX_DEFAULT
	msgbox SkyPillar_Top_Text_TomasTooLate, MSGBOX_DEFAULT
	closemessage
SkyPillar_Top_EventScript_MagmaStandoffEnd:
	releaseall
	end

SkyPillar_Top_EventScript_Ariz::
	lock
	msgbox SkyPillar_Top_Text_ArizTalk, MSGBOX_DEFAULT
	release
	end

SkyPillar_Top_EventScript_Tomas::
	lock
	msgbox SkyPillar_Top_Text_TomasTalk, MSGBOX_DEFAULT
	release
	end

SkyPillar_Top_EventScript_Quoc::
	trainerbattle_single TRAINER_QUOC_SKY_PILLAR, SkyPillar_Top_Text_QuocIntro, SkyPillar_Top_Text_QuocDefeat, SkyPillar_Top_EventScript_QuocDefeated
	msgbox SkyPillar_Top_Text_QuocGoOn, MSGBOX_NPC
	end

SkyPillar_Top_EventScript_QuocDefeated::
	msgbox SkyPillar_Top_Text_QuocProud, MSGBOX_DEFAULT
	msgbox SkyPillar_Top_Text_TomasAlright, MSGBOX_DEFAULT
	msgbox SkyPillar_Top_Text_ArizGo, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SKY_PILLAR_QUOC, SkyPillar_Top_Movement_QuocStepAside
	waitmovement 0
	clearflag FLAG_HIDE_SOOTOPOLIS_CITY_MAXIE
	release
	end

SkyPillar_Top_Movement_QuocStepAside:
	walk_up
	walk_left
	face_right
	step_end

""" + text("SkyPillar_Top_Text_ArizIveGotTomas", ["ARIZ: …{PLAYER}.", "…I've got TOMAS.", "…Go."])
    + text("SkyPillar_Top_Text_TomasTooLate", ["TOMAS: Hehehe… The BOSS's kid. You're too late!"])
    + text("SkyPillar_Top_Text_ArizTalk", ["ARIZ: …Go. Your dad's waiting."])
    + text("SkyPillar_Top_Text_TomasTalk", ["TOMAS: Can't you see I'm a little busy with your hooded friend here?!"])
    + text("SkyPillar_Top_Text_QuocIntro", [
        "QUOC: So. You came all this way. Up a tower. In this weather. Your mother would have a fit.",
        "KYOGRE is weak. You saw to that yourself.",
        "Now GROUDON finishes it, cleanly. No sky dragon. No interruptions.",
        "Years, I've fought for this. A world with more land for my kids to grow up on.",
        "…And you're the last thing in the way. Of course you are.",
        "One last time. Let me remind you who's in charge of this house!"])
    + text("SkyPillar_Top_Text_QuocDefeat", ["…Hah."])
    + text("SkyPillar_Top_Text_QuocProud", [
        "QUOC: …Hahaha… HAHAHAHA!",
        "Look at this little… Beaten by my own kid. Again!",
        "…What am I doing? Fighting my own kid on top of a tower, for a world I said was for my kids.",
        "I've been a fool. A stubborn old fool.",
        "…I knew you were a CHINESE MONKEY.",
        "…I'm proud of you, kid. I really am.",
        "Go on. Wake it up. Your old man will clean up the mess."])
    + text("SkyPillar_Top_Text_TomasAlright", ["TOMAS: BOSS…? …Hehe. Yeah. Alright."])
    + text("SkyPillar_Top_Text_ArizGo", ["ARIZ: … … …", "…Go."])
    + text("SkyPillar_Top_Text_QuocGoOn", ["QUOC: Go on. Wake it up."]))
sub_once(mp("Top") + "scripts.inc", "\tmap_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, SkyPillar_Top_OnWarp\n",
         "\tmap_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, SkyPillar_Top_OnWarp\n"
         "\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, SkyPillar_Top_OnFrame\n")

# ======================================================================= write maps
for floor, d in MAPS.items():
    jp = mp(floor) + "map.json"
    j = json.load(open(jp, encoding="utf-8"))
    taken = {(o["x"], o["y"]) for o in j["object_events"]}
    for o in d["objs"]:
        assert (o["x"], o["y"]) not in taken, "%s: two objects on (%d,%d)" % (floor, o["x"], o["y"])
        taken.add((o["x"], o["y"]))
    assert len(j["object_events"]) + len(d["objs"]) <= 16, floor + ": more than 16 objects"
    j["object_events"] += d["objs"]
    wr(jp, json.dumps(j, indent=2, ensure_ascii=False) + "\n")
    sp = mp(floor) + "scripts.inc"
    s = rd(sp)
    lab = "SkyPillar_%s_OnTransition:\n" % floor
    assert lab in s, floor + ": no OnTransition"
    s = s.replace(lab, lab + "\tcall SkyPillar_EventScript_MagmaStandVisibility\n", 1)
    wr(sp, s.rstrip("\n") + "\n\n" + d["code"])

# ======================================================================= Outside: Ariz runs ahead
swap(mp("Outside") + "scripts.inc", "SkyPillar_Outside_Text_GotToGoBackForSootopolis",
     ["ARIZ: …They're already inside. MAGMA.", "…I'll go ahead.", "…Catch up."])

# ======================================================================= Space Center: Quoc runs
SC = "data/maps/MossdeepCity_SpaceCenter_2F/scripts.inc"
swap(SC, "MossdeepCity_SpaceCenter_2F_Text_MaxieWeFailedIsAquaAlsoMisguided", [
    "QUOC: … … … … … …",
    "Beaten. Again. By my own kids…",
    "No. NO. This isn't over!",
    "Your mother's people are going after KYOGRE. When they wake it, GROUDON will need a clean fight."])
swap(SC, "MossdeepCity_SpaceCenter_2F_Text_MaxieWeWillGiveUp", [
    "QUOC: Keep your fuel. I don't need it.",
    "TOMAS! Gather everyone. TEAM MAGMA makes its last stand!"])
swap(SC, "MossdeepCity_SpaceCenter_2F_Text_StevenThankYouComeSeeMeAtHome", [
    "KIP: Hah! Did you see his face?!",
    "…“Last stand,” huh? He's up to something.",
    "I'm calling everyone. The WINSTRATES, the LEADERS, all of them. Whatever he's planning, we'll be there.",
    "Oh, and TATE's got a hideout right here on the island. He wants you to swing by.",
    "Go on, CHINESE."])

# ======================================================================= Seafloor: Quoc skips Sootopolis
sub_once("data/maps/SeafloorCavern_Room9/scripts.inc", "\tclearflag FLAG_HIDE_SOOTOPOLIS_CITY_MAXIE\n", "")

print("Sky Pillar: TEAM MAGMA's last stand installed (QUOC + 8 grunt fights, 17 friends, ARIZ vs TOMAS).")
