# Opening theme "Coming Home" (approved by Heston 2026-12-24 for both games: 1.1.6 and 2.0.8)
`opening.py` -> `mus_opening_theme.mid`; preview `../previews/originals/opening_theme.mp3`. Voicegroup custom_spar (custom_champ + dan tranh on 107), -E -R50 -V100 -P1, 8 notes. No new samples.
Timed to the game (measured in the emulator, stock build of 2.0.6; seconds after the first note): Game Freak scene 0, bike ride 17.1, Groudon/Kyogre/Rayquaza 34.7, title screen 50.7.
`split.py` cuts it at 34.74 and 50.70 into mus_intro, mus_intro_battle and mus_title, which replace the stock songs of those names (songs.json); no code changes.
Skipping the intro lands straight on the title hit. No loops: when mus_title stops, the title screen returns to the intro by itself (stock behaviour).
Public-domain quotations: Rachmaninoff Concerto 2, Handel Passacaglia HWV 432, Dvorak Symphony 9 finale, Holst Mars (own transcriptions already in this kit). The rest is original, by Claude for Heston.
