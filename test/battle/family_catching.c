#include "global.h"
#include "pokemon.h"
#include "safari_zone.h"
#include "test/battle.h"

// Pokemon Family Emerald: easier legendaries, False Swipe at level 1, longer Safari Zone games.

WILD_BATTLE_TEST("Family Emerald: catch odds of the raised catch rates")
{
    u32 recordedOdds, species, status, hp, expectedOdds;

    PARAMETRIZE(species = SPECIES_RAIKOU,     hp = 300, status = STATUS1_NONE,      expectedOdds = 4);
    PARAMETRIZE(species = SPECIES_RAIKOU,     hp = 1,   status = STATUS1_NONE,      expectedOdds = 12);
    PARAMETRIZE(species = SPECIES_RAIKOU,     hp = 1,   status = STATUS1_PARALYSIS, expectedOdds = 18);
    PARAMETRIZE(species = SPECIES_RAIKOU,     hp = 1,   status = STATUS1_SLEEP,     expectedOdds = 30);
    PARAMETRIZE(species = SPECIES_CHIEN_PAO,  hp = 300, status = STATUS1_NONE,      expectedOdds = 10);
    PARAMETRIZE(species = SPECIES_CHARMANDER, hp = 300, status = STATUS1_NONE,      expectedOdds = 74);
    PARAMETRIZE(species = SPECIES_GREAT_TUSK, hp = 300, status = STATUS1_NONE,      expectedOdds = 50);

    GIVEN {
        WITH_CONFIG(B_MISSING_BADGE_CATCH_MALUS, GEN_7);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(species) { Level(50); MaxHP(300); HP(hp); Status1(status); }
    } WHEN {
        TURN { USE_ITEM(player, ITEM_ULTRA_BALL); }
    } SCENE {
        CATCHING_CHANCE(&recordedOdds);
    } THEN {
        EXPECT_EQ(expectedOdds, recordedOdds);
    }
}

TEST("Family Emerald: False Swipe is a level 1 move wherever it is a level-up move")
{
    u32 i, species, count = 0;

    for (species = SPECIES_NONE + 1; species < NUM_SPECIES; species++)
    {
        const struct LevelUpMove *learnset;
        if (!IsSpeciesEnabled(species))
            continue;
        learnset = GetSpeciesLevelUpLearnset(species);
        for (i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
        {
            if (learnset[i].move != MOVE_FALSE_SWIPE)
                continue;
            EXPECT_EQ(learnset[i].level, 1);
            count++;
        }
    }
    EXPECT_GE(count, 200);
}

TEST("Family Emerald: a Safari Zone game lasts 1,000 steps")
{
    EnterSafariMode();
    EXPECT_EQ(gSafariZoneStepCounter, 1000);
    ExitSafariMode();
}
