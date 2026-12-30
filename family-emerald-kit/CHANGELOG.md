# Pokemon Family Emerald - changelog

Versions follow MAJOR.MINOR.PATCH (written as v1.0, v1.0.1, v1.1 ...).
- PATCH (v1.0.1): bug fixes and small text or balance tweaks. Old saves keep working.
- MINOR (v1.1): new content or bigger balance passes.
- MAJOR (v2.0): changes that can break old saves.

The current version lives in `VERSION`. To release: add a section here, bump `VERSION`,
rebuild the scripts zip, and run `push-updated-build.sh` (it tags the commit `v<VERSION>` and
names the ROM `pokemon-family-emerald-v<VERSION>.gba`).

## v1.1.14 - 2026-12-30 (KIP's Space Center team uses Mega Falinks, save-safe)

- KIP, your partner against QUOC and TOMAS at the Space Center, now Mega Evolves Falinks (Lv 73, sent out second)
  instead of Metagross. Metagross stays on his team at Lv 72, with a Metal Coat and no Mega.
- Everything else is the same as in v1.1.13.

## v1.1.13 - 2026-12-29 (Elite Four KIP uses Mega Falinks, save-safe)

- KIP's Mega in the Elite Four is now Mega Falinks (Lv 96, Falinksite, last slot) instead of Mega Metagross.
- To make up for losing Mega Metagross, his team is tougher elsewhere. Metagross stays without its Mega and opens with
  Stealth Rock, holding a Shuca Berry. Melmetal knows Thunder Wave instead of Acid Armor, and Scizor holds a Metal Coat.
- KIP's partner team at the Space Center is unchanged and keeps Mega Metagross.
- Everything else is the same as in v1.1.12.

## v1.1.12 - 2026-12-27 (Level Cap Candy, save-safe)

- New Key Item: the LEVEL CAP CANDY, a red and gold lollipop. Use it once and a Pokemon goes all the way to your current level cap.
  It never runs out, and like any Key Item it can be put on SELECT.
- Moves on the skipped levels are all offered. The Pokemon stops to evolve at the level where it evolves, then carries on to the cap
  by itself. If you stop an evolution, it goes to the cap without asking again; use the candy once more to evolve it.
- A note from NERY hands it over on your first step outside BIRCH's lab after getting your starter. Saves that are further along
  get it on their next step.
- The endless Rare Candy is unchanged: still in Items, still one level at a time.
- Everything else is the same as in v1.1.11.

## v1.1.11 - 2026-12-27 (Pokemon always obey, stronger Raticate, save-safe)

- Your Pokemon always do what you tell them. The badge check that made high-level Pokemon nap, loaf around, use another move or
  hurt themselves is gone, for caught, gifted and traded Pokemon alike. Level caps work as before.
- Rustboro City: the line about traded Pokemon not obeying without badges now says that they listen to you.
- Rattata evolves into Raticate at level 18 (was 20), in both the regular and Alolan forms. Raticate has 101 Attack (was 81) and
  107 Speed (was 97) and learns Hyper Fang at level 16. Alolan Raticate has 91 Attack (was 71) and 87 Speed (was 77).
- Everything else is the same as in v1.1.10.

## v1.1.10 - 2026-12-26 (bug fixes only, save-safe)

- Fixed the game staying black after the Lilycove rival scene, and after the scene on Route 128. The next door, or the next map,
  waited forever for a song to stop.
- Running Shoes: if a save has no Running Shoes after the start of the adventure, a note from Nery and the shoes turn up on the
  next step. This also works on saves that are already far along.
- Contests: Brave Bird, Bolt Strike, Mystical Fire and Ally Switch froze the contest. All 846 moves now finish their appeal.
- Lavaridge Gym: Cole says his line when you talk to him after his battle.
- Teams, story and music are the same as in v1.1.9.

## v1.1.9 - 2026-12-26 (new music for every remaining part of the game, save-safe)

- Every song that still was Emerald's own has a new one: 71 of them. Towns, routes, caves and buildings, the bike, surfing and
  boats, wild and trainer battles, Rayquaza and the Regis, all wins, every "a trainer spotted you" tune, contests, evolution,
  the weather crisis and The End. The Pokemon Center and Poke Mart keep their original songs, and so do the short jingles
  (item, level up, badge, healing and so on).
- Each gym has its own version of one shared gym song, "Before the Leader", with one or two of its leader's instruments, and a
  faster version for battles with that gym's trainers. Leaders keep their own themes.
- Beating an Elite Four member now plays the gym leader win song; the Champion's win song plays only for the Champion.
- Jagged Pass plays the Mt. Chimney song, and the Weather Institute plays Team Aqua's song while they hold it.

## v1.1.8 - 2026-12-25 (Okidogi trio, pseudo-legendaries in Scorched Slab, save-safe)

- Victory Road: Okidogi (1F, Lv 79), Munkidori (B1F, Lv 81) and Fezandipiti (B2F, Lv 81-82) appear in the wild, 1% each.
  Iron Crown (1F) and Great Tusk (B1F) go from 2% to 1% to make room.
- Scorched Slab: the cave floor past the water has wild pseudo-legendaries at Lv 20. Larvitar and Dratini 20% each;
  Deino, Dreepy, Frigibax and Goomy 10% each; Jangmo-o, Bagon, Beldum and Gible 5% each.
  The portal is unchanged.

## v1.1.7 - 2026-12-25 (new opening scene, save-safe)

- A new opening replaces Emerald's intro, cut to "Coming Home": the moving truck drives into the night with a small light
  following it, Quoc and Shana appear as silhouettes with Groudon and Kyogre, Tate, Kip and Heston each step up with
  friends and Gym Leaders behind them, then all three with Mega Steelix, Mega Metagross and Mega Alakazam. The rival's
  seven emotions lead into the title screen.
