# Custom music kit

Turns a MIDI into a song the game can play, and decides where it plays (a trainer battle or a map).

## How GBA music works (short version)

- The game doesn't play recordings. It plays **note data** (like a MIDI) through Emerald's built-in instrument samples, plus the Game Boy's 4 chip channels (two square waves, one wave, one noise). That's why every song sounds "GBA".
- Up to **10 parts** per song. Only **5 sampled notes** can sound at once (plus 1 per chip channel), so big piano chords get thinned out.
- A song loops between a start marker and an end marker.

## Files

| File | What it does |
|---|---|
| `custom_gm.inc` | One instrument set (a "voicegroup") laid out like General MIDI: program 1 = piano, 33 = bass, 48 = strings, 56 = trumpet, 73 = flute, 80/81 = chip square, 87 = chip wave bass, program 0 = drum kit. Built only from Emerald's own samples. |
| `midi_tool.py inspect song.mid` | Lists what's in a MIDI: parts, instruments, note ranges, how many notes play at once. |
| `midi_tool.py arrange plan.json out.mid` | Builds the game version from a **plan**: which source parts go to which instrument, tempo, which bars to keep, where the loop is, extra drums. |
| `ly_to_midi.py` | Reads the notes out of LilyPond sheet-music files into a MIDI **without running LilyPond** (downloaded .ly files can contain code). |
| `add-song.py` | Copies the result into your pokeemerald-expansion folder, registers the song, and hooks it to a trainer or map. Hooks: `--trainer`, `--trainer-class TRAINER_CLASS_X` (a whole class; single-trainer songs still win), `--map`, or `--playbgm 'data/maps/X/scripts.inc@@<script line>'` to start a song mid-scene. Safe to run twice. |
| `sources.md` | Where to find music you're allowed to use, and the **license log** for every song in the game. |
| `songs/<song>/` | One folder per song: the source MIDI, the plan, and the finished `.mid`. |

## Run it (Champion Heston test track)

In your Fedora (WSL) terminal, from your pokeemerald-expansion folder:

```
pip install mido
K=/path/to/emerald-setup/music
python3 $K/add-song.py --mid $K/songs/champion_heston/mus_vs_champion_heston.mid \
    --name mus_vs_champion_heston --trainer TRAINER_WALLACE
make -j$(nproc)
```

`TRAINER_WALLACE` is Champion Heston's slot. You only need `pip install mido` if you'll run `midi_tool.py` yourself; `add-song.py` needs nothing extra. To add every song in `songs.json` at once: `python3 $K/install-music.py` (run-all.sh does this as its last step).

## Plan file format (`plan.json`)

```json
{
  "source": "source.mid",          // MIDI next to the plan
  "tempo_bpm": 168,                // quarter notes per minute in the game
  "beats_per_bar": 4,
  "start_beat": 0, "end_beat": 256, // the slice of the source to keep (beats are quarter notes)
  "loop_start_beat": 0,            // where the loop jumps back to (after an intro, if any)
  "transpose": 0,                  // semitones, for all melodic parts
  "tracks": [                      // up to 10
    {"name": "lead", "from": [1], "program": 80, "pick": "top", "max_poly": 1, "volume": 60, "pan": -10},
    {"name": "bass", "from": [2], "program": 87, "pick": "bottom", "max_poly": 1, "octave": -1},
    {"name": "pad",  "from": [1,2], "program": 48, "min_len": 0.75, "max_poly": 1},
    {"name": "drums", "generate": "drums", "pattern": "battle", "crash_every": 8, "fill_every": 8, "hats": false},
    {"name": "hats",  "generate": "hats", "program": 127}
  ]
}
```

Whole-song extras: `"tempo_map": [[beat, bpm], ...]` for slow-downs, `"dynamics": [[beat, velocity], ...]` for a loudness curve (overrides note velocities; a part can opt out with `"ignore_dynamics": true`).

Per part: `from` = source track numbers (from `inspect`), `channel` = only that MIDI channel, `pick` = `top` / `bottom` / `below_top` / `all` notes of each chord, `max_poly` = most notes at once, `note_range`, `min_len` (keep only notes this long, in beats: good for pads), `octave`, `volume` 0-127, `pan` -64..63, `velocity_scale`, `velocity_min`, `staccato` (cut notes to this many beats). Drum patterns: `battle`, `rock`, `halftime`, `march`. A source drum track (MIDI channel 10) works as-is with `"program": 0`.

## Instruments and the 8-note setting (v1.1.3 / v2.0.3)
`install-music.py` first runs `instruments.py` (and last `song-places.py`: Elite Four win song, Weather Institute, Jagged Pass, gym reactions), which adds the recorded and synthesized instruments in `world-instruments/`,
`orchestra-instruments/`, `rival-instruments/` and `champion-instruments/`, and lets the music play 8 sampled notes at once
instead of 5. In `songs.json`, `voicegroup` picks a song's instrument set (`custom_world`, `custom_orch`, `custom_boss`...).
Each song was balanced on its own set, so don't move one to another set without listening to it again.
For 2.0 (branch `brothers-playable`), run `install-music.py songs-2.0.json`: it adds Nery's theme and leaves the Champion's
Room scene as 2.0 has it. The brothers' own fights are chosen in `src/brothers.c`.
