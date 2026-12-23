#ifndef GUARD_BROTHERS_H
#define GUARD_BROTHERS_H

#include "constants/brothers.h"
#include "constants/trainers.h"

struct Trainer;

enum PlayerGfx
{
    PLAYER_GFX_NORMAL,
    PLAYER_GFX_MACH_BIKE,
    PLAYER_GFX_ACRO_BIKE,
    PLAYER_GFX_SURFING,
    PLAYER_GFX_FIELD_MOVE,
    PLAYER_GFX_UNDERWATER,
    PLAYER_GFX_FISHING,
    PLAYER_GFX_WATERING,
    PLAYER_GFX_DECORATING,
    PLAYER_GFX_COUNT,
};

u32 GetPlayerCharacter(void);
void SetPlayerCharacter(u32 character);
const u8 *GetPlayerCharacterName(u32 character);
u32 GetBrothersStarter(u32 starterId);
enum TrainerPicID GetPlayerCharacterTrainerPic(void);
enum PlayerGfx GetPlayerGfxFromGraphicsId(u16 graphicsId);
u16 RemapGraphicsIdForCharacter(u16 graphicsId);
const struct Trainer *GetBrothersTrainer(u16 trainerId);
u16 GetBrothersBattleMusic(u16 trainerId);
u16 RemapSongForCharacter(u16 songId);
const u8 *RemapTextForCharacter(const u8 *text);
const u8 *const *GetBrothersTrainerSlides(u16 trainerId);
const u8 *GetBrothersRivalMatchCallName(void);
const u8 *GetBrothersRivalMatchCallDesc(void);
u16 Script_GetPlayerCharacter(void);

#endif // GUARD_BROTHERS_H
