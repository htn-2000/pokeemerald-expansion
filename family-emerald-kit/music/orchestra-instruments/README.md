# Orchestral instruments (in the game since v1.1.3 / v2.0.3)
Owned by the thread "Enrich existing music with new instruments". 47 recordings, 0.79 MB in the game, all CC0 (VSCO 2 CE and VCSL by Versilian Studios).
`custom_orch.inc` = the custom_gm set with these programs replaced (best note range in brackets):
1 grand piano (28-94) | 19 pipe organ with upper ranks (42-94) | 20 organ pedal (24-45) | 40 solo violin (55-88) | 41 violin section (55-90) |
42/43 cello section (36-67) | 44 tremolo violins (52-84) | 45 pizzicato (38-68) | 47 timpani (36-52) | 48/49 full strings, celli low and violins high (36-90) | 60 horn (45-68).
There is no choir: neither library has one, so 52 is still Emerald's.
To install: wavs into sound/direct_sound_samples, a DirectSoundWaveData_<name> entry for each in sound/direct_sound_data.inc, keysplits_orch.inc appended to
sound/keysplit_tables.inc, custom_orch.inc in sound/voicegroups plus an .include in sound/voice_groups.inc, and `-G_custom_orch` in midi.cfg.
Piano: the envelope supplies the decay, so quiet notes come from velocity. The samples are made for the values in custom_orch.inc; don't change them.
`orch_samples.py` rebuilds the samples (50 s). `enrich.py KIT` re-orchestrates finished songs into songs/<song>/orch/.
Notes at once: arrangements use up to 8 (the limit in the game). At today's limit of 5 they lose under 1 dB overall and still play.
custom_remix.inc = custom_orch plus the kit (0), reese bass (38) and supersaw (39) from ../world-instruments. Used by songs/isle_remix.
custom_boss.inc = custom_remix plus the kit (0) and distorted guitars (28 muted, 29 lead, 30 power chord) of ../rival-instruments. Used by songs/boss_quoc, boss_shana, boss_tomas, boss_tracey (shared helper songs/boss_lib.py). Needs the rival_*.wav samples, the drum set and guitar entries at the top of custom_rival.inc, and the rival_power keysplit.
custom_orch2.inc = custom_orch plus 7 more recorded instruments (27 samples, 0.46 MB in the game, same CC0 libraries): 46 harp (45-85) | 56 trumpet (55-82) |
57 trombone (43-67) | 59 muted trumpet (59-80) | 66 tenor sax (55-79) | 71 clarinet (50-80) | 73 flute (66-88). Include it after custom_orch.inc and add keysplits_orch2.inc.
Used by enrich2.py (needs enrich.py beside it): songs zarathustra, rach2_adagio, danny_boy, entertainer, rhapsody_town -> songs/<song>/orch/.
custom_brothers.inc = custom_boss plus the winds, brass and harp of custom_orch2, and an anvil (key 62 in the drum kit; bros_anvil.wav, synthesized by anvil.py). Used by songs/boss_tate and songs/boss_kip.
