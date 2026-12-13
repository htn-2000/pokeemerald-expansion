#!/usr/bin/env python3
"""install-music.py - add every song listed in songs.json (run from your pokeemerald-expansion folder).
Each entry: {"name": "mus_x", "mid": "songs/.../mus_x.mid", "trainer": [...], "map": [...], "replace": "mus_y",
             "volume": 80, "reverb": 50, "priority": 1}"""
import json, os, subprocess, sys
K = os.path.dirname(os.path.abspath(__file__))
for s in json.load(open(os.path.join(K, "songs.json"))):
    cmd = [sys.executable, os.path.join(K, "add-song.py"), "--mid", os.path.join(K, s["mid"]), "--name", s["name"]]
    for t in s.get("trainer", []): cmd += ["--trainer", t]
    for t in s.get("trainer_class", []): cmd += ["--trainer-class", t]
    for m in s.get("map", []): cmd += ["--map", m]
    for m in s.get("playbgm", []): cmd += ["--playbgm", m]
    for k in ("replace", "volume", "reverb", "priority"):
        if k in s: cmd += [f"--{k}", str(s[k])]
    print("==", s["name"]); subprocess.run(cmd, check=True)