- Any button still skips to the title screen.

## v1.1.6 - 2026-12-24 (opening theme, save-safe)

- New opening theme, "Coming Home", in place of Emerald's intro and title music. It follows the intro's scenes: Heston's
  tune on a lone piano, Quoc's and Shana's tunes over the bike ride, Tate's and Kip's over the legendary Pokemon, and the
  full theme when the title screen appears. It stops one note short; the Champion battle music plays the missing note.

## v1.1.5 - 2026-12-24 (Quoc and Shana as good friends, save-safe)

- Three lines changed so Quoc and Shana come across as good friends: Shana's line at the last dinner, the rumor in the
  Lilycove Pokemon Center, and Nery's phone call after the last badge.

## v1.1.4 - 2026-12-24 (faster text and movement, save-safe)

### Movement
- Walking is as fast as running used to be (twice as fast). That includes walking underwater.
- Running and surfing are about a third faster. The Acro Bike is half again as fast. The Mach Bike picks up speed sooner,
  and its top speed is the same.
- Your following Pokemon, and partners who walk with you, keep up. Your Pokemon also pops out of its ball faster.
- Not changed: how people walk in story scenes, ice and other forced movement, muddy slopes, rock stairs, ledges.

### Text
- TEXT SPEED in Options: FAST now prints two letters at a time (twice the old FAST), MID is the old FAST, SLOW is the old MID.
- New games start on FAST. A save you already have keeps its own setting, so check Options once.
- Dramatic pauses in dialogue last as long as before.

## v1.1.3 - 2026-12-24 (new music, save-safe)

### Battles
- **Gym Leaders**: all eight have their own original theme: Salman, Brian, Gandhar, Natalyn, Max, Raiie, Myko & Tiff
  and Meggie. Their rematches use it too.
- **Elite Four**: new original themes for G. Sandy and Ariz. Tate keeps the New World Symphony and Kip keeps Mars, both
  in much bigger arrangements.
- **The "???" rival**: each of the seven emotions has its own theme (adventure, gluttony, sadness, envy, anger,
  isolation, ambition). The Nocturne still plays in the scenes around the fights.
- **Champion**: "Yourself", where the seven rival themes finally come together. Nimrod still plays when the family runs in.
- **Quoc, Shana, Tomas and Tracey**: the same pieces, remixed to be more epic and intense.
- **Grunts**: a longer Team Magma remix that changes as it goes, and a new, more sinister Team Aqua theme.

### Places
- **Seafloor Cavern** has an original theme, and the **Magma Hideout** plays an electronic remix of Isle of the Dead.
- Same songs with new instruments: Mossdeep (and the Hall of Fame), Cave of Origin, the League halls, Victory Road,
  Sky Pillar, Mt. Pyre, Mauville and Lilycove.

### Under the hood
- 114 new instrument samples, all CC0 or made for this hack. Every source and license is in `music/sources.md`.
- The game now plays up to 8 sampled notes at once instead of 5, so the bigger arrangements keep all their parts.

## v1.1.2 - 2026-12-24 (grunt teams, Kubfu, late-game moves, easier catching; save-safe)

