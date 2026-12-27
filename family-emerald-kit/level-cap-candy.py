#!/usr/bin/env python3
"""LEVEL CAP CANDY (v1.1.12): one use takes a Pokemon straight to the current level cap. Run from the pokeemerald-expansion folder.

- A new Key Item with its own icon (red and gold lollipop). It is never used up. The endless Rare Candy (infinite-candy.py) stays as it is.
- It works as if a Rare Candy was used once per level: every move on the way is offered, and the Pokemon stops to evolve at the level where
  it evolves, then carries on by itself. If the player stops an evolution, it goes to the cap without asking again.
- A note from NERY hands it over on the first step after getting the starter, outside BIRCH's lab. Existing saves get it on their next step.

Uses FLAG_UNUSED_0x027. Run after infinite-candy.py and playtest-fixes.py. Safe to run again.
"""
import shutil
from pathlib import Path

ART = Path(__file__).resolve().parent / "level-cap-candy"


def edit(path, old, new, count=1):
    s = open(path, encoding="utf-8").read()
    if new in s:
        print(f"{path}: already in")
        return
    assert s.count(old) == count, f"{path}: expected text not found: {old!r}"
    open(path, "w", encoding="utf-8").write(s.replace(old, new))
    print(f"{path}: done")


# The item and its icon
shutil.copy(ART / "level_cap_candy.png", "graphics/items/icons/level_cap_candy.png")
shutil.copy(ART / "level_cap_candy.pal", "graphics/items/icon_palettes/level_cap_candy.pal")

edit("include/constants/items.h", "    ITEM_GLIMMORANITE = 873,\n\n",
     "    ITEM_GLIMMORANITE = 873,\n\n    ITEM_LEVEL_CAP_CANDY = 874,\n\n")

edit("include/graphics.h", "extern const u16 gItemIconPalette_RareCandy[];\n",
     "extern const u16 gItemIconPalette_RareCandy[];\n"
     "extern const u32 gItemIcon_LevelCapCandy[];\nextern const u16 gItemIconPalette_LevelCapCandy[];\n")

GFX = 'const u16 gItemIconPalette_RareCandy[] = INCGFX_U16("graphics/items/icon_palettes/rare_candy.pal", ".gbapal");\n'
edit("src/data/graphics/items.h", GFX, GFX + '\n'
     'const u32 gItemIcon_LevelCapCandy[] = INCGFX_U32("graphics/items/icons/level_cap_candy.png", ".4bpp.smol");\n'
     'const u16 gItemIconPalette_LevelCapCandy[] = INCGFX_U16("graphics/items/icon_palettes/level_cap_candy.pal", ".gbapal");\n')

edit("src/data/items.h", "    [ITEM_ROTOM_CATALOG] =\n", '''    [ITEM_LEVEL_CAP_CANDY] =
    {
        .name = ITEM_NAME("Level Cap Candy"),
        .price = 0,
        .importance = 1,
        .description = COMPOUND_STRING(
            "Raises a Pokémon\\n"
            "to the level cap.\\n"
            "Never runs out."),
        .pocket = POCKET_KEY_ITEMS,
        .type = ITEM_USE_PARTY_MENU,
        .fieldUseFunc = ItemUseOutOfBattle_RareCandy,
        .effect = gItemEffect_RareCandy,
        .iconPic = gItemIcon_LevelCapCandy,
        .iconPalette = gItemIconPalette_LevelCapCandy,
    },

    [ITEM_ROTOM_CATALOG] =
''')

# Using it
P = "src/party_menu.c"
edit(P, "static EWRAM_DATA u8 sFinalLevel = 0;\n",
     "static EWRAM_DATA u8 sFinalLevel = 0;\n"
     "static EWRAM_DATA enum Species sLevelCapCandySpecies = SPECIES_NONE; // what it was before its evolution scene\n"
     "static EWRAM_DATA bool8 sLevelCapCandyEvoStopped = FALSE; // the player stopped the evolution, so don't offer it again on the way to the cap\n")
edit(P, "static void PartyMenuTryEvolution(u8);\n",
     "static void PartyMenuTryEvolution(u8);\nstatic void CB2_ContinueLevelCapCandy(void);\n")
