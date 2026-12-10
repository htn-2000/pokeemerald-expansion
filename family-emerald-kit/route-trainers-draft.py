# Every remaining story trainer, scaled to the game's level caps (generated 2026-12-01 for the rough-draft build).
# Same format as the other drafts: (Pokemon, level, item, ability, moves). All IVs 31, neutral natures.
# Levels: each segment runs from just above the previous cap up to cap - 5, ramping with the vanilla trainer's place in that segment.
# Species are the vanilla ones, evolved to fit the new level. Teams below the minimum size (2 early, 3 mid, 4 late) get
# extra Pokemon from that route's wild pool. Moves are legal (level-up, or TM/tutor from Gym 3 on): strongest STAB,
# coverage, and one support move. Items follow the 1/2/3 rule (low-tier only). Post-game (Steven, S.S. Tidal) and
# rematch-only teams are left alone. Edit freely; apply-teams.py writes these into trainers.party.
T = {}
SEG = {}

# ---------- Segment 1 (Salman, cap 19) ----------
SEG['TRAINER_JAMES_1'] = 1
T['TRAINER_JAMES_1'] = ('James (Bug Catcher), PetalburgWoods', "", [
 ('Bounsweet', 12, None, 'Leaf Guard', ['Splash', 'Play Nice', 'Rapid Spin', 'Razor Leaf']),
 ('Nincada', 12, None, 'Compound Eyes', ['Scratch', 'Harden', 'False Swipe', 'Bug Bite']),
 # v1.0.1 (Heston 2026-12-05): last Nincada -> a Lv 14 Ninjask, a deliberate rule break (above the Woods band).
 ('Ninjask', 14, 'Silver Powder', 'Speed Boost', ['Fury Cutter', 'Aerial Ace', 'Metal Claw', 'Screech'])])
SEG['TRAINER_LYLE'] = 1
T['TRAINER_LYLE'] = ('Lyle (Bug Catcher), PetalburgWoods', "", [
 # v1.0.1 (Heston 2026-12-05): 3 of the 4 Wurmple swapped for other early bugs, every Pokemon has 4 moves.
 ('Wurmple', 12, None, 'Shield Dust', ['Tackle', 'Poison Sting', 'String Shot', 'Bug Bite']),
 ('Joltik', 13, 'Silver Powder', 'Compound Eyes', ['Fury Cutter', 'Electroweb', 'Bug Bite', 'String Shot']),
 ('Cutiefly', 12, None, 'Shield Dust', ['Fairy Wind', 'Absorb', 'Stun Spore', 'Sweet Scent']),
 ('Nymble', 13, 'Silver Powder', 'Swarm', ['Struggle Bug', 'Double Kick', 'Assurance', 'Astonish'])])
SEG['TRAINER_ALLEN'] = 1
T['TRAINER_ALLEN'] = ('Allen (Youngster), Route102', "", [
 ('Zigzagoon', 10, 'Oran Berry', 'Pickup', ['Tackle', 'Growl', 'Tail Whip']),
 ('Taillow', 10, None, 'Guts', ['Peck', 'Growl', 'Focus Energy'])])
SEG['TRAINER_CALVIN_1'] = 1
T['TRAINER_CALVIN_1'] = ('Calvin (Youngster), Route102', "", [
 ('Poochyena', 10, 'Oran Berry', 'Run Away', ['Tackle', 'Howl', 'Bite']),
 ('Lotad', 10, None, 'Swift Swim', ['Water Gun', 'Absorb', 'Astonish', 'Growl'])])
SEG['TRAINER_RICK'] = 1
T['TRAINER_RICK'] = ('Rick (Bug Catcher), Route102', "", [
 ('Silcoon', 10, None, 'Shed Skin', ['Harden']),
 ('Silcoon', 10, 'Oran Berry', 'Shed Skin', ['Harden'])])
SEG['TRAINER_TIANA'] = 1
T['TRAINER_TIANA'] = ('Tiana (Lass), Route102', "", [
 ('Zigzagoon', 10, None, 'Pickup', ['Tackle', 'Growl', 'Tail Whip']),
 ('Shroomish', 10, 'Oran Berry', 'Effect Spore', ['Absorb', 'Tackle', 'Leech Seed', 'Stun Spore'])])
SEG['TRAINER_GINA_AND_MIA_1'] = 1
T['TRAINER_GINA_AND_MIA_1'] = ('Gina & Mia (Twins), Route104', "", [
 ('Seedot', 11, None, 'Chlorophyll', ['Absorb', 'Tackle', 'Astonish', 'Harden']),
 ('Lotad', 12, 'Oran Berry', 'Swift Swim', ['Water Gun', 'Mega Drain', 'Astonish', 'Growl'])])
SEG['TRAINER_HALEY_1'] = 1
T['TRAINER_HALEY_1'] = ('Haley (Lass), Route104', "", [
 ('Lotad', 11, None, 'Swift Swim', ['Water Gun', 'Absorb', 'Astonish', 'Growl']),
 ('Shroomish', 12, 'Miracle Seed', 'Effect Spore', ['Stun Spore', 'Tackle', 'Leech Seed', 'Absorb'])])
SEG['TRAINER_IVAN'] = 1
T['TRAINER_IVAN'] = ('Ivan (Fisherman), Route104', "", [
 ('Magikarp', 11, 'Focus Sash', 'Swift Swim', ['Flail', 'Tackle', 'Splash']),
 ('Goldeen', 11, 'Mystic Water', 'Swift Swim', ['Water Pulse', 'Peck', 'Supersonic', 'Tail Whip']),
 ('Totodile', 12, 'Oran Berry', 'Torrent', ['Water Gun', 'Bite', 'Scratch', 'Leer'])])
SEG['TRAINER_WINSTON_1'] = 1
T['TRAINER_WINSTON_1'] = ('Winston (Rich Boy), Route104', "", [
 ('Zigzagoon', 12, 'Oran Berry', 'Pickup', ['Tackle', 'Growl', 'Headbutt', 'Covet']),
 ('Rowlet', 11, None, 'Overgrow', ['Leafage', 'Peck', 'Tackle', 'Growl'])])
# ---------- Segment 2 (Brian, cap 27) ----------
SEG['TRAINER_ELLIOT_1'] = 2
T['TRAINER_ELLIOT_1'] = ('Elliot (Fisherman), Route106', "", [
 ('Magikarp', 19, None, 'Swift Swim', ['Tackle', 'Splash']),
 ('Tentacool', 19, None, 'Clear Body', ['Water Pulse', 'Acid', 'Wrap', 'Water Gun']),
 ('Gyarados', 20, 'Oran Berry', 'Intimidate', ['Brine', 'Ice Fang', 'Bite', 'Leer'])])
SEG['TRAINER_NED'] = 2
T['TRAINER_NED'] = ('Ned (Fisherman), Route106', "", [
 ('Chinchou', 20, None, 'Volt Absorb', ['Thunder Wave', 'Bubble Beam', 'Confuse Ray', 'Spark']),
 ('Tentacool', 21, 'Oran Berry', 'Clear Body', ['Water Pulse', 'Acid', 'Wrap', 'Water Gun']),
 ('Toxtricity-Amped', 20, None, 'Punk Rock', ['Shock Wave', 'Acid', 'Taunt', 'Spark'])])
SEG['TRAINER_CLARK'] = 2
T['TRAINER_CLARK'] = ('Clark (Hiker), Route116', "", [
 ('Machop', 19, None, 'Guts', ['Focus Energy', 'Revenge', 'Low Sweep', 'Knock Off']),
 ('Geodude', 20, 'Oran Berry', 'Rock Head', ['Bulldoze', 'Smack Down', 'Tackle', 'Rock Polish']),
 ('Honedge', 19, None, 'No Guard', ['Shadow Sneak', 'Aerial Ace', 'Tackle', 'Metal Sound'])])
SEG['TRAINER_DAWSON'] = 2
T['TRAINER_DAWSON'] = ('Dawson (Rich Boy), Route116', "", [
 ('Vulpix', 22, 'Charcoal', 'Flash Fire', ['Incinerate', 'Quick Attack', 'Confuse Ray', 'Ember']),
 ('Linoone', 22, 'Silk Scarf', 'Pickup', ['Headbutt', 'Pin Missile', 'Covet', 'Tail Whip']),
 ('Mightyena', 23, 'Rocky Helmet', 'Intimidate', ['Bite', 'Fire Fang', 'Ice Fang', 'Howl'])])
SEG['TRAINER_DEVAN'] = 2
T['TRAINER_DEVAN'] = ('Devan (Hiker), Route116', "", [
 ('Tyrogue', 19, None, 'Guts', ['Tackle', 'Focus Energy', 'Fake Out', 'Helping Hand']),
 ('Geodude', 19, None, 'Rock Head', ['Bulldoze', 'Smack Down', 'Tackle', 'Rock Polish']),
 ('Geodude', 20, 'Hard Stone', 'Rock Head', ['Bulldoze', 'Smack Down', 'Tackle', 'Rock Polish'])])
SEG['TRAINER_JERRY_1'] = 2
T['TRAINER_JERRY_1'] = ('Jerry (School Kid), Route116', "", [
 ('Meditite', 22, 'Quick Claw', 'Pure Power', ['Force Palm', 'Confusion', 'Fake Out', 'Detect']),
 ('Kadabra', 22, 'Twisted Spoon', 'Synchronize', ['Psybeam', 'Kinesis', 'Reflect', 'Teleport']),
 ('Monferno', 23, 'Charcoal', 'Iron Fist', ['Flame Wheel', 'Mach Punch', 'Fury Swipes', 'Taunt'])])
SEG['TRAINER_JOEY'] = 2
T['TRAINER_JOEY'] = ('Joey (Youngster), Route116', "", [
 ('Pancham', 19, None, 'Iron Fist', ['Arm Thrust', 'Taunt', 'Circle Throw', 'Low Sweep']),
 ('Machop', 20, 'Black Belt', 'Guts', ['Low Sweep', 'Knock Off', 'Leer', 'Revenge']),
 ('Tandemaus', 19, None, 'Run Away', ['Pound', 'Bullet Seed', 'Double Hit', 'Echoed Voice'])])
SEG['TRAINER_JOHNSON'] = 2
T['TRAINER_JOHNSON'] = ('Johnson (Youngster), Route116', "", [
 ('Mankey', 19, None, 'Vital Spirit', ['Fury Swipes', 'Low Kick', 'Seismic Toss', 'Swagger']),
 ('Shroomish', 19, None, 'Effect Spore', ['Mega Drain', 'Tackle', 'Leech Seed', 'Absorb']),
 ('Lombre', 20, 'Mystic Water', 'Swift Swim', ['Water Gun', 'Mega Drain', 'Knock Off', 'Growl'])])
SEG['TRAINER_JOSE'] = 2
T['TRAINER_JOSE'] = ('Jose (Bug Catcher), Route116', "", [
 ('Dustox', 19, None, 'Shield Dust', ['Bug Bite', 'Confusion', 'Poison Powder', 'Moonlight']),
 ('Beautifly', 19, None, 'Swarm', ['Bug Bite', 'Gust', 'Tackle', 'Morning Sun']),
 ('Ninjask', 20, 'Oran Berry', 'Speed Boost', ['Aerial Ace', 'Metal Claw', 'Scratch', 'Agility'])])
SEG['TRAINER_KAREN_1'] = 2
T['TRAINER_KAREN_1'] = ('Karen (School Kid), Route116', "", [
 ('Shroomish', 20, 'Miracle Seed', 'Effect Spore', ['Mega Drain', 'Tackle', 'Leech Seed', 'Absorb']),
 ('Kadabra', 19, None, 'Synchronize', ['Psybeam', 'Reflect', 'Confusion', 'Ally Switch'])])
SEG['TRAINER_SARAH'] = 2
T['TRAINER_SARAH'] = ('Sarah (Lady), Route116', "", [
 ('Litleo', 19, None, 'Rivalry', ['Ember', 'Work Up', 'Headbutt', 'Noble Roar']),
 ('Lombre', 19, None, 'Swift Swim', ['Water Gun', 'Mega Drain', 'Knock Off', 'Growl']),
 ('Linoone', 20, 'Sitrus Berry', 'Pickup', ['Belly Drum', 'Headbutt', 'Quick Attack', 'Pin Missile'])])
SEG['TRAINER_MIKE_2'] = 4
T['TRAINER_MIKE_2'] = ('Mike (Hiker), RusturfTunnel', "", [
 ('Graveler', 34, None, 'Rock Head', ['Rock Blast', 'Bulldoze', 'Smack Down', 'Rock Polish']),
 ('Graveler', 34, None, 'Rock Head', ['Rock Blast', 'Bulldoze', 'Smack Down', 'Rock Polish']),
 ('Machoke', 35, 'Sitrus Berry', 'Guts', ['Brick Break', 'Knock Off', 'Ice Punch', 'Bulk Up'])])
# ---------- Segment 3 (Gandhar, cap 35) ----------
SEG['TRAINER_AMY_AND_LIV_1'] = 3
T['TRAINER_AMY_AND_LIV_1'] = ('Amy & Liv (Twins), Route103', "", [
 ('Plusle', 29, None, 'Plus', ['Shock Wave', 'Signal Beam', 'Swift', 'Nasty Plot']),
 ('Minun', 30, 'Sitrus Berry', 'Minus', ['Shock Wave', 'Signal Beam', 'Swift', 'Nasty Plot']),
 ('Flaaffy', 29, None, 'Static', ['Shock Wave', 'Signal Beam', 'Round', 'Thunder Wave'])])
SEG['TRAINER_ANDREW'] = 3
T['TRAINER_ANDREW'] = ('Andrew (Fisherman), Route103', "", [
 ('Gyarados', 29, None, 'Intimidate', ['Brine', 'Lash Out', 'Temper Flare', 'Dragon Dance']),
 ('Tentacool', 29, None, 'Clear Body', ['Bubble Beam', 'Venoshock', 'Giga Drain', 'Toxic']),
 ('Gyarados', 30, 'Mystic Water', 'Intimidate', ['Brine', 'Lash Out', 'Temper Flare', 'Dragon Dance'])])
SEG['TRAINER_DAISY'] = 3
T['TRAINER_DAISY'] = ('Daisy (Aroma Lady), Route103', "", [
 ('Breloom', 28, None, 'Effect Spore', ['Brick Break', 'Thunder Punch', 'Giga Drain', 'Swords Dance']),
 ('Roselia', 29, 'Miracle Seed', 'Natural Cure', ['Giga Drain', 'Venoshock', 'Round', 'Toxic']),
 ('Linoone', 28, None, 'Pickup', ['Headbutt', 'Stomping Tantrum', 'Shadow Claw', 'Thunder Wave'])])
SEG['TRAINER_ISABELLE'] = 6
T['TRAINER_ISABELLE'] = ('Isabelle (Swimmer F), Route103', "", [
 ('Azumarill', 49, 'Mystic Water', 'Thick Fat', ['Liquidation', 'Play Rough', 'Ice Punch', 'Toxic']),
 ('Ampharos', 48, None, 'Static', ['Thunderbolt', 'Signal Beam', 'Power Gem', 'Thunder Wave']),
 ('Linoone', 48, None, 'Pickup', ['Body Slam', 'Seed Bomb', 'Throat Chop', 'Thunder Wave'])])
SEG['TRAINER_MARCOS'] = 3
T['TRAINER_MARCOS'] = ('Marcos (Guitarist), Route103', "", [
 ('Electrode', 30, 'Magnet', 'Soundproof', ['Shock Wave', 'Signal Beam', 'Swift', 'Thunder Wave']),
 ('Staravia', 29, None, 'Intimidate', ['Facade', 'Wing Attack', 'Steel Wing', 'Toxic']),
 ('Toucannon', 29, None, 'Keen Eye', ['Facade', 'Pluck', 'Brick Break', 'Swords Dance'])])
SEG['TRAINER_MIGUEL_1'] = 3
T['TRAINER_MIGUEL_1'] = ('Miguel (Pokefan), Route103', "", [
 ('Skitty', 30, 'Silk Scarf', 'Cute Charm', ['Facade', 'Wake Up Slap', 'Payback', 'Thunder Wave']),
 ('Staravia', 29, None, 'Intimidate', ['Facade', 'Wing Attack', 'Steel Wing', 'Toxic']),
 ('Linoone', 29, None, 'Pickup', ['Headbutt', 'Stomping Tantrum', 'Shadow Claw', 'Thunder Wave'])])
