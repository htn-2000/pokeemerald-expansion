#include "global.h"
#include "brothers.h"
#include "battle.h"
#include "battle_main.h"
#include "battle_transition.h"
#include "data.h"
#include "event_data.h"
#include "pokemon.h"
#include "trainer_slide.h"
#include "constants/battle_ai.h"
#include "constants/battle_partner.h"
#include "constants/event_objects.h"
#include "constants/maps.h"
#include "constants/opponents.h"
#include "constants/songs.h"

// Heston's route is the original game. When the player picks Tate or Kip, the same maps and scripts
// run, and the tables below swap who stands there, which team they bring, what they say and which
// music plays. Nothing in this file has any effect while the player is Heston.

struct GraphicsRemap
{
    u16 mapId; // MAP_UNDEFINED matches every map
    u16 from;
    u16 to;
};

struct TrainerRemap
{
    u16 trainerId;
    u8 tate; // BROTHERS_TRAINER_*, BROTHERS_TRAINER_NONE keeps the original trainer
    u8 kip;
};

struct SongRemap
{
    u16 mapId;
    u16 from;
    u16 tate;
    u16 kip;
};

// Built by tools/brothers/build_lines.py. Ends with a NULL label.
struct TextRemap
{
    const u8 *label;
    const u8 *tate; // NULL keeps the original line
    const u8 *kip;
};

extern const struct TextRemap gBrothersTextRemaps[];

static const struct Trainer sBrothersTrainers[DIFFICULTY_COUNT][BROTHERS_TRAINERS_COUNT] =
{
#include "data/brothers_trainers.h"
};

static const u8 *const sPlayerCharacterNames[PLAYER_CHARACTER_COUNT] =
{
    [PLAYER_HESTON] = COMPOUND_STRING("HESTON"),
    [PLAYER_TATE]   = COMPOUND_STRING("TATE"),
    [PLAYER_KIP]    = COMPOUND_STRING("KIP"),
};

// In VAR_STARTER_MON order: grass, fire, water
static const u16 sBrothersStarters[PLAYER_CHARACTER_COUNT][3] =
{
    [PLAYER_TATE] = {SPECIES_TURTWIG, SPECIES_CHIMCHAR, SPECIES_PIPLUP},
    [PLAYER_KIP]  = {SPECIES_SNIVY, SPECIES_TEPIG, SPECIES_OSHAWOTT},
};

// The brothers' overworld sprites sit in these slots.
#define GFX_TATE   OBJ_EVENT_GFX_GLACIA
#define GFX_KIP    OBJ_EVENT_GFX_DRAKE
#define GFX_HESTON OBJ_EVENT_GFX_WALLACE

// The first match wins, so map-specific rows go above the general ones.
static const struct GraphicsRemap sGraphicsRemapsTate[] =
{
    {MAP_EVER_GRANDE_CITY_GLACIAS_ROOM, GFX_TATE,                      OBJ_EVENT_GFX_MOM}, // Nery
    {MAP_LAVARIDGE_TOWN,                GFX_TATE,                      GFX_KIP},
    {MAP_JAGGED_PASS,                   GFX_KIP,                       GFX_HESTON},
    {MAP_VICTORY_ROAD_1F,               OBJ_EVENT_GFX_RIVAL_AMBITION,  OBJ_EVENT_GFX_MAXIE},
    {MAP_UNDEFINED,                     GFX_TATE,                      GFX_HESTON},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_ADVENTURE, GFX_KIP},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_GLUTTONY,  GFX_KIP},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_SADNESS,   GFX_KIP},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_ANGER,     GFX_KIP},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_ENVY,      GFX_HESTON},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_ISOLATION, GFX_HESTON},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_BALL_OF_LIGHT,   GFX_HESTON},
};