edit(P, "void ItemUseCB_RareCandy(u8 taskId, TaskFunc task)\n{\n", '''// Raises the Pokémon one level at a time, like a Rare Candy, until it reaches the level cap or can evolve.
static bool32 UseLevelCapCandy(struct Pokemon *mon)
{
    bool32 canStopEvo = TRUE;
    bool32 cannotUseEffect = TRUE;
    u32 levelCap = GetCurrentLevelCap();

    while (GetMonData(mon, MON_DATA_LEVEL) < levelCap)
    {
        if (ExecuteTableBasedItemEffect(mon, gSpecialVar_ItemId, gPartyMenu.slotId, 0))
            break;
        cannotUseEffect = FALSE;
        if (!sLevelCapCandyEvoStopped && GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, ITEM_NONE, NULL, &canStopEvo, CHECK_EVO) != SPECIES_NONE)
            break;
    }
    return cannotUseEffect;
}

void ItemUseCB_RareCandy(u8 taskId, TaskFunc task)
{
''')
edit(P, "        cannotUseEffect = ExecuteTableBasedItemEffect(mon, *itemPtr, gPartyMenu.slotId, 0);\n"
        "        BufferMonStatsToTaskData(mon, &ptr->data[NUM_STATS]);\n    }\n    else\n    {\n        cannotUseEffect = TRUE;",
     "        if (*itemPtr == ITEM_LEVEL_CAP_CANDY)\n            cannotUseEffect = UseLevelCapCandy(mon);\n        else\n"
     "            cannotUseEffect = ExecuteTableBasedItemEffect(mon, *itemPtr, gPartyMenu.slotId, 0);\n"
     "        BufferMonStatsToTaskData(mon, &ptr->data[NUM_STATS]);\n    }\n    else\n    {\n        cannotUseEffect = TRUE;")
edit(P, "if (gSpecialVar_ItemId != ITEM_RARE_CANDY) RemoveBagItem(gSpecialVar_ItemId, 1);",
     "if (gSpecialVar_ItemId != ITEM_RARE_CANDY && gSpecialVar_ItemId != ITEM_LEVEL_CAP_CANDY) RemoveBagItem(gSpecialVar_ItemId, 1);", 2)
# evolving when the Pokemon was already at the cap
edit(P, "            FreePartyPointers();\n            gCB2_AfterEvolution = gPartyMenu.exitCallback;\n"
        "            BeginEvolutionScene(mon, targetSpecies, canStopEvo, gPartyMenu.slotId);\n",
     "            FreePartyPointers();\n            sLevelCapCandySpecies = GetMonData(mon, MON_DATA_SPECIES);\n"
     "            gCB2_AfterEvolution = (gSpecialVar_ItemId == ITEM_LEVEL_CAP_CANDY) ? CB2_ContinueLevelCapCandy : gPartyMenu.exitCallback;\n"
     "            BeginEvolutionScene(mon, targetSpecies, canStopEvo, gPartyMenu.slotId);\n")
edit(P, "static void PartyMenuTryEvolution(u8 taskId)\n{\n", '''// After an evolution, the Level Cap Candy carries on with the same Pokémon until it is at the level cap.
static void Task_ContinueLevelCapCandy(u8 taskId)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][gPartyMenu.slotId];
    bool32 canStopEvo = TRUE;

    if (gPaletteFade.active)
        return;

    if (GetMonData(mon, MON_DATA_LEVEL) < GetCurrentLevelCap()
     || (!sLevelCapCandyEvoStopped && GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, ITEM_NONE, NULL, &canStopEvo, CHECK_EVO) != SPECIES_NONE))
    {
        ItemUseCB_RareCandy(taskId, Task_ClosePartyMenuAfterText);
    }
    else
    {
        sLevelCapCandyEvoStopped = FALSE;
        DisplayPartyMenuStdMessage(PARTY_MSG_USE_ON_WHICH_MON);
        gTasks[taskId].func = Task_HandleChooseMonInput;
    }
}

static void CB2_ContinueLevelCapCandy(void)
{
    sLevelCapCandyEvoStopped = (GetMonData(&gParties[B_TRAINER_PLAYER][gPartyMenu.slotId], MON_DATA_SPECIES) == sLevelCapCandySpecies);
    gItemUseCB = ItemUseCB_RareCandy;
    InitPartyMenu(PARTY_MENU_TYPE_FIELD, PARTY_LAYOUT_SINGLE, PARTY_ACTION_USE_ITEM, TRUE, PARTY_MSG_NONE, Task_ContinueLevelCapCandy, gPartyMenu.exitCallback);
}

static void PartyMenuTryEvolution(u8 taskId)
{
''')
edit(P, "    sFinalLevel = 0;\n\n    targetSpecies = GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, ITEM_NONE, NULL, &canStopEvo, CHECK_EVO);\n",
     "    sFinalLevel = 0;\n\n    if (!sLevelCapCandyEvoStopped)\n"
     "        targetSpecies = GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, ITEM_NONE, NULL, &canStopEvo, CHECK_EVO);\n"
     "    sLevelCapCandyEvoStopped = FALSE;\n")
