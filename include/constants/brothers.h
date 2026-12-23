#ifndef GUARD_CONSTANTS_BROTHERS_H
#define GUARD_CONSTANTS_BROTHERS_H

// Which brother the player chose in Birch's opening speech (gSaveBlock2Ptr->playerCharacter).
// Heston has to stay 0: that is what every v1.x save file holds.
#define PLAYER_HESTON          0
#define PLAYER_TATE            1
#define PLAYER_KIP             2
#define PLAYER_CHARACTER_COUNT 3

// Trainers that only exist on Tate's and Kip's routes, see src/data/brothers_trainers.party.
// They replace a Heston-route trainer when a battle starts, and share that trainer's id and defeat flag.
#define BROTHERS_TRAINER_NONE              0
#define BROTHERS_TRAINER_KIP_ROUTE_103     1
#define BROTHERS_TRAINER_KIP_ROUTE_104     2
#define BROTHERS_TRAINER_KIP_ROUTE_110     3
#define BROTHERS_TRAINER_KIP_ROUTE_119     4
#define BROTHERS_TRAINER_TATE_ROUTE_103    5
#define BROTHERS_TRAINER_TATE_ROUTE_104    6
#define BROTHERS_TRAINER_TATE_ROUTE_110    7
#define BROTHERS_TRAINER_TATE_ROUTE_119    8
#define BROTHERS_TRAINER_HESTON_MAUVILLE   9
#define BROTHERS_TRAINER_HESTON_LILYCOVE  10
#define BROTHERS_TRAINER_QUOC_VICTORY_ROAD 11
#define BROTHERS_TRAINER_SHANA_VICTORY_ROAD 12
#define BROTHERS_TRAINER_NERY_TATE        13
#define BROTHERS_TRAINER_NERY_KIP         14
#define BROTHERS_TRAINER_KIP_ELITE_FOUR   15
#define BROTHERS_TRAINER_PARTNER_TATE     16
#define BROTHERS_TRAINERS_COUNT           17

#endif // GUARD_CONSTANTS_BROTHERS_H
