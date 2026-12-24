# Champion theme instruments (in the game since v1.1.3 / v2.0.3)
`gen_champ.py VSCO_FOLDER .` makes the wavs (about 340 KB in the game). Brass, bass drum, gong, anvil: VSCO 2 Community Edition, CC0. Choir: synthesized.
Low brass (57, notes 41-60) = trombone + tuba an octave under in one sample. Heroic brass (61, 58-82) = trumpet + trombone and horn an octave under.
Choir (52, 55-76) = high voices + low voices an octave under. Kit keys added: 37 concert bass drum, 44 gong, 49 anvil.
`make_inc.py` writes `custom_champ.inc` from `custom_boss.inc`; it needs orchestra-instruments, rival-instruments and world-instruments as well.
`scratch-install.py`: run in the scratch game after rival-themes/scratch-setup.py. It switches every mus_prev slot to custom_champ, which also plays the seven rival themes, with recorded strings, horn, piano and timpani and this choir in place of Emerald's.
Song: `rival-themes/champion.py` -> `mus_rival_champion.mid`; preview `previews/originals/champion_original.mp3`. Needs the proposed 8-note setting.
`custom_spar.inc` (both games since 1.1.6 / 2.0.8) = custom_champ with the dan tranh on 107, for mus_big_brother (2.0) and the opening theme.
