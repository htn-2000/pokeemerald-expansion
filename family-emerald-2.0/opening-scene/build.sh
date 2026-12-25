#!/usr/bin/env bash
# Draws the opening and packs it into movie.bin. About two minutes. Run it from this folder, then copy movie.bin to
# graphics/intro_movie/ and build the game.
set -e
mkdir -p as gm
python3 -W ignore art1.py
python3 -W ignore art2.py
export GAME=1
python3 -W ignore scenes.py tints
for s in 0 1 2 3; do python3 -W ignore scenes.py game $((382*s)) $((382*(s+1))) gm/$s.npz & done; wait
python3 colors.py
python3 palettes.py
for s in 0 1 2 3; do python3 encode.py $((382*s)) $((382*(s+1))) & done; wait
python3 pack.py
