# New songs for the parts that still play stock Emerald music (started 2026-12-26)
STATUS: installed in me-only 1.1.9 and 2.0.12 (Heston, 2026-12-26: "Go ahead"). songs.json holds the final install list (mus_desert's file is mus_route111), ../song-places.py the code spots (Elite Four win, Weather Institute, Jagged Pass, follower gym reactions). The "not in any game" notes below are history. Full list and directions: the doc "Vanilla music list".
`vlib.py` + one `<song>.py` each -> `mus_<song>.mid` (run `python3 <song>.py`; it also writes build/). Voicegroup custom_brothers, `-E -R50 -V100`, 8 notes, no new samples. Previews: ../previews/vanilla/.
To install after approval: songs.json entry with `replace` = the stock id: route101 = mus_route101, oldale = mus_oldale, woods = mus_petalburg_woods, route104 = mus_route104,
rustboro = mus_rustboro, pokecenter = mus_poke_center, vs_wild = mus_vs_wild, vs_trainer = mus_vs_trainer. Priority 0 for maps, 1 for battles.
tools/: rig.py records songs and solo parts from the real game (scratch clone; intro_movie.c patched to play the song number in gPrevMagic), ref.py measures existing songs. Their paths need editing.
Shapes (for the no-two-alike rule): route101 view changes every 8 bars, two tunes fit together at the end | oldale one more player per verse, leave one by one | woods clearing in the middle, no climax |
route104 open water, then verse a minor third up | rustboro call passed upward, one quiet window, all at once | pokecenter no build | vs_wild pounce, stalk, sudden major, half step up | vs_trainer duel, clock stare-down, heroic tune held back.
All original, by Claude for Heston. route101 uses the hum from the rival/opening themes, in major.

## Emotion map (2026-12-26)
Every song follows https://claude.ai/artifact/NimFDc9kqiDATmVNkHcTch (emotion, recipe, returning tunes). Proposed switches to make when installing, not done yet, need Heston's OK:
- JaggedPass/map.json: MUS_PETALBURG_WOODS -> MUS_MT_CHIMNEY (it follows Quoc's reveal).
- src/overworld.c, IsInfiltratedWeatherInstitute branch: MUS_MT_CHIMNEY -> MUS_ENCOUNTER_AQUA (the Space Center already does this with MUS_ENCOUNTER_MAGMA).

## Batch 2 (2026-12-26, drafts, not in any game)
Install (`replace`): surf = mus_surf, route110 = mus_route110, slateport = mus_slateport, museum = mus_oceanic_museum, chimney = mus_mt_chimney. Priority 0.
Not fully original: surf quotes Saturday Night Waltz (1928, same source as mus_saturday_waltz), museum quotes Handel HWV 432 in the cello and flute (same source as mus_passacaglia), chimney uses the bells and first theme of Rachmaninoff Concerto 2 (same source as mus_rach2). All other notes by Claude.
Shapes: surf two swells, one fiddle in a far key, sudden third home into the widest water | route110 marching, rain, 16 bars of major that slip back to minor | slateport stall to stall, haggling with stops, opens onto the sea |
museum innocent waltz, same chord circle started where Handel starts it, guide carries on | chimney heartbeat throughout, only the heart left, bells on top of you, no resolution.

## Batch 3 (2026-12-26, drafts, not in any game)
Batches 1 and 2: Heston said "these are good - keep them and keep going" (2026-12-26). Not yet told to put them in a game.
Install (`replace`): dewford = mus_dewford, fallarbor = mus_fallarbor, sootopolis = mus_sootopolis, pacifidlog = mus_lilycove (Pacifidlog uses the old Lilycove id; Lilycove itself has its own custom id), desert = mus_desert, route113 = mus_route113, route119 = mus_route119, route120 = mus_route120, route122 = mus_route122, gym = mus_gym.
Quotes: sootopolis = Saturday Night Waltz (both strains); route120 = Handel HWV 432 + Rachmaninoff Concerto 2, first theme; route122 = first line of the Londonderry Air (Danny Boy, traditional). The rest is original (Claude).
Shapes: dewford rests are the song | fallarbor one player, a better memory, one minor chord | sootopolis three solos, then one phrase together | pacifidlog two mallets out of step until the wind drops | desert near, answered from the horizon, a mirage |
route113 density of flakes | route119 rain never stops, major in the middle, last chord major | route120 she speaks, he speaks, both at once, once in major | route122 hymn with holes | gym never reaches its home chord.

## Pokemon Center and Poke Mart stay stock (Heston 2026-12-26)
"I like the philosophy on keeping pokemon centers identifiable and pokemarts, let's keep those tracks" (coordinator's reading: keep the ORIGINAL Emerald songs). Do not install pokecenter.py; it is kept only as a set-aside draft. No Mart song.

## Batch 4 (2026-12-26, drafts, not in any game)
Install (`replace`): ship = mus_abandoned_ship, tomb = mus_sealed_chamber, underwater = mus_underwater, safari = mus_safari_zone, bike = mus_cycling, vs_rayquaza = mus_vs_rayquaza (priority 1), vs_regi = mus_vs_regi (priority 1), meteor = mus_cave_of_origin (only Meteor Falls and unused maps still use that id), newmauville = mus_mt_pyre (only New Mauville uses that id now).
Quotes: underwater = Handel HWV 432; ship = our own Salt Wind in minor. The rest is original (Claude). vs_regi is in 7/8 (midi_tool.py now writes 7/8 for beats_per_bar 3.5).
Shapes: meteor call and farther echo | newmauville starting up, power cut | ship forgets the dance, tries lower, remembers it in major | tomb mostly air | underwater sinking then rising | safari sneak and freeze | bike gears, hands off |
vs_rayquaza starts at full height, less and less ground, dive | vs_regi assembled part by part, one blinking light, then perfect.

## Gyms, second direction (2026-12-26, drafts, not in any game)
Heston on the first try (eight different songs, now in gyms_first_try/, do not install): "different direction. Start from the gym song itself for everything. Then, weave in some of the key instruments. Don't make it sound totally like the gym leader's theme."
gymsong.py = "Before the Leader" reworked harder, once per gym, with one or two leader instruments: mus_gym1_salman ... mus_gym8_meggie (map, 134) and mus_gymfight1_salman ... 8 (the gym's trainers, 164). Leaders keep their own themes.
Voicegroup custom_gym (custom_gym.inc here = custom_brothers + oud 104, dan tranh 107, world hand drums 112): copy to sound/voicegroups/ and add an .include after custom_brothers in sound/voice_groups.inc. It adds no samples.
Install as NEW song ids with add-song.py: gym songs with --map (Lavaridge 1F + B1F and Sootopolis 1F + B1F are two maps each), priority 0; fights with --trainer for every trainer of that gym except the leader, priority 1. All original (Claude).
ship.py is version 2: a steady waltz (Heston: version 1 was off beat). Avoid written-in stumbles.

## Batch 5: the last 40 (2026-12-26, drafts, not in any game)
With these every stock song on Heston's list has a draft, except the Pokemon Center and Poke Mart, which stay stock.
Install (`replace`): birch_lab = mus_birch_lab, school = mus_school, lily_museum = mus_lilycove_museum, game_corner = mus_game_corner, trick_house = mus_trick_house, contest_lobby = mus_contest_lobby, contest = mus_contest (and mus_link_contest_p1..p4), contest_results = mus_contest_results, contest_winner = mus_contest_winner, tents = mus_b_tower_rs, cable_car = mus_cable_car, sailing = mus_sailing,
win_wild = mus_victory_wild, caught = mus_caught, win_trainer = mus_victory_trainer, win_leader = mus_victory_gym_leader, win_evil = mus_victory_aqua_magma, win_champion = mus_victory_league,
follow_me = mus_follow_me, help = mus_help, weather = mus_abnormal_weather, rayquaza_arrives = mus_rayquaza_appears, evolution = mus_evolution (the short mus_evolution_intro stays stock), roulette = mus_roulette, the_end = mus_end,
spot_boy = mus_encounter_male, spot_girl = mus_encounter_girl, spot_woman = mus_encounter_female, spot_tough = mus_encounter_intense, spot_cool = mus_encounter_cool, spot_swimmer = mus_encounter_swimmer, spot_hiker = mus_encounter_hiker, spot_twins = mus_encounter_twins, spot_rich = mus_encounter_rich, spot_suspicious = mus_encounter_suspicious, spot_reporter = mus_encounter_interviewer, spot_elite_four = mus_encounter_elite_four, spot_family = mus_encounter_may AND mus_encounter_brendan.
By map: hideout = Route121_SafariZoneEntrance and the SecretBase_* maps (stock id mus_fortree), kindness = Route104_PrettyPetalFlowerShop and Route104_MrBrineysHouse (stock id mus_petalburg). Check what else still uses those two ids before using replace.
rayquaza_arrives and the_end play once (no loop markers); check both against the scene length when installing.
Quotes: birch_lab and spot_family = Goin' Home (Dvorak); weather = Handel HWV 432 + Rachmaninoff Concerto 2; win_evil = Handel HWV 432. The hum resolves in win_champion and the_end.