SEG['TRAINER_PETE'] = 6
T['TRAINER_PETE'] = ('Pete (Swimmer M), Route103', "", [
 ('Tentacruel', 49, 'Mystic Water', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Pelipper', 48, None, 'Keen Eye', ['Air Slash', 'Surf', 'Ice Beam', 'Roost']),
 ('Ampharos', 48, None, 'Static', ['Thunderbolt', 'Signal Beam', 'Power Gem', 'Thunder Wave'])])
SEG['TRAINER_RHETT'] = 3
T['TRAINER_RHETT'] = ('Rhett (Black Belt), Route103', "", [
 ('Hariyama', 30, 'Black Belt', 'Thick Fat', ['Brick Break', 'Fire Punch', 'Ice Punch', 'Bulk Up']),
 ('Staravia', 29, None, 'Intimidate', ['Facade', 'Wing Attack', 'Steel Wing', 'Toxic']),
 ('Linoone', 29, None, 'Pickup', ['Headbutt', 'Stomping Tantrum', 'Shadow Claw', 'Thunder Wave'])])
SEG['TRAINER_CHANDLER'] = 3
T['TRAINER_CHANDLER'] = ('Chandler (Tuber M), Route109', "", [
 ('Tentacool', 27, None, 'Clear Body', ['Bubble Beam', 'Venoshock', 'Giga Drain', 'Toxic']),
 ('Tentacool', 28, 'Sitrus Berry', 'Clear Body', ['Bubble Beam', 'Venoshock', 'Giga Drain', 'Toxic']),
 ('Pelipper', 27, None, 'Keen Eye', ['Air Slash', 'Brine', 'Ominous Wind', 'Toxic'])])
SEG['TRAINER_EDMOND'] = 3
T['TRAINER_EDMOND'] = ('Edmond (Sailor), Route109', "", [
 ('Pelipper', 29, 'Sitrus Berry', 'Keen Eye', ['Air Slash', 'Brine', 'Ominous Wind', 'Toxic']),
 ('Scyther', 28, None, 'Swarm', ['Skitter Smack', 'Wing Attack', 'Brick Break', 'Swords Dance']),
 ('Tranquill', 28, None, 'Big Pecks', ['Facade', 'Aerial Ace', 'Night Slash', 'Toxic'])])
SEG['TRAINER_HAILEY'] = 3
T['TRAINER_HAILEY'] = ('Hailey (Tuber F), Route109', "", [
 ('Azumarill', 29, 'Mystic Water', 'Thick Fat', ['Bubble Beam', 'Draining Kiss', 'Round', 'Toxic']),
 ('Hatterene', 28, None, 'Healer', ['Psychic Noise', 'Draining Kiss', 'Giga Drain', 'Calm Mind']),
 ('Lapras', 28, None, 'Water Absorb', ['Avalanche', 'Facade', 'Smart Strike', 'Dragon Dance'])])
SEG['TRAINER_HUEY'] = 3
T['TRAINER_HUEY'] = ('Huey (Sailor), Route109', "", [
 ('Pelipper', 27, None, 'Keen Eye', ['Air Slash', 'Brine', 'Ominous Wind', 'Toxic']),
 ('Machoke', 28, 'Sitrus Berry', 'Guts', ['Brick Break', 'Fire Punch', 'Ice Punch', 'Bulk Up']),
 ('Throh', 27, None, 'Guts', ['Brick Break', 'Fire Punch', 'Ice Punch', 'Bulk Up'])])
SEG['TRAINER_LOLA_1'] = 3
T['TRAINER_LOLA_1'] = ('Lola (Tuber F), Route109', "", [
 ('Azumarill', 27, None, 'Thick Fat', ['Bubble Beam', 'Draining Kiss', 'Round', 'Toxic']),
 ('Azumarill', 28, 'Sitrus Berry', 'Thick Fat', ['Bubble Beam', 'Draining Kiss', 'Round', 'Toxic']),
 ('Loudred', 27, None, 'Soundproof', ['Facade', 'Brick Break', 'Fire Punch', 'Toxic'])])
SEG['TRAINER_RICKY_1'] = 3
T['TRAINER_RICKY_1'] = ('Ricky (Tuber M), Route109', "", [
 ('Linoone', 29, 'Sitrus Berry', 'Pickup', ['Headbutt', 'Stomping Tantrum', 'Shadow Claw', 'Thunder Wave']),
 ('Wyrdeer', 28, None, 'Intimidate', ['Facade', 'Psychic Noise', 'Bite', 'Thunder Wave']),
 ('Drampa', 28, None, 'Berserk', ['Dragon Breath', 'Round', 'Signal Beam', 'Calm Mind'])])
SEG['TRAINER_DWAYNE'] = 3
T['TRAINER_DWAYNE'] = ('Dwayne (Sailor), Route109_SeashoreHouse', "", [
 ('Pelipper', 27, None, 'Keen Eye', ['Air Slash', 'Brine', 'Ominous Wind', 'Toxic']),
 ('Machop', 27, None, 'Guts', ['Brick Break', 'Fire Punch', 'Ice Punch', 'Bulk Up']),
 ('Tentacool', 28, 'Mystic Water', 'Clear Body', ['Bubble Beam', 'Venoshock', 'Giga Drain', 'Toxic'])])
SEG['TRAINER_JOHANNA'] = 3
T['TRAINER_JOHANNA'] = ('Johanna (Beauty), Route109_SeashoreHouse', "", [
 ('Goldeen', 29, 'Mystic Water', 'Swift Swim', ['Bubble Beam', 'Facade', 'Smart Strike', 'Swords Dance']),
 ('Clawitzer', 28, None, 'Mega Launcher', ['Bubble Beam', 'Venoshock', 'Round', 'Toxic']),
 ('Slowbro', 28, None, 'Oblivious', ['Psychic Noise', 'Brine', 'Signal Beam', 'Calm Mind'])])
SEG['TRAINER_SIMON'] = 3
T['TRAINER_SIMON'] = ('Simon (Tuber M), Route109_SeashoreHouse', "", [
 ('Azumarill', 27, None, 'Thick Fat', ['Bubble Beam', 'Draining Kiss', 'Round', 'Toxic']),
 ('Azumarill', 28, 'Sitrus Berry', 'Thick Fat', ['Bubble Beam', 'Draining Kiss', 'Round', 'Toxic']),
 ('Walrein', 27, None, 'Thick Fat', ['Brine', 'Aurora Beam', 'Signal Beam', 'Toxic'])])
SEG['TRAINER_ABIGAIL_1'] = 3
T['TRAINER_ABIGAIL_1'] = ('Abigail (Triathlete), Route110', "", [
 ('Magnezone', 30, 'Magnet', 'Magnet Pull', ['Rising Voltage', 'Signal Beam', 'Round', 'Iron Defense']),
 ('Minun', 29, None, 'Minus', ['Shock Wave', 'Signal Beam', 'Swift', 'Nasty Plot']),
 ('Zebstrika', 29, None, 'Lightning Rod', ['Spark', 'Facade', 'Smart Strike', 'Thunder Wave'])])
SEG['TRAINER_ALYSSA'] = 3
T['TRAINER_ALYSSA'] = ('Alyssa (Triathlete), Route110', "", [
 ('Magnezone', 30, 'Sitrus Berry', 'Magnet Pull', ['Rising Voltage', 'Signal Beam', 'Round', 'Iron Defense']),
 ('Flaaffy', 29, None, 'Static', ['Shock Wave', 'Signal Beam', 'Round', 'Thunder Wave']),
 ('Manectric', 29, None, 'Static', ['Rising Voltage', 'Signal Beam', 'Flame Burst', 'Thunder Wave'])])
SEG['TRAINER_ANTHONY'] = 3
T['TRAINER_ANTHONY'] = ('Anthony (Triathlete), Route110', "", [
 ('Magnemite', 28, None, 'Magnet Pull', ['Rising Voltage', 'Signal Beam', 'Round', 'Iron Defense']),
 ('Magnemite', 29, 'Sitrus Berry', 'Magnet Pull', ['Rising Voltage', 'Signal Beam', 'Round', 'Iron Defense']),
 ('Swalot', 28, None, 'Liquid Ooze', ['Sludge', 'Brick Break', 'Fire Punch', 'Swords Dance'])])
SEG['TRAINER_BENJAMIN_1'] = 3
T['TRAINER_BENJAMIN_1'] = ('Benjamin (Triathlete), Route110', "", [
 ('Magnezone', 30, 'Sitrus Berry', 'Magnet Pull', ['Rising Voltage', 'Signal Beam', 'Round', 'Iron Defense']),
 ('Helioptile', 29, None, 'Dry Skin', ['Rising Voltage', 'Round', 'Signal Beam', 'Thunder Wave']),
 ('Manectric', 29, None, 'Static', ['Rising Voltage', 'Signal Beam', 'Flame Burst', 'Thunder Wave'])])
SEG['TRAINER_DALE'] = 3
T['TRAINER_DALE'] = ('Dale (Fisherman), Route110', "", [
 ('Tentacool', 27, None, 'Clear Body', ['Bubble Beam', 'Venoshock', 'Giga Drain', 'Toxic']),
 ('Wailmer', 28, 'Sitrus Berry', 'Water Veil', ['Brine', 'Facade', 'Avalanche', 'Toxic']),
 ('Tentacool', 28, None, 'Clear Body', ['Bubble Beam', 'Venoshock', 'Giga Drain', 'Toxic']),
 ('Wailmer', 29, 'Mystic Water', 'Water Veil', ['Brine', 'Facade', 'Avalanche', 'Toxic'])])
SEG['TRAINER_EDWARD'] = 3
T['TRAINER_EDWARD'] = ('Edward (Psychic), Route110', "", [
 ('Kadabra', 30, 'Twisted Spoon', 'Synchronize', ['Psybeam', 'Signal Beam', 'Round', 'Calm Mind']),
 ('Manectric', 29, None, 'Static', ['Rising Voltage', 'Signal Beam', 'Flame Burst', 'Thunder Wave']),
 ('Zebstrika', 29, None, 'Lightning Rod', ['Spark', 'Facade', 'Smart Strike', 'Thunder Wave'])])
SEG['TRAINER_EDWIN_1'] = 3
T['TRAINER_EDWIN_1'] = ('Edwin (Collector), Route110', "", [
 ('Lombre', 28, None, 'Swift Swim', ['Giga Drain', 'Bubble Beam', 'Round', 'Toxic']),
 ('Nuzleaf', 29, 'Miracle Seed', 'Chlorophyll', ['Lash Out', 'Grassy Glide', 'Brick Break', 'Swords Dance']),
 ('Flaaffy', 28, None, 'Static', ['Shock Wave', 'Signal Beam', 'Round', 'Thunder Wave'])])
SEG['TRAINER_JACLYN'] = 3
T['TRAINER_JACLYN'] = ('Jaclyn (Psychic), Route110', "", [
 ('Kirlia', 30, 'Sitrus Berry', 'Synchronize', ['Psybeam', 'Draining Kiss', 'Hypnosis', 'Charm']),
 ('Girafarig', 29, None, 'Inner Focus', ['Psybeam', 'Stomp', 'Double Hit', 'Agility']),
 ('Staryu', 29, None, 'Natural Cure', ['Brine', 'Psybeam', 'Swift', 'Confuse Ray'])])
SEG['TRAINER_JACOB'] = 3
T['TRAINER_JACOB'] = ('Jacob (Triathlete), Route110', "", [
 ('Voltorb', 28, None, 'Soundproof', ['Shock Wave', 'Signal Beam', 'Swift', 'Thunder Wave']),
 ('Voltorb', 28, None, 'Soundproof', ['Shock Wave', 'Signal Beam', 'Swift', 'Thunder Wave']),
 ('Magnemite', 29, 'Magnet', 'Magnet Pull', ['Rising Voltage', 'Signal Beam', 'Round', 'Iron Defense'])])
SEG['TRAINER_JASMINE'] = 3
T['TRAINER_JASMINE'] = ('Jasmine (Triathlete), Route110', "", [
 ('Magnemite', 28, None, 'Magnet Pull', ['Rising Voltage', 'Signal Beam', 'Round', 'Iron Defense']),
 ('Magnemite', 29, 'Sitrus Berry', 'Magnet Pull', ['Rising Voltage', 'Signal Beam', 'Round', 'Iron Defense']),
 ('Voltorb', 28, None, 'Soundproof', ['Shock Wave', 'Signal Beam', 'Swift', 'Thunder Wave'])])
SEG['TRAINER_JOSEPH'] = 3
T['TRAINER_JOSEPH'] = ('Joseph (Guitarist), Route110', "", [
 ('Manectric', 28, None, 'Static', ['Rising Voltage', 'Signal Beam', 'Flame Burst', 'Thunder Wave']),
 ('Voltorb', 29, 'Magnet', 'Soundproof', ['Shock Wave', 'Signal Beam', 'Swift', 'Thunder Wave']),
 ('Togedemaru', 28, None, 'Iron Barbs', ['Spark', 'Facade', 'Assurance', 'Thunder Wave'])])
SEG['TRAINER_KALEB'] = 3
T['TRAINER_KALEB'] = ('Kaleb (Pokefan), Route110', "", [
 ('Minun', 28, None, 'Minus', ['Shock Wave', 'Signal Beam', 'Swift', 'Nasty Plot']),
 ('Plusle', 29, 'Magnet', 'Plus', ['Shock Wave', 'Signal Beam', 'Swift', 'Nasty Plot']),
 ('Swalot', 28, None, 'Liquid Ooze', ['Sludge', 'Brick Break', 'Fire Punch', 'Swords Dance'])])
SEG['TRAINER_TIMMY'] = 3
T['TRAINER_TIMMY'] = ('Timmy (Youngster), Route110', "", [
 ('Aron', 30, 'Metal Coat', 'Sturdy', ['Rock Slide', 'Metal Claw', 'Headbutt', 'Iron Defense']),
 ('Manectric', 29, None, 'Static', ['Rising Voltage', 'Signal Beam', 'Flame Burst', 'Thunder Wave']),
 ('Zebstrika', 29, None, 'Lightning Rod', ['Spark', 'Facade', 'Smart Strike', 'Thunder Wave'])])
SEG['TRAINER_EDDIE'] = 3
T['TRAINER_EDDIE'] = ('Eddie (Youngster), Route110_TrickHousePuzzle1', "", [
 ('Linoone', 29, None, 'Pickup', ['Headbutt', 'Stomping Tantrum', 'Shadow Claw', 'Thunder Wave']),
 ('Linoone', 30, 'Silk Scarf', 'Pickup', ['Headbutt', 'Stomping Tantrum', 'Shadow Claw', 'Thunder Wave']),
 ('Pyroar', 29, None, 'Rivalry', ['Burning Jealousy', 'Round', 'Snarl', 'Will O Wisp'])])
SEG['TRAINER_ROBIN'] = 3
T['TRAINER_ROBIN'] = ('Robin (Lass), Route110_TrickHousePuzzle1', "", [
 ('Skitty', 28, None, 'Cute Charm', ['Facade', 'Wake Up Slap', 'Payback', 'Thunder Wave']),
 ('Breloom', 28, None, 'Effect Spore', ['Brick Break', 'Thunder Punch', 'Giga Drain', 'Swords Dance']),
 ('Azumarill', 29, 'Mystic Water', 'Thick Fat', ['Bubble Beam', 'Draining Kiss', 'Round', 'Toxic'])])
SEG['TRAINER_SALLY'] = 3
T['TRAINER_SALLY'] = ('Sally (Lass), Route110_TrickHousePuzzle1', "", [
 ('Gloom', 30, 'Miracle Seed', 'Chlorophyll', ['Giga Drain', 'Venoshock', 'Round', 'Toxic']),
 ('Skiddo', 29, None, 'Sap Sipper', ['Horn Leech', 'Brick Break', 'Stomping Tantrum', 'Bulk Up']),
 ('Meganium', 29, None, 'Overgrow', ['Giga Drain', 'Ancient Power', 'Round', 'Toxic'])])
# ---------- Segment 4 (Natalyn, cap 39) ----------
SEG['TRAINER_AUTUMN'] = 4
T['TRAINER_AUTUMN'] = ('Autumn (Picnicker), JaggedPass', "", [
 ('Breloom', 40, 'Sitrus Berry', 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Scovillain', 39, None, 'Chlorophyll', ['Seed Bomb', 'Temper Flare', 'Crunch', 'Will O Wisp']),
 ('Toedscruel', 39, None, 'Mycelium Might', ['Giga Drain', 'Dazzling Gleam', 'Flash Cannon', 'Toxic'])])
SEG['TRAINER_DIANA_1'] = 4
T['TRAINER_DIANA_1'] = ('Diana (Picnicker), JaggedPass', "", [
 ('Breloom', 39, None, 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Vileplume', 39, None, 'Chlorophyll', ['Giga Drain', 'Venoshock', 'Dazzling Gleam', 'Toxic']),
 ('Altaria', 40, 'Sitrus Berry', 'Natural Cure', ['Dragon Claw', 'Pluck', 'Body Slam', 'Dragon Dance'])])
SEG['TRAINER_ERIC'] = 4
T['TRAINER_ERIC'] = ('Eric (Hiker), JaggedPass', "", [
 ('Golem', 39, None, 'Rock Head', ['Stomping Tantrum', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Claydol', 40, 'Sitrus Berry', 'Levitate', ['Drill Run', 'Zen Headbutt', 'Body Press', 'Iron Defense']),
 ('Lycanroc-Midnight', 39, None, 'Keen Eye', ['Rock Slide', 'Body Slam', 'Psychic Fangs', 'Swords Dance'])])
SEG['TRAINER_ETHAN_1'] = 4
T['TRAINER_ETHAN_1'] = ('Ethan (Camper), JaggedPass', "", [
 ('Linoone', 39, None, 'Pickup', ['Body Slam', 'Seed Bomb', 'Throat Chop', 'Thunder Wave']),
 ('Swellow', 40, 'Silk Scarf', 'Guts', ['Facade', 'Pluck', 'Steel Wing', 'Toxic']),
 ('Bouffalant', 39, None, 'Reckless', ['Body Slam', 'Throat Chop', 'Iron Head', 'Swords Dance'])])
SEG['TRAINER_JULIO'] = 4
T['TRAINER_JULIO'] = ('Julio (Triathlete), JaggedPass', "", [
 ('Magnezone', 40, 'Magnet', 'Magnet Pull', ['Flash Cannon', 'Discharge', 'Tri Attack', 'Iron Defense']),
 ('Pawmot', 39, None, 'Volt Absorb', ['Body Press', 'Thunder Punch', 'Crunch', 'Bulk Up']),
 ('Kilowattrel', 39, None, 'Wind Power', ['Discharge', 'Air Slash', 'Tera Blast', 'Thunder Wave'])])
SEG['TRAINER_MELISSA'] = 4
T['TRAINER_MELISSA'] = ('Melissa (Beauty), MtChimney', "", [
 ('Azumarill', 40, 'Mystic Water', 'Thick Fat', ['Alluring Voice', 'Scald', 'Tera Blast', 'Toxic']),
 ('Mawile', 39, None, 'Hyper Cutter', ['Iron Head', 'Body Slam', 'Psychic Fangs', 'Swords Dance']),
 ('Gastrodon-East', 39, None, 'Sticky Hold', ['Water Pulse', 'Ancient Power', 'Body Slam', 'Recover'])])
SEG['TRAINER_SAWYER_1'] = 4
T['TRAINER_SAWYER_1'] = ('Sawyer (Hiker), MtChimney', "", [
 ('Golem', 40, 'Hard Stone', 'Rock Head', ['Stomping Tantrum', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Gliscor', 39, None, 'Hyper Cutter', ['Aerial Ace', 'Bulldoze', 'Psychic Fangs', 'Swords Dance']),
 ('Krokorok', 39, None, 'Intimidate', ['Crunch', 'Stomping Tantrum', 'Body Slam', 'Toxic'])])
SEG['TRAINER_SHEILA'] = 4
T['TRAINER_SHEILA'] = ('Sheila (Beauty), MtChimney', "", [
 ('Breloom', 40, 'Miracle Seed', 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Parasect', 39, None, 'Effect Spore', ['Leech Life', 'Seed Bomb', 'Body Slam', 'Swords Dance']),
 ('Shiftry', 39, None, 'Chlorophyll', ['Seed Bomb', 'Throat Chop', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_SHELBY_1'] = 4
T['TRAINER_SHELBY_1'] = ('Shelby (Expert), MtChimney', "", [
 ('Meditite', 39, None, 'Telepathy', ['Brick Break', 'Zen Headbutt', 'Body Slam', 'Bulk Up']),
 ('Hariyama', 40, 'Sitrus Berry', 'Thick Fat', ['Body Press', 'Body Slam', 'Iron Head', 'Bulk Up']),
 ('Wyrdeer', 39, None, 'Intimidate', ['Body Slam', 'Zen Headbutt', 'Lunge', 'Thunder Wave'])])
SEG['TRAINER_SHIRLEY'] = 4
T['TRAINER_SHIRLEY'] = ('Shirley (Beauty), MtChimney', "", [
 ('Camerupt', 40, 'Charcoal', 'Magma Armor', ['Lava Plume', 'Scorching Sands', 'Flash Cannon', 'Will O Wisp']),
 ('Vibrava', 39, None, 'Levitate', ['Dragon Claw', 'Bulldoze', 'Body Slam', 'Toxic']),
 ('Gliscor', 39, None, 'Hyper Cutter', ['Aerial Ace', 'Bulldoze', 'Psychic Fangs', 'Swords Dance'])])
SEG['TRAINER_GEORGIA'] = 4
T['TRAINER_GEORGIA'] = ('Georgia (School Kid), Route110_TrickHousePuzzle2', "", [
 ('Breloom', 34, None, 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Beautifly', 35, 'Silver Powder', 'Swarm', ['Signal Beam', 'Air Slash', 'Shadow Ball', 'Quiver Dance']),
 ('Frosmoth', 34, None, 'Shield Dust', ['Aurora Beam', 'Dazzling Gleam', 'Tera Blast', 'Calm Mind'])])
SEG['TRAINER_PAUL'] = 4
T['TRAINER_PAUL'] = ('Paul (School Kid), Route110_TrickHousePuzzle2', "", [
 ('Camerupt', 34, None, 'Magma Armor', ['Lava Plume', 'Scorching Sands', 'Flash Cannon', 'Will O Wisp']),
 ('Vileplume', 34, None, 'Chlorophyll', ['Giga Drain', 'Venoshock', 'Dazzling Gleam', 'Toxic']),
 ('Pelipper', 35, 'Sitrus Berry', 'Keen Eye', ['Scald', 'Air Slash', 'Tera Blast', 'Toxic'])])
SEG['TRAINER_TED'] = 4
T['TRAINER_TED'] = ('Ted (School Kid), Route110_TrickHousePuzzle2', "", [
 ('Gardevoir', 35, 'Twisted Spoon', 'Synchronize', ['Dazzling Gleam', 'Expanding Force', 'Aura Sphere', 'Calm Mind']),
 ('Farigiraf', 34, None, 'Cud Chew', ['Expanding Force', 'Tera Blast', 'Dazzling Gleam', 'Calm Mind']),
 ('Wigglytuff', 34, None, 'Cute Charm', ['Alluring Voice', 'Tera Blast', 'Dark Pulse', 'Calm Mind'])])
SEG['TRAINER_BIANCA'] = 4
T['TRAINER_BIANCA'] = ('Bianca (Picnicker), Route111', "", [
 ('Breloom', 35, 'Miracle Seed', 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Trapinch', 34, None, 'Hyper Cutter', ['Bulldoze', 'Body Slam', 'Crunch', 'Toxic']),
 ('Silicobra', 34, None, 'Sand Spit', ['Drill Run', 'Body Slam', 'Rock Slide', 'Stealth Rock'])])
SEG['TRAINER_BROOKE_1'] = 4
T['TRAINER_BROOKE_1'] = ('Brooke (Cooltrainer), Route111', "", [
 ('Pelipper', 36, None, 'Keen Eye', ['Scald', 'Air Slash', 'Tera Blast', 'Toxic']),
 ('Camerupt', 36, None, 'Magma Armor', ['Lava Plume', 'Scorching Sands', 'Flash Cannon', 'Will O Wisp']),
 ('Roserade', 37, 'Miracle Seed', 'Natural Cure', ['Giga Drain', 'Venoshock', 'Dazzling Gleam', 'Toxic'])])
SEG['TRAINER_CELINA'] = 4
T['TRAINER_CELINA'] = ('Celina (Aroma Lady), Route111', "", [
 ('Roserade', 35, 'Miracle Seed', 'Natural Cure', ['Giga Drain', 'Venoshock', 'Dazzling Gleam', 'Toxic']),
 ('Trapinch', 34, None, 'Hyper Cutter', ['Bulldoze', 'Body Slam', 'Crunch', 'Toxic']),
 ('Silicobra', 34, None, 'Sand Spit', ['Drill Run', 'Body Slam', 'Rock Slide', 'Stealth Rock'])])
SEG['TRAINER_DAISUKE'] = 4
T['TRAINER_DAISUKE'] = ('Daisuke (Black Belt), Route111', "", [
 ('Machamp', 38, 'Sitrus Berry', 'Guts', ['Brick Break', 'Body Slam', 'Darkest Lariat', 'Bulk Up']),
 ('Sandygast', 37, None, 'Water Compaction', ['Shadow Ball', 'Scorching Sands', 'Flash Cannon', 'Iron Defense']),
 ('Silicobra', 37, None, 'Sand Spit', ['Drill Run', 'Body Slam', 'Rock Slide', 'Stealth Rock'])])
SEG['TRAINER_HAYDEN'] = 4
T['TRAINER_HAYDEN'] = ('Hayden (Kindler), Route111', "", [
 ('Camerupt', 35, 'Charcoal', 'Magma Armor', ['Lava Plume', 'Scorching Sands', 'Flash Cannon', 'Will O Wisp']),
 ('Trapinch', 34, None, 'Hyper Cutter', ['Bulldoze', 'Body Slam', 'Crunch', 'Toxic']),
 ('Cacturne', 34, None, 'Water Absorb', ['Seed Bomb', 'Throat Chop', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_IRENE'] = 4
T['TRAINER_IRENE'] = ('Irene (Picnicker), Route111', "", [
 ('Breloom', 34, None, 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Azumarill', 35, 'Mystic Water', 'Thick Fat', ['Alluring Voice', 'Scald', 'Tera Blast', 'Toxic']),
 ('Hippowdon', 34, None, 'Sand Stream', ['Stomping Tantrum', 'Body Slam', 'Crunch', 'Toxic'])])
SEG['TRAINER_TRAVIS'] = 4
T['TRAINER_TRAVIS'] = ('Travis (Camper), Route111', "", [
 ('Sandslash', 35, 'Soft Sand', 'Sand Rush', ['Drill Run', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Trapinch', 34, None, 'Hyper Cutter', ['Bulldoze', 'Body Slam', 'Crunch', 'Toxic']),
 ('Sandygast', 34, None, 'Water Compaction', ['Shadow Ball', 'Scorching Sands', 'Flash Cannon', 'Iron Defense'])])
SEG['TRAINER_TYRON'] = 4
T['TRAINER_TYRON'] = ('Tyron (Camper), Route111', "", [
 ('Sandslash', 36, 'Soft Sand', 'Sand Rush', ['Drill Run', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Maractus', 35, None, 'Water Absorb', ['Giga Drain', 'Round', 'Poison Jab', 'Toxic']),
 ('Vibrava', 35, None, 'Levitate', ['Dragon Claw', 'Bulldoze', 'Body Slam', 'Toxic'])])
SEG['TRAINER_WILTON_1'] = 4
T['TRAINER_WILTON_1'] = ('Wilton (Cooltrainer), Route111', "", [
 ('Manectric', 36, None, 'Static', ['Discharge', 'Signal Beam', 'Flame Burst', 'Thunder Wave']),
 ('Wailmer', 36, None, 'Water Veil', ['Waterfall', 'Body Slam', 'Body Press', 'Toxic']),
 ('Hariyama', 37, 'Black Belt', 'Thick Fat', ['Body Press', 'Body Slam', 'Iron Head', 'Bulk Up'])])
SEG['TRAINER_BRICE'] = 4
T['TRAINER_BRICE'] = ('Brice (Hiker), Route112', "", [
 ('Camerupt', 34, None, 'Magma Armor', ['Lava Plume', 'Scorching Sands', 'Flash Cannon', 'Will O Wisp']),
 ('Machamp', 35, 'Black Belt', 'Guts', ['Brick Break', 'Body Slam', 'Darkest Lariat', 'Bulk Up']),
 ('Armarouge', 34, None, 'Flash Fire', ['Psyshock', 'Lava Plume', 'Dragon Pulse', 'Calm Mind'])])
SEG['TRAINER_BRYANT'] = 4
T['TRAINER_BRYANT'] = ('Bryant (Kindler), Route112', "", [
 ('Camerupt', 36, None, 'Magma Armor', ['Lava Plume', 'Scorching Sands', 'Flash Cannon', 'Will O Wisp']),
 ('Slugma', 37, 'Charcoal', 'Magma Armor', ['Lava Plume', 'Power Gem', 'Tera Blast', 'Iron Defense']),
 ('Litwick', 36, None, 'Flash Fire', ['Shadow Ball', 'Mystical Fire', 'Dark Pulse', 'Calm Mind'])])
SEG['TRAINER_SHAYLA'] = 4
T['TRAINER_SHAYLA'] = ('Shayla (Aroma Lady), Route112', "", [
 ('Breloom', 36, None, 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Roserade', 37, 'Sitrus Berry', 'Natural Cure', ['Giga Drain', 'Venoshock', 'Dazzling Gleam', 'Toxic']),
 ('Houndoom', 36, None, 'Early Bird', ['Dark Pulse', 'Burning Jealousy', 'Shadow Ball', 'Nasty Plot'])])
SEG['TRAINER_TRENT_1'] = 4
T['TRAINER_TRENT_1'] = ('Trent (Hiker), Route112', "", [
 ('Golem', 34, None, 'Rock Head', ['Stomping Tantrum', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Golem', 35, 'Sitrus Berry', 'Rock Head', ['Stomping Tantrum', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Golem', 34, None, 'Rock Head', ['Stomping Tantrum', 'Rock Slide', 'Body Slam', 'Iron Defense'])])
SEG['TRAINER_COBY'] = 4
T['TRAINER_COBY'] = ('Coby (Bird Keeper), Route113', "", [
 ('Skarmory', 37, None, 'Keen Eye', ['Drill Peck', 'Iron Head', 'Body Press', 'Swords Dance']),
 ('Swellow', 38, 'Sitrus Berry', 'Guts', ['Facade', 'Pluck', 'Steel Wing', 'Toxic']),
 ('Bergmite', 37, None, 'Own Tempo', ['Ice Fang', 'Body Slam', 'Crunch', 'Iron Defense'])])
SEG['TRAINER_DILLON'] = 4
T['TRAINER_DILLON'] = ('Dillon (Youngster), Route113', "", [
 ('Lairon', 38, 'Metal Coat', 'Sturdy', ['Iron Head', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Frosmoth', 37, None, 'Shield Dust', ['Aurora Beam', 'Dazzling Gleam', 'Tera Blast', 'Calm Mind']),
 ('Sandslash-Alola', 37, None, 'Slush Rush', ['Iron Head', 'Icicle Crash', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_JAYLEN'] = 4
T['TRAINER_JAYLEN'] = ('Jaylen (Youngster), Route113', "", [
 ('Vibrava', 38, 'Sitrus Berry', 'Levitate', ['Dragon Claw', 'Bulldoze', 'Body Slam', 'Toxic']),
 ('Ninetales-Alola', 37, None, 'Snow Warning', ['Dazzling Gleam', 'Freeze Dry', 'Extrasensory', 'Calm Mind']),
 ('Skarmory', 37, None, 'Keen Eye', ['Drill Peck', 'Iron Head', 'Body Press', 'Swords Dance'])])
SEG['TRAINER_LAO_1'] = 4
T['TRAINER_LAO_1'] = ('Lao (Ninja Boy), Route113', "", [
 ('Koffing', 36, None, 'Levitate', ['Sludge', 'Body Slam', 'Assurance', 'Will O Wisp']),
 ('Koffing', 36, None, 'Levitate', ['Sludge', 'Body Slam', 'Assurance', 'Will O Wisp']),
 ('Weezing', 37, 'Poison Barb', 'Levitate', ['Sludge', 'Body Slam', 'Assurance', 'Will O Wisp'])])
SEG['TRAINER_LAWRENCE'] = 4
T['TRAINER_LAWRENCE'] = ('Lawrence (Camper), Route113', "", [
 ('Baltoy', 36, None, 'Levitate', ['Drill Run', 'Zen Headbutt', 'Facade', 'Toxic']),
 ('Sandslash', 37, 'Soft Sand', 'Sand Rush', ['Drill Run', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Skarmory', 36, None, 'Keen Eye', ['Drill Peck', 'Iron Head', 'Body Press', 'Swords Dance'])])
SEG['TRAINER_LUNG'] = 4
T['TRAINER_LUNG'] = ('Lung (Ninja Boy), Route113', "", [
 ('Shedinja', 36, 'Spell Tag', 'Wonder Guard', ['Shadow Sneak', 'Shadow Claw', 'Dig', 'Confuse Ray']),
 ('Frogadier', 36, 'Mystic Water', 'Torrent', ['Water Pulse', 'Smack Down', 'Lick', 'Quick Attack']),
 ('Crobat', 36, 'Poison Barb', 'Inner Focus', ['Poison Fang', 'Air Cutter', 'Bite', 'Steel Wing']),
 ('Ninjask', 37, 'Wide Lens', 'Speed Boost', ['Bug Bite', 'Aerial Ace', 'Dig', 'Swords Dance'])])
SEG['TRAINER_MADELINE_1'] = 4
T['TRAINER_MADELINE_1'] = ('Madeline (Parasol Lady), Route113', "", [
 ('Camerupt', 38, 'Sitrus Berry', 'Magma Armor', ['Lava Plume', 'Scorching Sands', 'Flash Cannon', 'Will O Wisp']),
 ('Spinda', 37, None, 'Own Tempo', ['Body Slam', 'Brick Break', 'Fire Punch', 'Toxic']),
 ('Snover', 37, None, 'Snow Warning', ['Seed Bomb', 'Icicle Crash', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_SOPHIE'] = 4
T['TRAINER_SOPHIE'] = ('Sophie (Picnicker), Route113', "", [
 ('Azumarill', 37, None, 'Thick Fat', ['Alluring Voice', 'Scald', 'Tera Blast', 'Toxic']),
 ('Ludicolo', 38, 'Sitrus Berry', 'Swift Swim', ['Scald', 'Giga Drain', 'Tera Blast', 'Toxic']),
 ('Sandslash-Alola', 37, None, 'Slush Rush', ['Iron Head', 'Icicle Crash', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_TORI_AND_TIA'] = 4
T['TRAINER_TORI_AND_TIA'] = ('Tori & Tia (Twins), Route113', "", [
 ('Spinda', 37, None, 'Own Tempo', ['Body Slam', 'Brick Break', 'Fire Punch', 'Toxic']),
 ('Spinda', 38, 'Sitrus Berry', 'Own Tempo', ['Body Slam', 'Brick Break', 'Fire Punch', 'Toxic']),
 ('Sandslash-Alola', 37, None, 'Slush Rush', ['Iron Head', 'Icicle Crash', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_WYATT'] = 4
T['TRAINER_WYATT'] = ('Wyatt (Pokemaniac), Route113', "", [
 ('Lairon', 36, None, 'Sturdy', ['Iron Head', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Lairon', 37, 'Sitrus Berry', 'Sturdy', ['Iron Head', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Ninetales-Alola', 36, None, 'Snow Warning', ['Dazzling Gleam', 'Freeze Dry', 'Extrasensory', 'Calm Mind'])])
SEG['TRAINER_ANGELINA'] = 4
T['TRAINER_ANGELINA'] = ('Angelina (Picnicker), Route114', "", [
 ('Ludicolo', 36, None, 'Swift Swim', ['Scald', 'Giga Drain', 'Tera Blast', 'Toxic']),
 ('Azumarill', 37, 'Mystic Water', 'Thick Fat', ['Alluring Voice', 'Scald', 'Tera Blast', 'Toxic']),
 ('Zangoose', 36, None, 'Immunity', ['Body Slam', 'Poison Jab', 'Seed Bomb', 'Swords Dance'])])
SEG['TRAINER_BERNIE_1'] = 4
T['TRAINER_BERNIE_1'] = ('Bernie (Kindler), Route114', "", [
 ('Slugma', 36, None, 'Magma Armor', ['Lava Plume', 'Power Gem', 'Tera Blast', 'Iron Defense']),
 ('Pelipper', 37, 'Mystic Water', 'Keen Eye', ['Scald', 'Air Slash', 'Tera Blast', 'Toxic']),
 ('Swablu', 36, None, 'Natural Cure', ['Body Slam', 'Aerial Ace', 'Steel Wing', 'Toxic'])])
SEG['TRAINER_CHARLOTTE'] = 4
T['TRAINER_CHARLOTTE'] = ('Charlotte (Picnicker), Route114', "", [
 ('Shiinotic', 36, 'Fairy Feather', 'Effect Spore', ['Dazzling Gleam', 'Giga Drain', 'Moonlight', 'Strength Sap']),
 ('Seviper', 36, 'Poison Barb', 'Shed Skin', ['Venoshock', 'Flamethrower', 'Giga Drain', 'Glare']),
 ('Ludicolo', 36, 'Mystic Water', 'Swift Swim', ['Bubble Beam', 'Giga Drain', 'Fake Out', 'Rain Dance']),
 ('Altaria', 37, 'Wise Glasses', 'Natural Cure', ['Dragon Breath', 'Disarming Voice', 'Flamethrower', 'Roost'])])
SEG['TRAINER_CLAUDE'] = 4
T['TRAINER_CLAUDE'] = ('Claude (Fisherman), Route114', "", [
 ('Gyarados', 36, None, 'Intimidate', ['Waterfall', 'Body Slam', 'Crunch', 'Dragon Dance']),
 ('Seaking', 36, None, 'Swift Swim', ['Waterfall', 'Body Slam', 'Poison Jab', 'Swords Dance']),
 ('Whiscash', 37, 'Mystic Water', 'Oblivious', ['Liquidation', 'Stomping Tantrum', 'Body Slam', 'Dragon Dance'])])
SEG['TRAINER_KAI'] = 4
T['TRAINER_KAI'] = ('Kai (Fisherman), Route114', "", [
 ('Whiscash', 38, 'Sitrus Berry', 'Oblivious', ['Liquidation', 'Stomping Tantrum', 'Body Slam', 'Dragon Dance']),
 ('Ludicolo', 37, None, 'Swift Swim', ['Scald', 'Giga Drain', 'Tera Blast', 'Toxic']),
 ('Altaria', 37, None, 'Natural Cure', ['Dragon Claw', 'Pluck', 'Body Slam', 'Dragon Dance'])])
SEG['TRAINER_LENNY'] = 4
T['TRAINER_LENNY'] = ('Lenny (Hiker), Route114', "", [
 ('Golem', 36, None, 'Rock Head', ['Stomping Tantrum', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Machamp', 37, 'Sitrus Berry', 'Guts', ['Brick Break', 'Body Slam', 'Darkest Lariat', 'Bulk Up']),
 ('Ludicolo', 36, None, 'Swift Swim', ['Scald', 'Giga Drain', 'Tera Blast', 'Toxic'])])
SEG['TRAINER_LUCAS_1'] = 4
T['TRAINER_LUCAS_1'] = ('Lucas (Hiker), Route114', "", [
 ('Golem', 36, None, 'Rock Head', ['Stomping Tantrum', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Camerupt', 37, 'Charcoal', 'Magma Armor', ['Lava Plume', 'Scorching Sands', 'Flash Cannon', 'Will O Wisp']),
 ('Croagunk', 36, None, 'Anticipation', ['Poison Jab', 'Brick Break', 'Strength', 'Bulk Up'])])
SEG['TRAINER_NANCY'] = 4
T['TRAINER_NANCY'] = ('Nancy (Picnicker), Route114', "", [
 ('Azumarill', 36, None, 'Thick Fat', ['Alluring Voice', 'Scald', 'Tera Blast', 'Toxic']),
 ('Ludicolo', 37, 'Mystic Water', 'Swift Swim', ['Scald', 'Giga Drain', 'Tera Blast', 'Toxic']),
 ('Toedscruel', 36, None, 'Mycelium Might', ['Giga Drain', 'Dazzling Gleam', 'Flash Cannon', 'Toxic'])])
SEG['TRAINER_NOLAN'] = 4
T['TRAINER_NOLAN'] = ('Nolan (Fisherman), Route114', "", [
 ('Whiscash', 38, 'Sitrus Berry', 'Oblivious', ['Liquidation', 'Stomping Tantrum', 'Body Slam', 'Dragon Dance']),
 ('Goomy', 37, None, 'Sap Sipper', ['Dragon Pulse', 'Tera Blast', 'Water Pulse', 'Toxic']),
 ('Ludicolo', 37, None, 'Swift Swim', ['Scald', 'Giga Drain', 'Tera Blast', 'Toxic'])])
SEG['TRAINER_SHANE'] = 4
T['TRAINER_SHANE'] = ('Shane (Camper), Route114', "", [
 ('Sandslash', 36, None, 'Sand Rush', ['Drill Run', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Shiftry', 37, 'Sitrus Berry', 'Chlorophyll', ['Seed Bomb', 'Throat Chop', 'Body Slam', 'Swords Dance']),
 ('Zangoose', 36, None, 'Immunity', ['Body Slam', 'Poison Jab', 'Seed Bomb', 'Swords Dance'])])
SEG['TRAINER_STEVE_1'] = 4
T['TRAINER_STEVE_1'] = ('Steve (Pokemaniac), Route114', "", [
 ('Lairon', 38, 'Metal Coat', 'Sturdy', ['Iron Head', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Seviper', 37, None, 'Shed Skin', ['Poison Jab', 'Body Slam', 'Psychic Fangs', 'Swords Dance']),
 ('Ludicolo', 37, None, 'Swift Swim', ['Scald', 'Giga Drain', 'Tera Blast', 'Toxic'])])
SEG['TRAINER_TYRA_AND_IVY'] = 4
T['TRAINER_TYRA_AND_IVY'] = ('Tyra & Ivy (Sr And Jr), Route114', "", [
 ('Roserade', 37, None, 'Natural Cure', ['Giga Drain', 'Venoshock', 'Dazzling Gleam', 'Toxic']),
 ('Golem', 38, 'Sitrus Berry', 'Rock Head', ['Stomping Tantrum', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Seviper', 37, None, 'Shed Skin', ['Poison Jab', 'Body Slam', 'Psychic Fangs', 'Swords Dance'])])
SEG['TRAINER_CYNDY_1'] = 4
T['TRAINER_CYNDY_1'] = ('Cyndy (Battle Girl), Route115', "", [
 ('Meditite', 36, None, 'Telepathy', ['Brick Break', 'Zen Headbutt', 'Body Slam', 'Bulk Up']),
 ('Hariyama', 37, 'Sitrus Berry', 'Thick Fat', ['Body Press', 'Body Slam', 'Iron Head', 'Bulk Up']),
 ('Primarina', 36, None, 'Torrent', ['Alluring Voice', 'Scald', 'Shadow Ball', 'Calm Mind'])])
SEG['TRAINER_HECTOR'] = 4
T['TRAINER_HECTOR'] = ('Hector (Collector), Route115', "", [
 ('Zangoose', 36, None, 'Immunity', ['Body Slam', 'Poison Jab', 'Seed Bomb', 'Swords Dance']),
 ('Seviper', 37, 'Sitrus Berry', 'Shed Skin', ['Poison Jab', 'Body Slam', 'Psychic Fangs', 'Swords Dance']),
 ('Snorlax', 36, None, 'Immunity', ['Body Slam', 'Darkest Lariat', 'Body Press', 'Toxic'])])
SEG['TRAINER_MARLENE'] = 4
T['TRAINER_MARLENE'] = ('Marlene (Psychic), Route115', "", [
 ('Meditite', 36, None, 'Telepathy', ['Brick Break', 'Zen Headbutt', 'Body Slam', 'Bulk Up']),
 ('Grumpig', 37, 'Twisted Spoon', 'Thick Fat', ['Expanding Force', 'Power Gem', 'Dazzling Gleam', 'Calm Mind']),
 ('Swablu', 36, None, 'Natural Cure', ['Body Slam', 'Aerial Ace', 'Steel Wing', 'Toxic'])])
SEG['TRAINER_NOB_1'] = 4
T['TRAINER_NOB_1'] = ('Nob (Black Belt), Route115', "", [
 ('Machamp', 38, 'Sitrus Berry', 'Guts', ['Brick Break', 'Body Slam', 'Darkest Lariat', 'Bulk Up']),
 ('Primarina', 37, None, 'Torrent', ['Alluring Voice', 'Scald', 'Shadow Ball', 'Calm Mind']),
 ('Altaria', 37, None, 'Natural Cure', ['Dragon Claw', 'Pluck', 'Body Slam', 'Dragon Dance'])])
SEG['TRAINER_AISHA'] = 4
T['TRAINER_AISHA'] = ('Aisha (Battle Girl), Route117', "", [
 ('Meditite', 35, 'Sitrus Berry', 'Telepathy', ['Brick Break', 'Zen Headbutt', 'Body Slam', 'Bulk Up']),
 ('Flapple', 34, None, 'Ripen', ['Seed Bomb', 'Dragon Pulse', 'Facade', 'Dragon Dance']),
 ('Tangrowth', 34, None, 'Chlorophyll', ['Giga Drain', 'Ancient Power', 'Round', 'Toxic'])])
SEG['TRAINER_ANNA_AND_MEG_1'] = 4
T['TRAINER_ANNA_AND_MEG_1'] = ('Anna & Meg (Sr And Jr), Route117', "", [
 ('Linoone', 34, None, 'Pickup', ['Body Slam', 'Seed Bomb', 'Throat Chop', 'Thunder Wave']),
 ('Hariyama', 35, 'Sitrus Berry', 'Thick Fat', ['Body Press', 'Body Slam', 'Iron Head', 'Bulk Up']),
 ('Azumarill', 34, None, 'Thick Fat', ['Alluring Voice', 'Scald', 'Tera Blast', 'Toxic'])])
SEG['TRAINER_BRANDI'] = 4
T['TRAINER_BRANDI'] = ('Brandi (Psychic), Route117', "", [
 ('Gardevoir', 35, 'Sitrus Berry', 'Synchronize', ['Dazzling Gleam', 'Expanding Force', 'Aura Sphere', 'Calm Mind']),
 ('Roserade', 34, None, 'Natural Cure', ['Giga Drain', 'Venoshock', 'Dazzling Gleam', 'Toxic']),
 ('Illumise', 34, None, 'Oblivious', ['Silver Wind', 'Dazzling Gleam', 'Shadow Ball', 'Thunder Wave'])])
SEG['TRAINER_DEREK'] = 4
T['TRAINER_DEREK'] = ('Derek (Bug Maniac), Route117', "", [
 ('Dustox', 34, None, 'Shield Dust', ['Leech Life', 'Facade', 'Venoshock', 'Iron Defense']),
 ('Beautifly', 35, 'Silver Powder', 'Swarm', ['Signal Beam', 'Air Slash', 'Shadow Ball', 'Quiver Dance']),
 ('Flapple', 34, None, 'Ripen', ['Seed Bomb', 'Dragon Pulse', 'Facade', 'Dragon Dance'])])
SEG['TRAINER_DYLAN_1'] = 4
T['TRAINER_DYLAN_1'] = ('Dylan (Triathlete), Route117', "", [
 ('Dodrio', 35, 'Sitrus Berry', 'Run Away', ['Body Slam', 'Drill Peck', 'Lunge', 'Swords Dance']),
 ('Azumarill', 34, None, 'Thick Fat', ['Alluring Voice', 'Scald', 'Tera Blast', 'Toxic']),
 ('Volbeat', 34, None, 'Illuminate', ['Lunge', 'Body Slam', 'Brick Break', 'Thunder Wave'])])
SEG['TRAINER_ISAAC_1'] = 4
T['TRAINER_ISAAC_1'] = ('Isaac (Pkmn Breeder), Route117', "", [
 ('Loudred', 34, None, 'Soundproof', ['Body Slam', 'Brick Break', 'Fire Punch', 'Toxic']),
 ('Linoone', 34, None, 'Pickup', ['Body Slam', 'Seed Bomb', 'Throat Chop', 'Thunder Wave']),
 ('Lairon', 34, None, 'Sturdy', ['Iron Head', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Mightyena', 35, 'Black Glasses', 'Intimidate', ['Crunch', 'Body Slam', 'Psychic Fangs', 'Toxic']),
 ('Swellow', 35, 'Sitrus Berry', 'Guts', ['Facade', 'Pluck', 'Steel Wing', 'Toxic']),
 ('Hariyama', 36, 'Black Belt', 'Thick Fat', ['Body Press', 'Body Slam', 'Iron Head', 'Bulk Up'])])
SEG['TRAINER_MARIA_1'] = 4
T['TRAINER_MARIA_1'] = ('Maria (Triathlete), Route117', "", [
 ('Dodrio', 35, 'Sitrus Berry', 'Run Away', ['Body Slam', 'Drill Peck', 'Lunge', 'Swords Dance']),
 ('Tangrowth', 34, None, 'Chlorophyll', ['Giga Drain', 'Ancient Power', 'Round', 'Toxic']),
 ('Volbeat', 34, None, 'Illuminate', ['Lunge', 'Body Slam', 'Brick Break', 'Thunder Wave'])])
SEG['TRAINER_MELINA'] = 4
T['TRAINER_MELINA'] = ('Melina (Triathlete), Route117', "", [
 ('Dodrio', 35, 'Silk Scarf', 'Run Away', ['Body Slam', 'Drill Peck', 'Lunge', 'Swords Dance']),
 ('Florges-Red', 34, None, 'Flower Veil', ['Disarming Voice', 'Magical Leaf', 'Synthesis', 'Moonblast']),
 ('Roserade', 34, None, 'Natural Cure', ['Giga Drain', 'Venoshock', 'Dazzling Gleam', 'Toxic'])])
SEG['TRAINER_DALTON_1'] = 3
T['TRAINER_DALTON_1'] = ('Dalton (Guitarist), Route118', "", [
 ('Magnezone', 34, None, 'Magnet Pull', ['Flash Cannon', 'Discharge', 'Tri Attack', 'Iron Defense']),
 ('Loudred', 35, 'Sitrus Berry', 'Soundproof', ['Body Slam', 'Brick Break', 'Fire Punch', 'Toxic']),
 ('Eldegoss', 34, None, 'Cotton Down', ['Giga Drain', 'Round', 'Leech Seed', 'Magical Leaf'])])
SEG['TRAINER_DEANDRE'] = 3
T['TRAINER_DEANDRE'] = ('Deandre (Youngster), Route118', "", [
 ('Linoone', 27, None, 'Pickup', ['Headbutt', 'Stomping Tantrum', 'Shadow Claw', 'Thunder Wave']),
 ('Aron', 27, None, 'Sturdy', ['Rock Slide', 'Metal Claw', 'Headbutt', 'Iron Defense']),
 ('Manectric', 28, 'Magnet', 'Static', ['Rising Voltage', 'Signal Beam', 'Flame Burst', 'Thunder Wave'])])
SEG['TRAINER_WADE'] = 3
T['TRAINER_WADE'] = ('Wade (Fisherman), Route118', "", [
 ('Tentacool', 28, 'Mystic Water', 'Clear Body', ['Bubble Beam', 'Venoshock', 'Giga Drain', 'Toxic']),
 ('Linoone', 27, None, 'Pickup', ['Headbutt', 'Stomping Tantrum', 'Shadow Claw', 'Thunder Wave']),
 ('Furret', 27, None, 'Run Away', ['Headbutt', 'Seed Bomb', 'Brick Break', 'Toxic'])])
# ---------- Segment 5 (Max, cap 49) ----------
SEG['TRAINER_ALAN'] = 5
T['TRAINER_ALAN'] = ('Alan (Hiker), Route110_TrickHousePuzzle3', "", [
 ('Golem', 40, None, 'Rock Head', ['High Horsepower', 'Rock Slide', 'Body Slam', 'Iron Defense']),
 ('Probopass', 40, None, 'Sturdy', ['Power Gem', 'Flash Cannon', 'Earth Power', 'Iron Defense']),
 ('Golem', 41, 'Hard Stone', 'Rock Head', ['High Horsepower', 'Rock Slide', 'Body Slam', 'Iron Defense'])])
SEG['TRAINER_JUSTIN'] = 5
T['TRAINER_JUSTIN'] = ('Justin (Camper), Route110_TrickHousePuzzle3', "", [
 ('Kecleon', 44, 'Sitrus Berry', 'Color Change', ['Body Slam', 'Foul Play', 'Aqua Tail', 'Thunder Wave']),
 ('Squawkabilly-Green', 43, None, 'Intimidate', ['Facade', 'Aerial Ace', 'Taunt', 'Uproar']),
 ('Farigiraf', 43, None, 'Cud Chew', ['Hyper Voice', 'Psychic', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_MARTHA'] = 5
T['TRAINER_MARTHA'] = ('Martha (Picnicker), Route110_TrickHousePuzzle3', "", [
 ('Delcatty', 42, None, 'Cute Charm', ['Body Slam', 'Wild Charge', 'Play Rough', 'Thunder Wave']),
 ('Altaria', 43, 'Sitrus Berry', 'Natural Cure', ['Dragon Claw', 'Pluck', 'Body Slam', 'Dragon Dance']),
 ('Skarmory', 42, None, 'Keen Eye', ['Drill Peck', 'Iron Head', 'Body Press', 'Swords Dance'])])
SEG['TRAINER_BEAU'] = 5
T['TRAINER_BEAU'] = ('Beau (Camper), Route111', "", [
 ('Claydol', 39, None, 'Levitate', ['Drill Run', 'Zen Headbutt', 'Body Press', 'Iron Defense']),
 ('Sandslash', 39, None, 'Sand Rush', ['High Horsepower', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Claydol', 40, 'Sitrus Berry', 'Levitate', ['Drill Run', 'Zen Headbutt', 'Body Press', 'Iron Defense'])])
SEG['TRAINER_BECKY'] = 5
T['TRAINER_BECKY'] = ('Becky (Picnicker), Route111', "", [
 ('Hippowdon', 44, 'Smooth Rock', 'Sand Stream', ['Earthquake', 'Crunch', 'Yawn', 'Slack Off']),
 ('Sandslash', 44, 'Soft Sand', 'Sand Rush', ['Earthquake', 'Rock Slide', 'Brick Break', 'Swords Dance']),
 ('Cacturne', 44, 'Black Glasses', 'Water Absorb', ['Seed Bomb', 'Sucker Punch', 'Brick Break', 'Swords Dance']),
 ('Flygon', 45, 'Dragon Fang', 'Levitate', ['Dragon Claw', 'Earthquake', 'Rock Slide', 'Dragon Dance'])])
SEG['TRAINER_BRANDEN'] = 5
T['TRAINER_BRANDEN'] = ('Branden (Camper), Route111', "", [
 ('Swellow', 40, None, 'Guts', ['Facade', 'Pluck', 'Steel Wing', 'Toxic']),
 ('Shiftry', 41, 'Miracle Seed', 'Chlorophyll', ['Foul Play', 'Leaf Blade', 'Body Slam', 'Swords Dance']),
 ('Vibrava', 40, None, 'Levitate', ['Dragon Claw', 'Bulldoze', 'Body Slam', 'Toxic'])])
SEG['TRAINER_BRYAN'] = 5
T['TRAINER_BRYAN'] = ('Bryan (Ruin Maniac), Route111', "", [
 ('Sandslash', 40, None, 'Sand Rush', ['High Horsepower', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Sandslash', 41, 'Sitrus Berry', 'Sand Rush', ['High Horsepower', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Hippowdon', 40, None, 'Sand Stream', ['High Horsepower', 'Body Slam', 'Crunch', 'Toxic'])])
SEG['TRAINER_CELIA'] = 5
T['TRAINER_CELIA'] = ('Celia (Picnicker), Route111', "", [
 ('Azumarill', 40, None, 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Ludicolo', 41, 'Mystic Water', 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Vibrava', 40, None, 'Levitate', ['Dragon Claw', 'Bulldoze', 'Body Slam', 'Toxic'])])
SEG['TRAINER_DREW'] = 5
T['TRAINER_DREW'] = ('Drew (Camper), Route111', "", [
 ('Sandslash', 43, 'Soft Sand', 'Sand Rush', ['High Horsepower', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Vibrava', 42, None, 'Levitate', ['Dragon Claw', 'Bulldoze', 'Body Slam', 'Toxic']),
 ('Palossand', 42, None, 'Water Compaction', ['Earth Power', 'Shadow Ball', 'Energy Ball', 'Iron Defense'])])
SEG['TRAINER_DUSTY_1'] = 5
T['TRAINER_DUSTY_1'] = ('Dusty (Ruin Maniac), Route111', "", [
 ('Sandslash', 43, 'Soft Sand', 'Sand Rush', ['High Horsepower', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Maractus', 42, None, 'Water Absorb', ['Energy Ball', 'Hyper Voice', 'Poison Jab', 'Toxic']),
 ('Krookodile', 42, None, 'Intimidate', ['Foul Play', 'High Horsepower', 'Body Slam', 'Bulk Up'])])
SEG['TRAINER_HEIDI'] = 5
T['TRAINER_HEIDI'] = ('Heidi (Picnicker), Route111', "", [
 ('Sandslash', 40, None, 'Sand Rush', ['High Horsepower', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Claydol', 41, 'Sitrus Berry', 'Levitate', ['Drill Run', 'Zen Headbutt', 'Body Press', 'Iron Defense']),
 ('Maractus', 40, None, 'Water Absorb', ['Energy Ball', 'Hyper Voice', 'Poison Jab', 'Toxic'])])
# ---------- Segment 6 (Raiie, cap 54) ----------
SEG['TRAINER_CHARLIE'] = 6
T['TRAINER_CHARLIE'] = ('Charlie (Tuber M), AbandonedShip_Corridors_1F', "", [
 ('Azumarill', 50, 'Mystic Water', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Clawitzer', 49, None, 'Mega Launcher', ['Surf', 'Sludge Wave', 'Ice Beam', 'Toxic']),
 ('Shiinotic', 49, None, 'Illuminate', ['Moonblast', 'Energy Ball', 'Pollen Puff', 'Thunder Wave'])])
SEG['TRAINER_DUNCAN'] = 6
T['TRAINER_DUNCAN'] = ('Duncan (Sailor), AbandonedShip_Corridors_B1F', "", [
 ('Walrein', 49, None, 'Thick Fat', ['Surf', 'Ice Beam', 'Signal Beam', 'Toxic']),
 ('Machamp', 50, 'Black Belt', 'Guts', ['Cross Chop', 'Earthquake', 'Body Slam', 'Bulk Up']),
 ('Hariyama', 49, None, 'Thick Fat', ['Body Press', 'Earthquake', 'Body Slam', 'Bulk Up'])])
SEG['TRAINER_GARRISON'] = 6
T['TRAINER_GARRISON'] = ('Garrison (Ruin Maniac), AbandonedShip_Rooms2_1F', "", [
 ('Sandslash', 50, 'Soft Sand', 'Sand Rush', ['Earthquake', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Gliscor', 49, None, 'Hyper Cutter', ['Earthquake', 'Crabhammer', 'Aerial Ace', 'Swords Dance']),
 ('Garchomp', 49, None, 'Rough Skin', ['Earthquake', 'Dragon Claw', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_JANI'] = 6
T['TRAINER_JANI'] = ('Jani (Tuber F), AbandonedShip_Rooms2_1F', "", [
 ('Azumarill', 50, 'Sitrus Berry', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Wigglytuff', 49, None, 'Cute Charm', ['Hyper Voice', 'Alluring Voice', 'Energy Ball', 'Calm Mind']),
 ('Golduck', 49, None, 'Damp', ['Surf', 'Ice Beam', 'Psychic', 'Calm Mind'])])
SEG['TRAINER_KIRA_AND_DAN_1'] = 6
T['TRAINER_KIRA_AND_DAN_1'] = ('Kira & Dan (Young Couple), AbandonedShip_Rooms2_1F', "", [
 ('Volbeat', 49, None, 'Illuminate', ['Lunge', 'Body Slam', 'Play Rough', 'Thunder Wave']),
 ('Illumise', 50, 'Sitrus Berry', 'Oblivious', ['Bug Buzz', 'Thunderbolt', 'Dazzling Gleam', 'Thunder Wave']),
 ('Centiskorch', 49, None, 'Flash Fire', ['Leech Life', 'Fire Fang', 'Crunch', 'Will O Wisp'])])
SEG['TRAINER_DEMETRIUS'] = 6
T['TRAINER_DEMETRIUS'] = ('Demetrius (Youngster), AbandonedShip_Rooms_1F', "", [
 ('Linoone', 49, None, 'Pickup', ['Body Slam', 'Play Rough', 'Seed Bomb', 'Thunder Wave']),
 ('Manectric', 50, 'Magnet', 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Unfezant', 49, None, 'Big Pecks', ['Facade', 'Aerial Ace', 'Night Slash', 'Toxic'])])
SEG['TRAINER_THALIA_1'] = 6
T['TRAINER_THALIA_1'] = ('Thalia (Beauty), AbandonedShip_Rooms_1F', "", [
 ('Wailord', 49, None, 'Water Veil', ['Liquidation', 'Earthquake', 'Body Slam', 'Toxic']),
 ('Kingdra', 50, 'Mystic Water', 'Swift Swim', ['Liquidation', 'Breaking Swipe', 'Body Slam', 'Dragon Dance']),
 ('Clawitzer', 49, None, 'Mega Launcher', ['Surf', 'Sludge Wave', 'Ice Beam', 'Toxic'])])
SEG['TRAINER_ANDRES_1'] = 6
T['TRAINER_ANDRES_1'] = ('Andres (Ruin Maniac), Route105', "", [
 ('Sandslash', 49, None, 'Sand Rush', ['Earthquake', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Sandslash', 50, 'Soft Sand', 'Sand Rush', ['Earthquake', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Krookodile', 49, None, 'Intimidate', ['Earthquake', 'Foul Play', 'Body Slam', 'Bulk Up'])])
SEG['TRAINER_BEVERLY'] = 6
T['TRAINER_BEVERLY'] = ('Beverly (Swimmer F), Route105', "", [
 ('Pelipper', 49, None, 'Keen Eye', ['Surf', 'Air Slash', 'Ice Beam', 'Toxic']),
 ('Wailord', 50, 'Sitrus Berry', 'Water Veil', ['Liquidation', 'Earthquake', 'Body Slam', 'Toxic']),
 ('Walrein', 49, None, 'Thick Fat', ['Surf', 'Ice Beam', 'Signal Beam', 'Toxic'])])
SEG['TRAINER_DOMINIK'] = 6
T['TRAINER_DOMINIK'] = ('Dominik (Swimmer M), Route105', "", [
 ('Tentacruel', 50, 'Sitrus Berry', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Toxtricity-Amped', 49, None, 'Punk Rock', ['Sludge Wave', 'Thunderbolt', 'Hyper Voice', 'Thunder Wave']),
 ('Ludicolo', 49, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic'])])
SEG['TRAINER_FOSTER'] = 6
T['TRAINER_FOSTER'] = ('Foster (Ruin Maniac), Route105', "", [
 ('Sandslash', 49, None, 'Sand Rush', ['Earthquake', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Sandslash', 50, 'Sitrus Berry', 'Sand Rush', ['Earthquake', 'Body Slam', 'Leech Life', 'Swords Dance']),
 ('Ninjask', 49, None, 'Speed Boost', ['Leech Life', 'Aerial Ace', 'Facade', 'Swords Dance'])])
SEG['TRAINER_IMANI'] = 6
T['TRAINER_IMANI'] = ('Imani (Swimmer F), Route105', "", [
 ('Azumarill', 50, 'Sitrus Berry', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Lapras', 49, None, 'Water Absorb', ['Liquidation', 'Earthquake', 'Avalanche', 'Dragon Dance']),
 ('Walrein', 49, None, 'Thick Fat', ['Surf', 'Ice Beam', 'Signal Beam', 'Toxic'])])
SEG['TRAINER_JOSUE'] = 6
T['TRAINER_JOSUE'] = ('Josue (Bird Keeper), Route105', "", [
 ('Swellow', 49, None, 'Guts', ['Facade', 'Pluck', 'Steel Wing', 'Toxic']),
 ('Pelipper', 50, 'Sitrus Berry', 'Keen Eye', ['Surf', 'Air Slash', 'Ice Beam', 'Toxic']),
 ('Spinda', 49, None, 'Own Tempo', ['Body Slam', 'Wild Charge', 'Brick Break', 'Toxic'])])
SEG['TRAINER_LUIS'] = 6
T['TRAINER_LUIS'] = ('Luis (Swimmer M), Route105', "", [
 ('Sharpedo', 50, 'Mystic Water', 'Rough Skin', ['Liquidation', 'Crunch', 'Earthquake', 'Toxic']),
 ('Zoroark', 49, None, 'Illusion', ['Dark Pulse', 'Flamethrower', 'Hyper Voice', 'Calm Mind']),
 ('Lapras', 49, None, 'Water Absorb', ['Liquidation', 'Earthquake', 'Avalanche', 'Dragon Dance'])])
SEG['TRAINER_DOUGLAS'] = 6
T['TRAINER_DOUGLAS'] = ('Douglas (Swimmer M), Route106', "", [
 ('Tentacruel', 49, None, 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Tentacruel', 50, 'Sitrus Berry', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Barbaracle', 49, None, 'Tough Claws', ['Liquidation', 'Stone Edge', 'Earthquake', 'Swords Dance'])])
SEG['TRAINER_KYLA'] = 6
T['TRAINER_KYLA'] = ('Kyla (Swimmer F), Route106', "", [
 ('Wailord', 50, 'Mystic Water', 'Water Veil', ['Liquidation', 'Earthquake', 'Body Slam', 'Toxic']),
 ('Golduck', 49, None, 'Damp', ['Surf', 'Ice Beam', 'Psychic', 'Calm Mind']),
 ('Clawitzer', 49, None, 'Mega Launcher', ['Surf', 'Sludge Wave', 'Ice Beam', 'Toxic'])])
SEG['TRAINER_BETH'] = 6
T['TRAINER_BETH'] = ('Beth (Swimmer F), Route107', "", [
 ('Seaking', 50, 'Mystic Water', 'Swift Swim', ['Aqua Tail', 'Body Slam', 'Poison Jab', 'Swords Dance']),
 ('Carracosta', 49, None, 'Solid Rock', ['Liquidation', 'Stone Edge', 'Earthquake', 'Shell Smash']),
 ('Ludicolo', 49, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic'])])
SEG['TRAINER_CAMRON'] = 6
T['TRAINER_CAMRON'] = ('Camron (Triathlete), Route107', "", [
 ('Starmie', 50, 'Mystic Water', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Lapras', 49, None, 'Water Absorb', ['Liquidation', 'Earthquake', 'Avalanche', 'Dragon Dance']),
 ('Ludicolo', 49, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic'])])
SEG['TRAINER_DARRIN'] = 6
T['TRAINER_DARRIN'] = ('Darrin (Swimmer M), Route107', "", [
 ('Pelipper', 49, 'Sharp Beak', 'Drizzle', ['Surf', 'Air Slash', 'Ice Beam', 'Roost']),
 ('Tentacruel', 49, 'Poison Barb', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Floatzel', 49, 'Sea Incense', 'Swift Swim', ['Waterfall', 'Ice Punch', 'Aqua Jet', 'Bulk Up']),
 ('Gyarados', 50, 'Mystic Water', 'Intimidate', ['Waterfall', 'Crunch', 'Ice Fang', 'Rain Dance'])])
SEG['TRAINER_DENISE'] = 6
T['TRAINER_DENISE'] = ('Denise (Swimmer F), Route107', "", [
 ('Pelipper', 49, None, 'Keen Eye', ['Surf', 'Air Slash', 'Ice Beam', 'Toxic']),
 ('Seaking', 50, 'Sitrus Berry', 'Swift Swim', ['Aqua Tail', 'Body Slam', 'Poison Jab', 'Swords Dance']),
 ('Staraptor', 49, None, 'Intimidate', ['Take Down', 'Wing Attack', 'Steel Wing', 'Toxic'])])
SEG['TRAINER_LISA_AND_RAY'] = 6
T['TRAINER_LISA_AND_RAY'] = ('Lisa & Ray (Sis And Bro), Route107', "", [
 ('Seaking', 50, 'Sitrus Berry', 'Swift Swim', ['Aqua Tail', 'Body Slam', 'Poison Jab', 'Swords Dance']),
 ('Tentacruel', 49, None, 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Skuntank', 49, None, 'Stench', ['Foul Play', 'Poison Jab', 'Body Slam', 'Toxic'])])
SEG['TRAINER_TONY_1'] = 6
T['TRAINER_TONY_1'] = ('Tony (Swimmer M), Route107', "", [
 ('Sharpedo', 50, 'Mystic Water', 'Rough Skin', ['Liquidation', 'Crunch', 'Earthquake', 'Toxic']),
 ('Barbaracle', 49, None, 'Tough Claws', ['Liquidation', 'Stone Edge', 'Earthquake', 'Swords Dance']),
 ('Mightyena', 49, None, 'Intimidate', ['Foul Play', 'Body Slam', 'Psychic Fangs', 'Toxic'])])
SEG['TRAINER_CAROLINA'] = 6
T['TRAINER_CAROLINA'] = ('Carolina (Cooltrainer), Route108', "", [
 ('Manectric', 49, None, 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Swellow', 49, None, 'Guts', ['Facade', 'Pluck', 'Steel Wing', 'Toxic']),
 ('Manectric', 50, 'Magnet', 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave'])])
SEG['TRAINER_CORY_1'] = 6
T['TRAINER_CORY_1'] = ('Cory (Sailor), Route108', "", [
 ('Pelipper', 49, None, 'Keen Eye', ['Surf', 'Air Slash', 'Ice Beam', 'Toxic']),
 ('Machamp', 49, None, 'Guts', ['Cross Chop', 'Earthquake', 'Body Slam', 'Bulk Up']),
 ('Tentacruel', 50, 'Mystic Water', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic'])])
SEG['TRAINER_JEROME'] = 6
T['TRAINER_JEROME'] = ('Jerome (Swimmer M), Route108', "", [
 ('Tentacruel', 50, 'Mystic Water', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Seviper', 49, None, 'Shed Skin', ['Poison Jab', 'Earthquake', 'Body Slam', 'Swords Dance']),
 ('Lapras', 49, None, 'Water Absorb', ['Liquidation', 'Earthquake', 'Avalanche', 'Dragon Dance'])])
SEG['TRAINER_MATTHEW'] = 6
T['TRAINER_MATTHEW'] = ('Matthew (Swimmer M), Route108', "", [
 ('Sharpedo', 50, 'Mystic Water', 'Rough Skin', ['Liquidation', 'Crunch', 'Earthquake', 'Toxic']),
 ('Spiritomb', 49, None, 'Pressure', ['Foul Play', 'Body Slam', 'Shadow Ball', 'Will O Wisp']),
 ('Kingambit', 49, None, 'Defiant', ['Foul Play', 'Iron Head', 'Poison Jab', 'Swords Dance'])])
SEG['TRAINER_MISSY'] = 6
T['TRAINER_MISSY'] = ('Missy (Swimmer F), Route108', "", [
 ('Seaking', 50, 'Sitrus Berry', 'Swift Swim', ['Aqua Tail', 'Body Slam', 'Poison Jab', 'Swords Dance']),
 ('Primarina', 49, None, 'Torrent', ['Moonblast', 'Sparkling Aria', 'Hyper Voice', 'Calm Mind']),
 ('Barbaracle', 49, None, 'Tough Claws', ['Liquidation', 'Stone Edge', 'Earthquake', 'Swords Dance'])])
SEG['TRAINER_TARA'] = 6
T['TRAINER_TARA'] = ('Tara (Swimmer F), Route108', "", [
 ('Kingdra', 49, None, 'Swift Swim', ['Liquidation', 'Breaking Swipe', 'Body Slam', 'Dragon Dance']),
 ('Azumarill', 50, 'Sitrus Berry', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Clawitzer', 49, None, 'Mega Launcher', ['Surf', 'Sludge Wave', 'Ice Beam', 'Toxic'])])
SEG['TRAINER_ALICE'] = 6
T['TRAINER_ALICE'] = ('Alice (Swimmer F), Route109', "", [
 ('Seaking', 49, None, 'Swift Swim', ['Aqua Tail', 'Body Slam', 'Poison Jab', 'Swords Dance']),
 ('Pelipper', 49, None, 'Keen Eye', ['Surf', 'Air Slash', 'Ice Beam', 'Toxic']),
 ('Seaking', 50, 'Mystic Water', 'Swift Swim', ['Aqua Tail', 'Body Slam', 'Poison Jab', 'Swords Dance'])])
SEG['TRAINER_AUSTINA'] = 6
T['TRAINER_AUSTINA'] = ('Austina (Tuber F), Route109', "", [
 ('Azumarill', 50, 'Sitrus Berry', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Shiinotic', 49, None, 'Illuminate', ['Moonblast', 'Energy Ball', 'Pollen Puff', 'Thunder Wave']),
 ('Mawile', 49, None, 'Hyper Cutter', ['Play Rough', 'Iron Head', 'Foul Play', 'Swords Dance'])])
SEG['TRAINER_CARTER'] = 6
T['TRAINER_CARTER'] = ('Carter (Fisherman), Route109', "", [
 ('Wailord', 49, None, 'Water Veil', ['Liquidation', 'Earthquake', 'Body Slam', 'Toxic']),
 ('Tentacruel', 50, 'Mystic Water', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Salazzle', 49, None, 'Corrosion', ['Sludge Wave', 'Flamethrower', 'Hyper Voice', 'Nasty Plot'])])
SEG['TRAINER_DAVID'] = 6
T['TRAINER_DAVID'] = ('David (Swimmer M), Route109', "", [
 ('Tentacruel', 49, None, 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Sharpedo', 50, 'Mystic Water', 'Rough Skin', ['Liquidation', 'Crunch', 'Earthquake', 'Toxic']),
 ('Absol', 49, None, 'Pressure', ['Foul Play', 'Body Slam', 'Play Rough', 'Swords Dance'])])
SEG['TRAINER_ELIJAH'] = 6
T['TRAINER_ELIJAH'] = ('Elijah (Bird Keeper), Route109', "", [
 ('Skarmory', 49, None, 'Keen Eye', ['Drill Peck', 'Iron Head', 'Body Press', 'Swords Dance']),
 ('Skarmory', 50, 'Metal Coat', 'Keen Eye', ['Drill Peck', 'Iron Head', 'Body Press', 'Swords Dance']),
 ('Vespiquen', 49, None, 'Pressure', ['Attack Order', 'Aerial Ace', 'Take Down', 'Toxic'])])
SEG['TRAINER_GWEN'] = 6
T['TRAINER_GWEN'] = ('Gwen (Tuber F), Route109', "", [
 ('Azumarill', 50, 'Mystic Water', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Gastrodon-East', 49, None, 'Sticky Hold', ['Earth Power', 'Water Pulse', 'Ancient Power', 'Recover']),
 ('Wigglytuff', 49, None, 'Cute Charm', ['Hyper Voice', 'Alluring Voice', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_MEL_AND_PAUL'] = 6
T['TRAINER_MEL_AND_PAUL'] = ('Mel & Paul (Young Couple), Route109', "", [
 ('Dustox', 49, None, 'Shield Dust', ['Leech Life', 'Sludge Bomb', 'Facade', 'Iron Defense']),
 ('Beautifly', 50, 'Silver Powder', 'Swarm', ['Bug Buzz', 'Air Slash', 'Energy Ball', 'Quiver Dance']),
 ('Seviper', 49, None, 'Shed Skin', ['Poison Jab', 'Earthquake', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_CORA'] = 6
T['TRAINER_CORA'] = ('Cora (Battle Girl), Route110_TrickHousePuzzle4', "", [
 ('Medicham', 50, 'Sitrus Berry', 'Telepathy', ['Brick Break', 'Zen Headbutt', 'Body Slam', 'Bulk Up']),
 ('Pawmot', 49, None, 'Volt Absorb', ['Wild Charge', 'Body Press', 'Play Rough', 'Bulk Up']),
 ('Chimecho', 49, None, 'Levitate', ['Psychic', 'Uproar', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_PAULA'] = 6
T['TRAINER_PAULA'] = ('Paula (Battle Girl), Route110_TrickHousePuzzle4', "", [
 ('Breloom', 50, 'Sitrus Berry', 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Lurantis', 49, None, 'Leaf Guard', ['Petal Blizzard', 'X Scissor', 'Poison Jab', 'Swords Dance']),
 ('Meowscarada', 49, None, 'Overgrow', ['Foul Play', 'Petal Blizzard', 'Play Rough', 'Leech Seed'])])
SEG['TRAINER_YUJI'] = 6
T['TRAINER_YUJI'] = ('Yuji (Black Belt), Route110_TrickHousePuzzle4', "", [
 ('Hariyama', 49, None, 'Thick Fat', ['Body Press', 'Earthquake', 'Body Slam', 'Bulk Up']),
 ('Machamp', 50, 'Black Belt', 'Guts', ['Cross Chop', 'Earthquake', 'Body Slam', 'Bulk Up']),
 ('Bewear', 49, None, 'Fluffy', ['Hammer Arm', 'Body Slam', 'Earthquake', 'Swords Dance'])])
SEG['TRAINER_ALIX'] = 6
T['TRAINER_ALIX'] = ('Alix (Psychic), Route115', "", [
 ('Alakazam', 49, None, 'Synchronize', ['Psychic', 'Energy Ball', 'Dazzling Gleam', 'Calm Mind']),
 ('Gardevoir', 50, 'Twisted Spoon', 'Synchronize', ['Moonblast', 'Psychic', 'Energy Ball', 'Calm Mind']),
 ('Wigglytuff', 49, None, 'Cute Charm', ['Hyper Voice', 'Alluring Voice', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_HELENE'] = 6
T['TRAINER_HELENE'] = ('Helene (Battle Girl), Route115', "", [
 ('Medicham', 49, None, 'Telepathy', ['Brick Break', 'Zen Headbutt', 'Body Slam', 'Bulk Up']),
 ('Hariyama', 50, 'Black Belt', 'Thick Fat', ['Body Press', 'Earthquake', 'Body Slam', 'Bulk Up']),
 ('Squawkabilly-Green', 49, None, 'Intimidate', ['Facade', 'Aerial Ace', 'Roost', 'Uproar'])])
SEG['TRAINER_JAIDEN'] = 6
T['TRAINER_JAIDEN'] = ('Jaiden (Ninja Boy), Route115', "", [
 ('Ninjask', 49, None, 'Speed Boost', ['Leech Life', 'Aerial Ace', 'Facade', 'Swords Dance']),
 ('Swalot', 50, 'Sitrus Berry', 'Liquid Ooze', ['Poison Jab', 'Earthquake', 'Body Slam', 'Swords Dance']),
 ('Swellow', 49, None, 'Guts', ['Facade', 'Pluck', 'Steel Wing', 'Toxic'])])
SEG['TRAINER_KOICHI'] = 6
T['TRAINER_KOICHI'] = ('Koichi (Black Belt), Route115', "", [
 ('Machamp', 49, None, 'Guts', ['Cross Chop', 'Earthquake', 'Body Slam', 'Bulk Up']),
 ('Machamp', 50, 'Black Belt', 'Guts', ['Cross Chop', 'Earthquake', 'Body Slam', 'Bulk Up']),
 ('Hawlucha', 49, None, 'Limber', ['Flying Press', 'Wing Attack', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_KYRA'] = 6
T['TRAINER_KYRA'] = ('Kyra (Triathlete), Route115', "", [
 ('Dodrio', 49, None, 'Run Away', ['Body Slam', 'Drill Peck', 'Lunge', 'Swords Dance']),
 ('Dodrio', 50, 'Sitrus Berry', 'Run Away', ['Body Slam', 'Drill Peck', 'Lunge', 'Swords Dance']),
 ('Hawlucha', 49, None, 'Limber', ['Flying Press', 'Wing Attack', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_TIMOTHY_1'] = 6
T['TRAINER_TIMOTHY_1'] = ('Timothy (Expert), Route115', "", [
 ('Hariyama', 50, 'Black Belt', 'Thick Fat', ['Body Press', 'Earthquake', 'Body Slam', 'Bulk Up']),
 ('Altaria', 49, None, 'Natural Cure', ['Dragon Claw', 'Earthquake', 'Pluck', 'Dragon Dance']),
 ('Farfetchd', 49, None, 'Keen Eye', ['Body Slam', 'Aerial Ace', 'Leaf Blade', 'Swords Dance'])])
SEG['TRAINER_BARNY'] = 6
T['TRAINER_BARNY'] = ('Barny (Fisherman), Route118', "", [
 ('Tentacruel', 49, None, 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Sharpedo', 50, 'Mystic Water', 'Rough Skin', ['Liquidation', 'Crunch', 'Earthquake', 'Toxic']),
 ('Talonflame', 49, None, 'Flame Body', ['Temper Flare', 'Aerial Ace', 'Take Down', 'Swords Dance'])])
SEG['TRAINER_PERRY'] = 6
T['TRAINER_PERRY'] = ('Perry (Bird Keeper), Route118', "", [
 ('Pelipper', 50, 'Mystic Water', 'Keen Eye', ['Surf', 'Air Slash', 'Ice Beam', 'Toxic']),
 ('Linoone', 49, None, 'Pickup', ['Body Slam', 'Play Rough', 'Seed Bomb', 'Thunder Wave']),
 ('Furret', 49, None, 'Run Away', ['Body Slam', 'Aqua Tail', 'Play Rough', 'Toxic'])])
SEG['TRAINER_BRENT'] = 6
T['TRAINER_BRENT'] = ('Brent (Bug Maniac), Route119', "", [
 ('Masquerain', 50, 'Silver Powder', 'Intimidate', ['Bug Buzz', 'Air Slash', 'Energy Ball', 'Quiver Dance']),
 ('Lurantis', 49, None, 'Leaf Guard', ['Petal Blizzard', 'X Scissor', 'Poison Jab', 'Swords Dance']),
 ('Kecleon', 49, None, 'Color Change', ['Body Slam', 'Foul Play', 'Aqua Tail', 'Thunder Wave'])])
SEG['TRAINER_CATHERINE_1'] = 6
T['TRAINER_CATHERINE_1'] = ('Catherine (Pkmn Ranger), Route119', "", [
 ('Vileplume', 49, None, 'Chlorophyll', ['Sludge Wave', 'Energy Ball', 'Moonblast', 'Toxic']),
 ('Roserade', 50, 'Sitrus Berry', 'Natural Cure', ['Energy Ball', 'Sludge Bomb', 'Uproar', 'Toxic']),
 ('Breloom', 49, None, 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_CHRIS'] = 6
T['TRAINER_CHRIS'] = ('Chris (Fisherman), Route119', "", [
 ('Gyarados', 50, 'Mystic Water', 'Intimidate', ['Aqua Tail', 'Earthquake', 'Body Slam', 'Dragon Dance']),
 ('Tentacruel', 48, None, 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Milotic', 49, 'Sitrus Berry', 'Marvel Scale', ['Surf', 'Ice Beam', 'Dragon Pulse', 'Toxic']),
 ('Sharpedo', 49, None, 'Rough Skin', ['Liquidation', 'Crunch', 'Earthquake', 'Toxic'])])
SEG['TRAINER_DAYTON'] = 6
T['TRAINER_DAYTON'] = ('Dayton (Kindler), Route119', "", [
 ('Magcargo', 49, None, 'Magma Armor', ['Flamethrower', 'Power Gem', 'Earth Power', 'Iron Defense']),
 ('Camerupt', 50, 'Sitrus Berry', 'Magma Armor', ['Earth Power', 'Flamethrower', 'Flash Cannon', 'Will O Wisp']),
 ('Gogoat', 49, None, 'Sap Sipper', ['Leaf Blade', 'Earthquake', 'Wild Charge', 'Bulk Up'])])
SEG['TRAINER_DONALD'] = 6
T['TRAINER_DONALD'] = ('Donald (Bug Maniac), Route119', "", [
 ('Beautifly', 49, 'Sharp Beak', 'Swarm', ['Bug Buzz', 'Aerial Ace', 'Giga Drain', 'Quiver Dance']),
 ('Galvantula', 49, 'Magnet', 'Compound Eyes', ['Thunder', 'Bug Buzz', 'Giga Drain', 'Sticky Web']),
 ('Heracross', 49, 'Black Belt', 'Guts', ['Megahorn', 'Brick Break', 'Rock Slide', 'Swords Dance']),
 ('Scizor', 50, 'Silver Powder', 'Technician', ['Bullet Punch', 'X-Scissor', 'Aerial Ace', 'Swords Dance'])])
SEG['TRAINER_DOUG'] = 6
T['TRAINER_DOUG'] = ('Doug (Bug Catcher), Route119', "", [
 ('Ninjask', 49, None, 'Speed Boost', ['Leech Life', 'Aerial Ace', 'Facade', 'Swords Dance']),
 ('Ninjask', 50, 'Silver Powder', 'Speed Boost', ['Leech Life', 'Aerial Ace', 'Facade', 'Swords Dance']),
 ('Linoone', 49, None, 'Pickup', ['Body Slam', 'Play Rough', 'Seed Bomb', 'Thunder Wave'])])
SEG['TRAINER_FABIAN'] = 6
T['TRAINER_FABIAN'] = ('Fabian (Guitarist), Route119', "", [
 ('Manectric', 50, 'Magnet', 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Amoonguss', 49, None, 'Effect Spore', ['Seed Bomb', 'Foul Play', 'Sludge Bomb', 'Toxic']),
 ('Gogoat', 49, None, 'Sap Sipper', ['Leaf Blade', 'Earthquake', 'Wild Charge', 'Bulk Up'])])
SEG['TRAINER_GREG'] = 6
T['TRAINER_GREG'] = ('Greg (Bug Catcher), Route119', "", [
 ('Volbeat', 49, None, 'Illuminate', ['Lunge', 'Body Slam', 'Play Rough', 'Thunder Wave']),
 ('Illumise', 50, 'Silver Powder', 'Oblivious', ['Bug Buzz', 'Thunderbolt', 'Dazzling Gleam', 'Thunder Wave']),
 ('Vikavolt', 49, None, 'Levitate', ['Thunderbolt', 'Bug Buzz', 'Energy Ball', 'Iron Defense'])])
SEG['TRAINER_HIDEO'] = 6
T['TRAINER_HIDEO'] = ('Hideo (Ninja Boy), Route119', "", [
 ('Weezing', 49, None, 'Levitate', ['Sludge Wave', 'Body Slam', 'Assurance', 'Will O Wisp']),
 ('Weezing', 50, 'Poison Barb', 'Levitate', ['Sludge Wave', 'Body Slam', 'Assurance', 'Will O Wisp']),
 ('Kecleon', 49, None, 'Color Change', ['Body Slam', 'Foul Play', 'Aqua Tail', 'Thunder Wave'])])
SEG['TRAINER_HUGH'] = 6
T['TRAINER_HUGH'] = ('Hugh (Bird Keeper), Route119', "", [
 ('Pelipper', 49, None, 'Keen Eye', ['Surf', 'Air Slash', 'Ice Beam', 'Toxic']),
 ('Tropius', 50, 'Miracle Seed', 'Chlorophyll', ['Energy Ball', 'Air Slash', 'Dragon Pulse', 'Calm Mind']),
 ('Vileplume', 49, None, 'Chlorophyll', ['Sludge Wave', 'Energy Ball', 'Moonblast', 'Toxic'])])
SEG['TRAINER_JACKSON_1'] = 6
T['TRAINER_JACKSON_1'] = ('Jackson (Pkmn Ranger), Route119', "", [
 ('Breloom', 50, 'Sitrus Berry', 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Gogoat', 49, None, 'Sap Sipper', ['Leaf Blade', 'Earthquake', 'Wild Charge', 'Bulk Up']),
 ('Linoone', 49, None, 'Pickup', ['Body Slam', 'Play Rough', 'Seed Bomb', 'Thunder Wave'])])
SEG['TRAINER_KENT'] = 6
T['TRAINER_KENT'] = ('Kent (Bug Catcher), Route119', "", [
 ('Ninjask', 50, 'Silver Powder', 'Speed Boost', ['Leech Life', 'Aerial Ace', 'Facade', 'Swords Dance']),
 ('Breloom', 49, None, 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Lurantis', 49, None, 'Leaf Guard', ['Petal Blizzard', 'X Scissor', 'Poison Jab', 'Swords Dance'])])
SEG['TRAINER_PHIL'] = 6
T['TRAINER_PHIL'] = ('Phil (Bird Keeper), Route119', "", [
 ('Swellow', 50, 'Sitrus Berry', 'Guts', ['Facade', 'Pluck', 'Steel Wing', 'Toxic']),
 ('Lurantis', 49, None, 'Leaf Guard', ['Petal Blizzard', 'X Scissor', 'Poison Jab', 'Swords Dance']),
 ('Linoone', 49, None, 'Pickup', ['Body Slam', 'Play Rough', 'Seed Bomb', 'Thunder Wave'])])
SEG['TRAINER_RACHEL'] = 6
T['TRAINER_RACHEL'] = ('Rachel (Parasol Lady), Route119', "", [
 ('Seaking', 50, 'Mystic Water', 'Swift Swim', ['Aqua Tail', 'Body Slam', 'Poison Jab', 'Swords Dance']),
 ('Breloom', 49, None, 'Effect Spore', ['Seed Bomb', 'Sky Uppercut', 'Body Slam', 'Swords Dance']),
 ('Vileplume', 49, None, 'Chlorophyll', ['Sludge Wave', 'Energy Ball', 'Moonblast', 'Toxic'])])
SEG['TRAINER_TAKASHI'] = 6
T['TRAINER_TAKASHI'] = ('Takashi (Ninja Boy), Route119', "", [
 ('Ninjask', 49, None, 'Speed Boost', ['Leech Life', 'Aerial Ace', 'Facade', 'Swords Dance']),
 ('Weezing', 50, 'Sitrus Berry', 'Levitate', ['Sludge Wave', 'Body Slam', 'Assurance', 'Will O Wisp']),
 ('Lurantis', 49, None, 'Leaf Guard', ['Petal Blizzard', 'X Scissor', 'Poison Jab', 'Swords Dance'])])
SEG['TRAINER_TAYLOR'] = 6
T['TRAINER_TAYLOR'] = ('Taylor (Bug Maniac), Route119', "", [
 ('Beautifly', 49, None, 'Swarm', ['Bug Buzz', 'Air Slash', 'Energy Ball', 'Quiver Dance']),
 ('Dustox', 49, None, 'Shield Dust', ['Leech Life', 'Sludge Bomb', 'Facade', 'Iron Defense']),
 ('Dustox', 50, 'Silver Powder', 'Shield Dust', ['Leech Life', 'Sludge Bomb', 'Facade', 'Iron Defense'])])
SEG['TRAINER_YASU'] = 6
T['TRAINER_YASU'] = ('Yasu (Ninja Boy), Route119', "", [
 ('Ninjask', 50, 'Silver Powder', 'Speed Boost', ['Leech Life', 'Aerial Ace', 'Facade', 'Swords Dance']),
 ('Lurantis', 49, None, 'Leaf Guard', ['Petal Blizzard', 'X Scissor', 'Poison Jab', 'Swords Dance']),
 ('Tropius', 49, None, 'Chlorophyll', ['Energy Ball', 'Air Slash', 'Dragon Pulse', 'Calm Mind'])])
SEG['TRAINER_ANGELICA'] = 7
T['TRAINER_ANGELICA'] = ('Angelica (Parasol Lady), Route120', "", [
 ('Castform', 55, 'Silk Scarf', 'Forecast', ['Body Slam', 'Avalanche', 'Thief', 'Thunder Wave']),
 ('Honchkrow', 54, None, 'Insomnia', ['Foul Play', 'Drill Peck', 'Take Down', 'Thunder Wave']),
 ('Mightyena', 54, None, 'Intimidate', ['Foul Play', 'Body Slam', 'Psychic Fangs', 'Toxic'])])
SEG['TRAINER_CALLIE'] = 7
T['TRAINER_CALLIE'] = ('Callie (Battle Girl), Route120', "", [
 ('Medicham', 54, None, 'Telepathy', ['Brick Break', 'Zen Headbutt', 'Body Slam', 'Bulk Up']),
 ('Hariyama', 55, 'Black Belt', 'Thick Fat', ['Body Press', 'Earthquake', 'Body Slam', 'Bulk Up']),
 ('Grafaiai', 54, None, 'Unburden', ['Poison Jab', 'Take Down', 'Foul Play', 'Swords Dance'])])
SEG['TRAINER_CHIP'] = 7
T['TRAINER_CHIP'] = ('Chip (Ruin Maniac), Route120', "", [
 ('Claydol', 54, 'Soft Sand', 'Levitate', ['Earth Power', 'Psychic', 'Ancient Power', 'Cosmic Power']),
 ('Sigilyph', 54, 'Sharp Beak', 'Magic Guard', ['Air Slash', 'Psychic', 'Ice Beam', 'Cosmic Power']),
 ('Golurk', 54, 'Spell Tag', 'Iron Fist', ['Earthquake', 'Shadow Punch', 'Ice Punch', 'Curse']),
 ('Cofagrigus', 55, 'Weakness Policy', 'Mummy', ['Shadow Ball', 'Dark Pulse', 'Will-O-Wisp', 'Nasty Plot'])])
SEG['TRAINER_CLARISSA'] = 6
T['TRAINER_CLARISSA'] = ('Clarissa (Parasol Lady), Route120', "", [
 ('Roserade', 49, None, 'Natural Cure', ['Energy Ball', 'Sludge Bomb', 'Uproar', 'Toxic']),
 ('Wailord', 50, 'Mystic Water', 'Water Veil', ['Liquidation', 'Earthquake', 'Body Slam', 'Toxic']),
 ('Honchkrow', 49, None, 'Insomnia', ['Foul Play', 'Drill Peck', 'Take Down', 'Thunder Wave'])])
SEG['TRAINER_COLIN'] = 7
T['TRAINER_COLIN'] = ('Colin (Bird Keeper), Route120', "", [
 ('Pelipper', 54, None, 'Keen Eye', ['Surf', 'Air Slash', 'Ice Beam', 'Toxic']),
 ('Xatu', 55, 'Sitrus Berry', 'Synchronize', ['Psychic', 'Air Slash', 'Heat Wave', 'Calm Mind']),
 ('Zoroark', 54, None, 'Illusion', ['Dark Pulse', 'Flamethrower', 'Hyper Voice', 'Calm Mind'])])
SEG['TRAINER_JEFFREY_1'] = 7
T['TRAINER_JEFFREY_1'] = ('Jeffrey (Bug Maniac), Route120', "", [
 ('Masquerain', 54, None, 'Intimidate', ['Bug Buzz', 'Air Slash', 'Energy Ball', 'Quiver Dance']),
 ('Masquerain', 54, None, 'Intimidate', ['Bug Buzz', 'Air Slash', 'Energy Ball', 'Quiver Dance']),
 ('Masquerain', 55, 'Sitrus Berry', 'Intimidate', ['Bug Buzz', 'Air Slash', 'Energy Ball', 'Quiver Dance'])])
SEG['TRAINER_JENNA'] = 7
T['TRAINER_JENNA'] = ('Jenna (Pkmn Ranger), Route120', "", [
 ('Ludicolo', 54, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Ludicolo', 54, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Shiftry', 55, 'Miracle Seed', 'Chlorophyll', ['Foul Play', 'Leaf Blade', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_JENNIFER'] = 7
T['TRAINER_JENNIFER'] = ('Jennifer (Cooltrainer), Route120', "", [
 ('Sableye', 55, 'Sitrus Berry', 'Keen Eye', ['Foul Play', 'Shadow Claw', 'Body Slam', 'Bulk Up']),
 ('Honchkrow', 54, None, 'Insomnia', ['Foul Play', 'Drill Peck', 'Take Down', 'Thunder Wave']),
 ('Boltund', 54, None, 'Strong Jaw', ['Wild Charge', 'Psychic Fangs', 'Play Rough', 'Bulk Up'])])
SEG['TRAINER_KEIGO'] = 7
T['TRAINER_KEIGO'] = ('Keigo (Ninja Boy), Route120', "", [
 ('Weezing', 54, None, 'Levitate', ['Sludge Wave', 'Body Slam', 'Assurance', 'Will O Wisp']),
 ('Ninjask', 55, 'Sitrus Berry', 'Speed Boost', ['Leech Life', 'Aerial Ace', 'Facade', 'Swords Dance']),
 ('Honchkrow', 54, None, 'Insomnia', ['Foul Play', 'Drill Peck', 'Take Down', 'Thunder Wave'])])
SEG['TRAINER_LEONEL'] = 7
T['TRAINER_LEONEL'] = ('Leonel (Cooltrainer), Route120', "", [
 ('Manectric', 55, 'Sitrus Berry', 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Mightyena', 54, None, 'Intimidate', ['Foul Play', 'Body Slam', 'Psychic Fangs', 'Toxic']),
 ('Skuntank', 54, None, 'Stench', ['Foul Play', 'Poison Jab', 'Body Slam', 'Toxic'])])
SEG['TRAINER_LORENZO'] = 7
T['TRAINER_LORENZO'] = ('Lorenzo (Pkmn Ranger), Route120', "", [
 ('Shiftry', 54, None, 'Chlorophyll', ['Foul Play', 'Leaf Blade', 'Body Slam', 'Swords Dance']),
 ('Shiftry', 54, None, 'Chlorophyll', ['Foul Play', 'Leaf Blade', 'Body Slam', 'Swords Dance']),
 ('Ludicolo', 55, 'Mystic Water', 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic'])])
SEG['TRAINER_RILEY'] = 7
T['TRAINER_RILEY'] = ('Riley (Ninja Boy), Route120', "", [
 ('Ninjask', 54, None, 'Speed Boost', ['Leech Life', 'Aerial Ace', 'Facade', 'Swords Dance']),
 ('Weezing', 55, 'Sitrus Berry', 'Levitate', ['Sludge Wave', 'Body Slam', 'Assurance', 'Will O Wisp']),
 ('Shiftry', 54, None, 'Chlorophyll', ['Foul Play', 'Leaf Blade', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_ROBERT_1'] = 6
T['TRAINER_ROBERT_1'] = ('Robert (Bird Keeper), Route120', "", [
 ('Altaria', 50, 'Dragon Fang', 'Natural Cure', ['Dragon Claw', 'Earthquake', 'Pluck', 'Dragon Dance']),
 ('Zoroark', 49, None, 'Illusion', ['Dark Pulse', 'Flamethrower', 'Hyper Voice', 'Calm Mind']),
 ('Skuntank', 49, None, 'Stench', ['Foul Play', 'Poison Jab', 'Body Slam', 'Toxic'])])
# ---------- Segment 7 (Myko & Tiff, cap 69) ----------
SEG['TRAINER_DEZ_AND_LUKE'] = 7
T['TRAINER_DEZ_AND_LUKE'] = ('Dez & Luke (Young Couple), MtPyre_2F', "", [
 ('Delcatty', 58, None, 'Cute Charm', ['Double Edge', 'Wild Charge', 'Play Rough', 'Thunder Wave']),
 ('Manectric', 59, 'Magnet', 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Snorlax', 58, None, 'Immunity', ['Double Edge', 'Outrage', 'Superpower', 'Toxic'])])
SEG['TRAINER_LEAH'] = 7
T['TRAINER_LEAH'] = ('Leah (Hex Maniac), MtPyre_2F', "", [
 ('Grumpig', 59, 'Twisted Spoon', 'Thick Fat', ['Psychic', 'Earth Power', 'Energy Ball', 'Calm Mind']),
 ('Espathra', 58, None, 'Opportunist', ['Psychic', 'Uproar', 'Energy Ball', 'Calm Mind']),
 ('Solrock', 58, None, 'Levitate', ['Stone Edge', 'Flare Blitz', 'Double Edge', 'Swords Dance'])])
SEG['TRAINER_MARK'] = 7
T['TRAINER_MARK'] = ('Mark (Pokemaniac), MtPyre_2F', "", [
 ('Rhyperior', 59, 'Soft Sand', 'Lightning Rod', ['Earthquake', 'Stone Edge', 'Double Edge', 'Swords Dance']),
 ('Drednaw', 58, None, 'Strong Jaw', ['Liquidation', 'Double Edge', 'Stone Edge', 'Swords Dance']),
 ('Ninjask', 58, None, 'Speed Boost', ['Leech Life', 'Double Edge', 'Aerial Ace', 'Swords Dance'])])
SEG['TRAINER_ZANDER'] = 7
T['TRAINER_ZANDER'] = ('Zander (Black Belt), MtPyre_2F', "", [
 ('Hariyama', 59, 'Black Belt', 'Thick Fat', ['Close Combat', 'Double Edge', 'Headlong Rush', 'Bulk Up']),
 ('Passimian', 58, None, 'Receiver', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up']),
 ('Falinks', 58, None, 'Battle Armor', ['Close Combat', 'Megahorn', 'High Horsepower', 'Swords Dance'])])
SEG['TRAINER_GABRIELLE_1'] = 7
T['TRAINER_GABRIELLE_1'] = ('Gabrielle (Pkmn Breeder), MtPyre_3F', "", [
 ('Delcatty', 54, None, 'Cute Charm', ['Double Edge', 'Wild Charge', 'Play Rough', 'Thunder Wave']),
 ('Mightyena', 54, None, 'Intimidate', ['Foul Play', 'Double Edge', 'Psychic Fangs', 'Toxic']),
 ('Linoone', 54, None, 'Pickup', ['Double Edge', 'Gunk Shot', 'Play Rough', 'Thunder Wave']),
 ('Ludicolo', 55, 'Sitrus Berry', 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Shiftry', 55, 'Sitrus Berry', 'Chlorophyll', ['Foul Play', 'Leaf Blade', 'Double Edge', 'Swords Dance']),
 ('Swellow', 56, 'Silk Scarf', 'Guts', ['Brave Bird', 'Double Edge', 'Steel Wing', 'Toxic'])])
SEG['TRAINER_KAYLA'] = 7
T['TRAINER_KAYLA'] = ('Kayla (Psychic), MtPyre_3F', "", [
 ('Wobbuffet', 55, None, 'Telepathy', ['Encore', 'Destiny Bond', 'Safeguard', 'Mirror Coat']),
 ('Xatu', 55, None, 'Synchronize', ['Psychic', 'Air Slash', 'Heat Wave', 'Calm Mind']),
 ('Alakazam', 56, 'Sitrus Berry', 'Synchronize', ['Psychic', 'Energy Ball', 'Dazzling Gleam', 'Calm Mind'])])
SEG['TRAINER_WILLIAM'] = 7
T['TRAINER_WILLIAM'] = ('William (Psychic), MtPyre_3F', "", [
 ('Gardevoir', 55, None, 'Synchronize', ['Moonblast', 'Psychic', 'Energy Ball', 'Calm Mind']),
 ('Gardevoir', 55, None, 'Synchronize', ['Moonblast', 'Psychic', 'Energy Ball', 'Calm Mind']),
 ('Gardevoir', 56, 'Sitrus Berry', 'Synchronize', ['Moonblast', 'Psychic', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_ATSUSHI'] = 7
T['TRAINER_ATSUSHI'] = ('Atsushi (Black Belt), MtPyre_4F', "", [
 ('Hariyama', 60, 'Sitrus Berry', 'Thick Fat', ['Close Combat', 'Headlong Rush', 'Double Edge', 'Bulk Up']),
 ('Annihilape', 59, None, 'Vital Spirit', ['Close Combat', 'Outrage', 'Double Edge', 'Bulk Up']),
 ('Grapploct', 59, None, 'Limber', ['Superpower', 'Body Slam', 'Liquidation', 'Bulk Up'])])
SEG['TRAINER_TASHA'] = 7
T['TRAINER_TASHA'] = ('Tasha (Hex Maniac), MtPyre_5F', "", [
 ('Banette', 60, 'Spell Tag', 'Insomnia', ['Shadow Claw', 'Double Edge', 'Gunk Shot', 'Swords Dance']),
 ('Ceruledge', 59, None, 'Flash Fire', ['Flare Blitz', 'Close Combat', 'Shadow Claw', 'Swords Dance']),
 ('Gourgeist-Average', 59, None, 'Pickup', ['Seed Bomb', 'Shadow Ball', 'Moonblast', 'Leech Seed'])])
SEG['TRAINER_CEDRIC'] = 7
T['TRAINER_CEDRIC'] = ('Cedric (Psychic), MtPyre_6F', "", [
 ('Wobbuffet', 60, 'Twisted Spoon', 'Telepathy', ['Encore', 'Destiny Bond', 'Safeguard', 'Mirror Coat']),
 ('Alakazam', 59, None, 'Synchronize', ['Psychic', 'Energy Ball', 'Dazzling Gleam', 'Calm Mind']),
 ('Wobbuffet', 59, None, 'Telepathy', ['Encore', 'Destiny Bond', 'Safeguard', 'Mirror Coat'])])
SEG['TRAINER_VALERIE_1'] = 7
T['TRAINER_VALERIE_1'] = ('Valerie (Hex Maniac), MtPyre_6F', "", [
 ('Sableye', 60, 'Sitrus Berry', 'Keen Eye', ['Foul Play', 'Double Edge', 'Shadow Claw', 'Bulk Up']),
 ('Dusknoir', 59, None, 'Pressure', ['Shadow Punch', 'Earthquake', 'Hard Press', 'Will O Wisp']),
 ('Chandelure', 59, None, 'Flash Fire', ['Fire Blast', 'Shadow Ball', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_BENNY'] = 7
T['TRAINER_BENNY'] = ('Benny (Bird Keeper), Route110_TrickHousePuzzle6', "", [
 ('Swellow', 61, None, 'Guts', ['Brave Bird', 'Double Edge', 'Steel Wing', 'Toxic']),
 ('Pelipper', 61, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Xatu', 62, 'Twisted Spoon', 'Synchronize', ['Psychic', 'Air Slash', 'Heat Wave', 'Calm Mind'])])
SEG['TRAINER_SEBASTIAN'] = 7
T['TRAINER_SEBASTIAN'] = ('Sebastian (Pkmn Ranger), Route110_TrickHousePuzzle6', "", [
 ('Cacturne', 64, 'Sitrus Berry', 'Water Absorb', ['Foul Play', 'Double Edge', 'Seed Bomb', 'Swords Dance']),
 ('Absol', 63, None, 'Pressure', ['Foul Play', 'Close Combat', 'Double Edge', 'Swords Dance']),
 ('Breloom', 63, None, 'Effect Spore', ['Close Combat', 'Seed Bomb', 'Double Edge', 'Swords Dance'])])
SEG['TRAINER_SOPHIA'] = 7
T['TRAINER_SOPHIA'] = ('Sophia (Pkmn Ranger), Route110_TrickHousePuzzle6', "", [
 ('Altaria', 62, None, 'Natural Cure', ['Brave Bird', 'Outrage', 'Double Edge', 'Dragon Dance']),
 ('Roserade', 63, 'Sitrus Berry', 'Natural Cure', ['Energy Ball', 'Sludge Bomb', 'Uproar', 'Toxic']),
 ('Skuntank', 62, None, 'Stench', ['Gunk Shot', 'Foul Play', 'Double Edge', 'Toxic'])])
SEG['TRAINER_CALE'] = 7
T['TRAINER_CALE'] = ('Cale (Bug Maniac), Route121', "", [
 ('Dustox', 57, None, 'Shield Dust', ['Leech Life', 'Double Edge', 'Sludge Bomb', 'Iron Defense']),
 ('Beautifly', 58, 'Silver Powder', 'Swarm', ['Bug Buzz', 'Air Slash', 'Energy Ball', 'Quiver Dance']),
 ('Kecleon', 57, None, 'Color Change', ['Double Edge', 'Foul Play', 'Aqua Tail', 'Thunder Wave'])])
SEG['TRAINER_CRISTIN_1'] = 7
T['TRAINER_CRISTIN_1'] = ('Cristin (Cooltrainer), Route121', "", [
 ('Exploud', 57, None, 'Soundproof', ['Double Edge', 'Outrage', 'Earthquake', 'Toxic']),
 ('Slaking', 58, 'Silk Scarf', 'Truant', ['Double Edge', 'Outrage', 'Earthquake', 'Bulk Up']),
 ('Vileplume', 57, None, 'Chlorophyll', ['Sludge Wave', 'Energy Ball', 'Moonblast', 'Toxic'])])
SEG['TRAINER_JESSICA_1'] = 7
T['TRAINER_JESSICA_1'] = ('Jessica (Beauty), Route121', "", [
 ('Kecleon', 57, None, 'Color Change', ['Double Edge', 'Foul Play', 'Aqua Tail', 'Thunder Wave']),
 ('Seviper', 58, 'Sitrus Berry', 'Shed Skin', ['Gunk Shot', 'Double Edge', 'Earthquake', 'Swords Dance']),
 ('Linoone', 57, None, 'Pickup', ['Double Edge', 'Gunk Shot', 'Play Rough', 'Thunder Wave'])])
SEG['TRAINER_KATE_AND_JOY'] = 7
T['TRAINER_KATE_AND_JOY'] = ('Kate & Joy (Sr And Jr), Route121', "", [
 ('Spinda', 59, None, 'Own Tempo', ['Double Edge', 'Wild Charge', 'Brick Break', 'Toxic']),
 ('Slaking', 60, 'Sitrus Berry', 'Truant', ['Double Edge', 'Outrage', 'Earthquake', 'Bulk Up']),
 ('Wyrdeer', 59, None, 'Intimidate', ['Double Edge', 'Zen Headbutt', 'Megahorn', 'Thunder Wave'])])
SEG['TRAINER_MARCEL'] = 7
T['TRAINER_MARCEL'] = ('Marcel (Cooltrainer), Route121', "", [
 ('Manectric', 57, None, 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Shiftry', 58, 'Miracle Seed', 'Chlorophyll', ['Foul Play', 'Leaf Blade', 'Double Edge', 'Swords Dance']),
 ('Vileplume', 57, None, 'Chlorophyll', ['Sludge Wave', 'Energy Ball', 'Moonblast', 'Toxic'])])
SEG['TRAINER_MYLES'] = 7
T['TRAINER_MYLES'] = ('Myles (Pkmn Breeder), Route121', "", [
 ('Hariyama', 53, None, 'Thick Fat', ['Close Combat', 'Double Edge', 'Headlong Rush', 'Bulk Up']),
 ('Pelipper', 53, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Tropius', 53, None, 'Chlorophyll', ['Energy Ball', 'Air Slash', 'Dragon Pulse', 'Calm Mind']),
 ('Linoone', 54, 'Sitrus Berry', 'Pickup', ['Double Edge', 'Gunk Shot', 'Play Rough', 'Thunder Wave']),
 ('Manectric', 54, 'Magnet', 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Camerupt', 55, 'Sitrus Berry', 'Magma Armor', ['Fire Blast', 'Earth Power', 'Flash Cannon', 'Will O Wisp'])])
SEG['TRAINER_PAT'] = 7
T['TRAINER_PAT'] = ('Pat (Pkmn Breeder), Route121', "", [
 ('Mightyena', 53, None, 'Intimidate', ['Foul Play', 'Double Edge', 'Psychic Fangs', 'Toxic']),
 ('Breloom', 53, None, 'Effect Spore', ['Close Combat', 'Seed Bomb', 'Double Edge', 'Swords Dance']),
 ('Manectric', 53, None, 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Azumarill', 54, 'Sitrus Berry', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Sandslash', 54, 'Sitrus Berry', 'Sand Rush', ['Earthquake', 'Double Edge', 'Gunk Shot', 'Swords Dance']),
 ('Swalot', 55, 'Poison Barb', 'Liquid Ooze', ['Gunk Shot', 'Double Edge', 'Earthquake', 'Swords Dance'])])
SEG['TRAINER_TAMMY'] = 7
T['TRAINER_TAMMY'] = ('Tammy (Hex Maniac), Route121', "", [
 ('Dusknoir', 57, None, 'Pressure', ['Shadow Punch', 'Earthquake', 'Hard Press', 'Will O Wisp']),
 ('Banette', 58, 'Sitrus Berry', 'Insomnia', ['Shadow Claw', 'Double Edge', 'Gunk Shot', 'Swords Dance']),
 ('Passimian', 57, None, 'Receiver', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up'])])
SEG['TRAINER_WALTER_1'] = 7
T['TRAINER_WALTER_1'] = ('Walter (Gentleman), Route121', "", [
 ('Manectric', 58, 'Sitrus Berry', 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Wyrdeer', 57, None, 'Intimidate', ['Double Edge', 'Zen Headbutt', 'Megahorn', 'Thunder Wave']),
 ('Linoone', 57, None, 'Pickup', ['Double Edge', 'Gunk Shot', 'Play Rough', 'Thunder Wave'])])
SEG['TRAINER_ALBERTO'] = 7
T['TRAINER_ALBERTO'] = ('Alberto (Bird Keeper), Route123', "", [
 ('Pelipper', 57, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Xatu', 58, 'Twisted Spoon', 'Synchronize', ['Psychic', 'Air Slash', 'Heat Wave', 'Calm Mind']),
 ('Gumshoos', 57, None, 'Stakeout', ['Double Edge', 'Earthquake', 'Wild Charge', 'Toxic'])])
SEG['TRAINER_BRAXTON'] = 7
T['TRAINER_BRAXTON'] = ('Braxton (Cooltrainer), Route123', "", [
 ('Swellow', 55, None, 'Guts', ['Brave Bird', 'Double Edge', 'Steel Wing', 'Toxic']),
 ('Flygon', 55, None, 'Levitate', ['Outrage', 'Earthquake', 'Superpower', 'Dragon Dance']),
 ('Wailord', 56, 'Sitrus Berry', 'Water Veil', ['Liquidation', 'Double Edge', 'Earthquake', 'Toxic']),
 ('Magnezone', 56, None, 'Magnet Pull', ['Thunderbolt', 'Flash Cannon', 'Tri Attack', 'Iron Defense']),
 ('Shiftry', 57, 'Sitrus Berry', 'Chlorophyll', ['Foul Play', 'Leaf Blade', 'Double Edge', 'Swords Dance'])])
SEG['TRAINER_CAMERON_1'] = 7
T['TRAINER_CAMERON_1'] = ('Cameron (Psychic), Route123', "", [
 ('Solrock', 59, 'Sitrus Berry', 'Levitate', ['Stone Edge', 'Flare Blitz', 'Double Edge', 'Swords Dance']),
 ('Staraptor', 58, None, 'Intimidate', ['Brave Bird', 'Double Edge', 'Close Combat', 'Toxic']),
 ('Mightyena', 58, None, 'Intimidate', ['Foul Play', 'Double Edge', 'Psychic Fangs', 'Toxic'])])
SEG['TRAINER_DAVIS'] = 6
T['TRAINER_DAVIS'] = ('Davis (Bug Catcher), Route123', "", [
 ('Pinsir', 49, 'Silver Powder', 'Hyper Cutter', ['X Scissor', 'Submission', 'Double Edge', 'Swords Dance']),
 ('Kecleon', 48, None, 'Color Change', ['Double Edge', 'Sucker Punch', 'Aqua Tail', 'Thunder Wave']),
 ('Leavanny', 48, None, 'Swarm', ['Leaf Blade', 'X Scissor', 'Poison Jab', 'Swords Dance'])])
SEG['TRAINER_ED'] = 7
T['TRAINER_ED'] = ('Ed (Collector), Route123', "", [
 ('Zangoose', 57, None, 'Immunity', ['Double Edge', 'Close Combat', 'Gunk Shot', 'Swords Dance']),
 ('Seviper', 58, 'Poison Barb', 'Shed Skin', ['Gunk Shot', 'Double Edge', 'Earthquake', 'Swords Dance']),
 ('Mightyena', 57, None, 'Intimidate', ['Foul Play', 'Double Edge', 'Psychic Fangs', 'Toxic'])])
SEG['TRAINER_FERNANDO_1'] = 7
T['TRAINER_FERNANDO_1'] = ('Fernando (Guitarist), Route123', "", [
 ('Manectric', 57, None, 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Exploud', 58, 'Sitrus Berry', 'Soundproof', ['Double Edge', 'Outrage', 'Earthquake', 'Toxic']),
 ('Dubwool', 57, None, 'Fluffy', ['Double Edge', 'Wild Charge', 'Body Press', 'Swords Dance'])])
SEG['TRAINER_FREDRICK'] = 7
T['TRAINER_FREDRICK'] = ('Fredrick (Expert), Route123', "", [
 ('Hariyama', 57, None, 'Thick Fat', ['Close Combat', 'Double Edge', 'Headlong Rush', 'Bulk Up']),
 ('Machamp', 58, 'Sitrus Berry', 'Guts', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up']),
 ('Leavanny', 57, None, 'Swarm', ['Leaf Blade', 'X Scissor', 'Poison Jab', 'Swords Dance'])])
SEG['TRAINER_JACKI_1'] = 7
T['TRAINER_JACKI_1'] = ('Jacki (Psychic), Route123', "", [
 ('Alakazam', 57, None, 'Synchronize', ['Psychic', 'Energy Ball', 'Dazzling Gleam', 'Calm Mind']),
 ('Lunatone', 58, 'Hard Stone', 'Levitate', ['Psychic', 'Power Gem', 'Moonblast', 'Calm Mind']),
 ('Vileplume', 57, None, 'Chlorophyll', ['Sludge Wave', 'Energy Ball', 'Moonblast', 'Toxic'])])
SEG['TRAINER_JAZMYN'] = 6
T['TRAINER_JAZMYN'] = ('Jazmyn (Cooltrainer 2), Route123', "", [
 ('Absol', 49, 'Black Glasses', 'Pressure', ['Foul Play', 'Close Combat', 'Double Edge', 'Swords Dance']),
 ('Vileplume', 48, None, 'Chlorophyll', ['Sludge Wave', 'Energy Ball', 'Moonblast', 'Toxic']),
 ('Kecleon', 48, None, 'Color Change', ['Double Edge', 'Sucker Punch', 'Aqua Tail', 'Thunder Wave'])])
SEG['TRAINER_JONAS'] = 7
T['TRAINER_JONAS'] = ('Jonas (Ninja Boy), Route123', "", [
 ('Weezing', 59, 'Poison Barb', 'Levitate', ['Gunk Shot', 'Body Slam', 'Fire Blast', 'Will O Wisp']),
 ('Lokix', 58, None, 'Swarm', ['Lunge', 'Throat Chop', 'Double Edge', 'Swords Dance']),
 ('Kecleon', 58, None, 'Color Change', ['Double Edge', 'Foul Play', 'Aqua Tail', 'Thunder Wave'])])
SEG['TRAINER_KAYLEY'] = 7
T['TRAINER_KAYLEY'] = ('Kayley (Parasol Lady), Route123', "", [
 ('Castform', 59, 'Silk Scarf', 'Forecast', ['Double Edge', 'Fire Blast', 'Avalanche', 'Thunder Wave']),
 ('Gumshoos', 58, None, 'Stakeout', ['Double Edge', 'Earthquake', 'Wild Charge', 'Toxic']),
 ('Mightyena', 58, None, 'Intimidate', ['Foul Play', 'Double Edge', 'Psychic Fangs', 'Toxic'])])
SEG['TRAINER_KINDRA'] = 7
T['TRAINER_KINDRA'] = ('Kindra (Hex Maniac), Route123', "", [
 ('Dusknoir', 57, None, 'Pressure', ['Shadow Punch', 'Earthquake', 'Hard Press', 'Will O Wisp']),
 ('Banette', 58, 'Sitrus Berry', 'Insomnia', ['Shadow Claw', 'Double Edge', 'Gunk Shot', 'Swords Dance']),
 ('Kecleon', 57, None, 'Color Change', ['Double Edge', 'Foul Play', 'Aqua Tail', 'Thunder Wave'])])
SEG['TRAINER_MIU_AND_YUKI'] = 6
T['TRAINER_MIU_AND_YUKI'] = ('Miu & Yuki (Twins), Route123', "", [
 ('Beautifly', 48, None, 'Swarm', ['Bug Buzz', 'Air Slash', 'Energy Ball', 'Quiver Dance']),
 ('Dustox', 49, 'Silver Powder', 'Shield Dust', ['Leech Life', 'Double Edge', 'Sludge Bomb', 'Iron Defense']),
 ('Vileplume', 48, None, 'Chlorophyll', ['Sludge Wave', 'Energy Ball', 'Moonblast', 'Toxic'])])
SEG['TRAINER_VIOLET'] = 6
T['TRAINER_VIOLET'] = ('Violet (Aroma Lady), Route123', "", [
 ('Roserade', 48, None, 'Natural Cure', ['Energy Ball', 'Sludge Bomb', 'Uproar', 'Toxic']),
 ('Vileplume', 49, 'Sitrus Berry', 'Chlorophyll', ['Sludge Wave', 'Energy Ball', 'Moonblast', 'Toxic']),
 ('Gumshoos', 48, None, 'Stakeout', ['Double Edge', 'Earthquake', 'Wild Charge', 'Toxic'])])
SEG['TRAINER_CHAD'] = 7
T['TRAINER_CHAD'] = ('Chad (Swimmer M), Route124', "", [
 ('Tentacruel', 59, None, 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Wailord', 60, 'Sitrus Berry', 'Water Veil', ['Liquidation', 'Double Edge', 'Earthquake', 'Toxic']),
 ('Gastrodon-East', 59, None, 'Sticky Hold', ['Earth Power', 'Water Pulse', 'Ancient Power', 'Recover'])])
SEG['TRAINER_DECLAN'] = 7
T['TRAINER_DECLAN'] = ('Declan (Swimmer M), Route124', "", [
 ('Gyarados', 61, 'Mystic Water', 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Altaria', 60, None, 'Natural Cure', ['Brave Bird', 'Outrage', 'Double Edge', 'Dragon Dance']),
 ('Dodrio', 60, None, 'Run Away', ['Brave Bird', 'Double Edge', 'Lunge', 'Swords Dance'])])
SEG['TRAINER_GRACE'] = 7
T['TRAINER_GRACE'] = ('Grace (Swimmer F), Route124', "", [
 ('Azumarill', 61, 'Sitrus Berry', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Shiinotic', 60, None, 'Illuminate', ['Moonblast', 'Energy Ball', 'Pollen Puff', 'Thunder Wave']),
 ('Florges-Red', 60, None, 'Flower Veil', ['Moonblast', 'Magical Leaf', 'Synthesis', 'Disarming Voice'])])
SEG['TRAINER_ISABELLA'] = 7
T['TRAINER_ISABELLA'] = ('Isabella (Triathlete), Route124', "", [
 ('Starmie', 61, 'Sitrus Berry', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Pelipper', 60, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Omastar', 60, None, 'Swift Swim', ['Surf', 'Ancient Power', 'Earth Power', 'Iron Defense'])])
SEG['TRAINER_JENNY_1'] = 7
T['TRAINER_JENNY_1'] = ('Jenny (Swimmer F), Route124', "", [
 ('Wailord', 61, 'Sitrus Berry', 'Water Veil', ['Liquidation', 'Double Edge', 'Earthquake', 'Toxic']),
 ('Pelipper', 60, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Gastrodon-East', 60, None, 'Sticky Hold', ['Earth Power', 'Water Pulse', 'Ancient Power', 'Recover'])])
SEG['TRAINER_LILA_AND_ROY_1'] = 7
T['TRAINER_LILA_AND_ROY_1'] = ('Lila & Roy (Sis And Bro), Route124', "", [
 ('Lanturn', 61, 'Mystic Water', 'Volt Absorb', ['Surf', 'Thunderbolt', 'Ice Beam', 'Thunder Wave']),
 ('Sharpedo', 60, None, 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic']),
 ('Barbaracle', 60, None, 'Tough Claws', ['Liquidation', 'Stone Edge', 'Close Combat', 'Swords Dance'])])
SEG['TRAINER_ROLAND'] = 7
T['TRAINER_ROLAND'] = ('Roland (Swimmer M), Route124', "", [
 ('Sharpedo', 61, 'Sitrus Berry', 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic']),
 ('Slowbro', 60, None, 'Oblivious', ['Surf', 'Psychic', 'Fire Blast', 'Calm Mind']),
 ('Krookodile', 60, None, 'Intimidate', ['Earthquake', 'Foul Play', 'Outrage', 'Bulk Up'])])
SEG['TRAINER_SPENCER'] = 7
T['TRAINER_SPENCER'] = ('Spencer (Swimmer M), Route124', "", [
 ('Tentacruel', 59, None, 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Pelipper', 60, 'Mystic Water', 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Squawkabilly-Green', 59, None, 'Intimidate', ['Brave Bird', 'Facade', 'Roost', 'Aerial Ace'])])
SEG['TRAINER_AURON'] = 7
T['TRAINER_AURON'] = ('Auron (Expert), Route125', "", [
 ('Manectric', 59, None, 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Machamp', 60, 'Black Belt', 'Guts', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up']),
 ('Manectric', 59, None, 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave'])])
SEG['TRAINER_ERNEST_1'] = 7
T['TRAINER_ERNEST_1'] = ('Ernest (Sailor), Route125', "", [
 ('Pelipper', 59, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Machamp', 60, 'Black Belt', 'Guts', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up']),
 ('Hariyama', 59, None, 'Thick Fat', ['Close Combat', 'Double Edge', 'Headlong Rush', 'Bulk Up'])])
SEG['TRAINER_KIM_AND_IRIS'] = 7
T['TRAINER_KIM_AND_IRIS'] = ('Kim & Iris (Sr And Jr), Route125', "", [
 ('Altaria', 60, None, 'Natural Cure', ['Brave Bird', 'Outrage', 'Double Edge', 'Dragon Dance']),
 ('Camerupt', 61, 'Charcoal', 'Magma Armor', ['Fire Blast', 'Earth Power', 'Flash Cannon', 'Will O Wisp']),
 ('Charizard', 60, None, 'Blaze', ['Fire Blast', 'Air Slash', 'Dragon Pulse', 'Will O Wisp'])])
SEG['TRAINER_NOLEN'] = 7
T['TRAINER_NOLEN'] = ('Nolen (Swimmer M), Route125', "", [
 ('Tentacruel', 61, 'Mystic Water', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Glimmora', 60, None, 'Toxic Debris', ['Sludge Wave', 'Power Gem', 'Earth Power', 'Iron Defense']),
 ('Lapras', 60, None, 'Water Absorb', ['Liquidation', 'Double Edge', 'Outrage', 'Dragon Dance'])])
SEG['TRAINER_PRESLEY'] = 7
T['TRAINER_PRESLEY'] = ('Presley (Bird Keeper), Route125', "", [
 ('Tropius', 59, None, 'Chlorophyll', ['Energy Ball', 'Air Slash', 'Dragon Pulse', 'Calm Mind']),
 ('Xatu', 60, 'Twisted Spoon', 'Synchronize', ['Psychic', 'Air Slash', 'Heat Wave', 'Calm Mind']),
 ('Espathra', 59, None, 'Opportunist', ['Psychic', 'Uproar', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_SHARON'] = 7
T['TRAINER_SHARON'] = ('Sharon (Swimmer F), Route125', "", [
 ('Seaking', 61, 'Mystic Water', 'Swift Swim', ['Aqua Tail', 'Double Edge', 'Megahorn', 'Swords Dance']),
 ('Kabutops', 60, None, 'Swift Swim', ['Liquidation', 'Double Edge', 'Stone Edge', 'Swords Dance']),
 ('Pelipper', 60, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic'])])
SEG['TRAINER_STAN'] = 7
T['TRAINER_STAN'] = ('Stan (Swimmer M), Route125', "", [
 ('Kingdra', 61, 'Mystic Water', 'Swift Swim', ['Outrage', 'Wave Crash', 'Double Edge', 'Dragon Dance']),
 ('Ludicolo', 60, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Clawitzer', 60, None, 'Mega Launcher', ['Surf', 'Sludge Wave', 'Ice Beam', 'Toxic'])])
SEG['TRAINER_TANYA'] = 7
T['TRAINER_TANYA'] = ('Tanya (Swimmer F), Route125', "", [
 ('Luvdisc', 61, 'Sitrus Berry', 'Swift Swim', ['Surf', 'Ice Beam', 'Tera Blast', 'Toxic']),
 ('Slowbro', 60, None, 'Oblivious', ['Surf', 'Psychic', 'Fire Blast', 'Calm Mind']),
 ('Golisopod', 60, None, 'Emergency Exit', ['Liquidation', 'Close Combat', 'Leech Life', 'Swords Dance'])])
SEG['TRAINER_BARRY'] = 7
T['TRAINER_BARRY'] = ('Barry (Swimmer M), Route126', "", [
 ('Gyarados', 61, 'Mystic Water', 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Farfetchd', 60, None, 'Keen Eye', ['Brave Bird', 'Double Edge', 'Close Combat', 'Swords Dance']),
 ('Hawlucha', 60, None, 'Limber', ['Brave Bird', 'Close Combat', 'Body Slam', 'Swords Dance'])])
SEG['TRAINER_BRENDA'] = 8
T['TRAINER_BRENDA'] = ('Brenda (Swimmer F), Route126', "", [
 ('Seaking', 70, 'Mystic Water', 'Swift Swim', ['Aqua Tail', 'Double Edge', 'Megahorn', 'Swords Dance']),
 ('Carracosta', 69, None, 'Solid Rock', ['Liquidation', 'Stone Edge', 'Superpower', 'Shell Smash']),
 ('Lapras', 69, None, 'Water Absorb', ['Liquidation', 'Double Edge', 'Outrage', 'Dragon Dance'])])
SEG['TRAINER_DEAN'] = 7
T['TRAINER_DEAN'] = ('Dean (Swimmer M), Route126', "", [
 ('Sharpedo', 58, None, 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic']),
 ('Pelipper', 58, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Sharpedo', 59, 'Mystic Water', 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic'])])
SEG['TRAINER_ISOBEL'] = 7
T['TRAINER_ISOBEL'] = ('Isobel (Triathlete), Route126', "", [
 ('Starmie', 61, 'Sitrus Berry', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Golisopod', 60, None, 'Emergency Exit', ['Liquidation', 'Close Combat', 'Leech Life', 'Swords Dance']),
 ('Pelipper', 60, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic'])])
SEG['TRAINER_LEONARDO'] = 7
T['TRAINER_LEONARDO'] = ('Leonardo (Swimmer M), Route126', "", [
 ('Sharpedo', 61, 'Sitrus Berry', 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic']),
 ('Muk-Alola', 60, None, 'Poison Touch', ['Gunk Shot', 'Foul Play', 'Body Slam', 'Toxic']),
 ('Honchkrow', 60, None, 'Insomnia', ['Brave Bird', 'Foul Play', 'Double Edge', 'Thunder Wave'])])
SEG['TRAINER_NIKKI'] = 7
T['TRAINER_NIKKI'] = ('Nikki (Swimmer F), Route126', "", [
 ('Azumarill', 59, None, 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Walrein', 60, 'Never-Melt Ice', 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic']),
 ('Sandslash-Alola', 59, None, 'Slush Rush', ['Iron Head', 'Double Edge', 'Icicle Crash', 'Swords Dance'])])
SEG['TRAINER_PABLO_1'] = 7
T['TRAINER_PABLO_1'] = ('Pablo (Triathlete), Route126', "", [
 ('Starmie', 59, None, 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Starmie', 60, 'Mystic Water', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Carracosta', 59, None, 'Solid Rock', ['Liquidation', 'Stone Edge', 'Superpower', 'Shell Smash'])])
SEG['TRAINER_SIENNA'] = 7
T['TRAINER_SIENNA'] = ('Sienna (Swimmer F), Route126', "", [
 ('Luvdisc', 59, None, 'Swift Swim', ['Surf', 'Ice Beam', 'Tera Blast', 'Toxic']),
 ('Luvdisc', 60, 'Sitrus Berry', 'Swift Swim', ['Surf', 'Ice Beam', 'Tera Blast', 'Toxic']),
 ('Feraligatr', 59, None, 'Torrent', ['Liquidation', 'Double Edge', 'Outrage', 'Swords Dance'])])
SEG['TRAINER_AIDAN'] = 7
T['TRAINER_AIDAN'] = ('Aidan (Bird Keeper), Route127', "", [
 ('Swellow', 59, None, 'Guts', ['Brave Bird', 'Double Edge', 'Steel Wing', 'Toxic']),
 ('Skarmory', 60, 'Metal Coat', 'Keen Eye', ['Brave Bird', 'Double Edge', 'Iron Head', 'Swords Dance']),
 ('Kecleon', 59, None, 'Color Change', ['Double Edge', 'Foul Play', 'Aqua Tail', 'Thunder Wave'])])
SEG['TRAINER_ATHENA'] = 7
T['TRAINER_ATHENA'] = ('Athena (Cooltrainer), Route127', "", [
 ('Manectric', 59, None, 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Linoone', 60, 'Silk Scarf', 'Pickup', ['Double Edge', 'Gunk Shot', 'Play Rough', 'Thunder Wave']),
 ('Toxtricity-Amped', 59, None, 'Punk Rock', ['Sludge Wave', 'Thunderbolt', 'Hyper Voice', 'Thunder Wave'])])
SEG['TRAINER_CAMDEN'] = 7
T['TRAINER_CAMDEN'] = ('Camden (Triathlete), Route127', "", [
 ('Starmie', 59, None, 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Starmie', 60, 'Mystic Water', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Azumarill', 59, None, 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic'])])
SEG['TRAINER_DONNY'] = 7
T['TRAINER_DONNY'] = ('Donny (Triathlete), Route127', "", [
 ('Pelipper', 60, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Starmie', 61, 'Mystic Water', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Lapras', 60, None, 'Water Absorb', ['Liquidation', 'Double Edge', 'Outrage', 'Dragon Dance'])])
SEG['TRAINER_HENRY'] = 7
T['TRAINER_HENRY'] = ('Henry (Fisherman), Route127', "", [
 ('Sharpedo', 60, None, 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic']),
 ('Tentacruel', 61, 'Sitrus Berry', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Zoroark', 60, None, 'Illusion', ['Dark Pulse', 'Flamethrower', 'Hyper Voice', 'Calm Mind'])])
SEG['TRAINER_JONAH'] = 7
T['TRAINER_JONAH'] = ('Jonah (Fisherman), Route127', "", [
 ('Wailord', 59, None, 'Water Veil', ['Liquidation', 'Double Edge', 'Earthquake', 'Toxic']),
 ('Tentacruel', 59, None, 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Sharpedo', 60, 'Mystic Water', 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic'])])
SEG['TRAINER_KOJI_1'] = 7
T['TRAINER_KOJI_1'] = ('Koji (Black Belt), Route127', "", [
 ('Machamp', 61, 'Sitrus Berry', 'Guts', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up']),
 ('Falinks', 60, None, 'Battle Armor', ['Close Combat', 'Megahorn', 'High Horsepower', 'Swords Dance']),
 ('Passimian', 60, None, 'Receiver', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up'])])
SEG['TRAINER_ROGER'] = 7
T['TRAINER_ROGER'] = ('Roger (Fisherman), Route127', "", [
 ('Gyarados', 60, None, 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Gyarados', 60, None, 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Gyarados', 61, 'Sitrus Berry', 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance'])])
# ---------- Segment 8 (Meggie, cap 75) ----------
SEG['TRAINER_ALEXIS'] = 8
T['TRAINER_ALEXIS'] = ('Alexis (Psychic), Route110_TrickHousePuzzle7', "", [
 ('Gardevoir', 69, 'Sitrus Berry', 'Synchronize', ['Moonblast', 'Psychic', 'Energy Ball', 'Calm Mind']),
 ('Xatu', 70, 'Twisted Spoon', 'Synchronize', ['Psychic', 'Air Slash', 'Heat Wave', 'Calm Mind']),
 ('Tinkaton', 68, None, 'Mold Breaker', ['Hard Press', 'Play Rough', 'Foul Play', 'Swords Dance']),
 ('Grumpig', 69, None, 'Thick Fat', ['Psychic', 'Earth Power', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_ALVARO'] = 8
T['TRAINER_ALVARO'] = ('Alvaro (Psychic), Route110_TrickHousePuzzle7', "", [
 ('Banette', 69, 'Spell Tag', 'Insomnia', ['Shadow Claw', 'Double Edge', 'Gunk Shot', 'Swords Dance']),
 ('Alakazam', 70, 'Sitrus Berry', 'Synchronize', ['Psychic', 'Energy Ball', 'Dazzling Gleam', 'Calm Mind']),
 ('Chimecho', 68, None, 'Levitate', ['Psychic', 'Uproar', 'Energy Ball', 'Calm Mind']),
 ('Annihilape', 69, None, 'Vital Spirit', ['Close Combat', 'Outrage', 'Double Edge', 'Bulk Up'])])
SEG['TRAINER_EVERETT'] = 8
T['TRAINER_EVERETT'] = ('Everett (Gentleman), Route110_TrickHousePuzzle7', "", [
 ('Wobbuffet', 70, 'Twisted Spoon', 'Telepathy', ['Encore', 'Destiny Bond', 'Safeguard', 'Mirror Coat']),
 ('Espathra', 68, None, 'Opportunist', ['Psychic', 'Uproar', 'Energy Ball', 'Calm Mind']),
 ('Lunatone', 69, 'Sitrus Berry', 'Levitate', ['Psychic', 'Power Gem', 'Moonblast', 'Calm Mind']),
 ('Sigilyph', 69, None, 'Wonder Skin', ['Psychic', 'Air Slash', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_JOSHUA'] = 8
T['TRAINER_JOSHUA'] = ('Joshua (Psychic), Route110_TrickHousePuzzle7', "", [
 ('Alakazam', 69, 'Twisted Spoon', 'Synchronize', ['Psychic', 'Energy Ball', 'Dazzling Gleam', 'Calm Mind']),
 ('Solrock', 70, 'Sitrus Berry', 'Levitate', ['Stone Edge', 'Flare Blitz', 'Double Edge', 'Swords Dance']),
 ('Barbaracle', 68, None, 'Tough Claws', ['Liquidation', 'Stone Edge', 'Close Combat', 'Swords Dance']),
 ('Farigiraf', 69, None, 'Cud Chew', ['Psychic', 'Hyper Voice', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_MARIELA'] = 8
T['TRAINER_MARIELA'] = ('Mariela (Psychic), Route110_TrickHousePuzzle7', "", [
 ('Chimecho', 70, 'Twisted Spoon', 'Levitate', ['Psychic', 'Uproar', 'Energy Ball', 'Calm Mind']),
 ('Gothitelle', 68, None, 'Frisk', ['Psychic', 'Energy Ball', 'Thunderbolt', 'Calm Mind']),
 ('Farigiraf', 69, 'Silk Scarf', 'Cud Chew', ['Psychic', 'Hyper Voice', 'Energy Ball', 'Calm Mind']),
 ('Lunatone', 69, None, 'Levitate', ['Psychic', 'Power Gem', 'Moonblast', 'Calm Mind'])])
SEG['TRAINER_PATRICIA'] = 8
T['TRAINER_PATRICIA'] = ('Patricia (Hex Maniac), Route110_TrickHousePuzzle7', "", [
 ('Banette', 69, 'Spell Tag', 'Insomnia', ['Shadow Claw', 'Double Edge', 'Gunk Shot', 'Swords Dance']),
 ('Lunatone', 70, 'Hard Stone', 'Levitate', ['Psychic', 'Power Gem', 'Moonblast', 'Calm Mind']),
 ('Trevenant', 68, None, 'Natural Cure', ['Wood Hammer', 'Shadow Claw', 'Earthquake', 'Will O Wisp']),
 ('Mr-Mime', 69, None, 'Soundproof', ['Psychic', 'Dazzling Gleam', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_ALEXA'] = 7
T['TRAINER_ALEXA'] = ('Alexa (Cooltrainer), Route128', "", [
 ('Vileplume', 63, 'Miracle Seed', 'Chlorophyll', ['Sludge Wave', 'Energy Ball', 'Moonblast', 'Toxic']),
 ('Azumarill', 64, 'Sitrus Berry', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Ludicolo', 62, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Wigglytuff', 63, None, 'Cute Charm', ['Hyper Voice', 'Alluring Voice', 'Fire Blast', 'Calm Mind'])])
SEG['TRAINER_CARLEE'] = 7
T['TRAINER_CARLEE'] = ('Carlee (Swimmer F), Route128', "", [
 ('Seaking', 64, 'Mystic Water', 'Swift Swim', ['Aqua Tail', 'Double Edge', 'Megahorn', 'Swords Dance']),
 ('Drednaw', 62, None, 'Strong Jaw', ['Body Slam', 'Liquidation', 'Double Edge', 'Swords Dance']),
 ('Clawitzer', 63, 'Sitrus Berry', 'Mega Launcher', ['Surf', 'Sludge Wave', 'Ice Beam', 'Toxic']),
 ('Kabutops', 63, None, 'Swift Swim', ['Liquidation', 'Double Edge', 'Stone Edge', 'Swords Dance'])])
SEG['TRAINER_HARRISON'] = 7
T['TRAINER_HARRISON'] = ('Harrison (Swimmer M), Route128', "", [
 ('Tentacruel', 64, 'Sitrus Berry', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Revavroom', 62, None, 'Overcoat', ['Spin Out', 'Gunk Shot', 'Double Edge', 'Iron Defense']),
 ('Toxicroak', 63, 'Sitrus Berry', 'Anticipation', ['Close Combat', 'Gunk Shot', 'Earthquake', 'Swords Dance']),
 ('Nidoqueen', 63, None, 'Poison Point', ['Earthquake', 'Superpower', 'Double Edge', 'Toxic'])])
SEG['TRAINER_ISAIAH_1'] = 7
T['TRAINER_ISAIAH_1'] = ('Isaiah (Triathlete), Route128', "", [
 ('Starmie', 64, 'Sitrus Berry', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Pelipper', 62, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Slowbro', 63, 'Mystic Water', 'Oblivious', ['Surf', 'Psychic', 'Fire Blast', 'Calm Mind']),
 ('Drednaw', 63, None, 'Strong Jaw', ['Body Slam', 'Liquidation', 'Double Edge', 'Swords Dance'])])
SEG['TRAINER_KATELYN_1'] = 7
T['TRAINER_KATELYN_1'] = ('Katelyn (Triathlete), Route128', "", [
 ('Starmie', 64, 'Sitrus Berry', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Golduck', 62, None, 'Damp', ['Surf', 'Ice Beam', 'Psychic', 'Calm Mind']),
 ('Omastar', 63, 'Sitrus Berry', 'Swift Swim', ['Surf', 'Ancient Power', 'Earth Power', 'Iron Defense']),
 ('Azumarill', 63, None, 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic'])])
SEG['TRAINER_WAYNE'] = 7
T['TRAINER_WAYNE'] = ('Wayne (Fisherman), Route128', "", [
 ('Tentacruel', 63, 'Sitrus Berry', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Tentacruel', 63, None, 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Wailord', 64, 'Sitrus Berry', 'Water Veil', ['Water Spout', 'Double Edge', 'Earthquake', 'Toxic']),
 ('Crobat', 62, None, 'Inner Focus', ['Brave Bird', 'Double Edge', 'Cross Poison', 'Toxic'])])
SEG['TRAINER_ALLISON'] = 7
T['TRAINER_ALLISON'] = ('Allison (Triathlete), Route129', "", [
 ('Pelipper', 63, 'Sitrus Berry', 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Starmie', 64, 'Mystic Water', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Walrein', 62, None, 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic']),
 ('Dodrio', 63, None, 'Run Away', ['Brave Bird', 'Double Edge', 'Lunge', 'Swords Dance'])])
SEG['TRAINER_CHASE'] = 7
T['TRAINER_CHASE'] = ('Chase (Triathlete), Route129', "", [
 ('Pelipper', 63, 'Mystic Water', 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Starmie', 64, 'Mystic Water', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Talonflame', 62, None, 'Flame Body', ['Flare Blitz', 'Brave Bird', 'Double Edge', 'Swords Dance']),
 ('Salamence', 63, None, 'Intimidate', ['Outrage', 'Double Edge', 'Earthquake', 'Dragon Dance'])])
SEG['TRAINER_CLARENCE'] = 7
T['TRAINER_CLARENCE'] = ('Clarence (Swimmer M), Route129', "", [
 ('Sharpedo', 64, 'Mystic Water', 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic']),
 ('Walrein', 62, None, 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic']),
 ('Mightyena', 63, 'Black Glasses', 'Intimidate', ['Foul Play', 'Double Edge', 'Psychic Fangs', 'Toxic']),
 ('Houndoom', 63, None, 'Early Bird', ['Fire Blast', 'Dark Pulse', 'Hyper Voice', 'Nasty Plot'])])
SEG['TRAINER_REED'] = 7
T['TRAINER_REED'] = ('Reed (Swimmer M), Route129', "", [
 ('Walrein', 63, 'Never-Melt Ice', 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic']),
 ('Sharpedo', 64, 'Mystic Water', 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic']),
 ('Beartic', 62, None, 'Slush Rush', ['Icicle Crash', 'Superpower', 'Double Edge', 'Swords Dance']),
 ('Pelipper', 63, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic'])])
SEG['TRAINER_TISHA'] = 7
T['TRAINER_TISHA'] = ('Tisha (Swimmer F), Route129', "", [
 ('Lanturn', 64, 'Mystic Water', 'Volt Absorb', ['Surf', 'Thunderbolt', 'Ice Beam', 'Thunder Wave']),
 ('Pelipper', 62, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Golisopod', 63, 'Silver Powder', 'Emergency Exit', ['Liquidation', 'Close Combat', 'Leech Life', 'Swords Dance']),
 ('Manectric', 63, None, 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave'])])
SEG['TRAINER_KATIE'] = 7
T['TRAINER_KATIE'] = ('Katie (Swimmer F), Route130', "", [
 ('Seaking', 63, 'Sitrus Berry', 'Swift Swim', ['Aqua Tail', 'Double Edge', 'Megahorn', 'Swords Dance']),
 ('Walrein', 64, 'Never-Melt Ice', 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic']),
 ('Wobbuffet', 62, None, 'Telepathy', ['Encore', 'Destiny Bond', 'Safeguard', 'Mirror Coat']),
 ('Hatterene', 63, None, 'Healer', ['Psychic', 'Dazzling Gleam', 'Dark Pulse', 'Calm Mind'])])
SEG['TRAINER_RODNEY'] = 7
T['TRAINER_RODNEY'] = ('Rodney (Swimmer M), Route130', "", [
 ('Gyarados', 64, 'Sitrus Berry', 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Wobbuffet', 62, None, 'Telepathy', ['Encore', 'Destiny Bond', 'Safeguard', 'Mirror Coat']),
 ('Indeedee-M', 63, 'Twisted Spoon', 'Inner Focus', ['Psychic', 'Hyper Voice', 'Energy Ball', 'Calm Mind']),
 ('Chimecho', 63, None, 'Levitate', ['Psychic', 'Uproar', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_SANTIAGO'] = 7
T['TRAINER_SANTIAGO'] = ('Santiago (Swimmer M), Route130', "", [
 ('Tentacruel', 63, 'Sitrus Berry', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Wailord', 64, 'Mystic Water', 'Water Veil', ['Water Spout', 'Double Edge', 'Earthquake', 'Toxic']),
 ('Wobbuffet', 62, None, 'Telepathy', ['Encore', 'Destiny Bond', 'Safeguard', 'Mirror Coat']),
 ('Wobbuffet', 63, None, 'Telepathy', ['Encore', 'Destiny Bond', 'Safeguard', 'Mirror Coat'])])
SEG['TRAINER_HERMAN'] = 7
T['TRAINER_HERMAN'] = ('Herman (Swimmer M), Route131', "", [
 ('Pelipper', 63, 'Mystic Water', 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Tentacruel', 64, 'Sitrus Berry', 'Clear Body', ['Sludge Wave', 'Surf', 'Ice Beam', 'Toxic']),
 ('Honchkrow', 62, None, 'Insomnia', ['Brave Bird', 'Foul Play', 'Double Edge', 'Thunder Wave']),
 ('Ludicolo', 63, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic'])])
SEG['TRAINER_KARA'] = 7
T['TRAINER_KARA'] = ('Kara (Swimmer F), Route131', "", [
 ('Seaking', 64, 'Mystic Water', 'Swift Swim', ['Aqua Tail', 'Double Edge', 'Megahorn', 'Swords Dance']),
 ('Ludicolo', 62, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Ludicolo', 63, 'Mystic Water', 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Walrein', 63, None, 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic'])])
SEG['TRAINER_KEVIN'] = 7
T['TRAINER_KEVIN'] = ('Kevin (Swimmer M), Route131', "", [
 ('Walrein', 64, 'Never-Melt Ice', 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic']),
 ('Carracosta', 62, None, 'Solid Rock', ['Liquidation', 'Stone Edge', 'Superpower', 'Shell Smash']),
 ('Pelipper', 63, 'Mystic Water', 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Beartic', 63, None, 'Slush Rush', ['Icicle Crash', 'Superpower', 'Double Edge', 'Swords Dance'])])
SEG['TRAINER_RELI_AND_IAN'] = 7
T['TRAINER_RELI_AND_IAN'] = ('Reli & Ian (Sis And Bro), Route131', "", [
 ('Azumarill', 64, 'Mystic Water', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Pelipper', 63, 'Mystic Water', 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Dodrio', 62, None, 'Run Away', ['Brave Bird', 'Double Edge', 'Lunge', 'Swords Dance']),
 ('Xatu', 63, None, 'Synchronize', ['Psychic', 'Air Slash', 'Heat Wave', 'Calm Mind'])])
SEG['TRAINER_RICHARD'] = 7
T['TRAINER_RICHARD'] = ('Richard (Swimmer M), Route131', "", [
 ('Pelipper', 64, 'Mystic Water', 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Kilowattrel', 62, None, 'Wind Power', ['Thunderbolt', 'Brave Bird', 'Uproar', 'Thunder Wave']),
 ('Drifblim', 63, 'Spell Tag', 'Aftermath', ['Shadow Ball', 'Air Slash', 'Psychic', 'Calm Mind']),
 ('Unfezant', 63, None, 'Big Pecks', ['Brave Bird', 'Facade', 'Night Slash', 'Toxic'])])
SEG['TRAINER_SUSIE'] = 7
T['TRAINER_SUSIE'] = ('Susie (Swimmer F), Route131', "", [
 ('Luvdisc', 64, 'Sitrus Berry', 'Swift Swim', ['Surf', 'Ice Beam', 'Tera Blast', 'Toxic']),
 ('Carracosta', 62, None, 'Solid Rock', ['Liquidation', 'Stone Edge', 'Superpower', 'Shell Smash']),
 ('Pelipper', 63, 'Sitrus Berry', 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Golduck', 63, None, 'Damp', ['Surf', 'Ice Beam', 'Psychic', 'Calm Mind'])])
SEG['TRAINER_TALIA'] = 7
T['TRAINER_TALIA'] = ('Talia (Triathlete), Route131', "", [
 ('Starmie', 64, 'Mystic Water', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Clawitzer', 62, None, 'Mega Launcher', ['Surf', 'Sludge Wave', 'Ice Beam', 'Toxic']),
 ('Gastrodon-East', 63, 'Mystic Water', 'Sticky Hold', ['Earth Power', 'Water Pulse', 'Ancient Power', 'Recover']),
 ('Omastar', 63, None, 'Swift Swim', ['Surf', 'Ancient Power', 'Earth Power', 'Iron Defense'])])
SEG['TRAINER_DANA'] = 7
T['TRAINER_DANA'] = ('Dana (Swimmer F), Route132', "", [
 ('Azumarill', 64, 'Sitrus Berry', 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic']),
 ('Ludicolo', 62, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Klefki', 63, 'Metal Coat', 'Prankster', ['Play Rough', 'Foul Play', 'Flash Cannon', 'Iron Defense']),
 ('Mr-Mime', 63, None, 'Soundproof', ['Psychic', 'Dazzling Gleam', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_DARCY'] = 7
T['TRAINER_DARCY'] = ('Darcy (Cooltrainer), Route132', "", [
 ('Pelipper', 63, 'Sitrus Berry', 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Camerupt', 64, 'Sitrus Berry', 'Magma Armor', ['Eruption', 'Earth Power', 'Flash Cannon', 'Will O Wisp']),
 ('Squawkabilly-Green', 62, None, 'Intimidate', ['Brave Bird', 'Facade', 'Roost', 'Aerial Ace']),
 ('Pelipper', 63, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic'])])
SEG['TRAINER_GILBERT'] = 7
T['TRAINER_GILBERT'] = ('Gilbert (Swimmer M), Route132', "", [
 ('Sharpedo', 64, 'Mystic Water', 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic']),
 ('Kingambit', 62, None, 'Defiant', ['Foul Play', 'Iron Head', 'Poison Jab', 'Swords Dance']),
 ('Clawitzer', 63, 'Mystic Water', 'Mega Launcher', ['Surf', 'Sludge Wave', 'Ice Beam', 'Toxic']),
 ('Carracosta', 63, None, 'Solid Rock', ['Liquidation', 'Stone Edge', 'Superpower', 'Shell Smash'])])
SEG['TRAINER_JONATHAN'] = 7
T['TRAINER_JONATHAN'] = ('Jonathan (Cooltrainer), Route132', "", [
 ('Kecleon', 63, 'Silk Scarf', 'Color Change', ['Double Edge', 'Foul Play', 'Aqua Tail', 'Thunder Wave']),
 ('Exploud', 64, 'Silk Scarf', 'Soundproof', ['Double Edge', 'Outrage', 'Earthquake', 'Toxic']),
 ('Sawsbuck-Spring', 62, None, 'Chlorophyll', ['Double Edge', 'Horn Leech', 'Megahorn', 'Leech Seed']),
 ('Bibarel', 63, None, 'Simple', ['Double Edge', 'Liquidation', 'Superpower', 'Swords Dance'])])
SEG['TRAINER_KIYO'] = 7
T['TRAINER_KIYO'] = ('Kiyo (Black Belt), Route132', "", [
 ('Hariyama', 64, 'Sitrus Berry', 'Thick Fat', ['Close Combat', 'Headlong Rush', 'Double Edge', 'Bulk Up']),
 ('Bewear', 62, None, 'Fluffy', ['Double Edge', 'Superpower', 'Earthquake', 'Swords Dance']),
 ('Pawmot', 63, 'Sitrus Berry', 'Volt Absorb', ['Close Combat', 'Wild Charge', 'Double Edge', 'Bulk Up']),
 ('Kommo-O', 63, None, 'Bulletproof', ['Outrage', 'Close Combat', 'Double Edge', 'Swords Dance'])])
SEG['TRAINER_MAKAYLA'] = 7
T['TRAINER_MAKAYLA'] = ('Makayla (Expert), Route132', "", [
 ('Roserade', 63, 'Miracle Seed', 'Natural Cure', ['Energy Ball', 'Sludge Bomb', 'Uproar', 'Toxic']),
 ('Medicham', 64, 'Sitrus Berry', 'Telepathy', ['Close Combat', 'Double Edge', 'Zen Headbutt', 'Bulk Up']),
 ('Scovillain', 62, None, 'Chlorophyll', ['Seed Bomb', 'Temper Flare', 'Crunch', 'Will O Wisp']),
 ('Lunatone', 63, None, 'Levitate', ['Psychic', 'Power Gem', 'Moonblast', 'Calm Mind'])])
SEG['TRAINER_PAXTON'] = 7
T['TRAINER_PAXTON'] = ('Paxton (Expert), Route132', "", [
 ('Swellow', 63, 'Silk Scarf', 'Guts', ['Brave Bird', 'Double Edge', 'Steel Wing', 'Toxic']),
 ('Breloom', 64, 'Sitrus Berry', 'Effect Spore', ['Close Combat', 'Seed Bomb', 'Double Edge', 'Swords Dance']),
 ('Smeargle', 62, None, 'Own Tempo', []),
 ('Conkeldurr', 63, None, 'Guts', ['Superpower', 'Double Edge', 'Earthquake', 'Bulk Up'])])
SEG['TRAINER_RONALD'] = 7
T['TRAINER_RONALD'] = ('Ronald (Fisherman), Route132', "", [
 ('Gyarados', 62, None, 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Gyarados', 62, None, 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Gyarados', 62, None, 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Gyarados', 63, 'Mystic Water', 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Gyarados', 63, 'Sitrus Berry', 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Gyarados', 64, 'Mystic Water', 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance'])])
SEG['TRAINER_BECK'] = 7
T['TRAINER_BECK'] = ('Beck (Bird Keeper), Route133', "", [
 ('Tropius', 64, 'Sitrus Berry', 'Chlorophyll', ['Energy Ball', 'Air Slash', 'Dragon Pulse', 'Calm Mind']),
 ('Maractus', 62, None, 'Water Absorb', ['Energy Ball', 'Hyper Voice', 'Poison Jab', 'Toxic']),
 ('Talonflame', 63, 'Charcoal', 'Flame Body', ['Flare Blitz', 'Brave Bird', 'Double Edge', 'Swords Dance']),
 ('Talonflame', 63, None, 'Flame Body', ['Flare Blitz', 'Brave Bird', 'Double Edge', 'Swords Dance'])])
SEG['TRAINER_CONOR'] = 7
T['TRAINER_CONOR'] = ('Conor (Expert), Route133', "", [
 ('Lanturn', 63, 'Mystic Water', 'Volt Absorb', ['Surf', 'Thunderbolt', 'Ice Beam', 'Thunder Wave']),
 ('Hariyama', 64, 'Black Belt', 'Thick Fat', ['Close Combat', 'Headlong Rush', 'Double Edge', 'Bulk Up']),
 ('Plusle', 62, None, 'Plus', ['Thunderbolt', 'Uproar', 'Alluring Voice', 'Nasty Plot']),
 ('Luxray', 63, None, 'Rivalry', ['Wild Charge', 'Double Edge', 'Superpower', 'Thunder Wave'])])
SEG['TRAINER_DEBRA'] = 7
T['TRAINER_DEBRA'] = ('Debra (Swimmer F), Route133', "", [
 ('Seaking', 64, 'Mystic Water', 'Swift Swim', ['Aqua Tail', 'Double Edge', 'Megahorn', 'Swords Dance']),
 ('Walrein', 62, None, 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic']),
 ('Pelipper', 63, 'Mystic Water', 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Azumarill', 63, None, 'Thick Fat', ['Surf', 'Alluring Voice', 'Hyper Voice', 'Toxic'])])
SEG['TRAINER_FRANKLIN'] = 7
T['TRAINER_FRANKLIN'] = ('Franklin (Swimmer M), Route133', "", [
 ('Walrein', 64, 'Sitrus Berry', 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic']),
 ('Walrein', 62, None, 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic']),
 ('Primarina', 63, 'Sitrus Berry', 'Torrent', ['Moonblast', 'Sparkling Aria', 'Hyper Voice', 'Calm Mind']),
 ('Pelipper', 63, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic'])])
SEG['TRAINER_LINDA'] = 7
T['TRAINER_LINDA'] = ('Linda (Swimmer F), Route133', "", [
 ('Kingdra', 63, 'Mystic Water', 'Swift Swim', ['Outrage', 'Wave Crash', 'Double Edge', 'Dragon Dance']),
 ('Kingdra', 64, 'Sitrus Berry', 'Swift Swim', ['Outrage', 'Wave Crash', 'Double Edge', 'Dragon Dance']),
 ('Ludicolo', 62, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Carracosta', 63, None, 'Solid Rock', ['Liquidation', 'Stone Edge', 'Superpower', 'Shell Smash'])])
SEG['TRAINER_MOLLIE'] = 7
T['TRAINER_MOLLIE'] = ('Mollie (Expert), Route133', "", [
 ('Whiscash', 63, 'Mystic Water', 'Oblivious', ['Earthquake', 'Liquidation', 'Double Edge', 'Dragon Dance']),
 ('Medicham', 64, 'Sitrus Berry', 'Telepathy', ['Close Combat', 'Double Edge', 'Zen Headbutt', 'Bulk Up']),
 ('Kabutops', 62, None, 'Swift Swim', ['Liquidation', 'Double Edge', 'Stone Edge', 'Swords Dance']),
 ('Farigiraf', 63, None, 'Cud Chew', ['Psychic', 'Hyper Voice', 'Energy Ball', 'Calm Mind'])])
SEG['TRAINER_WARREN'] = 7
T['TRAINER_WARREN'] = ('Warren (Cooltrainer), Route133', "", [
 ('Golem', 63, 'Hard Stone', 'Rock Head', ['Earthquake', 'Double Edge', 'Stone Edge', 'Iron Defense']),
 ('Ludicolo', 64, 'Sitrus Berry', 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic']),
 ('Golurk', 62, None, 'Iron Fist', ['Earthquake', 'Close Combat', 'Double Edge', 'Iron Defense']),
 ('Sunflora', 63, None, 'Chlorophyll', ['Energy Ball', 'Earth Power', 'Sludge Bomb', 'Toxic'])])
SEG['TRAINER_AARON'] = 7
T['TRAINER_AARON'] = ('Aaron (Dragon Tamer), Route134', "", [
 ('Salamence', 64, 'Sitrus Berry', 'Intimidate', ['Outrage', 'Double Edge', 'Earthquake', 'Dragon Dance']),
 ('Haxorus', 62, None, 'Rivalry', ['Outrage', 'Close Combat', 'Double Edge', 'Swords Dance']),
 ('Drampa', 63, 'Sitrus Berry', 'Berserk', ['Hyper Voice', 'Dragon Pulse', 'Fire Blast', 'Calm Mind']),
 ('Dragapult', 63, None, 'Clear Body', ['Dragon Darts', 'Phantom Force', 'U-turn', 'Dragon Dance'])])
SEG['TRAINER_ALEX'] = 7
T['TRAINER_ALEX'] = ('Alex (Bird Keeper), Route134', "", [
 ('Xatu', 63, 'Twisted Spoon', 'Synchronize', ['Psychic', 'Air Slash', 'Heat Wave', 'Calm Mind']),
 ('Swellow', 64, 'Silk Scarf', 'Guts', ['Brave Bird', 'Double Edge', 'Steel Wing', 'Toxic']),
 ('Heliolisk', 62, None, 'Dry Skin', ['Thunderbolt', 'Hyper Voice', 'Surf', 'Thunder Wave']),
 ('Beheeyem', 63, None, 'Telepathy', ['Psychic', 'Energy Ball', 'Thunderbolt', 'Calm Mind'])])
SEG['TRAINER_HITOSHI'] = 7
T['TRAINER_HITOSHI'] = ('Hitoshi (Black Belt), Route134', "", [
 ('Machamp', 63, 'Sitrus Berry', 'Guts', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up']),
 ('Machamp', 64, 'Sitrus Berry', 'Guts', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up']),
 ('Toxicroak', 62, None, 'Anticipation', ['Close Combat', 'Gunk Shot', 'Earthquake', 'Swords Dance']),
 ('Hariyama', 63, None, 'Thick Fat', ['Close Combat', 'Headlong Rush', 'Double Edge', 'Bulk Up'])])
SEG['TRAINER_HUDSON'] = 7
T['TRAINER_HUDSON'] = ('Hudson (Sailor), Route134', "", [
 ('Wailord', 64, 'Sitrus Berry', 'Water Veil', ['Water Spout', 'Double Edge', 'Earthquake', 'Toxic']),
 ('Carracosta', 62, None, 'Solid Rock', ['Liquidation', 'Stone Edge', 'Superpower', 'Shell Smash']),
 ('Clawitzer', 63, 'Mystic Water', 'Mega Launcher', ['Surf', 'Sludge Wave', 'Ice Beam', 'Toxic']),
 ('Ludicolo', 63, None, 'Swift Swim', ['Energy Ball', 'Surf', 'Hyper Voice', 'Toxic'])])
SEG['TRAINER_JACK'] = 7
T['TRAINER_JACK'] = ('Jack (Swimmer M), Route134', "", [
 ('Gyarados', 64, 'Mystic Water', 'Intimidate', ['Aqua Tail', 'Double Edge', 'Outrage', 'Dragon Dance']),
 ('Pelipper', 62, None, 'Keen Eye', ['Surf', 'Brave Bird', 'Ice Beam', 'Toxic']),
 ('Corviknight', 63, 'Sharp Beak', 'Pressure', ['Brave Bird', 'Double Edge', 'Iron Head', 'Bulk Up']),
 ('Toucannon', 63, None, 'Keen Eye', ['Brave Bird', 'Boomburst', 'Gunk Shot', 'Swords Dance'])])
SEG['TRAINER_KELVIN'] = 7
T['TRAINER_KELVIN'] = ('Kelvin (Sailor), Route134', "", [
 ('Machamp', 63, 'Black Belt', 'Guts', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up']),
 ('Walrein', 64, 'Never-Melt Ice', 'Thick Fat', ['Surf', 'Ice Beam', 'Double Edge', 'Toxic']),
 ('Dragonite', 62, None, 'Inner Focus', ['Outrage', 'Waterfall', 'Extreme Speed', 'Dragon Dance']),
 ('Avalugg', 63, None, 'Own Tempo', ['Icicle Crash', 'Double Edge', 'Superpower', 'Iron Defense'])])
SEG['TRAINER_LAUREL'] = 7
T['TRAINER_LAUREL'] = ('Laurel (Swimmer F), Route134', "", [
 ('Luvdisc', 63, 'Mystic Water', 'Swift Swim', ['Surf', 'Ice Beam', 'Tera Blast', 'Toxic']),
 ('Luvdisc', 64, 'Sitrus Berry', 'Swift Swim', ['Surf', 'Ice Beam', 'Tera Blast', 'Toxic']),
 ('Clawitzer', 62, None, 'Mega Launcher', ['Surf', 'Sludge Wave', 'Ice Beam', 'Toxic']),
 ('Feraligatr', 63, None, 'Torrent', ['Liquidation', 'Aqua Tail', 'Double Edge', 'Swords Dance'])])
SEG['TRAINER_MARLEY'] = 7
T['TRAINER_MARLEY'] = ('Marley (Cooltrainer), Route134', "", [
 ('Manectric', 64, 'Magnet', 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Electrode', 62, None, 'Soundproof', ['Thunderbolt', 'Tera Blast', 'Signal Beam', 'Thunder Wave']),
 ('Kilowattrel', 63, 'Magnet', 'Wind Power', ['Thunderbolt', 'Brave Bird', 'Uproar', 'Thunder Wave']),
 ('Zebstrika', 63, None, 'Lightning Rod', ['Wild Charge', 'Double Edge', 'High Horsepower', 'Thunder Wave'])])
SEG['TRAINER_REYNA'] = 7
T['TRAINER_REYNA'] = ('Reyna (Battle Girl), Route134', "", [
 ('Medicham', 63, 'Black Belt', 'Telepathy', ['Close Combat', 'Double Edge', 'Zen Headbutt', 'Bulk Up']),
 ('Hariyama', 64, 'Black Belt', 'Thick Fat', ['Close Combat', 'Headlong Rush', 'Double Edge', 'Bulk Up']),
 ('Metagross', 62, None, 'Clear Body', ['Hard Press', 'Psychic Fangs', 'Double Edge', 'Iron Defense']),
 ('Beheeyem', 63, None, 'Telepathy', ['Psychic', 'Energy Ball', 'Thunderbolt', 'Calm Mind'])])
# ---------- Segment 9 (Elite Four, cap 95) ----------
SEG['TRAINER_JOHN_AND_JAY_1'] = 9
T['TRAINER_JOHN_AND_JAY_1'] = ('John & Jay (Old Couple), MeteorFalls_1F_2R', "", [
 ('Medicham', 78, 'Black Belt', 'Telepathy', ['Close Combat', 'Double Edge', 'Zen Headbutt', 'Bulk Up']),
 ('Hariyama', 79, 'Black Belt', 'Thick Fat', ['Close Combat', 'Headlong Rush', 'Double Edge', 'Bulk Up']),
 ('Hawlucha', 77, None, 'Limber', ['Brave Bird', 'Close Combat', 'Body Slam', 'Swords Dance']),
 ('Passimian', 78, None, 'Receiver', ['Close Combat', 'Double Edge', 'Earthquake', 'Bulk Up'])])
SEG['TRAINER_NICOLAS_1'] = 9
T['TRAINER_NICOLAS_1'] = ('Nicolas (Dragon Tamer), MeteorFalls_1F_2R', "", [
 ('Kingdra', 82, 'Mystic Water', 'Sniper', ['Surf', 'Dragon Pulse', 'Ice Beam', 'Focus Energy']),
 ('Flygon', 82, 'Soft Sand', 'Levitate', ['Earthquake', 'Dragon Claw', 'Rock Slide', 'Dragon Dance']),
 ('Altaria', 83, 'Sitrus Berry', 'Natural Cure', ['Moonblast', 'Dragon Pulse', 'Flamethrower', 'Roost']),
 ('Haxorus', 83, 'Hard Stone', 'Mold Breaker', ['Dragon Claw', 'Earthquake', 'Rock Slide', 'Dragon Dance']),
 ('Salamence', 84, 'Dragon Fang', 'Intimidate', ['Dragon Claw', 'Earthquake', 'Aerial Ace', 'Dragon Dance'])])
SEG['TRAINER_KEIRA'] = 9
T['TRAINER_KEIRA'] = ('Keira (Cooltrainer), Route110_TrickHousePuzzle8', "", [
 ('Aggron', 87, 'Metal Coat', 'Sturdy', ['Head Smash', 'Iron Head', 'Double Edge', 'Iron Defense']),
 ('Manectric', 88, 'Sitrus Berry', 'Static', ['Thunderbolt', 'Flamethrower', 'Hyper Voice', 'Thunder Wave']),
 ('Orthworm', 86, None, 'Earth Eater', ['Iron Head', 'Double Edge', 'Earthquake', 'Iron Defense']),
 ('Kabutops', 87, None, 'Swift Swim', ['Liquidation', 'Stone Edge', 'Double Edge', 'Swords Dance'])])
SEG['TRAINER_LEROY'] = 9
T['TRAINER_LEROY'] = ('Leroy (Cooltrainer), Route110_TrickHousePuzzle8', "", [
 ('Mawile', 89, 'Sitrus Berry', 'Hyper Cutter', ['Play Rough', 'Iron Head', 'Double Edge', 'Swords Dance']),
 ('Starmie', 90, 'Mystic Water', 'Illuminate', ['Psychic', 'Surf', 'Ice Beam', 'Thunder Wave']),
 ('Wobbuffet', 88, None, 'Telepathy', ['Encore', 'Destiny Bond', 'Safeguard', 'Mirror Coat']),
 ('Dedenne', 89, None, 'Cheek Pouch', ['Thunderbolt', 'Dazzling Gleam', 'Tera Blast', 'Thunder Wave'])])
SEG['TRAINER_VINCENT'] = 9
T['TRAINER_VINCENT'] = ('Vincent (Cooltrainer), Route110_TrickHousePuzzle8', "", [
 ('Sableye', 86, 'Black Glasses', 'Keen Eye', ['Foul Play', 'Double Edge', 'Shadow Claw', 'Bulk Up']),
 ('Medicham', 86, None, 'Telepathy', ['Close Combat', 'Double Edge', 'Zen Headbutt', 'Bulk Up']),
 ('Sharpedo', 87, 'Sitrus Berry', 'Rough Skin', ['Liquidation', 'Crunch', 'Close Combat', 'Toxic']),
 ('Hariyama', 85, None, 'Thick Fat', ['Close Combat', 'Headlong Rush', 'Double Edge', 'Bulk Up'])])
