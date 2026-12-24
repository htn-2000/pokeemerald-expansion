# Handoff: seven rival themes + Champion theme
`songs-entries.json` holds the eight songs.json entries (mid, voicegroup, volume 100, reverb 50, priority 1, trainer ids). All eight were previewed with exactly these settings and the 8-note limit.

## Where each plays
| Song | Fight | Heston's route (both games) | Tate's and Kip's routes (2.0) |
|---|---|---|---|
| mus_rival_adventure | Route 103 | TRAINER_BRENDAN/MAY_ROUTE_103_* | not used (brother is the rival, keeps MUS_VS_TATE/KIP) |
| mus_rival_gluttony | Route 104, and the Rustboro copy | *_RUSTBORO_* (both scripts use these ids) | not used |
| mus_rival_sadness | Route 110 | *_ROUTE_110_* | not used |
| mus_rival_envy | Mauville | TRAINER_WALLY_MAUVILLE | BROTHERS_TRAINER_HESTON_MAUVILLE |
| mus_rival_anger | Route 119 | *_ROUTE_119_* | not used |
| mus_rival_isolation | Lilycove | *_LILYCOVE_* | BROTHERS_TRAINER_HESTON_LILYCOVE |
| mus_rival_ambition | Victory Road entrance | TRAINER_WALLY_VR_1 | not used (Quoc + Shana double battle there) |
| mus_rival_champion | Champion | TRAINER_WALLACE | TRAINER_WALLACE (same fight on all three routes) |

- 2.0: change the two MUS_NOCTURNE20 rows of sBrothersTrainerSongs in src/brothers.c. The trainer hooks alone do not cover those routes.
- Remove the 32 trainer ids from mus_nocturne20 and TRAINER_WALLACE from mus_nimrod. Keep both songs: Nocturne 20 stays in the map scenes (all its `playbgm` lines and the sSongRemaps rows), Nimrod stays at the family scene in the Champion's Room (`playbgm MUS_NIMROD`). TRAINER_WALLY_VR_2 (post-game) is not a rival fight.

## Instruments
- Seven themes: `rival-instruments/custom_rival.inc` + its wavs + world kick, snare, reese_36, supersaw, darbuka_tek/ka, tamb. Keysplits: supersaw, rival_power (see scratch-setup.py).
- Champion: `champion-instruments/custom_champ.inc` + `keysplits_champ.inc` + its wavs + the orchestra, rival and world samples (see champion-instruments/scratch-install.py).
- Please keep both as their own voicegroups. Moving the seven themes to a merged set would change their strings, horn, piano and choir, and they have not been balanced for that.

## Licenses
- Compositions: original, by Claude for Heston. Exception: champion quotes the opening theme of Rachmaninoff's Piano Concerto No. 2 (1901, public domain), written out by Claude, no edition or MIDI file used.
- champ_lobrass_*, champ_hibrass_*, champ_bdrum, champ_gong, champ_anvil: made from VSCO 2 Community Edition (github.com/sgossner/VSCO-2-CE), CC0.
- champ_choir_*, rival_*: synthesized by gen_champ.py / gen_rival.py, no recordings.

## Not tested
None of the eight has been in a real battle. The Champion briefly asks for 9 notes at once (about 4 of its 368 beats); a 12-note recording gave the same section levels within 1 dB.

# Addition, in 2.0.6 (Heston approved 2026-12-24): lighter Heston theme for Tate's and Kip's routes
`spar.py` -> `mus_rival_spar.mid`, preview `previews/originals/heston_rival_light.mp3`. Volume 100, reverb 50, priority 1, voicegroup `custom_spar` (champion-instruments/custom_spar.inc: custom_champ with the dan tranh on program 107; uses no new samples).
Song id mus_big_brother (songs-2.0.json). Hook: BOTH BROTHERS_TRAINER_HESTON_MAUVILLE and BROTHERS_TRAINER_HESTON_LILYCOVE in sBrothersTrainerSongs (src/brothers.c), replacing envy and isolation there only. Heston's route and the Champion fight do not change.
Composition original. Tested in both real fights; never asks for more than 8 notes.
