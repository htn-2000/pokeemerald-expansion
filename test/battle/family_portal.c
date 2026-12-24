#include "global.h"
#include "event_data.h"
#include "script_pokemon_util.h"
#include "test/battle.h"

// Pokemon Family Emerald: a portal Pokemon can't knock itself out.

WILD_BATTLE_TEST("Portal: recoil, crash and Struggle leave a portal Pokemon at 1 HP")
{
    u32 move, hp;

    PARAMETRIZE(move = MOVE_STRUGGLE,       hp = 1);
    PARAMETRIZE(move = MOVE_STRUGGLE,       hp = 50);
    PARAMETRIZE(move = MOVE_BRAVE_BIRD,     hp = 1);
    PARAMETRIZE(move = MOVE_BRAVE_BIRD,     hp = 10);
    PARAMETRIZE(move = MOVE_STEEL_BEAM,     hp = 1);
    PARAMETRIZE(move = MOVE_STEEL_BEAM,     hp = 50);
    PARAMETRIZE(move = MOVE_CHLOROBLAST,    hp = 1);
    PARAMETRIZE(move = MOVE_CHLOROBLAST,    hp = 50);

    GIVEN {
        FLAG_SET(FLAG_PORTAL_BATTLE);
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(900); HP(900); }
        OPPONENT(SPECIES_MEW) { MaxHP(400); HP(hp); }
    } WHEN {
        TURN { MOVE(opponent, move); }
        TURN { MOVE(opponent, move); } // the battle goes on, still at 1 HP
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, opponent);
        HP_BAR(player);
        ANIMATION(ANIM_TYPE_MOVE, move, opponent);
        HP_BAR(player);
    } THEN {
        EXPECT_EQ(opponent->hp, 1);
    }
}

WILD_BATTLE_TEST("Portal: other wild Pokemon still faint from recoil")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(900); HP(900); }
        OPPONENT(SPECIES_MEW) { MaxHP(400); HP(50); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_STRUGGLE); }
    } SCENE {
        MESSAGE("The wild Mew fainted!");
    }
}

WILD_BATTLE_TEST("Portal: you still take recoil and can knock the portal Pokemon out")
{
    GIVEN {
        FLAG_SET(FLAG_PORTAL_BATTLE);
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(400); HP(400); }
        OPPONENT(SPECIES_MEW) { MaxHP(400); HP(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_STRUGGLE); }
    } SCENE {
        MESSAGE("The wild Mew fainted!");
    } THEN {
        EXPECT_EQ(player->hp, 300);
    }
}

TEST("Portal: no portal Pokemon knows a move that makes it faint")
{
    static const struct { u16 species; u8 level; } sPortalMons[] =
    {
        {SPECIES_JIRACHI, 65}, {SPECIES_TING_LU, 65}, {SPECIES_RAIKOU, 50},
    };
    struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][0];

    for (u32 i = 0; i < ARRAY_COUNT(sPortalMons); i++)
    {
        CreateScriptedWildMon(sPortalMons[i].species, sPortalMons[i].level, ITEM_NONE);
        RemovePortalSelfKOMoves();
        for (u32 slot = 0; slot < MAX_MON_MOVES; slot++)
        {
            enum Move move = GetMonData(mon, MON_DATA_MOVE1 + slot);
            EXPECT_NE(move, MOVE_NONE);
            EXPECT_NE(move, MOVE_HEALING_WISH);
            EXPECT_NE(move, MOVE_MEMENTO);
            EXPECT_GT(GetMonData(mon, MON_DATA_PP1 + slot), 0);
        }
    }
}