### Brian's gift (brian-kubfu.py)
- After you beat the Magma Hideout, BRIAN meets you outside its entrance on Jagged Pass and gives you a KUBFU
  (Lv 60, perfect IVs, met at BRIAN'S GIFT). On a save that is already past the hideout, he waits there for you.
- Kubfu evolves into Urshifu with a Dusk Stone (Single Strike, Dark) or a Dawn Stone (Rapid Strike, Water).
  The Dawn Stone replaces the Water Stone.

### Bibarel, Exploud and Castform (bibarel-exploud-castform.py)
- **Bibarel**: ADAPTABILITY on every ordinary Bibarel (its Normal and Water moves hit for x2 instead of x1.5, so Cut,
  Strength, Surf, Waterfall and Dive all gain). Simple moves to the hidden slot; Unaware and Moody are gone.
- **Exploud**: new ability ANGER BOOMBOX. When it takes a hit, its next damaging sound move has double power.
  The boost waits until it is used (or Exploud leaves the field), and Roar or Screech don't use it up.
  Every Whismur and Loudred evolves into an Exploud with it. Soundproof is the second ability, Scrappy still hidden.
  Stats 120/65/80/130/90/35 (HP/Atk/Def/SpA/SpD/Spe), total 520 (was 490).
- **Whismur line sound moves**: Disarming Voice 12, Snarl 18, Overdrive 34, Psychic Noise 42 (Loudred 46),
  Sparkling Aria 49 (Loudred 53), Alluring Voice 58 (Loudred 60).
- **Castform**: HP 80, Sp. Atk 115, Speed 115 in all four forms, total 510 (was 470).
- The Explouds of PARKER (Petalburg Gym), CRISTIN and FERNANDO have Anger Boombox and special sound moves
  instead of Double-Edge, Outrage and Earthquake.
- Irene's Castform gets the new stats too.

### Trainer teams after Raiie (trainer-variety.py, teams in trainer-variety/)
- Every trainer after Raiie has at least 4 Pokemon, and every Victory Road trainer at least 5. The added Pokemon fits
  the trainer's theme or strategy and sits at the team's lowest level. Only QUOC and TOMAS at the Space Center keep 3
  each, because a 2-on-2 battle holds 3 per trainer.
- All Team Aqua and Team Magma grunts from the Weather Institute on have a team built around one idea (rain, Explosion,
  recoil, fossils, priority moves...). No species appears twice among an area's grunts, and nobody opens with Amnesia.
- The Mt. Chimney and Jagged Pass grunts' Numel lost Amnesia too.

### Easier catching (catching.py)
- Starters, pseudo-legendaries, legendaries, mythicals, Ultra Beasts and Paradox Pokemon are about 2.5 times
  easier to catch per ball. A legendary with catch rate 3 is now 7, a starter 45 is now 112.
- False Swipe is a level 1 move on 228 level-up lists (22 before), so the move relearner always offers it.
- A Safari Zone game lasts 1,000 steps instead of 500.
- A portal Pokemon can't knock itself out: recoil, crash damage and Struggle leave it at 1 HP, and it never knows
  a move that makes its user faint (Jirachi's Healing Wish, Ting-Lu's Memento) (portal-safe.py).

### Late-game moves (late-game-moves.py)
- Every fully evolved Pokemon (and every one that never evolves) whose level-up list stopped at Lv 60 or earlier
  learns two strong same-type or coverage moves: one at Lv 68 (in time for Gym 7) and one at Lv 90 (Victory Road and
  the League). 363 move lists. Ditto, Wobbuffet and Pyukumuku are left out.
- **Steelix** learns Earthquake at Lv 50, Heavy Slam at 68 and Head Smash at 90.
- More accurate: Inferno, Zap Cannon and Dynamic Punch 50 -> 70, Blizzard 70 -> 80 (same as Thunder and Hurricane).

## v1.1.1 - 2026-12-22 (Nery's phone calls, save-safe)

- Fixed: Nery's five phone calls with family news (after badges 3, 4, 6, 7 and 8) were in the game but never
  played. Call her on the PokeNav to hear them. Nothing else changed, so the v1.1.0 player guide still applies.

## v1.1.0 - 2026-12-16 (every Pokemon catchable + Scolipede, save-safe)

### Wild Pokemon (missing-species.py)
- Every non-legendary Pokemon can now be caught before the Champion. 98 single wild slots were swapped (same
  odds and levels as before), and every Pokemon they replaced is still caught somewhere else. Heston's encounter
  rules still hold: 14 per pool, 24 per area, early areas keep their type focus, Paradox slots untouched.
- Early game: Patrat (Rt 101), Venipede (Rt 102), Corphish, Panpour, Alolan Meowth, Alolan Rattata (Rt 103),
  Scatterbug, Combee, Swirlix (Oldale), Drowzee (Petalburg), Bunnelby (Rt 104), Alolan Geodude, Pachirisu, Emolga,
  Morpeko (Rustboro), Pansear, Galarian Farfetch'd (Rt 116), Durant, Ferroseed, Galarian Meowth, Galarian Stunfisk,
  Alolan Diglett (Rusturf), Sneasel, West Sea Shellos, Galarian Darumaka (Dewford), Vullaby, Woobat, Combat Tauros,
  Bonsly, Klawf, Druddigon (Granite Cave), Doduo, Rattata (Rt 115).
- Mid game: Pincurchin, Trubbish (Slateport), Herdier, Yanma (Rt 118), Sunkern (Rt 117), Aipom (Verdanturf),
  Arbok (Rt 112), Grimer, Blaze Tauros (Fiery Path), Parasect, Stunfisk (Rt 114), Minior (Meteor Falls), Stonjourner
  (Jagged Pass), Galarian Ponyta (Lavaridge), Ariados, Kricketune, Burmy, Pineco, Escavalier, Shelmet (Fallarbor),
  Unown, Galarian Yamask, Aerodactyl, Dracozolt, Dracovish (Mirage Tower), Hisuian Voltorb (New Mauville),
  Weepinbell, Exeggcute, Komala, Cherrim, Pinsir, Blue-Striped Basculin (Rt 119), Mabosstiff, Venomoth,
  Red-Striped Basculin (Rt 120), Pansage (Fortree).
- Late game: Bouffalant, Kangaskhan, Tauros, Lickilicky (Rt 121), Comfey, Aqua Tauros (Rt 123), Furfrou,
  Aromatisse, Alcremie (Lilycove), Runerigus, Gimmighoul (Mt. Pyre), Veluza (Rt 124 Surf), Stretchy Tatsugiri
  (Rt 125 Surf), Jynx, Sneasel, Galarian Darumaka, Arctozolt, Arctovish (Shoal Cave), Bloodmoon Ursaluna (Victory
  Road B2F).
- Ultra Beasts are rare 1% guests from Gym 8 on: Celesteela, Kartana, Xurkitree (Sky Pillar), Nihilego, Guzzlord
  (Cave of Origin), Stakataka, Buzzwole, Pheromosa (Meteor Falls), Blacephalon (Ever Grande), Poipole (Victory Road).
- Smoochum/Jynx, Tauros, Pinsir and Druddigon used to come only from the one random Game Corner pick; now they are wild.

### Items
- ROTOM CATALOG in the Mauville Mart (2,000): switch Rotom between its six forms.
- RED, YELLOW, PINK and PURPLE NECTAR in the Fortree Mart: switch Oricorio's style.
- BEAST BALLS (1,000) on the badge shelves from badge 7. Other balls catch Ultra Beasts at a tenth of the usual rate.
- New Mega Stones on the badge shelves: SCOLIPITE (badge 5), VICTREEBELITE, AERODACTYLITE, PINSIRITE (badge 7),
  KANGASKHANITE (badge 8).

### Balance (stat-buffs.py)
- Scolipede line, A tier early, mid and late on the power-rating tool (which can't even see Speed Boost):
  Speed Boost guaranteed on every stage and on Mega Scolipede (was Shell Armor). Venipede 310, Whirlipede 410,
  Scolipede 527, Mega Scolipede 585 (75/140/139/55/99/77). Whirlipede at Lv 18 (was 22), Scolipede at Lv 26 (was 30),
  so you have it before Gandhar. New moves: Bug Bite 9, Poison Jab 18, Leech Life 22 on Whirlipede, Swords Dance 34,
  Megahorn 40, Earthquake 46 on Scolipede.

### Guide
- Player guide v1.1.0 (PDF + Excel). Ultra Beasts, Bloodmoon Ursaluna, Aerodactyl and Druddigon are listed under
  rare wild guests.

## v1.0.14 - 2026-12-13 (gym text fixes, save-safe)

### Text
- NATALYN's gym trainers no longer speak Flannery's FIRE lines. COLE, AXLE, KEEGAN, GERALD and JEFF now talk
  about focus, minds and visions (they still sit in the hot sand, now to meditate).
- MOSSDEEP GYM GUIDE describes MYKO & TIFF's FAIRY team (POISON and STEEL work, leave DRAGONS at home, watch for
  MYKO's GYARADOS and TIFF's MAUSHOLD). NATE and MACEY now say FAIRY type instead of PSYCHIC type.

## v1.0.13 - 2026-12-11 (Natalyn's gym, save-safe)

### Balance
- NATALYN's gym trainers rebuilt: no unevolved Pokemon left (everything is Stage 1+, or a Pokemon that never
  evolves), stronger moves, and most teams carry an answer to DARK types (Focus Blast, Drain Punch, Dazzling Gleam,
  Moonblast, Megahorn, Play Rough). Levels 37-39, every one under her ace (Gardevoir 40).
  - COLE: Gallade, Sigilyph, Bronzong, Espathra | AXLE: Wyrdeer, Oranguru, Alolan Raichu, Galarian Rapidash
  - KEEGAN: Mr. Rime, Musharna, Chimecho, Hattrem | DANIELLE: Hypno, Farigiraf, Reuniclus, Medicham
  - GERALD: Solrock, Gothitelle, Slowking, Galarian Slowbro | JACE: Metang, Swoobat, Lunatone, Kadabra
  - JEFF: Bruxish, Claydol, Galarian Slowking, Beheeyem | ELI: Grumpig, Mr. Mime, Hatterene, Exeggutor
