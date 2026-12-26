#!/usr/bin/env python3
"""install-music.py - add every song listed in songs.json (run from your pokeemerald-expansion folder).
Each entry: {"name": "mus_x", "mid": "songs/.../mus_x.mid", "trainer": [...], "map": [...], "replace": "mus_y",
             "volume": 80, "reverb": 50, "priority": 1, "voicegroup": "custom_gm", "exact_gate": true}
For 2.0 (branch brothers-playable) add its own list: install-music.py songs-2.0.json
The recorded and synthesized instruments go in first (instruments.py)."""
import json, os, subprocess, sys
K = os.path.dirname(os.path.abspath(__file__))
print("== instruments"); subprocess.run([sys.executable, os.path.join(K, "instruments.py")], check=True)
songs = {}
for f in ["songs.json"] + sys.argv[1:]:      # a later list adds songs, or changes keys of an earlier entry
    for s in json.load(open(os.path.join(K, f))): songs.setdefault(s["name"], {}).update(s)
for s in songs.values():
    cmd = [sys.executable, os.path.join(K, "add-song.py"), "--mid", os.path.join(K, s["mid"]), "--name", s["name"]]
    for t in s.get("trainer", []): cmd += ["--trainer", t]
    for t in s.get("trainer_class", []): cmd += ["--trainer-class", t]
    for m in s.get("map", []): cmd += ["--map", m]
    for m in s.get("playbgm", []): cmd += ["--playbgm", m]
    for k in ("replace", "voicegroup", "volume", "reverb", "priority"):
        if k in s: cmd += [f"--{k}", str(s[k])]
    if not s.get("exact_gate", True): cmd.append("--no-exact-gate")
    print("==", s["name"]); subprocess.run(cmd, check=True)
print("== song-places"); subprocess.run([sys.executable, os.path.join(K, "song-places.py")], check=True)
