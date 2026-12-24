#!/usr/bin/env python3
"""instruments.py - add every recorded and synthesized instrument to the game (run from your pokeemerald-expansion folder).

Copies the samples and voicegroups of world-, orchestra-, rival- and champion-instruments/, adds their keysplits, and
lets the music play 8 sampled notes at once instead of 5. install-music.py runs this first. Safe to run again.
The sets stay separate (custom_world, custom_rival...) because each song was balanced on its own set.
"""
import glob, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDERS = ["world-instruments", "orchestra-instruments", "rival-instruments", "champion-instruments"]
VOICEGROUPS = ["orchestra-instruments/custom_orch", "orchestra-instruments/custom_orch2", "world-instruments/custom_world",
               "orchestra-instruments/custom_remix", "rival-instruments/custom_rival", "orchestra-instruments/custom_boss",
               "orchestra-instruments/custom_brothers", "champion-instruments/custom_champ"]
KEYSPLITS = ["world-instruments/keysplits_world.inc", "orchestra-instruments/keysplits_orch.inc",
             "orchestra-instruments/keysplits_orch2.inc", "champion-instruments/keysplits_champ.inc"]
MAX_NOTES = 8
# Sets only 2.0 uses: install-music.py names them here when it is given songs-2.0.json.
VOICEGROUPS += sys.argv[1:]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    if not os.path.exists(path) or read(path) != text:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print("  updated", path)


def blocks(text, keyword):
    """Split an .inc into (name, text) at every line that starts with `keyword`; comments above a block stay with it."""
    parts = re.split(rf"(?m)^(?=(?:@[^\n]*\n)*{keyword} )", text)
    out = []
    for p in parts:
        m = re.search(rf"(?m)^{keyword} (\w+)", p)
        if m:
            out.append((m.group(1), p.strip("\n") + "\n"))
    return out


def bare(text):
    """The block without comments and spacing, for comparing two definitions."""
    return [re.sub(r"\s+", " ", l.split("@")[0]).strip() for l in text.splitlines() if l.split("@")[0].strip()]


def main():
    if not os.path.exists("include/constants/songs.h"):
        sys.exit("Run this from your pokeemerald-expansion folder.")

    data = read("sound/direct_sound_data.inc")
    for folder in FOLDERS:
        for wav in sorted(glob.glob(os.path.join(HERE, folder, "*.wav"))):
            name = os.path.basename(wav)[:-4]
            shutil.copy(wav, "sound/direct_sound_samples/")
            if f"DirectSoundWaveData_{name}::" not in data:
                data = data.rstrip("\n") + (f"\n\n\t.align 2\nDirectSoundWaveData_{name}::\n"
                                            f"\t.incbin \"sound/direct_sound_samples/{name}.bin\"\n")
    write("sound/direct_sound_data.inc", data)

    splits = read("sound/keysplit_tables.inc")
    for path in KEYSPLITS:
        for name, text in blocks(read(os.path.join(HERE, path)), "keysplit"):
            if not re.search(rf"(?m)^keysplit {name},", splits):
                splits = splits.rstrip("\n") + "\n\n" + text
    write("sound/keysplit_tables.inc", splits)

    # Several sets carry the same helper groups (orch_piano_keysplit...): the first file to define one keeps it.
    seen = {}
    index = read("sound/voice_groups.inc")
    for path in VOICEGROUPS:
        name = os.path.basename(path)
        kept = []
        for group, text in blocks(read(os.path.join(HERE, path + ".inc")), "voice_group"):
            if group not in seen:
                seen[group] = bare(text)
                kept.append(text)
            elif seen[group] != bare(text):
                sys.exit(f"{path}.inc: voice_group {group} differs from an earlier set's")
        write(f"sound/voicegroups/{name}.inc", "\n".join(kept))
        if f"/{name}.inc" not in index:
            index = index.rstrip("\n") + f'\n.include "sound/voicegroups/{name}.inc"\n'
    write("sound/voice_groups.inc", index)

    m4a = read("src/m4a.c")
    new, count = re.subn(r"\(\d+ << SOUND_MODE_MAXCHN_SHIFT\)", f"({MAX_NOTES} << SOUND_MODE_MAXCHN_SHIFT)", m4a)
    if count != 1:
        sys.exit("src/m4a.c: the note limit is not where it used to be")
    write("src/m4a.c", new)


if __name__ == "__main__":
    main()
