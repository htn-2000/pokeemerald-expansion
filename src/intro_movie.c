#include "global.h"
#include "gpu_regs.h"
#include "intro_movie.h"
#include "m4a.h"
#include "main.h"
#include "malloc.h"
#include "palette.h"
#include "scanline_effect.h"
#include "sprite.h"
#include "task.h"
#include "title_screen.h"
#include "constants/songs.h"

/*
    The opening of Pokemon Family Emerald. It plays between the credits screen and the title screen, in place of
    Emerald's own intro (src/intro.c, which is still there but no longer started).

    graphics/intro_movie/movie.bin is made by the opening-scene folder in family-emerald-2.0/ (2.0) or
    family-emerald-kit/ (me-only game); see the README there. It holds
    MOVIE_FRAMES pictures of 240x160 pixels in 256 colors, two vblanks each, for the two pages of video mode 4:

    u32 offset of the pixel chunks
    One picture after another:
        u8  flags         bit 0: a new palette follows, bit 1: fade to white (else black), bits 3-7: fade strength 0-16
        u16 palette[256]  only with bit 0
        u16 number of new 8x8 blocks this picture takes from the pixel chunks
        commands, until all 600 blocks are done. Low 6 bits: number of blocks - 1. High 2 bits:
            0: leave alone (this page already has them)
            1: copy from the picture on screen, at the same offset as the last copy
            2: the same, but a new offset follows (s8 x, s8 y)
            3: take the next new blocks
    Pixel chunks: u16 size, then an LZ4 block of CHUNK_SIZE pixels. A size of 0 ends the list.

    The pixels are unpacked ahead of time into a ring buffer whenever there is time left, because the first picture of
    a new shot needs all 600 blocks at once.
*/

#define MOVIE_FRAMES     1528
#define VBLANKS_PER_FRAME   2
#define BATTLE_SONG_FRAME 1048 // Tate's entrance. mus_intro ends here
#define TITLE_LEAD_VBLANKS  8 // the title screen needs this long to start its song

#define RING_SIZE      0x10000 // must match the LZ4 history
#define LAST_UNPACK_LINE   150
#define CHUNK_SIZE        1024
#define BLOCKS_WIDE         30
#define BLOCKS_TOTAL       600
#define PAGE_HWORDS_WIDE   120
#define DISPCNT_SECOND_PAGE 0x0010

struct IntroMovie
{
    const u8 *src;
    const u8 *chunk;
    u8 *ring;
    u32 written;   // pixels unpacked so far
    u32 read;      // pixels used so far
    vu32 vblanks;
    u16 decoded;   // pictures decoded so far
    vu16 shown;    // pictures shown so far
    u16 palette[PLTT_SIZE / 2 / sizeof(u16)];
    u8 newPalette;
    vu8 ready;     // the back page waits to be shown
    u8 page;       // page on screen
    u8 fade;
    u8 started;
};

static EWRAM_DATA struct IntroMovie *sMovie = NULL;

static const u8 sMovieData[] = INCBIN_U8("graphics/intro_movie/movie.bin");

static void CB2_IntroMovie(void);
static void VBlankCB_IntroMovie(void);

// These two are copied to the stack and run from there, because a picture has to be ready within two vblanks.
// Don't place them in .iwram: that leaves too little stack for the rest of the game.
ARM_FUNC __attribute__((noinline, no_reorder, optimize("-O2"))) static const u8 *UnpackChunk(const u8 *src, u8 *ring, u32 pos)
{
    u32 size = src[0] | (src[1] << 8);
    const u8 *end;
    u8 *dest = &ring[pos]; // chunks divide the ring evenly, so writing never wraps halfway

    src += 2;
    end = src + size;
    while (TRUE)
    {
        u32 token = *src++;
        u32 count = token >> 4;
        u32 from, extra;
        const u8 *copy;

        if (count == 15)
        {
            do
            {
                extra = *src++;
                count += extra;
            } while (extra == 255);
        }
        for (; count >= 4; count -= 4)
        {
            dest[0] = src[0];
            dest[1] = src[1];
            dest[2] = src[2];
            dest[3] = src[3];
            dest += 4;
            src += 4;
        }
        while (count-- != 0)
            *dest++ = *src++;
        if (src >= end)
            return src;

        from = src[0] | (src[1] << 8);
        src += 2;
        from = ((dest - ring) - from) & (RING_SIZE - 1);
        count = token & 15;
        if (count == 15)
        {
            do
            {
                extra = *src++;
                count += extra;
            } while (extra == 255);
        }
        count += 4;
        copy = &ring[from];
        if (from + count > RING_SIZE)
        {
            u32 first = RING_SIZE - from;

            count -= first;
            while (first-- != 0)
                *dest++ = *copy++;
            copy = ring;
        }
        for (; count >= 4; count -= 4)
        {
            dest[0] = copy[0];
            dest[1] = copy[1];
            dest[2] = copy[2];
            dest[3] = copy[3];
            dest += 4;
            copy += 4;
        }
        while (count-- != 0)
            *dest++ = *copy++;
    }
}