edit(P, "        FreePartyPointers();\n        if (GetItemFieldFunc(gSpecialVar_ItemId) == ItemUseOutOfBattle_RareCandy &&",
     "        FreePartyPointers();\n        sLevelCapCandySpecies = GetMonData(mon, MON_DATA_SPECIES);\n"
     "        if (gSpecialVar_ItemId == ITEM_LEVEL_CAP_CANDY)\n            gCB2_AfterEvolution = CB2_ContinueLevelCapCandy;\n"
     "        else if (GetItemFieldFunc(gSpecialVar_ItemId) == ItemUseOutOfBattle_RareCandy &&")

# Handing it over
edit("include/constants/flags.h", "#define FLAG_UNUSED_0x027    0x27 // Unused Flag\n",
     "#define FLAG_RECEIVED_LEVEL_CAP_CANDY    0x27\n")
edit("include/event_scripts.h", "extern const u8 LittlerootTown_EventScript_FindMissedRunningShoes[];\n",
     "extern const u8 LittlerootTown_EventScript_FindMissedRunningShoes[];\nextern const u8 LittlerootTown_EventScript_FindLevelCapCandy[];\n")
F = "src/field_control_avatar.c"
edit(F, "static bool8 TryStartStepCountScript(u16 metatileBehavior)\n{\n", '''// NERY's gift: the Level Cap Candy turns up in the Bag on the first step after getting the starter.
static bool32 ShouldFindLevelCapCandy(void)
{
    if (!FlagGet(FLAG_SYS_POKEMON_GET) || FlagGet(FLAG_RECEIVED_LEVEL_CAP_CANDY))
        return FALSE;
    if (gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB) && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB))
        return FALSE;
    if (CurrentBattlePyramidLocation() != PYRAMID_LOCATION_NONE)
        return FALSE;
    return CheckBagHasSpace(ITEM_LEVEL_CAP_CANDY, 1);
}

static bool8 TryStartStepCountScript(u16 metatileBehavior)
{
''')
STEP = "            ScriptContext_SetupScript(LittlerootTown_EventScript_FindMissedRunningShoes);\n            return TRUE;\n        }\n"
edit(F, STEP, STEP + "        if (ShouldFindLevelCapCandy())\n        {\n"
     "            ScriptContext_SetupScript(LittlerootTown_EventScript_FindLevelCapCandy);\n            return TRUE;\n        }\n")
s = open(F, encoding="utf-8").read()
for h in ["battle_pyramid.h", "item.h"]:
    if f'#include "{h}"' not in s:
        s = s.replace('#include "bike.h"\n', f'#include "{h}"\n#include "bike.h"\n', 1)
        assert f'#include "{h}"' in s
open(F, "w", encoding="utf-8").write(s)
edit("data/maps/LittlerootTown/scripts.inc", "LittlerootTown_Text_NoteFromNery:\n", '''LittlerootTown_EventScript_FindLevelCapCandy::
	lockall
	msgbox LittlerootTown_Text_CandyFromNery, MSGBOX_DEFAULT
	giveitem ITEM_LEVEL_CAP_CANDY
	setflag FLAG_RECEIVED_LEVEL_CAP_CANDY
	msgbox LittlerootTown_Text_HowLevelCapCandyWorks, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

LittlerootTown_Text_CandyFromNery:
	.string "There's a big lollipop in the BAG,\\n"
	.string "with a note from NERY.\\p"
	.string "“{PLAYER}! Share this one with your\\n"
	.string "POKéMON, honey. It never runs out!”$"

LittlerootTown_Text_HowLevelCapCandyWorks:
	.string "One lick takes a POKéMON all the way\\n"
	.string "to your current level cap.\\p"
	.string "Your RARE CANDY still raises it\\n"
	.string "by just one level.$"

LittlerootTown_Text_NoteFromNery:
''')
print("Level Cap Candy: in")
