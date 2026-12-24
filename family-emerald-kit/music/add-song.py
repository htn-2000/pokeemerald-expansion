#!/usr/bin/env python3
"""add-song.py - put a game-ready MIDI into pokeemerald-expansion and (optionally) choose where it plays.

Run from your pokeemerald-expansion folder:
  python3 add-song.py --mid songs/champion_heston/mus_vs_champion_heston.mid --name mus_vs_champion_heston \
      --trainer TRAINER_WALLACE
Options:
  --name mus_xxx        song id (lowercase, starts with mus_). Becomes MUS_XXX in the code.
  --replace mus_yyy     overwrite an existing song's music instead of adding a new id (everything that played
                        mus_yyy now plays the new tune). Without this a new song id is added.
  --trainer TRAINER_X   that trainer's battles use this song (repeatable)
  --trainer-class TRAINER_CLASS_X   every trainer of that class uses this song (single --trainer songs win)
  --map MapName         that map's background music becomes this song (repeatable; folder name in data/maps)
  --playbgm 'data/maps/X/scripts.inc@@<script line>'   start the song mid-scene, right before that script line
  --voicegroup custom_gm   the instrument set (the custom_world, custom_orch... sets need instruments.py first)
  --volume 80 --reverb 50 --priority 1   mid2agb settings (defaults match Emerald's battle themes)
Safe to run again: it updates its own entries instead of adding duplicates.
"""
import argparse, os, re, shutil, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--mid", required=True); ap.add_argument("--name", required=True)
ap.add_argument("--replace"); ap.add_argument("--trainer", action="append", default=[])
ap.add_argument("--map", action="append", default=[])
ap.add_argument("--trainer-class", action="append", default=[], dest="trainer_class",
                help="every trainer of this class (TRAINER_CLASS_X) uses this song, unless a --trainer song is set for them")
ap.add_argument("--playbgm", action="append", default=[],
                help="FILE@@LINE: in a map script, start this song just before the first line equal to LINE")
ap.add_argument("--volume", type=int, default=80); ap.add_argument("--reverb", type=int, default=50)
ap.add_argument("--priority", type=int, default=1); ap.add_argument("--voicegroup", default="custom_gm")
ap.add_argument("--no-exact-gate", action="store_true", help="leave out mid2agb's -E (note lengths rounded like the previews)")
a = ap.parse_args()

if not os.path.exists("include/constants/songs.h"):
    sys.exit("Run this from your pokeemerald-expansion folder.")
name = a.name.lower()
if not re.fullmatch(r"mus_[a-z0-9_]+", name): sys.exit("--name must look like mus_something")
target = (a.replace or name).lower()
CONST = target.upper()

def rw(path, fn):
    s = open(path, encoding="utf-8").read(); n = fn(s)
    if n != s: open(path, "w", encoding="utf-8", newline="\n").write(n); print("  updated", path)

# 1. the instrument set (voicegroup)
if a.voicegroup == "custom_gm":
    shutil.copy(os.path.join(HERE, "custom_gm.inc"), "sound/voicegroups/custom_gm.inc")
    rw("sound/voice_groups.inc", lambda s: s if "custom_gm.inc" in s else s.rstrip("\n") + '\n.include "sound/voicegroups/custom_gm.inc"\n')

# 2. the MIDI + its mid2agb settings
shutil.copy(a.mid, f"sound/songs/midi/{target}.mid"); print(f"  copied -> sound/songs/midi/{target}.mid")
gate = "" if a.no_exact_gate else "-E "
cfg_line = f"{target}.mid: {gate}-R{a.reverb} -G_{a.voicegroup} -V{a.volume:03d} -P{a.priority}"
def cfg(s):
    lines = [l for l in s.split("\n") if not l.startswith(f"{target}.mid:")]
    while lines and lines[-1] == "": lines.pop()
    return "\n".join(lines + [cfg_line]) + "\n"
rw("sound/songs/midi/midi.cfg", cfg)
stale = f"sound/songs/midi/{target}.s"     # force mid2agb to rerun
if os.path.exists(stale): os.remove(stale)