ARM_FUNC __attribute__((noinline, no_reorder, optimize("-O2"))) static const u8 *DrawBlocks(const u8 *src, u16 *back, const u16 *front, const u8 *ring, u32 read)
{
    u32 block = 0, bx = 0;
    u16 *dest = back;
    s32 offset = 0;

    while (block < BLOCKS_TOTAL)
    {
        u32 command = *src++;
        u32 count = (command & 63) + 1;

        block += count;
        command >>= 6;
        if (command == 2)
        {
            s32 x = (s8)src[0];
            s32 y = (s8)src[1];

            offset = y * PAGE_HWORDS_WIDE * 2 + x;
            src += 2;
        }
        do
        {
            u32 row;

            if (command == 3)
            {
                u16 *d = dest;

                for (row = 0; row < 8; row++)
                {
                    const u16 *s = (const u16 *)&ring[read]; // blocks are 64 bytes, so they never wrap halfway

                    d[0] = s[0];
                    d[1] = s[1];
                    d[2] = s[2];
                    d[3] = s[3];
                    d += PAGE_HWORDS_WIDE;
                    read = (read + 8) & (RING_SIZE - 1);
                }
            }
            else if (command != 0)
            {
                u16 *d = dest;
                u32 from = (u32)front + ((u32)dest - (u32)back) + offset;
                const u16 *s = (const u16 *)(from & ~1);

                if (from & 1)
                {
                    for (row = 0; row < 8; row++)
                    {
                        u32 a = s[0], b = s[1], c = s[2];

                        d[0] = (a >> 8) | (b << 8);
                        a = s[3];
                        d[1] = (b >> 8) | (c << 8);
                        b = s[4];
                        d[2] = (c >> 8) | (a << 8);
                        d[3] = (a >> 8) | (b << 8);
                        d += PAGE_HWORDS_WIDE;
                        s += PAGE_HWORDS_WIDE;
                    }
                }
                else
                {
                    for (row = 0; row < 8; row++)
                    {
                        d[0] = s[0];
                        d[1] = s[1];
                        d[2] = s[2];
                        d[3] = s[3];
                        d += PAGE_HWORDS_WIDE;
                        s += PAGE_HWORDS_WIDE;
                    }
                }
            }
            dest += 4;
            if (++bx == BLOCKS_WIDE)
            {
                bx = 0;
                dest += PAGE_HWORDS_WIDE * 7;
            }
        } while (--count != 0);
    }
    return src;
}

typedef const u8 *(*UnpackFunc)(const u8 *src, u8 *ring, u32 pos);
typedef const u8 *(*DrawFunc)(const u8 *src, u16 *back, const u16 *front, const u8 *ring, u32 read);

ARM_FUNC __attribute__((noinline, no_reorder)) static const u8 *CallUnpackChunk(const u8 *src, u8 *ring, u32 pos, UnpackFunc func)
{
    return func(src, ring, pos);
}

ARM_FUNC __attribute__((noinline, no_reorder)) static const u8 *CallDrawBlocks(const u8 *src, u16 *back, const u16 *front, const u8 *ring, u32 read, DrawFunc func)
{
    return func(src, back, front, ring, read);
}

#define FUNC_BUFFER_SIZE(funcStart, funcEnd) (((u32)(funcEnd) - (u32)(funcStart) + 3) / 4)

static bool32 CanUnpackChunk(void)
{
    return (sMovie->chunk[0] | sMovie->chunk[1]) != 0
        && sMovie->written - sMovie->read <= RING_SIZE - CHUNK_SIZE;
}

static void UnpackNextChunk(UnpackFunc unpack)
{
    sMovie->chunk = CallUnpackChunk(sMovie->chunk, sMovie->ring, sMovie->written & (RING_SIZE - 1), unpack);
    sMovie->written += CHUNK_SIZE;
}

static void DecodeNextFrame(UnpackFunc unpack, DrawFunc draw)
{
    const u8 *src = sMovie->src;
    u16 *pages[2] = {(u16 *)VRAM, (u16 *)(VRAM + 0xA000)};
    u32 flags = *src++;
    u32 newPixels;

    sMovie->fade = flags;
    sMovie->newPalette = FALSE;
    if (flags & 1)
    {
        u32 i;

        // the data is not aligned
        for (i = 0; i < ARRAY_COUNT(sMovie->palette); i++)
            sMovie->palette[i] = src[i * 2] | (src[i * 2 + 1] << 8);
        sMovie->newPalette = TRUE;
        src += PLTT_SIZE / 2;
    }
    newPixels = (src[0] | (src[1] << 8)) * 64;
    src += 2;
    while (sMovie->written - sMovie->read < newPixels)
        UnpackNextChunk(unpack);
    sMovie->src = CallDrawBlocks(src, pages[sMovie->page ^ 1], pages[sMovie->page], sMovie->ring, sMovie->read & (RING_SIZE - 1), draw);
    sMovie->read += newPixels;
    sMovie->decoded++;
    sMovie->ready = TRUE;
}

