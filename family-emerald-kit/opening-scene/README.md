# The opening scene
Replaces Emerald's intro in 2.0.9 and in the me-only game 1.1.7. Approved by Heston on 2026-12-25 (draft 3).
The game side is `src/intro_movie.c`, which also describes the file format.

`bash build.sh` draws everything and writes `movie.bin`. It needs Python with numpy, Pillow, opencv-python-headless and
lz4, the friends' art in `/mnt/project-files/sprites/`, and a clone of this repository. `G` near the top of `art1.py`
and `scenes.py` is the path of that clone.

- `art1.py`, `art2.py`: cut the characters out of the concept art, and draw Littleroot from the map data.
- `scenes.py`: every shot. One function per shot, in order in `frame()`. The shots are timed in vblanks to "Coming
  Home": brothers at 2096, title at 3056, 24 vblanks per beat after 2096.
- `palettes.py`, `encode.py`, `pack.py`: 256 colors per shot, 8x8 blocks, then LZ4.

1528 pictures, about 30 per second, 2.4 MB. Fades to black and white are done by the hardware.
