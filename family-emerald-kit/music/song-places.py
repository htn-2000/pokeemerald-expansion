#!/usr/bin/env python3
"""song-places.py - code spots that pick a song by something other than the map or the trainer.
Run from your pokeemerald-expansion folder (install-music.py runs it last). Safe to run again."""
import sys

LEADER_WIN = "        case TRAINER_CLASS_LEADER:\n            PlayBGM(MUS_VICTORY_GYM_LEADER);"
GYMS = ["MUS_GYM1_SALMAN", "MUS_GYM2_BRIAN", "MUS_GYM3_GANDHAR", "MUS_GYM4_NATALYN", "MUS_GYM5_MAX", "MUS_GYM6_RAIIE",
        "MUS_GYM7_MYKO_TIFF", "MUS_GYM8_MEGGIE"]
EDITS = [
    # The Champion's win song leads into the ending, so Elite Four wins use the gym leader one.
    ("src/battle_main.c", "        case TRAINER_CLASS_ELITE_FOUR:\n        case TRAINER_CLASS_CHAMPION:\n            PlayBGM(MUS_VICTORY_LEAGUE);",
     "        case TRAINER_CLASS_CHAMPION:\n            PlayBGM(MUS_VICTORY_LEAGUE);"),
    ("src/battle_main.c", LEADER_WIN, LEADER_WIN.replace("LEADER:\n", "LEADER:\n        case TRAINER_CLASS_ELITE_FOUR:\n", 1)),
    # Mt. Chimney's song is Quoc's, but Team Aqua holds the Weather Institute.
    ("src/overworld.c", "IsInfiltratedWeatherInstitute(warp) == TRUE)\n        return MUS_MT_CHIMNEY;",
     "IsInfiltratedWeatherInstitute(warp) == TRUE)\n        return MUS_ENCOUNTER_AQUA;"),
    # Following Pokemon react to the gym's type; they recognised a gym by its music.
    ("src/event_object_movement.c", "    if (GetCurrentMapMusic() == MUS_GYM || GetCurrentMapMusic() == MUS_RG_GYM)",
     "    if (IsGymMusic(GetCurrentMapMusic()))"),
    ("data/maps/JaggedPass/map.json", '"music": "MUS_PETALBURG_WOODS"', '"music": "MUS_MT_CHIMNEY"'),
]
HELPER = ("static bool32 IsGymMusic(u32 song)\n{\n    switch (song)\n    {\n    case MUS_GYM:\n    case MUS_RG_GYM:\n"
          + "".join(f"    case {g}:\n" for g in GYMS) + "        return TRUE;\n    default:\n        return FALSE;\n    }\n}\n\n")

HELPER_BEFORE = "// Check if follower info can be displayed in the current situation;\n"


def main():
    for path, old, new in EDITS:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if old not in text and new in text:
            continue
        if text.count(old) != 1:
            sys.exit(f"{path}: expected this once, found {text.count(old)}: {old}")
        text = text.replace(old, new)
        if "IsGymMusic" in new:
            if text.count(HELPER_BEFORE) != 1:
                sys.exit(f"{path}: no place for IsGymMusic")
            text = text.replace(HELPER_BEFORE, HELPER + HELPER_BEFORE)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print("  updated", path)


if __name__ == "__main__":
    main()
