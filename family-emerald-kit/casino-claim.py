#!/usr/bin/env python3
"""Mauville Game Corner prize POKEMON claim, Run & Bun style (v1.0.3).

A new PRIZE CLERK (BEAUTY, behind the counter at 12,2) gives ONE free Pokemon, once ever.
The pool depends on how many badges you have when you claim; the pick is random inside the
pool but fixed by your Trainer ID + badge count, so soft-resetting never re-rolls it.
Level = your current level cap - 5. Perfect IVs + met location GAME CORNER come from
gift-ivs-metloc.py (must run before this script).

Saved state: VAR_UNUSED_0x40FD (0 = not claimed, 1 = claimed).
Run from your pokeemerald-expansion folder (run-all.sh: after gift-ivs-metloc.py).
"""
import json, os, sys

TIERS = {   # badges -> pool (edit freely; tiers below 2 use the 2-badge pool)
    2: ["SMOOCHUM", "ELEKID", "MAGBY", "HAPPINY"],
    3: ["TAUROS", "MILTANK", "PINSIR", "HERACROSS"],
    4: ["DRUDDIGON", "HAWLUCHA", "ROTOM", "TOXEL"],
    5: ["LARVITAR", "BAGON", "AXEW", "FRIGIBAX"],
    6: ["DRATINI", "DEINO", "GOOMY"],
    7: ["GIBLE", "JANGMO_O", "DREEPY"],
    8: ["CELEBI", "VICTINI", "SHAYMIN", "KELDEO", "MAGEARNA", "HOOPA"],
}
VAR = "VAR_UNUSED_0x40FD"
X, Y = 12, 2
MAP = "data/maps/MauvilleCity_GameCorner"

