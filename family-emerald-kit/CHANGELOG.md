# Pokemon Family Emerald - changelog

Versions follow MAJOR.MINOR.PATCH (written as v1.0, v1.0.1, v1.1 ...).
- PATCH (v1.0.1): bug fixes and small text or balance tweaks. Old saves keep working.
- MINOR (v1.1): new content or bigger balance passes.
- MAJOR (v2.0): changes that can break old saves.

The current version lives in `VERSION`. To release: add a section here, bump `VERSION`,
rebuild the scripts zip, and run `push-updated-build.sh` (it tags the commit `v<VERSION>` and
names the ROM `pokemon-family-emerald-v<VERSION>.gba`).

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
