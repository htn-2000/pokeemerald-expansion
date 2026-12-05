# Replay tools (2026-12-02)

Headless replay of scenes in the Emerald hack. Used for the replay pass logged in ../../fix-log.md.

## Setup (about 10 minutes, mostly the build)
1. `apt-get update && apt-get install -y libmgba-dev libpng-dev gcc-arm-none-eabi binutils-arm-none-eabi libnewlib-arm-none-eabi`
2. Clone the fork to `/home/user/htn-2000/pokeemerald-expansion` (g.py expects that path; change REPO in g.py otherwise).
3. In the clone: `bash /mnt/project-files/emerald-setup/run-all.sh`, commit, then `git apply testrom.patch`, copy `test_hooks.inc` to `data/scripts/`, `make -j4`.
4. Copy this folder to a scratch dir, `gcc drv.c -o drv -lmgba -lpng`, copy `pokeemerald.gba` -> `test.gba` and `pokeemerald.elf` -> `test.elf` there, `mkdir shots`.
5. `python3 mkbase.py` (plays the intro, gives a Lv 100 Mewtwo + Rayquaza, 4 badges, saves base.ss).
6. `for x in A B C D E F G H; do python3 sec$x.py; done > out.txt` (about 10 minutes). Each section loads the previous section's savestate.

## What the test ROM patch does (never give this ROM to Heston)
- `gTestHook` (RAM): warp anywhere, set/clear flags, set vars, run any script label, add items, heal. Used through g.py: `G.warp(map,x,y)`, `G.flag(name,on)`, `G.var(name,v)`, `G.script(label)`, `G.item(name)`, `G.hook(7)` (heal).
- `gTestNoSee`: trainers don't spot you (`G.nosee()`).
- No wild encounters; the player's side always deals 9999 damage and ignores type immunity; the enemy deals 1; no obedience checks.

## g.py in short
- Text is read from RAM (gStringVar4 and the battle text buffer) and printed, so most checks need no screenshots.
- `G.trainer(map,x,y,tag)`: heal, stand next to the trainer, talk, screenshot the battle intro, win, talk again for the post-battle line.
- `G.goto_adj`, `G.talk`, `G.mash`, `G.battle`, `G.shot(name)` (3x PNG in shots/), `G.objs()` (live objects), `g.const('FLAG_X')` (any constant from the headers), `g.sym('Label')` (address from test.elf).
- Savestates only work on the exact ROM that made them. After any rebuild, run mkbase.py and the sections again.

## Things learned
- Emerald draws at most 16 objects at once. An object added last to a busy map may never appear (Route 116 Eviolite). Check with `G.objs()`.
- Water tiles count as walkable for `goto_adj`; `trainer()` tries the next side if nothing happens.
- Sootopolis: use VAR_SOOTOPOLIS_CITY_STATE 3 (crisis) and 5 (after Rayquaza) to test talk lines; state 1 starts the long cutscene.

## Tall grass encounter test
`for w in 0 1 2 3; do python3 grass.py $w 4 > grass_$w.log & done; wait; python3 gsum.py` (about 15 minutes). Per land-encounter map: counts encounter tiles (hook 9), draws 1,000 samples from the game's generator (hook 8), then walks real grass for 10 battles with gTestWild=1. gsum.py flags off-table species, bad levels, chi-square misfits and unfinished battles.

## Surf / fishing / Rock Smash tests
`python3 wsample.py` rolls 1,000 Pokemon from every water, rod and Rock Smash table (hook 8 with a=1 water, 2 rocks, 3/4/5 rods). `python3 water.py <w> <n>` surfs for real (Test_Surfer gives a Lapras with Surf), casts each rod (hook 11 = StartFishing, A is pressed by reading the fishing task state) and runs Test_RockSmash. Env MAPS=a,b limits maps (use worker 0 of 1), SKIP picks another shore spot, CASTS sets Old Rod casts.
