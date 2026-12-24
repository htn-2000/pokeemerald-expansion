#!/usr/bin/env python3
"""BRIAN gives you a KUBFU outside the Magma Hideout (v1.1.2, Heston 2026-12-24).

- Once GROUDON has woken up, BRIAN waits below the hideout entrance on Jagged Pass. Walk out
  (or use an Escape Rope) and he comes up to you. He stays until you have the Kubfu, so a save
  that already finished the hideout can go back and talk to him.
- Kubfu is Lv 60 with perfect IVs, met at BRIAN'S GIFT.
- Kubfu evolves with a stone: DUSK STONE = Urshifu Single Strike (Dark),
  DAWN STONE = Urshifu Rapid Strike (Water, was a Water Stone).
- Flags: FLAG_UNUSED_0x039 = got the Kubfu, FLAG_UNUSED_0x03A = Brian and Kubfu hidden.

Run from your pokeemerald-expansion folder (run-all.sh runs it after casino-claim).
"""
import json, os, sys

if not os.path.exists("data/event_scripts.s"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")

LEVEL = 60
OUT = "data/scripts/brian_kubfu.inc"
if os.path.exists(OUT):
    sys.exit("brian-kubfu: already applied.")

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    if old not in s:
        sys.exit(f"brian-kubfu: anchor not found in {path}:\n{old[:120]}")
    open(path, "w", encoding="utf-8").write(s.replace(old, new, 1))

# ---- lines: one paragraph = one text box, wrapped automatically ----
TEXTS = {
"Story_Text_BrianKubfuBefore": """
BRIAN: At ease, {PLAYER}.

The whole mountain shook. I figured that was you and your father.

You stood your ground against your own family, and you kept your head. No GYM can teach that.

SENECA said that people learn while they teach. He was right. I learned plenty back when you worked for me.

I think you're ready for your own student now.
""",
"Story_Text_BrianKubfuAfter": """
BRIAN: That KUBFU trains at my GYM. It gets knocked down a lot, and it gets up every time.

One day it will have to pick a path.

A DUSK STONE teaches it to end a fight with a single strike.

A DAWN STONE teaches it to flow like water and never stop striking.

Don't rush it. In jiu-jitsu, a black belt is just a white belt who never quit.

Take care of your student, {PLAYER}. Keep moving forward.
""",
"Story_Text_BrianKubfuNoRoom": """
BRIAN: You've got no room for a student right now.

Make some space. I'll hold this position.
""",
"Story_Text_BrianKubfuPC": """
Your party is full, so KUBFU will wait for you in the PC.
""",
}

def wrap(box, limit=34):
    size = lambda t: len(t.replace("{PLAYER}", "x" * 7))
    lines, cur = [], ""
    for w in box.split():
        if cur and size(cur + " " + w) > limit:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]

def assemble(text):
    boxes, out = text.strip().split("\n\n"), []
    for i, box in enumerate(boxes):
        lines = wrap(box)
        for j, line in enumerate(lines):
            end = ("\\n" if j == 0 else "\\l") if j + 1 < len(lines) else ("\\p" if i + 1 < len(boxes) else "$")
            out.append(f'\t.string "{line}{end}"')
    return "\n".join(out)

SCRIPT = f"""@ BRIAN's gift KUBFU outside the Magma Hideout (brian-kubfu.py)

Story_Jagged_ShowBrian::
	setflag FLAG_UNUSED_0x03A
	goto_if_unset FLAG_GROUDON_AWAKENED_MAGMA_HIDEOUT, Story_Return
	goto_if_set FLAG_UNUSED_0x039, Story_Return
	clearflag FLAG_UNUSED_0x03A
	@ He only walks up to you when you come out of the hideout
	getplayerxy VAR_0x8004, VAR_0x8005
	goto_if_ne VAR_0x8004, 16, Story_Return
	goto_if_lt VAR_0x8005, 18, Story_Return
	goto_if_gt VAR_0x8005, 19, Story_Return
	setvar VAR_TEMP_2, 1
	return

Story_Jagged_BrianMeets::
	lockall
	setvar VAR_TEMP_2, 0
	playse SE_PIN
	applymovement LOCALID_STORY_JAGGED_BRIAN, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_STORY_JAGGED_BRIAN, Common_Movement_Delay48
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	applymovement LOCALID_STORY_JAGGED_BRIAN, Story_Movement_BrianWalkUp
	waitmovement 0
	goto Story_Jagged_BrianGift

Story_Jagged_BrianTalk::
	lockall
	faceplayer
Story_Jagged_BrianGift::
	msgbox Story_Text_BrianKubfuBefore, MSGBOX_DEFAULT
	givemon SPECIES_KUBFU, {LEVEL}
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Story_Jagged_BrianNoRoom
	removeobject LOCALID_STORY_JAGGED_KUBFU
	call_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, Story_Jagged_KubfuParty
	call_if_eq VAR_RESULT, MON_GIVEN_TO_PC, Story_Jagged_KubfuPC
	setflag FLAG_UNUSED_0x039
	msgbox Story_Text_BrianKubfuAfter, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_STORY_JAGGED_BRIAN
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Story_Jagged_BrianNoRoom::
	msgbox Story_Text_BrianKubfuNoRoom, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

Story_Jagged_KubfuParty::
	call Story_Jagged_KubfuFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Story_Jagged_KubfuDone
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
Story_Jagged_KubfuDone::
	setvar VAR_RESULT, MON_GIVEN_TO_PARTY  @ the caller checks it again for the PC
	return

Story_Jagged_KubfuPC::
	msgbox Story_Text_BrianKubfuPC, MSGBOX_DEFAULT
	call Story_Jagged_KubfuFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	call_if_eq VAR_RESULT, YES, Story_Jagged_NameKubfuInBox
	setvar VAR_TEMP_TRANSFERRED_SPECIES, SPECIES_KUBFU
	call Common_EventScript_TransferredToPC
	return

@ Common_EventScript_NameReceivedBoxMon also does faceplayer, which would turn the player around
@ here because nobody was talked to.
Story_Jagged_NameKubfuInBox::
	fadescreen FADE_TO_BLACK
	setvar VAR_0x8004, PC_MON_CHOSEN
	special ChangePokemonNickname
	return

Story_Jagged_KubfuFanfare::
	bufferspeciesname STR_VAR_2, SPECIES_KUBFU
	playfanfare MUS_OBTAIN_ITEM
	message Story_Text_ObtainedGiftMon
	waitmessage
	waitfanfare
	bufferspeciesname STR_VAR_1, SPECIES_KUBFU
	return

Story_Movement_BrianWalkUp:
	walk_up
	step_end
"""
with open(OUT, "w", encoding="utf-8") as f:
    f.write(SCRIPT)
    for label, text in TEXTS.items():
        f.write(f"\n{label}:\n{assemble(text)}\n")

