# New instruments (in the game since v1.1.3 / v2.0.3)
Oud, supersaw, reese bass, kick, snare: synthesized by gen_samples.py. Darbuka, tambourine: Versilian Community Sample Library (github.com/sgossner/VCSL, CC0).
custom_world.inc = the custom_gm set with program 0 (kit: 36 kick, 38 snare, 60 doum, 62 tek, 64 ka, 65 tambourine), 104 (oud), 38 (reese bass), 39 (supersaw) replaced.
Installing also needs, in the game folder: the wavs in sound/direct_sound_samples, a DirectSoundWaveData_<name> entry each in sound/direct_sound_data.inc,
keysplits in sound/keysplit_tables.inc (oud, 24: splits 53/60/67/108; supersaw, 24: 68/108), and an .include in sound/voice_groups.inc.
Size: about 107 KB for all 13. Measured 2026-12-24 on the full-build branch: 6.2 MB free of 32 MB.
Mixer time (share of a frame, average / worst): 5 notes 14.8% / 20.6%, 8 notes 18.8% / 29.8%, 10 notes 20.3% / 35.1%, 12 notes 21.1% / 40.4%. Vivaldi Winter at 5 notes: 16.7% / 21.9%.
The limit is SOUND_MODE_MAXCHN in src/m4a.c m4aSoundInit. Measured with music only (intro), not yet in a real battle.

## How previews are made (scratch copy of the game, nothing pushed)
1. Compose with `../band.py` (Song: form, put, harm, cut), write plan.json, arrange with `../midi_tool.py`.
2. In the scratch game: empty song slots `mus_prev_00..65` made with add-song.py, with `-G_custom_world -V100 -R50 -P1` in midi.cfg.
3. Scratch-only code: src/m4a.c takes the note limit (SOUND_MODE_MAXCHN) from a constant that patch.py can change in the ROM; src/main.c times m4aSoundMain in scanlines; src/intro.c plays the song number in gPrevMagic. Nothing else in the sound engine changed: 13379 Hz, 8-bit, master volume 12, reverb as before.
4. stems.py + meas.py: solo loudness of every part, over time. rec.sh / final.sh: record the real output with mGBA. `CH=8` sets the note limit. Paths in these scripts are the thread's own and need editing.
The game uses 8 since v1.1.3 / v2.0.3; battle-test/ has the test.

Update 2026-12-24, later: added an 808-style cowbell (key 56) and two congas (61, 63), synthesized, about 11 KB. custom_world.inc now also points programs 1, 19, 20, 40-45, 47-49 and 60
at the recordings in ../orchestra-instruments/, so it needs those wavs, data entries and keysplits too. The *_v3 songs use this combined set.
Also added: dan tranh (program 107, keysplit tranh, 24: splits 68/74/80/108), four VCSL recordings (CC0) corrected to concert pitch, about 52 KB.
World and orchestra samples together: about 0.94 MB of the 6.2 MB that was free.
