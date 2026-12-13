---
name: emerald-music
description: Use when Heston names a song or scene for his Emerald hack's music, asks for new/custom music, or wants a MIDI converted and put in the game.
---

# Emerald hack: add a song

The kit lives in `/mnt/project-files/emerald-setup/music/` (README.md explains every file). Heston runs scripts himself: deliver the finished `.mid`, the plan, a `songs.json` entry and the license-log row, plus run steps. Never push to his repo unless asked.

## 1. Check the license first (sources.md)
- OK: public-domain compositions (classical, folk) in an openly licensed file (Mutopia, OpenGameArt, Wikimedia Commons, music21 corpus), Heston's or friends' own MIDIs, or an original tune you compose.
- Not OK: other games' soundtracks (VGMusic/Khinsider fan MIDIs), pop songs, BitMidi or unlicensed "free MIDI" sites. If he names one of these, say so plainly and offer a public-domain or original alternative in the same mood.
- CC BY / BY-SA: needs a credit line in the log.

## 2. Get a MIDI
- Mutopia (works from the cloud; the website itself is blocked but GitHub isn't):
  ```
  git clone --depth 1 --filter=blob:none --sparse https://github.com/MutopiaProject/MutopiaProject.git mutopia
  cd mutopia && git ls-tree -r --name-only HEAD ftp/<ComposerCode> | grep -i <piece>
  git sparse-checkout set ftp/<ComposerCode>/<Opus>
  ```
  Read the `.ly` header for `license`/`copyright` and the maintainer. Then `apt install lilypond`, `convert-ly -e file.ly`, `lilypond -dno-print-pages file.ly` (layout errors are harmless if a `.midi` comes out; the file needs a `\midi {}` block).
- An uploaded MIDI: files Heston uploads are in `/mnt/project-files/uploads/hearth/` (no extension). Ask where it came from if it's not his own.
- Original: write the notes with mido directly (melody, bass, chords, drums on separate tracks).

## 3. Arrange (this is the "AI" step)
`pip install mido`, then `python3 midi_tool.py inspect source.mid`. Write `songs/<song>/plan.json` (format in README.md):
- Pick the slice that loops cleanly: end right before a return to the opening key/figure (often the end of an exposition or a repeat sign). Set `tempo_bpm` (battle themes ~150-180).
- Max 10 parts. Emerald mixes only 5 sampled notes at once: keep sampled parts at `max_poly` 1-2, and put lead/bass on chip voices (80/81 square, 87 wave) which are free. Use `"hats": false` + a `hats` part (noise chip) to save a sampled voice.
- Piano music: top line → lead + piano, lower hand top note → piano, lower hand bottom note → bass, long notes (`min_len`) → strings pad, add generated drums for battles.
- Run `python3 midi_tool.py arrange plan.json mus_<name>.mid`; heed the voice-budget warning.

## 4. Install, build, preview
- Add an entry to `songs.json` (`name`, `mid`, and `trainer` ids and/or `map` folder names; `replace` to overwrite an existing song) and a row to the license log in `sources.md`.
- Test in a cloud clone: `git clone --depth 1 https://github.com/htn-2000/pokeemerald-expansion`, `apt install gcc-arm-none-eabi binutils-arm-none-eabi libnewlib-arm-none-eabi libpng-dev`, `python3 /mnt/project-files/emerald-setup/music/install-music.py`, `make -j$(nproc)` (first build ~20-30 min).
- Preview audio: `apt install libmgba-dev`, then from the built repo `bash /mnt/project-files/emerald-setup/music/preview/make-preview.sh MUS_<NAME> 60 /mnt/project-files/emerald-setup/music/previews/<name>.wav`. It records the real GBA output. Attach the WAV (or convert to .mp3 with ffmpeg if installed) so Heston can listen. Listen-check yourself by looking at levels (no silence, no clipping).
- Trainer ids: Champion Heston = TRAINER_WALLACE (other renamed cast: see rename-cast.sh and team_drafts.py). Map folder names: data/maps/.

## 5. Report
One short message: what plays where, the license, a link to the preview, and the run step (`python3 <kit>/install-music.py` then `make`).