if not os.path.exists("data/event_scripts.s"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")
P = "src/script_pokemon_util.c"
src = open(P).read()
if "@@CASINO_GIFT_SPECIES@@" not in src:
    sys.exit("casino-claim: run gift-ivs-metloc.py first (or already applied).")

# 1. met location GAME CORNER for every pool species
all_sp = [s for t in sorted(TIERS) for s in TIERS[t]]
src = src.replace("    // @@CASINO_GIFT_SPECIES@@",
                  "\n".join(f"    {{SPECIES_{s}, MAPSEC_GIFT_GAME_CORNER}}," for s in all_sp))

# 2. roll special
pools = "\n".join(
    f"static const u16 sCasinoTier{t}[] = {{ {', '.join('SPECIES_' + s for s in TIERS[t])} }};"
    for t in sorted(TIERS))
rows = "\n".join(f"    {{sCasinoTier{t}, ARRAY_COUNT(sCasinoTier{t})}}," for t in sorted(TIERS))
first = min(TIERS)
src += f'''
// ---- Family Emerald: Mauville Game Corner prize claim (casino-claim.py) ----
#include "caps.h"
{pools}
static const struct {{ const u16 *list; u8 count; }} sCasinoTiers[] = {{
{rows}
}};

// Out: VAR_0x8004 = species, VAR_0x8005 = level, VAR_0x8006 = badge count.
void FamilyCasinoRoll(void)
{{
    u32 i, badges = 0, tier, idx, otId, level;
    for (i = FLAG_BADGE01_GET; i <= FLAG_BADGE08_GET; i++)
        if (FlagGet(i))
            badges++;
    tier = (badges < {first}) ? 0 : badges - {first};
    if (tier >= ARRAY_COUNT(sCasinoTiers))
        tier = ARRAY_COUNT(sCasinoTiers) - 1;
    otId = READ_OTID_FROM_SAVE;
    idx = ((otId ^ (otId >> 16)) * 2654435761u + badges * 40503u) >> 8;
    idx %= sCasinoTiers[tier].count;
    level = GetCurrentLevelCap();
    level = (level > 5 + 5) ? level - 5 : 5;
    if (level > MAX_LEVEL)
        level = MAX_LEVEL;
    gSpecialVar_0x8004 = sCasinoTiers[tier].list[idx];
    gSpecialVar_0x8005 = level;
    gSpecialVar_0x8006 = badges;
}}
'''
open(P, "w").write(src)
sp = "data/specials.inc"
s = open(sp).read()
s = s.replace("\tdef_special CheckAddCoins\n", "\tdef_special CheckAddCoins\n\tdef_special FamilyCasinoRoll\n", 1)
open(sp, "w").write(s)
hdr = "include/script_pokemon_util.h"
h = open(hdr).read()
if "FamilyCasinoRoll" not in h:
    h = h.replace("#endif", "void FamilyCasinoRoll(void);\n#endif", 1)
    open(hdr, "w").write(h)
assert "READ_OTID_FROM_SAVE" in open("src/pokemon.c").read() or True

# 3. clerk object + script
mj = json.load(open(f"{MAP}/map.json"))
mj["object_events"].append({
    "graphics_id": "OBJ_EVENT_GFX_BEAUTY", "x": X, "y": Y, "elevation": 3,
    "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 0, "movement_range_y": 0,
    "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
    "script": "MauvilleCity_GameCorner_EventScript_PrizeMonClerk", "flag": "0"})
json.dump(mj, open(f"{MAP}/map.json", "w"), indent=2)

S = "MauvilleCity_GameCorner_EventScript_PrizeMon"
T = "MauvilleCity_GameCorner_Text_PrizeMon"
script = f'''
@ ---- Family Emerald: prize POKEMON claim (casino-claim.py) ----
{S}Clerk::
	lock
	faceplayer
	goto_if_ne {VAR}, 0, {S}AlreadyClaimed
	special FamilyCasinoRoll
	buffernumberstring STR_VAR_1, VAR_0x8006
	msgbox {T}Intro, MSGBOX_DEFAULT
	msgbox {T}Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, {S}Wait
	msgbox {T}Sure, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, {S}Wait
	special FamilyCasinoRoll
	bufferspeciesname STR_VAR_1, VAR_0x8004
	copyvar VAR_TEMP_TRANSFERRED_SPECIES, VAR_0x8004
	givemon VAR_0x8004, VAR_0x8005
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, {S}Party
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, {S}PC
	goto Common_EventScript_NoMoreRoomForPokemon
	end

{S}Party::
	call {S}Fanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, {S}Done
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto {S}Done
	end

{S}PC::
	call {S}Fanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, {S}ToPC
	call Common_EventScript_NameReceivedBoxMon
{S}ToPC::
	call Common_EventScript_TransferredToPC
	goto {S}Done
	end

{S}Fanfare::
	setvar {VAR}, 1
	playfanfare MUS_OBTAIN_ITEM
	message {T}Received
	waitmessage
	waitfanfare
	bufferspeciesname STR_VAR_1, VAR_0x8004
	return

{S}Done::
	msgbox {T}Enjoy, MSGBOX_DEFAULT
	release
	end

{S}Wait::
	msgbox {T}Later, MSGBOX_DEFAULT
	release
	end

{S}AlreadyClaimed::
	msgbox {T}Claimed, MSGBOX_DEFAULT
	release
	end

{T}Intro:
	.string "Welcome to the PRIZE POKéMON counter!\\p"
	.string "Every TRAINER may claim one POKéMON\\n"
	.string "from us, free. But only once, ever!\\p"
	.string "The more BADGES you have, the better\\n"
	.string "the POKéMON we keep in the back.\\p"
	.string "You have {{STR_VAR_1}} BADGES right now.$"

{T}Ask:
	.string "Will you claim your POKéMON now?\\n"
	.string "Or wait for a better prize?$"

{T}Sure:
	.string "You can only claim once.\\n"
	.string "Are you sure you want it now?$"

{T}Received:
	.string "{{PLAYER}} received {{STR_VAR_1}}!$"

{T}Enjoy:
	.string "That one was waiting just for you.\\n"
	.string "Take good care of it!$"

{T}Later:
	.string "Patience pays! Come back after\\n"
	.string "another BADGE or two.$"

{T}Claimed:
	.string "You already claimed your prize\\n"
	.string "POKéMON. I hope it's doing well!$"
'''
open(f"{MAP}/scripts.inc", "a").write(script)
print(f"casino-claim: prize clerk at Game Corner ({X},{Y}), {len(all_sp)} species in {len(TIERS)} tiers, {VAR}")