- NATALYN: Starmie and Meowstic 38 -> 39, so her whole team is 39 with Gardevoir 40 as the ace.

### Text
- LAVARIDGE GYM GUIDE now gives PSYCHIC advice (BUG, GHOST and DARK moves; bench FIGHTING and POISON; her FAIRY ace
  falls to GHOST or STEEL) instead of Flannery's FIRE tips, and his after-badge line fits too.

## v1.0.12 - 2026-12-10 (tier re-check follow-up, save-safe)

### Balance
- Re-rated every Pokemon on v1.0.11 and lifted the buffed ones that still rated at the bottom:
  - LEDIAN (435 -> 485: 70 HP / 110 Atk / 65 Def / 110 SpD / 95 Spe) learns Leech Life (22), Lunge (34) and
    Dual Wingbeat (38), so its Iron Fist punches finally have Bug and Flying hits beside them.
  - SEVIPER (468 -> 490: 80 HP / 115 Atk) learns Poison Jab (24), Sucker Punch (36) and Gunk Shot (44).
  - LURANTIS (480 -> 525: 75 HP / 115 Atk / 95 Def / 95 SpD / 65 Spe).
  - DOLLIV (354 -> 396) learns Hyper Voice (28); ARBOLIVA (510 -> 538) gets Hyper Voice on evolving and Earth Power (36).
  - SNOM and FROSMOTH always have ICE SCALES (special hits do half damage); Shield Dust is the hidden ability.

## v1.0.11 - 2026-12-10 (Platinum Kaizo move picks, save-safe)

### Moves
- Weak and mid moves buffed in the spirit of Platinum Kaizo (a little under its numbers, so the big moves still win later):
  FIRE / ICE / THUNDER PUNCH 90 | FIRE / ICE / THUNDER FANG 80 | POISON STING 40 | PECK 40 | RAZOR LEAF 60 |
  FURY SWIPES 25 | HYPER FANG 90 (30% flinch) | TRI ATTACK 90 (30% status) | PURSUIT 70 | FORCE PALM 80 |
  PSYCHO CUT 80 | POWER GEM 90 | DRAGON BREATH 70 | TWISTER 60 | STEEL WING 80 | PAYBACK 60 |
  SLAM and BONE RUSH 100 acc | BLAZE KICK 20% burn | CROSS POISON 20% poison.
- Trainers use the same numbers. No trainer team changed.

## v1.0.10 - 2026-12-09 (move rebalance, save-safe)

### Moves
- Signature moves are now real picks during their part of the game (bigger moves still beat them later):
  OCTAZOOKA 80 power, 100 acc | NEEDLE ARM 85 power, learned again by CACNEA / CACTURNE at Lv 13 (instead of Sand Attack) |
  POISON TAIL 80 power | CRUSH CLAW 80 power, 100 acc | BLAZE KICK 90 power, 100 acc | CHATTER 75 power (still always confuses) |
  LEAF TORNADO 75 power, 100 acc | NIGHT DAZE 100 acc | MUDDY WATER 95 acc | TRIPLE KICK 15/30/45, 100 acc |
  SYRUP BOMB 70 power, 100 acc | PSYSHIELD BASH 80 power, 100 acc | SHADOW PUNCH 80 power |
  100 acc for DUAL CHOP, GEAR GRIND, TRIPLE DIVE, BONEMERANG, ICE HAMMER, FROST BREATH, ELECTROWEB, TAIL SLAP,
  STEEL WING, CRABHAMMER, METEOR MASH, SKITTER SMACK.
- No more accuracy drops from attacks: OCTAZOOKA, LEAF TORNADO, NIGHT DAZE and MUDDY WATER have a 30% chance to lower Speed instead.
- Every move that had 95 accuracy now has 100 (Air Slash, Rock Tomb, Ice/Fire/Thunder Fang, Icy Wind, Razor Leaf, Drill Run,
  High Horsepower, Snarl, Fly, Cut and the rest).