static void PrepareFrames(void)
{
    u32 unpack[FUNC_BUFFER_SIZE(UnpackChunk, DrawBlocks)];
    u32 draw[FUNC_BUFFER_SIZE(DrawBlocks, CallUnpackChunk)];
    u32 now;

    CpuCopy32(UnpackChunk, unpack, sizeof(unpack));
    CpuCopy32(DrawBlocks, draw, sizeof(draw));

    if (!sMovie->ready && sMovie->decoded < MOVIE_FRAMES)
        DecodeNextFrame((UnpackFunc)unpack, (DrawFunc)draw);

    // Use the rest of this frame to unpack ahead
    now = sMovie->vblanks;
    while (sMovie->vblanks == now && REG_VCOUNT < LAST_UNPACK_LINE && CanUnpackChunk())
        UnpackNextChunk((UnpackFunc)unpack);
}

static void VBlankCB_IntroMovie(void)
{
    if (sMovie == NULL || !sMovie->started)
        return;

    if (sMovie->ready && sMovie->vblanks >= sMovie->shown * VBLANKS_PER_FRAME)
    {
        u32 strength = sMovie->fade >> 3;

        sMovie->page ^= 1;
        REG_DISPCNT = DISPCNT_MODE_4 | DISPCNT_BG2_ON | (sMovie->page ? DISPCNT_SECOND_PAGE : 0);
        if (sMovie->newPalette)
            DmaCopy16(3, sMovie->palette, (void *)PLTT, PLTT_SIZE / 2);
        REG_BLDCNT = BLDCNT_TGT1_BG2 | BLDCNT_TGT1_BD | ((sMovie->fade & 2) ? BLDCNT_EFFECT_LIGHTEN : BLDCNT_EFFECT_DARKEN);
        REG_BLDY = strength;
        sMovie->shown++;
        sMovie->ready = FALSE;
    }
    sMovie->vblanks++;
}

void CB2_InitIntroMovie(void)
{
    SetVBlankCallback(NULL);
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDALPHA, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    ScanlineEffect_Stop();
    ResetTasks();
    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetPaletteFade();
    DmaFill16(3, 0, (void *)VRAM, VRAM_SIZE);
    DmaFill32(3, 0, (void *)OAM, OAM_SIZE);
    DmaFill16(3, 0, (void *)PLTT, PLTT_SIZE);
    SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(0));
    SetGpuReg(REG_OFFSET_BG2PA, 0x100);
    SetGpuReg(REG_OFFSET_BG2PB, 0);
    SetGpuReg(REG_OFFSET_BG2PC, 0);
    SetGpuReg(REG_OFFSET_BG2PD, 0x100);
    SetGpuReg(REG_OFFSET_BG2X_L, 0);
    SetGpuReg(REG_OFFSET_BG2X_H, 0);
    SetGpuReg(REG_OFFSET_BG2Y_L, 0);
    SetGpuReg(REG_OFFSET_BG2Y_H, 0);

    sMovie = AllocZeroed(sizeof(*sMovie));
    if (sMovie != NULL)
        sMovie->ring = AllocZeroed(RING_SIZE);
    if (sMovie == NULL || sMovie->ring == NULL)
    {
        TRY_FREE_AND_SET_NULL(sMovie);
        SetMainCallback2(CB2_InitTitleScreen);
        return;
    }
    sMovie->src = sMovieData + 4;
    sMovie->chunk = sMovieData + (sMovieData[0] | (sMovieData[1] << 8) | (sMovieData[2] << 16));
    SetVBlankCallback(VBlankCB_IntroMovie);
    EnableInterrupts(INTR_FLAG_VBLANK);
    PrepareFrames();
    SetMainCallback2(CB2_IntroMovie);
}

static void EndIntroMovie(void)
{
    SetVBlankCallback(NULL);
    // Black until the title screen takes over
    REG_DISPCNT = 0;
    *(u16 *)PLTT = 0;
    Free(sMovie->ring);
    FREE_AND_SET_NULL(sMovie);
    SetMainCallback2(CB2_InitTitleScreen);
}

static void CB2_IntroMovie(void)
{
    if (!sMovie->started)
    {
        m4aSongNumStart(MUS_INTRO);
        sMovie->started = TRUE;
        return;
    }
    if (JOY_NEW(KEYS_MASK) || sMovie->vblanks >= MOVIE_FRAMES * VBLANKS_PER_FRAME - TITLE_LEAD_VBLANKS)
    {
        EndIntroMovie();
        return;
    }
    // shown counts the picture on screen too, so this is the vblank it appeared in
    if (sMovie->shown == BATTLE_SONG_FRAME + 1 && sMovie->started == 1)
    {
        m4aSongNumStart(MUS_INTRO_BATTLE);
        sMovie->started = 2;
    }
    PrepareFrames();
}