INC = '\t.include "data/scripts/story_expansion.inc"\n'
sub("data/event_scripts.s", INC, INC + f'\t.include "{OUT}"\n')

# ---- Jagged Pass ----
S = "data/maps/JaggedPass/scripts.inc"
sub(S, "\tmap_script MAP_SCRIPT_ON_LOAD, JaggedPass_OnLoad\n",
       "\tmap_script MAP_SCRIPT_ON_LOAD, JaggedPass_OnLoad\n\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, JaggedPass_OnFrame\n")
sub(S, "JaggedPass_OnTransition:\n", """JaggedPass_OnFrame:
	map_script_2 VAR_TEMP_2, 1, Story_Jagged_BrianMeets
	.2byte 0

JaggedPass_OnTransition:
	call Story_Jagged_ShowBrian
""")

M = "data/maps/JaggedPass/map.json"
d = json.load(open(M, encoding="utf-8"))
def person(local_id, gfx, x, y, move, script):
    return {"local_id": local_id, "graphics_id": gfx, "x": x, "y": y, "elevation": 3,
            "movement_type": move, "movement_range_x": 0, "movement_range_y": 0,
            "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
            "script": script, "flag": "FLAG_UNUSED_0x03A"}
d["object_events"] += [
    person("LOCALID_STORY_JAGGED_BRIAN", "OBJ_EVENT_GFX_BRAWLY", 16, 21, "MOVEMENT_TYPE_FACE_UP", "Story_Jagged_BrianTalk"),
    person("LOCALID_STORY_JAGGED_KUBFU", "OBJ_EVENT_GFX_SPECIES(KUBFU)", 17, 21, "MOVEMENT_TYPE_FACE_UP", "0x0"),
]
with open(M, "w", encoding="utf-8") as f:
    json.dump(d, f, indent=2, ensure_ascii=False)
    f.write("\n")

# ---- met location ----
J = "src/data/region_map/region_map_sections.json"
d = json.load(open(J, encoding="utf-8"))
d["map_sections"].append({"id": "MAPSEC_GIFT_BRIANS_GIFT", "name": "BRIAN'S GIFT"})
assert len(d["map_sections"]) < 0xFD, "map sections would hit METLOC_SPECIAL_EGG"
with open(J, "w", encoding="utf-8") as f:
    json.dump(d, f, indent=2)
    f.write("\n")
row = "    {SPECIES_ONIX, MAPSEC_GIFT_TATES_GIFT},\n"
sub("src/script_pokemon_util.c", row, row + "    {SPECIES_KUBFU, MAPSEC_GIFT_BRIANS_GIFT},\n")

# ---- evolutions ----
P = "src/data/pokemon/species_info/gen_8_families.h"
s = open(P, encoding="utf-8").read()
i = s.index(".evolutions", s.index("[SPECIES_KUBFU] ="))
j = s.index("}),", i) + 3
assert "URSHIFU" in s[i:j] and j < s.index("[SPECIES_URSHIFU_SINGLE_STRIKE] =")
s = (s[:i] + ".evolutions = EVOLUTION({EVO_ITEM, ITEM_DUSK_STONE, SPECIES_URSHIFU_SINGLE_STRIKE},\n"
     + " " * 32 + "{EVO_ITEM, ITEM_DAWN_STONE, SPECIES_URSHIFU_RAPID_STRIKE})," + s[j:])
open(P, "w", encoding="utf-8").write(s)

print(f"brian-kubfu: Brian's scene outside the Magma Hideout, Kubfu Lv {LEVEL}, Dusk/Dawn Stone evolutions")