static const struct GraphicsRemap sGraphicsRemapsKip[] =
{
    {MAP_EVER_GRANDE_CITY_DRAKES_ROOM,  GFX_KIP,                       OBJ_EVENT_GFX_MOM}, // Nery
    {MAP_SLATEPORT_CITY,                GFX_KIP,                       GFX_TATE},
    {MAP_JAGGED_PASS,                   GFX_KIP,                       GFX_HESTON},
    {MAP_MOSSDEEP_CITY_SPACE_CENTER_1F, GFX_KIP,                       GFX_TATE},
    {MAP_MOSSDEEP_CITY_SPACE_CENTER_2F, GFX_KIP,                       GFX_TATE},
    {MAP_MAUVILLE_CITY,                 GFX_TATE,                      GFX_HESTON},
    {MAP_VICTORY_ROAD_1F,               OBJ_EVENT_GFX_RIVAL_AMBITION,  OBJ_EVENT_GFX_MAXIE},
    {MAP_UNDEFINED,                     GFX_KIP,                       GFX_HESTON},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_ADVENTURE, GFX_TATE},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_GLUTTONY,  GFX_TATE},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_SADNESS,   GFX_TATE},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_ANGER,     GFX_TATE},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_ENVY,      GFX_HESTON},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_RIVAL_ISOLATION, GFX_HESTON},
    {MAP_UNDEFINED,                     OBJ_EVENT_GFX_BALL_OF_LIGHT,   GFX_HESTON},
};

