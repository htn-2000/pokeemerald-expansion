# Seven rival emotion themes (previews, nothing is in the game until Heston says yes)
One motif in every theme, scale degrees 1 2 5 - 6 5 2: climbs, aches, falls back and stops one step above home. Never resolved on purpose; the Champion theme could resolve it.
Each theme has its OWN shape (Heston 2026-12-24: no shared low + drum build template). The first lines of each .py describe it.
- `<theme>.py` composes and writes `mus_rival_<theme>.mid` directly (loop marks and automation included, no plan.json). `rival_lib.py` = helpers.
- `render.py [--stems] theme...` builds a scratch game and records it (GAME, OUT, CH env); `mp3.py` makes previews in ../previews/originals/rival_<theme>.mp3; `seam.py` checks the loop.
- `scratch-setup.py`: run inside a throwaway clone of full-build to add samples, voicegroups, 96 empty song slots and a boot-to-song patch. `record` = ../preview/record.c compiled into OUT.
- midi.cfg flags used: -E -R50 -G_custom_rival -V100 -P1. Needs the proposed 8-note mixer limit (raising it further changed nothing measurable).
- Gluttony, Sadness, Envy change tempo inside the loop.

## Champion theme
`champion.py`: "Yourself", C minor, 2:31 then loops. The shared rival tune is finished here. Uses `champion-instruments/` (run its scratch-install.py before render.py). Quotes the opening theme of Rachmaninoff Concerto 2 (public domain) at 0:45; the rest is original.