- Run & Bun accuracy fixes: 100 for Rock Slide, Rock Throw, Rock Blast, Zen Headbutt, Play Rough, Icicle Crash, Heat Wave,
  Overheat, Leaf Storm, Draco Meteor, Hyper Beam, the trapping moves (Bind, Wrap, Fire Spin, Whirlpool, Sand Tomb) and more;
  95 for Aqua Tail, Circle Throw, Dragon Tail, Bounce; 90 for Cross Chop, Fury Swipes, Megahorn, Power Whip;
  85 for Hydro Pump, Stone Edge, Gunk Shot, Head Smash, Iron Tail; 80 for Thunder, Hurricane, Focus Blast.
- Weak everyday moves hit harder (Run & Bun / Platinum): Absorb 40, Mega Drain 60, Lick 40, Astonish 40, Rock Smash 60,
  Disarming Voice 50, Draining Kiss 60, Poison Fang 65, Flame Wheel / Aurora Beam / Bubble Beam / Sludge 75, Cut 60,
  Shadow Claw 80, Cross Poison 80, Strength 90, Wild Charge 100. SMOG always poisons (90 acc); CHARGE BEAM is 40 power,
  100 acc and always raises Sp. Atk.
- Trainers use the same numbers. No trainer team changed.

## v1.0.9 - 2026-12-09 (Ledian ability, more ability items, save-safe)

### Balance
- LEDYBA and LEDIAN can no longer have EARLY BIRD. Ledian is IRON FIST (or SWARM as its hidden ability);
  Ledyba is SWARM (or RATTLED). A Ledyba that had Early Bird becomes Iron Fist when it evolves.

### Items
- Three more optional trainers hand over an ability item when you beat them: Triathlete ABIGAIL (Route 110)
  and Camper BRANDEN (Route 111) give an ABILITY CAPSULE, Cooltrainer BRAXTON (Route 123) an ABILITY PATCH.

## v1.0.8 - Pokemon buffs, part 3 (save-safe)

### Balance
- The rest of the Platinum Kaizo-style buff plan (old -> new base stat total; "X first" = new main ability):
  - Route bugs that stall out: METAPOD 205 -> 235 | KAKUNA 205 -> 235 | SILCOON 205 -> 235 | CASCOON 205 -> 235 | BUTTERFREE 395 -> 445; learns Quiver Dance (30), Tailwind (26), Hurricane (40) | BEAUTIFLY 395 -> 445; TINTED LENS first; learns Quiver Dance (30), Hurricane (40), Bug Buzz (28) | DUSTOX 385 -> 465; learns Roost (24), Quiver Dance (34), Sludge Bomb (40) | BEEDRILL 395 -> 430; learns First Impression (20), U-turn (24) | LEDYBA 265 -> 295 | LEDIAN 390 -> 435; IRON FIST first; learns Mach Punch (18), Drain Punch (26), Thunder Punch (30), Ice Punch (30), Fire Punch (30) | SPIDOPS 404 -> 438; learns Sticky Web (20), First Impression (24), Silk Trap (28) | SURSKIT 269 -> 324 | MASQUERAIN 454 -> 474; learns Quiver Dance (30), Hurricane (38) | VOLBEAT 430 -> 470; PRANKSTER first; learns Lunge (28), U-turn (24) | ILLUMISE 430 -> 470; PRANKSTER first; learns Bug Buzz (28), Wish (24) | LOKIX 450 -> 470; learns Sucker Punch (28).
  - Everyday Normals and birds: SENTRET 215 -> 225 | FURRET 415 -> 420; FUR COAT first; learns Knock Off (30), U-turn (26) | PERSIAN 440 -> 460; TECHNICIAN first; learns U-turn (30), Knock Off (34) | DELCATTY 400 -> 460; WONDER SKIN first | PURUGLY 452 -> 485; DEFIANT first; learns U-turn (34), Sucker Punch (38) | GUMSHOOS 418 -> 443; ADAPTABILITY first | BIBAREL 410 -> 440; SIMPLE first; learns Curse (20), Aqua Jet (15) | FEAROW 442 -> 467; SNIPER first; learns Drill Run (30) | NOCTOWL 452 -> 482; TINTED LENS first; learns Calm Mind (24), Roost (20), Hurricane (34) | CHATOT 411 -> 458; PUNK ROCK first; learns Boomburst (40), Nasty Plot (30).
  - One-of-a-kind oddballs: SPINDA 360 -> 480; CONTRARY first; learns Superpower (30), Drain Punch (24) | SMEARGLE 250 -> 455; TECHNICIAN first; learns Spore (21), Sticky Web (31), Stealth Rock (41), Shell Smash (51) | DELIBIRD 330 -> 460; SKILL LINK first; learns Icicle Spear (1), Ice Shard (1), Brave Bird (40) | CASTFORM 420 -> 470 | KECLEON 440 -> 465; PROTEAN first; learns Shadow Sneak (1), Knock Off (30), Drain Punch (35) | LUVDISC 330 -> 480; HYDRATION first; now Water/Fairy; learns Draining Kiss (1), Wish (1), Calm Mind (1), Moonblast (1) | PLUSLE 405 -> 460; LIGHTNING ROD first | MINUN 405 -> 465; VOLT ABSORB first; learns Wish (20) | DEDENNE 431 -> 461 | TOGEDEMARU 435 -> 470 | CARNIVINE 454 -> 493; learns Power Whip (40) | TROPIUS 460 -> 490; HARVEST first; learns Dragon Dance (30) | SEVIPER 458 -> 468; learns Coil (30), Glare (20) | CORSOLA 410 -> 450; REGENERATOR first | HEATMOR 484 -> 504; learns Sucker Punch (30) | WUGTRIO 425 -> 455 | QWILFISH 440 -> 460; INTIMIDATE first | SEAKING 450 -> 480; SWIFT SWIM first | LUMINEON 460 -> 477 | SOLROCK 460 -> 470; LEVITATE first | LUNATONE 460 -> 470; learns Moonblast (40) | MARACTUS 461 -> 481; STORM DRAIN first.
  - Ghosts, psychics and grass that fade mid-game: SHUPPET 295 -> 305 | BANETTE 455 -> 475; learns Shadow Sneak (1), Gunk Shot (40) | DUSKNOIR 525 -> 525 | COFAGRIGUS 483 -> 500 | BEHEEYEM 485 -> 495; ANALYTIC first | GRUMPIG 470 -> 490 | JUMPLUFF 460 -> 490 | ELDEGOSS 460 -> 485; REGENERATOR first | CACTURNE 475 -> 495; SAND RUSH first; learns Spiky Shield (1), Sucker Punch (30) | LURANTIS CONTRARY first | SHIINOTIC 405 -> 435.
  - Rocks and fossils: SLUGMA 250 -> 300 | MAGCARGO 430 -> 470 | SANDSLASH 450 -> 460; SAND RUSH first; learns Rapid Spin (20), Knock Off (30) | ALOLAN SANDSLASH 450 -> 470; SLUSH RUSH first; learns Rapid Spin (1) | BASTIODON 495 -> 515; learns Body Press (30) | CRADILY 495 -> 515.
  - Slow starters (strong late, painful early): SNOM evolves at 30 | NOIBAT 245 -> 315; evolves at 40 | JOLTIK evolves at 24 | FLITTLE evolves at 28 | IMPIDIMP evolves at 24 / 36 | HATENNA evolves at 24 / 36 | BRAMBLIN 275 -> 325; evolves at 26 | SINISTEA 308 -> 353 | SMOLIV 260 -> 285 | JIGGLYPUFF 270 -> 333 | WIGGLYTUFF 435 -> 475 | HONEDGE evolves at 30 | BRONZOR 300 -> 380; evolves at 30 | BALTOY evolves at 30 | KLINK evolves at 30 / 42 | LITWICK evolves at 32 | VANILLITE evolves at 30 / 40 | MIENFOO evolves at 40 | SKRELP evolves at 40 | MAREANIE evolves at 34 | ELGYEM evolves at 36 | GLAMEOW evolves at 35 | PAWNIARD evolves at 42 / 56 | LARVESTA evolves at 52.
