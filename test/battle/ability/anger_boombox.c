#include "global.h"
#include "test/battle.h"

SINGLE_BATTLE_TEST("Anger Boombox doubles the next sound move after being hit, then wears off")
{
    s16 dmgBefore, dmgBoosted, dmgAfter;

    GIVEN {
        ASSUME(IsSoundMove(MOVE_OVERDRIVE));
        PLAYER(SPECIES_EXPLOUD) { Ability(ABILITY_ANGER_BOOMBOX); Speed(10); }
        OPPONENT(SPECIES_WOBBUFFET) { Ability(ABILITY_LIMBER); Speed(5); MaxHP(3000); HP(3000); }
    } WHEN {
        TURN { MOVE(player, MOVE_OVERDRIVE); MOVE(opponent, MOVE_SCRATCH); }
        TURN { MOVE(player, MOVE_OVERDRIVE); MOVE(opponent, MOVE_CELEBRATE); }
        TURN { MOVE(player, MOVE_OVERDRIVE); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &dmgBefore);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, opponent);
        HP_BAR(player);
        ABILITY_POPUP(player, ABILITY_ANGER_BOOMBOX);
        MESSAGE("Being hit by Scratch cranked up Exploud's volume!");
        HP_BAR(opponent, captureDamage: &dmgBoosted);
        HP_BAR(opponent, captureDamage: &dmgAfter);
    } THEN {
        EXPECT_MUL_EQ(dmgBefore, Q_4_12(2.0), dmgBoosted);
        EXPECT_EQ(dmgBefore, dmgAfter);
    }
}

SINGLE_BATTLE_TEST("Anger Boombox doesn't boost other moves, and they and status sound moves don't use it up")
{
    s16 plain, charged, sound, soundBoosted;
    enum Move filler;

    PARAMETRIZE { filler = MOVE_SWIFT; }
    PARAMETRIZE { filler = MOVE_SCREECH; }

    GIVEN {
        ASSUME(!IsSoundMove(MOVE_SWIFT));
        ASSUME(IsSoundMove(MOVE_SCREECH));
        PLAYER(SPECIES_EXPLOUD) { Ability(ABILITY_ANGER_BOOMBOX); Speed(10); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(5); MaxHP(3000); HP(3000); }
    } WHEN {
        TURN { MOVE(player, MOVE_SWIFT); }
        TURN { MOVE(player, MOVE_SNARL, WITH_RNG(RNG_SECONDARY_EFFECT, FALSE)); MOVE(opponent, MOVE_SCRATCH); }
        TURN { MOVE(player, MOVE_SWIFT); }
        TURN { MOVE(player, filler); }
        TURN { MOVE(player, MOVE_SNARL, WITH_RNG(RNG_SECONDARY_EFFECT, FALSE)); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &plain);
        HP_BAR(opponent, captureDamage: &sound);
        ABILITY_POPUP(player, ABILITY_ANGER_BOOMBOX);
        HP_BAR(opponent, captureDamage: &charged);
        ANIMATION(ANIM_TYPE_MOVE, filler, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SNARL, player);
        HP_BAR(opponent, captureDamage: &soundBoosted);
    } THEN {
        EXPECT_EQ(plain, charged);
        EXPECT_MUL_EQ(sound, Q_4_12(2.0), soundBoosted);
    }
}

SINGLE_BATTLE_TEST("Anger Boombox doesn't trigger behind a Substitute")
{
    GIVEN {
        PLAYER(SPECIES_EXPLOUD) { Ability(ABILITY_ANGER_BOOMBOX); Speed(10); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(5); }
    } WHEN {
        TURN { MOVE(player, MOVE_SUBSTITUTE); MOVE(opponent, MOVE_SCRATCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, opponent);
        NOT ABILITY_POPUP(player, ABILITY_ANGER_BOOMBOX);
    }
}
