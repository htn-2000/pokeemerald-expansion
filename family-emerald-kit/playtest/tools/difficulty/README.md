Paper difficulty check for boss fights (2026-12-04).
Needs a built pokeemerald-expansion tree with run-all applied (paths at the top of core.py/data.py).
1. Preprocess: arm-none-eabi-gcc -E -P -I include -I . -I gflib -iquote include -DMODERN=1 src/pokemon.c -o dc/pokemon.i (same for src/move.c -> move.i)
2. python3 data.py   (parses species, moves, learnsets, Mega stones into data.pkl)
3. python3 run.py 400            -> out_cap.json (player at the level cap)
   PLVL=ace python3 run.py 400   -> out_ace.json (player at the boss ace's level)
bosses.py lists the 28 fights and trainer ids; pool.py holds the tool/TM/stone gating by segment.
Report: https://claude.ai/artifact/Jy5Dk54HkpHiutAWz1KaSh
