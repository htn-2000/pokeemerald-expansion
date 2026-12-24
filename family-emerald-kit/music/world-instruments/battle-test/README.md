# Battle test of 8 sampled notes at once (2026-12-24)
Scratch debug build of 1.1.2 (full-build 47aa3591) plus the replay tools' testrom.patch and test-only.patch here. Never ship that build.
battle.py plays one real battle with a chosen song and note limit and prints: share of frames where the game fell behind, sound time (average/worst),
held notes cut off, notes refused for lack of a free voice, and how often a sound effect used a chip channel. results-2026-12-24.txt has the 55 runs.
Finding: no added slowdown at 8 (same as today's songs at 5), and refused notes fall from up to several hundred to near zero for most songs.
The one code change needed is SOUND_MODE_MAXCHN 5 -> 8 in m4aSoundInit (src/m4a.c). Tested in an emulator, not on real hardware.
bgm.py asks the game which song every trainer gets, for each player character (it needs a TestDumpBgm hook); maps.py visits maps and reads the song playing.
results-2026-12-24-all-songs.txt = every battle song of v1.1.3 in real battles at 8 notes.