- Trainer teams re-checked: trainer Kecleon get PROTEAN, Spinda and Lurantis CONTRARY (Superpower / Leaf Storm instead of
  Teeter Dance or Swords Dance), Bird Keeper JARED's Ledian IRON FIST punches, Delibird SKILL LINK Icicle Spear, Chatot PUNK ROCK
  Boomburst, Beautifly TINTED LENS; Luvdisc lose Tera Blast (Tera is off) for Draining Kiss / Moonblast; CHARLOTTE's Seviper turns
  physical. Furret trainers get FUR COAT. No boss team uses any of these Pokemon.

### Level caps and splits
- Level caps are now 18 / 26 / 34 / 42 / 50 / 56 / 70 / 78 / 100 (were 18 / 26 / 34 / 38 / 48 / 53 / 68 / 74 / 94).
  Badge speeches and the Pokemon Center guide name the new caps.
- Every gym leader's ace is 2 levels under the cap (NATALYN 40, MAX 48, RAIIE 54, MYKO & TIFF 68, MEGGIE 76).
  The Elite Four aces are 93 / 94 / 95 / 96 and Champion HESTON's are 97.
- Trainers rise through each split by how early you meet them: NATALYN's split 34-40, MAX's 43-48, RAIIE's 49-54,
  MYKO & TIFF's 56-68, MEGGIE's 70-76, Victory Road 84-92. ??? (Ambition) stays at 87-89.
  Wild Pokemon from MAX's split on are 3-4 levels higher to keep pace.
