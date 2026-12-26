#!/usr/bin/env python3
"""Bug fixes found in the full playthrough of 2026-12-26 (v1.1.10). Run from the pokeemerald-expansion folder.

- sound.c: a paused song is ended at once, so the screen no longer stays black after the Lilycove rival and Route 128 scenes
- field_control_avatar.c + LittlerootTown: a save past NERY's scene without the Running Shoes gets them on the next step
- contest.c: Brave Bird, Bolt Strike, Mystical Fire and Ally Switch no longer freeze a contest
- LavaridgeTown_Gym_1F: Cole says his line after his battle

Safe to run again.
"""
import subprocess
import sys
from pathlib import Path

PATCH = Path(__file__).resolve().parent / "playtest-fixes" / "fixes.patch"


def applies(*flags):
    return subprocess.run(["git", "apply", "--check", *flags, str(PATCH)], capture_output=True).returncode == 0


if applies("-R"):
    print("playtest fixes: already in")
elif applies():
    subprocess.run(["git", "apply", str(PATCH)], check=True)
    print("playtest fixes: done")
else:
    sys.exit("playtest fixes: the source looks different from what fixes.patch expects")