# 3. a new song id (skipped with --replace)
if not a.replace:
    def songs_h(s):
        if re.search(rf"#define {CONST}\s", s): return s
        end = int(re.search(r"#define END_MUS\s+(\d+)", s).group(1))
        new = end + 1
        def bump(m):
            v = int(m.group(2)); return m.group(1) + str(v + 1 if v > end and v < 0x7FFF else v)
        head, tail = s.split("#define END_MUS", 1)
        tail = re.sub(r"(#define PH_\w+\s+)(\d+)", bump, tail)
        tail = re.sub(r"^(\s+)\d+", rf"\g<1>{new}", tail, count=1)
        return head + f"#define {CONST:<27} {new} // added by add-song.py\n\n#define END_MUS" + tail
    rw("include/constants/songs.h", songs_h)
    rw("sound/song_table.inc", lambda s: s if re.search(rf"song {target},", s) else
       s.replace("\tsong ph_trap_blend,", f"\tsong {target}, MUSIC_PLAYER_BGM, 0\n\tsong ph_trap_blend,", 1))

    # the night-music table is one entry short for the last song id; make room so new songs are safe on maps
    rw("src/overworld.c", lambda s: s.replace("sNightMusicTable[END_MUS - START_MUS] =", "sNightMusicTable[END_MUS - START_MUS + 1] ="))

# 4. where it plays
for tr in a.trainer:
    tag = f"// add-song.py: {tr}"
    line = (f"        if (!(gBattleTypeFlags & (BATTLE_TYPE_FRONTIER | BATTLE_TYPE_TRAINER_HILL))\n"
            f"         && TRAINER_BATTLE_PARAM.opponentA == {tr}) {tag}\n            return {CONST};\n")
    def poke(s):
        s = re.sub(rf"        if \(!\(gBattleTypeFlags[^\n]*\n[^\n]*{re.escape(tag)}\n[^\n]*\n", "", s)
        i = s.index("trainerClass = GetTrainerClassFromId(TRAINER_BATTLE_PARAM.opponentA);")
        j = s.index("        switch (trainerClass)\n", i)
        k = s.find("// add-song.py class:", i, j)       # single-trainer songs go before class-wide ones
        if k != -1: j = s.rindex("\n        if (", i, k) + 1
        return s[:j] + line + s[j:]
    rw("src/pokemon.c", poke)
for tc in a.trainer_class:
    tag = f"// add-song.py class: {tc}"
    line = (f"        if (!(gBattleTypeFlags & (BATTLE_TYPE_FRONTIER | BATTLE_TYPE_TRAINER_HILL))\n"
            f"         && trainerClass == {tc}) {tag}\n            return {CONST};\n")
    def pokec(s):
        s = re.sub(rf"        if \(!\(gBattleTypeFlags[^\n]*\n[^\n]*{re.escape(tag)}\n[^\n]*\n", "", s)
        i = s.index("trainerClass = GetTrainerClassFromId(TRAINER_BATTLE_PARAM.opponentA);")
        j = s.index("        switch (trainerClass)\n", i)
        return s[:j] + line + s[j:]
    rw("src/pokemon.c", pokec)
for m in a.map:
    p = f"data/maps/{m}/map.json"
    if not os.path.exists(p): sys.exit(f"no map folder {p}")
    rw(p, lambda s: re.sub(r'"music": "[A-Z0-9_]+"', f'"music": "{CONST}"', s, count=1))
for spec in a.playbgm:
    path, anchor = spec.split("@@", 1)
    anchor = anchor.strip()
    def hook(s):
        lines = s.split("\n")
        cmd = f"\tplaybgm {CONST}, FALSE"
        for i, l in enumerate(lines):
            if l.strip() == anchor:
                if i and lines[i - 1] == cmd: return s
                lines.insert(i, cmd); return "\n".join(lines)
        sys.exit(f"line not found in {path}: {anchor} (run the scene's script first?)")
    rw(path, hook)
print(f"Done: {CONST} is in. Build with: make -j$(nproc)")