- An area belongs to the split in which you can first walk into it. Re-leveled to match: Route 118's Mauville bank
  (27-29), Route 123 west (49-50), Routes 128-134 (now MYKO & TIFF's split), Route 120 south of the bridge,
  Route 126's diver, Rusturf Tunnel MIKE and the Route 103 swimmers.

### Trainer AI
- Every trainer now leans toward super effective moves. It is a nudge, not a damage calculator: a trainer with one
  super effective attack picks it about 7 turns in 10 and still mixes in status and setup moves.

### World
- Roads stay shut until the badge: Mauville's exits to Routes 117 and 111 are blocked by riders and GANDHAR's
  VOLTORB / ELECTRODE until you beat him, and Rustboro's east exit to Route 116 by a HIKER and SALMAN's ARCHEN.
- LINH now stands next to her husband PAOLO across the water on Route 118.
- JACLYN (Route 110) has her own team instead of a copy of Psychic EDWARD's.
- Fallarbor Town's encounter patch is normal tall grass now; the grey ash strip looked like decoration.

### Text
- You are the eldest of the three brothers, and TATE, KIP, G. SANDY, TRACEY and QUOC now talk to you that way.

## v1.0.7 - 2026-12-06 (Champion tuning, save-safe)

### Balance
- Champion HESTON carries 2 Full Restores instead of 4.
- His DIALGA holds an ADAMANT ORB (Dragon and Steel moves 1.2x) instead of CHOICE SPECS (every move 1.5x).
  He stays the hardest fight in the game, just winnable for a prepared player who isn't a rom-hack veteran.

## v1.0.6 - 2026-12-06 (Jimmy and Irene lines, save-safe)

### Text
- Camper JIMMY and Picnicker IRENE on Route 112 now have their own intro, defeat and after-battle lines
  (JIMMY: architect and car guy, always up for motocross, autocross or a road trip; IRENE: his quiet engineer
  girlfriend who tunes her weather team like an engine). They mention each other.

### Build
- The ROM is built with `make release` again (v1.0.5 went out as a debug build by mistake).

## v1.0.5 - 2026-12-06 (Seedot line buff, save-safe)

### Balance
- SEEDOT line is now a real pick from start to finish (A tier early, mid and late game on the boss check):
  - SEEDOT (220 -> 315), NUZLEAF (340 -> 430: 80 HP / 95 Atk / 75 Spe), SHIFTRY (480 -> 540: 95 HP / 120 Atk / 70 Def / 90 SpA / 70 SpD / 95 Spe).
  - New ability SHARPNESS on the whole line (slicing moves hit 1.5x harder: Razor Leaf, Leaf Blade, Night Slash,
    Air Slash, Sacred Sword...). Chlorophyll stays as the hidden ability.
  - NUZLEAF learns Air Slash (16) and Night Slash (20); SHIFTRY gets Air Slash and Night Slash on evolving and
    Sacred Sword at 56 (for Steel, Ice and Rock types late in the game).
- Trainers' Nuzleaf and Shiftry get the new stats but keep Chlorophyll. No boss uses this line.

## v1.0.4 - 2026-12-05 (Pokemon buffs and new sprites, save-safe)

### Balance
- First Pokemon buffs, Platinum Kaizo style (total base stats in brackets, old -> new):
  - DRIFBLIM: +20 Attack, +20 Speed (498 -> 538). RAIIE's Unburden Acrobatics Drifblim hits harder and outspeeds more.
  - CROCALOR (411 -> 450) and SKELEDIRGE (530 -> 600: 110 HP / 75 Atk / 110 Def / 130 SpA / 90 SpD / 85 Spe).
    The rival's and the Champion's Skeledirge now stands with the greats.
  - MUNCHLAX (390 -> 425) and SNORLAX (540 -> 570: 165 HP / 120 Atk / 80 Def / 110 SpD).
  - CUBONE (320 -> 355), MAROWAK and ALOLAN MAROWAK (425 -> 475).
  - FARFETCH'D (377 -> 455): new ability SUPER LUCK (replaces Keen Eye; with a Leek nearly every hit crits),
    learns Leaf Blade (22), Night Slash (26) and Brave Bird (34) by level.
  - PAWNIARD (340 -> 410) and ONIX (385 -> 430), the brothers' gifts, are useful before they evolve.
  - MINCCINO (300 -> 355) and SNOM (185 -> 290).
  - HATENNA (265 -> 325), HATTREM (370 -> 430), HATTERENE (510 -> 535).
  - MIENFOO (350 -> 415): bulky brawler, REGENERATOR first, learns Drain Punch (18) and Bulk Up (24).
  - MIENSHAO (510 -> 525): fast counter-sweeper (130 Atk / 115 Spe), RECKLESS first, gets Upper Hand,
    High Jump Kick, Knock Off and Bulk Up when it evolves.
- LEEK and THICK CLUB are sold in every Poke Mart (plus the Lilycove 3F and League shops) from 2 badges.
- Harder as a result: rival fights 5-7 and the Champion (Skeledirge, Snorlax), Raiie (Drifblim).

### Sprites
- New battle pictures and walking sprites for 11 friends: Camper JIMMY and Picnicker IRENE (Route 112),
  the four WINSTRATES (JACOB, SAMI, HOA, MICHELLE; Route 111 and their house), Parasol Lady LINH and
  Ranger PAOLO (Route 118), Expert AUDREY (Route 117), Battle Girl DESTINEE (Route 116) and Psychic HOLLY (Route 121).
  JACOB keeps his look on Route 132, HOA's walker also stands at her Mauville shop, and the friends at Sky Pillar use theirs.
- Every custom battle picture is now full body (head to feet): G. SANDY, MEGGIE, NATALYN, RAIIE, TATE, KIP,
  TOMAS, TRACEY, the player, the Champion and all 7 ??? rival pictures (the others already were).

## v1.0.3 - 2026-12-05 (gift Pokemon and the Game Corner prize, save-safe)

### New
- MAUVILLE GAME CORNER prize POKEMON (Run & Bun style): a new clerk at the prize counter gives ONE free
  Pokemon, once ever. It's a random pick from a pool that gets better with every badge, so waiting pays.
  The pick is tied to your save, so soft-resetting won't re-roll it. Level = your level cap - 5.
  - 2 badges: Smoochum, Elekid, Magby, Happiny
  - 3 badges: Tauros, Miltank, Pinsir, Heracross
  - 4 badges: Druddigon, Hawlucha, Rotom, Toxel
  - 5 badges: Larvitar, Bagon, Axew, Frigibax
  - 6 badges: Dratini, Deino, Goomy
  - 7 badges: Gible, Jangmo-o, Dreepy
  - 8 badges: Celebi, Victini, Shaymin, Keldeo, Magearna, Hoopa

### Gift Pokemon
- Every gift Pokemon has perfect IVs (31 in every stat): your starter, KIP's Pawniard, TATE's Onix,
  the Devon fossil, Castform, the Wynaut egg, Beldum, the Johto starters and the Game Corner prize.
- Every gift has its own met location, so none share an area with a wild first encounter (Nuzlocke):
  BIRCH'S BAG, KIP'S GIFT, TATE'S GIFT, DEVON LAB, WEATHER LAB, HOT SPRINGS (Wynaut, kept after hatching),
  TATE'S LETTER, BIRCH'S LAB, GAME CORNER.

## v1.0.2 - 2026-12-05 (HOA's shop and the SKY PILLAR finale, save-safe)

### New
- SKY PILLAR is TEAM MAGMA's last stand. After losing at the SPACE CENTER, QUOC runs instead of giving up,
  and KIP calls in everyone you know. At SKY PILLAR, MAGMA grunts fill the cave, the outside and every floor,
  and your friends are there fighting them: the WINSTRATES in the cave; DESTINEE, PAOLO, LINH and AUDREY outside;
  SALMAN and BRIAN (1F), GANDHAR and NATALYN (2F), MAX, RAIIE and MEGGIE (3F), and MYKO & TIFF (5F).
  LINH and MYKO & TIFF heal your team.
- 8 MAGMA grunt fights on the climb (Lv 68-70), one guarding each set of stairs.
- At the top, ARIZ holds off TOMAS while QUOC makes his final stand: Landorus-T, Roaring Moon, Galarian Moltres,
  Hydreigon, Heatran and Mega Tyranitar (Lv 69-70). His proud-dad moment now happens here, then you wake RAYQUAZA.
- QUOC no longer stands in SOOTOPOLIS during the crisis; he shows up there after RAYQUAZA.
- HOA (the Winstrate with the PIKACHU family) runs a black-market shop in the back alley left of
  the MAUVILLE GAME CORNER. She only deals with you after you beat her on Route 111.
- She sells powerful items with a catch: LIFE ORB (50,000), CHOICE BAND / SPECS / SCARF (20,000),
  BLACK SLUDGE (10,000), FLAME ORB / TOXIC ORB (8,000), STICKY BARB (5,000),
  IRON BALL / LAGGING TAIL / RING TARGET (3,000). Each comes with a shady pitch.
- Her menu uses street names (CURSED ORB, GRUDGE BAND, SHADY SPECS, ZOOMY SCARF, HOT ROCK, FUNKY ORB,
  MYSTERY GOO, HOT POTATO, BOWLING BALL, NAP TAIL, KICK ME SIGN); the real name shows once it is in your bag.
- Limit: 3 items from HOA in total, ever.
- HOA's line in the Winstrate house now hints at the alley.

## v1.0.1 - 2026-12-05 (patch: early trainers, save-safe)

### Battles and balance
- Route 104 Fisherman MYKO: every Magikarp knows Tackle, and his Lv 12 Magikarp knows Hydro Pump.
- Route 104 Fisherman IVAN: his Magikarp knows Tackle too (Flail, Tackle, Splash).
- Petalburg Woods Bug Catcher LYLE: three of his four Wurmple are now Joltik, Cutiefly and Nymble.
  Every Pokemon in the fight has four moves.
- Petalburg Woods Bug Catcher JAMES: his last Nincada is now a Lv 14 Ninjask (Speed Boost,
  Fury Cutter, Aerial Ace, Metal Claw, Screech), above the Woods level band on purpose.
  Every Pokemon in the fight has four moves.

## v1.0 - 2026-12-05 (first release for friends)

Base: pokeemerald-expansion (Heston's fork, master f878591d), built with `make release`.

### Name and release
- Game renamed to **Pokemon Family Emerald**: new "FAMILY / EMERALD" title-screen logo,
  ROM header title `FAMILY EMER` (game code stays BPEE so emulators pick the right save type).
- Options menu header shows `FAMILY EMERALD v1.0`, so friends can tell which build they have.
- Battle style is locked to **SET** (no free switch after a KO). Applies to old saves too;
  the Options menu shows SET only.

### Story
- A family story: Champion Heston as the final challenge, Quoc (Team Magma) and Shana
  (Team Aqua) as the player's parents, brothers Tate and Kip in the Elite Four, grandmother
  G. Sandy, the "???" rival with seven emotion fights, and friends as gym leaders and trainers.
- Rewritten dialogue for leaders, Elite Four, Champion, rival, evil teams, grunts, world NPCs,
  plus story scenes (Granite Cave, Sootopolis, Mossdeep, Champion's Room, dinner ending).

### Battles and balance
- Custom teams for every story trainer (gyms, rival, evil-team bosses and grunts, route
  trainers, Victory Road puzzle teams, Elite Four, Champion). Maxed IVs, neutral natures.
- Hard level caps 18/26/34/38/48/53/68/74/94, no EVs, no Terastallizing.
- Mega Evolution from Gym 5 on (Mega Ring after Max, stones sold in Poke Marts).
- Optional trainers are tougher than mandatory ones and give a prize item.
- Infinite Rare Candy (stops at the level cap) is part of the design.

### Final sweep fixes (before release)
- Space Center partner is named KIP (was STEVEN); Mr. Stone's calls name SALMAN, who is "him"
  in phone calls and the Rustboro Gym.
- The Rayquaza phone call is a ??? whisper instead of MAY/BRENDAN.
- Champion HESTON is no longer named before the League (Meggie's call, two Sootopolis townspeople).
- Lilycove Fan Club gossip uses the new cast names.
- Verdanturf, Petalburg and Seafloor Cavern music raised to match the rest of the game.
- A Seafloor Cavern grunt's Crawdaunt no longer knows Guillotine (no OHKO moves).

### World
- New wild encounter tables (mixed generations, 2% Paradox slot after Gym 2), town grass,
  Oldale Old Rod, legendary portals, fishing that never fails.
- Quality of life: reusable TMs, move relearner and tutors, followers, HGSS Pokedex, battle type
  icons, Gen 5 map popups, Poke Rider, IVs on the summary screen, faster battle text,
  Bottle Caps in stone shops, double prize money.
- Custom sprites for the whole cast and custom music (classical pieces for key fights and towns).