#define RIVAL_TRAINERS(place, tateRow, kipRow)          \
    {TRAINER_MAY_##place##_TREECKO, tateRow, kipRow},    \
    {TRAINER_MAY_##place##_TORCHIC, tateRow, kipRow},    \
    {TRAINER_MAY_##place##_MUDKIP, tateRow, kipRow}

static const struct TrainerRemap sTrainerRemaps[] =
{
    RIVAL_TRAINERS(ROUTE_103, BROTHERS_TRAINER_KIP_ROUTE_103, BROTHERS_TRAINER_TATE_ROUTE_103),
    RIVAL_TRAINERS(RUSTBORO,  BROTHERS_TRAINER_KIP_ROUTE_104, BROTHERS_TRAINER_TATE_ROUTE_104),
    RIVAL_TRAINERS(ROUTE_110, BROTHERS_TRAINER_KIP_ROUTE_110, BROTHERS_TRAINER_TATE_ROUTE_110),
    RIVAL_TRAINERS(ROUTE_119, BROTHERS_TRAINER_KIP_ROUTE_119, BROTHERS_TRAINER_TATE_ROUTE_119),
    RIVAL_TRAINERS(LILYCOVE,  BROTHERS_TRAINER_HESTON_LILYCOVE, BROTHERS_TRAINER_HESTON_LILYCOVE),
    {TRAINER_WALLY_MAUVILLE,      BROTHERS_TRAINER_HESTON_MAUVILLE,    BROTHERS_TRAINER_HESTON_MAUVILLE},
    {TRAINER_WALLY_VR_1,          BROTHERS_TRAINER_QUOC_VICTORY_ROAD,  BROTHERS_TRAINER_QUOC_VICTORY_ROAD},
    {TRAINER_BRENDAN_PLACEHOLDER, BROTHERS_TRAINER_SHANA_VICTORY_ROAD, BROTHERS_TRAINER_SHANA_VICTORY_ROAD},
    {TRAINER_GLACIA,              BROTHERS_TRAINER_NERY_TATE,          BROTHERS_TRAINER_NONE},
    {TRAINER_DRAKE,               BROTHERS_TRAINER_KIP_ELITE_FOUR,     BROTHERS_TRAINER_NERY_KIP},
    {TRAINER_PARTNER(PARTNER_STEVEN), BROTHERS_TRAINER_NONE,           BROTHERS_TRAINER_PARTNER_TATE},
};

static const u16 sBrothersTrainerSongs[BROTHERS_TRAINERS_COUNT] =
{
    [BROTHERS_TRAINER_KIP_ROUTE_103]      = MUS_VS_KIP,
    [BROTHERS_TRAINER_KIP_ROUTE_104]      = MUS_VS_KIP,
    [BROTHERS_TRAINER_KIP_ROUTE_110]      = MUS_VS_KIP,
    [BROTHERS_TRAINER_KIP_ROUTE_119]      = MUS_VS_KIP,
    [BROTHERS_TRAINER_KIP_ELITE_FOUR]     = MUS_VS_KIP,
    [BROTHERS_TRAINER_TATE_ROUTE_103]     = MUS_VS_TATE,
    [BROTHERS_TRAINER_TATE_ROUTE_104]     = MUS_VS_TATE,
    [BROTHERS_TRAINER_TATE_ROUTE_110]     = MUS_VS_TATE,
    [BROTHERS_TRAINER_TATE_ROUTE_119]     = MUS_VS_TATE,
    [BROTHERS_TRAINER_HESTON_MAUVILLE]    = MUS_NOCTURNE20,
    [BROTHERS_TRAINER_HESTON_LILYCOVE]    = MUS_NOCTURNE20,
    [BROTHERS_TRAINER_QUOC_VICTORY_ROAD]  = MUS_WAVES_OF_THE_DANUBE,
    [BROTHERS_TRAINER_SHANA_VICTORY_ROAD] = MUS_WAVES_OF_THE_DANUBE,
};

// The mysterious rival's Nocturne belongs to Heston. A brother bursting in gets his own fanfare.
static const struct SongRemap sSongRemaps[] =
{
    {MAP_ROUTE103,      MUS_NOCTURNE20, MUS_ENCOUNTER_BRENDAN, MUS_ENCOUNTER_BRENDAN},
    {MAP_ROUTE104,      MUS_NOCTURNE20, MUS_ENCOUNTER_BRENDAN, MUS_ENCOUNTER_BRENDAN},
    {MAP_RUSTBORO_CITY, MUS_NOCTURNE20, MUS_ENCOUNTER_BRENDAN, MUS_ENCOUNTER_BRENDAN},
    {MAP_ROUTE110,      MUS_NOCTURNE20, MUS_ENCOUNTER_BRENDAN, MUS_ENCOUNTER_BRENDAN},
    {MAP_ROUTE119,      MUS_NOCTURNE20, MUS_ENCOUNTER_BRENDAN, MUS_ENCOUNTER_BRENDAN},
    {MAP_MAGMA_HIDEOUT_1F, MUS_VS_KIP, MUS_VS_KIP, MUS_VS_TATE},
    {MAP_VICTORY_ROAD_1F, MUS_NOCTURNE20, MUS_WAVES_OF_THE_DANUBE, MUS_WAVES_OF_THE_DANUBE},
};

static u32 GetCurrentMapId(void)
{
    return (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;
}

u32 GetPlayerCharacter(void)
{
    // The girl can only come from an old save, and she has no brother route.
    if (IS_FRLG || gSaveBlock2Ptr->playerGender != MALE || gSaveBlock2Ptr->playerCharacter >= PLAYER_CHARACTER_COUNT)
        return PLAYER_HESTON;
    return gSaveBlock2Ptr->playerCharacter;
}

void SetPlayerCharacter(u32 character)
{
    gSaveBlock2Ptr->playerGender = MALE;
    gSaveBlock2Ptr->playerCharacter = character;
}

const u8 *GetPlayerCharacterName(u32 character)
{
    return sPlayerCharacterNames[character];
}

// Returns SPECIES_NONE on Heston's route
u32 GetBrothersStarter(u32 starterId)
{
    return sBrothersStarters[GetPlayerCharacter()][starterId];
}

enum TrainerPicID GetPlayerCharacterTrainerPic(void)
{
    switch (GetPlayerCharacter())
    {
    case PLAYER_TATE:
        return TRAINER_PIC_ELITE_FOUR_GLACIA;
    case PLAYER_KIP:
        return TRAINER_PIC_ELITE_FOUR_DRAKE;
    default:
        return TRAINER_PIC_BRENDAN;
    }
}

enum PlayerGfx GetPlayerGfxFromGraphicsId(u16 graphicsId)
{
    switch (graphicsId)
    {
    case OBJ_EVENT_GFX_BRENDAN_NORMAL:
    case OBJ_EVENT_GFX_RIVAL_BRENDAN_NORMAL:
        return PLAYER_GFX_NORMAL;
    case OBJ_EVENT_GFX_BRENDAN_MACH_BIKE:
    case OBJ_EVENT_GFX_RIVAL_BRENDAN_MACH_BIKE:
        return PLAYER_GFX_MACH_BIKE;
    case OBJ_EVENT_GFX_BRENDAN_ACRO_BIKE:
    case OBJ_EVENT_GFX_RIVAL_BRENDAN_ACRO_BIKE:
        return PLAYER_GFX_ACRO_BIKE;
    case OBJ_EVENT_GFX_BRENDAN_SURFING:
    case OBJ_EVENT_GFX_RIVAL_BRENDAN_SURFING:
        return PLAYER_GFX_SURFING;
    case OBJ_EVENT_GFX_BRENDAN_FIELD_MOVE:
    case OBJ_EVENT_GFX_RIVAL_BRENDAN_FIELD_MOVE:
        return PLAYER_GFX_FIELD_MOVE;
    case OBJ_EVENT_GFX_BRENDAN_UNDERWATER:
        return PLAYER_GFX_UNDERWATER;
    case OBJ_EVENT_GFX_BRENDAN_FISHING:
        return PLAYER_GFX_FISHING;
    case OBJ_EVENT_GFX_BRENDAN_WATERING:
        return PLAYER_GFX_WATERING;
    case OBJ_EVENT_GFX_BRENDAN_DECORATING:
        return PLAYER_GFX_DECORATING;
    default:
        return PLAYER_GFX_COUNT;
    }
}

u16 RemapGraphicsIdForCharacter(u16 graphicsId)
{
    const struct GraphicsRemap *remaps;
    u32 i, count, mapId;

    switch (GetPlayerCharacter())
    {
    case PLAYER_TATE:
        remaps = sGraphicsRemapsTate;
        count = ARRAY_COUNT(sGraphicsRemapsTate);
        break;
    case PLAYER_KIP:
        remaps = sGraphicsRemapsKip;
        count = ARRAY_COUNT(sGraphicsRemapsKip);
        break;
    default:
        return graphicsId;
    }

    mapId = GetCurrentMapId();
    for (i = 0; i < count; i++)
    {
        if (remaps[i].from == graphicsId && (remaps[i].mapId == MAP_UNDEFINED || remaps[i].mapId == mapId))
            return remaps[i].to;
    }
    return graphicsId;
}

static u32 GetBrothersTrainerIndex(u16 trainerId)
{
    u32 i, character = GetPlayerCharacter();

    if (character == PLAYER_HESTON)
        return BROTHERS_TRAINER_NONE;

    for (i = 0; i < ARRAY_COUNT(sTrainerRemaps); i++)
    {
        if (sTrainerRemaps[i].trainerId == trainerId)
            return character == PLAYER_TATE ? sTrainerRemaps[i].tate : sTrainerRemaps[i].kip;
    }
    return BROTHERS_TRAINER_NONE;
}

// Returns NULL when the original trainer should be used.
const struct Trainer *GetBrothersTrainer(u16 trainerId)
{
    u32 index = GetBrothersTrainerIndex(trainerId);

    if (index == BROTHERS_TRAINER_NONE)
        return NULL;
    return &sBrothersTrainers[DIFFICULTY_NORMAL][index];
}

// Returns MUS_DUMMY when the original battle music should be used.
u16 GetBrothersBattleMusic(u16 trainerId)
{
    return sBrothersTrainerSongs[GetBrothersTrainerIndex(trainerId)];
}

u16 RemapSongForCharacter(u16 songId)
{
    u32 i, mapId, character = GetPlayerCharacter();

    if (character == PLAYER_HESTON)
        return songId;

    mapId = GetCurrentMapId();
    for (i = 0; i < ARRAY_COUNT(sSongRemaps); i++)
    {
        if (sSongRemaps[i].from == songId && sSongRemaps[i].mapId == mapId)
            return character == PLAYER_TATE ? sSongRemaps[i].tate : sSongRemaps[i].kip;
    }
    return songId;
}

const u8 *RemapTextForCharacter(const u8 *text)
{
    const struct TextRemap *remap;
    const u8 *replacement;
    u32 character = GetPlayerCharacter();

    if (character == PLAYER_HESTON)
        return text;

    for (remap = gBrothersTextRemaps; remap->label != NULL; remap++)
    {
        if (remap->label == text)
        {
            replacement = character == PLAYER_TATE ? remap->tate : remap->kip;
            return replacement != NULL ? replacement : text;
        }
    }
    return text;
}

// Quoc and Shana start this battle side by side but not together. What they say while it goes on
// is where they make up.
static const u8 *const sQuocVictoryRoadSlides[TRAINER_SLIDE_COUNT] =
{
    [TRAINER_SLIDE_BEFORE_FIRST_TURN] = COMPOUND_STRING("QUOC: SHANA, stay on your side.\nI've got this one.{PAUSE_UNTIL_PRESS}"),
    [TRAINER_SLIDE_ATTACKER_LANDS_FIRST_DOWN] = COMPOUND_STRING("QUOC: SHANA! Did you see that?\n…Your turn. I'll cover you.{PAUSE_UNTIL_PRESS}"),
    [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("QUOC: I should've listened to you\nyears ago, SHANA. There. I said it.{PAUSE_UNTIL_PRESS}"),
};

static const u8 *const sShanaVictoryRoadSlides[TRAINER_SLIDE_COUNT] =
{
    [TRAINER_SLIDE_BEFORE_FIRST_TURN] = COMPOUND_STRING("SHANA: That's what you said about\nthe volcano, QUOC.{PAUSE_UNTIL_PRESS}"),
    [TRAINER_SLIDE_DEFENDER_TAKES_FIRST_DOWN] = COMPOUND_STRING("SHANA: Oh! QUOC, watch my left.\n…Please.{PAUSE_UNTIL_PRESS}"),
    [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("SHANA: I missed this, QUOC.\nThe two of us, on the same side.{PAUSE_UNTIL_PRESS}"),
};

// Returns NULL when the original trainer's slides should be used.
const u8 *const *GetBrothersTrainerSlides(u16 trainerId)
{
    switch (GetBrothersTrainerIndex(trainerId))
    {
    case BROTHERS_TRAINER_QUOC_VICTORY_ROAD:
        return sQuocVictoryRoadSlides;
    case BROTHERS_TRAINER_SHANA_VICTORY_ROAD:
        return sShanaVictoryRoadSlides;
    default:
        return NULL;
    }
}

// The rival's entry in the PokéNav. Returns NULL for the mysterious rival.
const u8 *GetBrothersRivalMatchCallName(void)
{
    switch (GetPlayerCharacter())
    {
    case PLAYER_TATE:
        return sPlayerCharacterNames[PLAYER_KIP];
    case PLAYER_KIP:
        return sPlayerCharacterNames[PLAYER_TATE];
    default:
        return NULL;
    }
}

const u8 *GetBrothersRivalMatchCallDesc(void)
{
    switch (GetPlayerCharacter())
    {
    case PLAYER_TATE:
        return COMPOUND_STRING("HARD HEADED BROTHER");
    case PLAYER_KIP:
        return COMPOUND_STRING("HIGH FLYING BROTHER");
    default:
        return NULL;
    }
}

// specialvar VAR_RESULT: PLAYER_*
u16 Script_GetPlayerCharacter(void)
{
    return GetPlayerCharacter();
}
