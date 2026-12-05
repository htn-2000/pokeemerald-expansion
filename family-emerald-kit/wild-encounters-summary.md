# Wild encounter tables (draft)

Draft only. Nothing is in your game until you run `emerald-setup/wild-encounters.py`.

**Rules used**

- No pool has more than 14 Pokemon. (The game only has 12 grass slots, 5 Surf, 2/3/5 rod slots and 5 Rock Smash slots, so pools are 12 or fewer.)
- No area has more than 24 different species across grass, water, fishing and Rock Smash. (Grass alone tops out at 12, the game's slot count.)
- Every pool mixes generations 1-9.
- Every route after Brian (Gym 2) has a 2% Paradox Pokemon: the two 1% grass slots, and the last Surf slot (Surf odds changed to 60/30/5/3/2 to make a clean 2%). Routes 101-104, 115 and 116 get none because you walk them before Brian.
- Wild levels stay under each badge cap. Water levels follow when you get each tool: Old Rod in Oldale (start), Good Rod after Gym 2, Surf after Gym 5, Super Rod after Gym 6, Dive after Gym 7.
- New town grass (small patch, lower encounter rate) in 13 towns: all except Mauville, Littleroot (no Pokemon yet) and Pacifidlog (only water). Painted by town-grass.py.
- Every early fishing spot has its own Old Rod pair, so Nuzlocke players get a different fish at each one.
- Safari Zone: South = rare finds (Eevee, Chansey, Ditto, Hisuian forms, Dragonair, Porygon); Southwest = marsh + Hisuian/Galarian forms, dragon fishing (Dratini, Feebas, Lapras, Milotic); North = pseudo-legendary and fossil mountain; Northwest = mysterious forest (Absol, Zoroark, Mimikyu, Rotom, Spiritomb, Kleavor, Ursaluna) with rare fishing.

**Type focus of the first 12 areas**

| # | Area | Focus |
|---|---|---|
| 1 | Route 101 | Normal, Flying |
| 2 | Oldale Town | Fairy, Bug |
| 3 | Route 103 | Water, Dark |
| 4 | Route 102 | Grass, Poison |
| 5 | Petalburg City | Psychic, Dragon |
| 6 | Route 104 | Bug, Ground |
| 7 | Petalburg Woods | Ghost, Grass |
| 8 | Rustboro City | Rock, Electric |
| 9 | Route 116 | Fighting, Fire |
| 10 | Rusturf Tunnel | Ground, Steel |
| 11 | Dewford Town | Water, Ice |
| 12 | Granite Cave | Rock, Fighting, Dark |
- Kept out of the wild: Crocalor, Skeledirge, Snorlax and every legendary and mythical (legendaries come from the portals).
**1% starters**

| Where | Starter (level) |
|---|---|
| Route 101 | Sprigatito (4) |
| Route 103 | Totodile, Froakie (5-6) |
| Route 102 | Bulbasaur (5-6) |
| Petalburg City | Fennekin (8) |
| Petalburg Woods | Rowlet, Fuecoco (8-9) |
| Route 116 | Chimchar, Tepig (9-10) |
| Rusturf Tunnel | Turtwig (14-15) |
| Dewford Town | Squirtle, Piplup (14-15) |
| Granite Cave 1F / B1F / B2F / Salman's room | Chespin / Litten / Scorbunny / Charmander (15-18) |
| Route 115 | Popplio (17-18) |
| Fiery Path | Quilava (30-31) |
| Jagged Pass | Thwackey (32-33) |
| Mirage Tower | Bayleef (35-38) |
| Mt. Pyre exterior | Serperior (52-53) |
| Super Rod in Slateport / Lilycove / Mossdeep | Samurott / Inteleon / Quaquaval (55-56) |

Other special guests: Munchlax 1% on Route 115, Falinks 1% in Jagged Pass, Great Tusk 2% (Paradox) in Victory Road B1F.

**Paradox by route (weak early, strong late)**

| First reachable | Route: Paradox (method) |
|---|---|
| Gym 2 to Gym 3 (Gandhar) | Route 110: Scream Tail (grass + Surf); Route 117: Iron Treads (grass + Surf); Route 118: Brute Bonnet (grass + Surf) |
| Gym 3 to Gym 4 (Natalyn) | Route 112: Slither Wing (grass); Route 113: Iron Jugulis (grass); Route 114: Iron Thorns (grass + Surf) |
| Gym 4 to Gym 5 (Max) | Route 111: Sandy Shocks (grass + Surf) |
| Gym 5 to Gym 6 (Raiie) | Route 106: Scream Tail (Surf); Route 109: Iron Thorns (Surf); Route 105: Iron Bundle (Surf); Route 107: Iron Treads (Surf); Route 108: Iron Jugulis (Surf); Route 119: Iron Hands (grass + Surf); Route 120: Iron Moth (grass + Surf) |
| Gym 6 to Gym 7 (Myko & Tiff) | Route 121: Flutter Mane (grass + Surf); Route 122: Iron Moth (Surf); Route 123: Brute Bonnet (grass + Surf); Route 124: Iron Bundle (Surf); Route 125: Slither Wing (Surf); Route 126: Iron Hands (Surf); Route 127: Sandy Shocks (Surf) |
| Gym 7 to Gym 8 (Meggie) | Route 128: Walking Wake (Surf); Route 129: Iron Leaves (Surf); Route 130: Roaring Moon (grass + Surf); Route 131: Iron Valiant (Surf); Route 132: Gouging Fire (Surf); Route 133: Raging Bolt (Surf); Route 134: Iron Boulder (Surf) |
| Victory Road | Victory Road 1F: Iron Crown (grass); Victory Road B1F: Great Tusk (grass) |

Iron Crown is a bonus on Victory Road 1F (not a route). Drop it if you want routes only.

Each map is listed under the badge stretch when you can first reach its grass/cave. Its water rows use the later tool timing above.


## Before Gym 1 (Salman), cap 19

### Route 101  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Zigzagoon 20% (2-4), Starly 20% (2-4), Lechonk 10% (2-4), Pidgey 10% (3-4), Bidoof 10% (3-4), Fletchling 10% (3-4), Skwovet 5% (3-4), Spearow 5% (3-4), Yungoos 4% (3-4), Taillow 4% (3-4), Wooloo 1% (4), Sprigatito 1% (4) |

### Oldale Town  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Ledyba 20% (3-5), Cutiefly 20% (3-5), Snubbull 10% (3-5), Weedle 10% (4-5), Fidough 10% (4-5), Igglybuff 10% (4-5), Surskit 5% (4-5), Flabébé 5% (4-5), Blipbug 4% (4-5), Cleffa 4% (4-5), Togepi 1% (5), Wurmple 1% (5) |

### Route 103  (23 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Poochyena 20% (3-5), Wingull 20% (3-5), Zigzagoon Galar 10% (4-6), Nickit 10% (4-6), Surskit 10% (4-6), Purrloin 10% (4-6), Buizel 5% (5-6), Murkrow 5% (5-6), Marill 4% (5-6), Impidimp 4% (5-6), Totodile 1% (5-6), Froakie 1% (5-6) |
| Surf | Tentacruel 60% (42-44), Pelipper 30% (43-45), Wailmer 5% (44-46), Lumineon 3% (45-46), Mantine 2% (46) |
| Old Rod | Tentacool 70% (2-4), Finizen 30% (3-5) |
| Good Rod | Tentacool 60% (21-23), Carvanha 20% (22-24), Magikarp 20% (23-25) |
| Super Rod | Sharpedo 40% (51-53), Gyarados 40% (52-54), Tentacruel 15% (53-55), Lumineon 4% (54-56), Mantine 1% (55-56) |

### Route 102  (23 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Seedot 20% (3-5), Lotad 20% (3-5), Oddish 10% (4-6), Budew 10% (4-6), Nidoran♀ 10% (4-6), Nidoran♂ 10% (4-6), Smoliv 5% (5-6), Fomantis 5% (5-6), Shroodle 4% (5-6), Hoppip 4% (5-6), Ralts 1% (5-6), Bulbasaur 1% (5-6) |
| Surf | Quagsire 60% (42-44), Azumarill 30% (43-45), Floatzel 5% (44-46), Whiscash 3% (45-46), Araquanid 2% (46) |
| Old Rod | Poliwag 70% (2-4), Wooper 30% (3-5) |
| Good Rod | Barboach 80% (21-25), Magikarp 20% (22-24) |
| Super Rod | Gyarados 40% (51-53), Whiscash 40% (52-54), Azumarill 15% (53-55), Floatzel 4% (54-56), Dragonair 1% (55-56) |

### Petalburg City  (23 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Natu 20% (5-7), Spoink 20% (5-7), Munna 10% (6-8), Espurr 10% (6-8), Wynaut 10% (6-8), Hatenna 10% (6-8), Abra 5% (7-8), Flittle 5% (7-8), Axew 4% (7-8), Frigibax 4% (7-8), Fennekin 1% (7-8), Dratini 1% (7-8) |
| Surf | Azumarill 60% (42-44), Palpitoad 30% (43-45), Masquerain 5% (44-46), Poliwhirl 3% (45-46), Golduck 2% (46) |
| Old Rod | Goldeen 70% (2-4), Psyduck 30% (3-5) |
| Good Rod | Goldeen 80% (21-25), Magikarp 20% (22-24) |
| Super Rod | Seaking 40% (51-53), Gyarados 40% (52-54), Golduck 15% (53-55), Palpitoad 4% (54-56), Dragonair 1% (55-56) |

### Route 104  (23 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Wurmple 20% (4-6), Caterpie 20% (4-6), Sandile 10% (5-7), Sewaddle 10% (5-7), Diglett 10% (5-7), Tarountula 10% (6-8), Nincada 5% (6-8), Grubbin 5% (6-8), Skorupi 4% (6-8), Wooper Paldea 4% (7-8), Eevee 1% (7-8), Nymble 1% (7-8) |
| Surf | Pelipper 60% (42-44), Tentacruel 30% (43-45), Cramorant 5% (44-46), Bruxish 3% (45-46), Kingler 2% (46) |
| Old Rod | Krabby 70% (2-4), Horsea 30% (3-5) |
| Good Rod | Finizen 60% (21-23), Krabby 20% (22-24), Tentacool 20% (23-25) |
| Super Rod | Kingler 40% (51-53), Bruxish 40% (52-54), Cramorant 15% (53-55), Sharpedo 4% (54-56), Dondozo 1% (55-56) |

### Petalburg Woods  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Shroomish 20% (5-7), Phantump 20% (5-7), Gastly 10% (6-8), Slakoth 10% (6-8), Morelull 10% (6-8), Bounsweet 10% (7-9), Gossifleur 5% (7-9), Sinistea 5% (7-9), Pumpkaboo 4% (7-9), Bramblin 4% (8-9), Rowlet 1% (8-9), Fuecoco 1% (8-9) |

### Rustboro City  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Shinx 20% (8-10), Nosepass 20% (8-10), Rolycoly 10% (9-11), Joltik 10% (9-11), Dwebble 10% (9-11), Elekid 10% (10-12), Pichu 5% (10-12), Tadbulb 5% (10-12), Pawmi 4% (10-12), Togedemaru 4% (11-12), Tyrunt 1% (11-12), Archen 1% (11-12) |

### Route 116  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Mankey 20% (6-8), Vulpix 20% (6-8), Machop 10% (7-9), Litleo 10% (7-9), Tyrogue 10% (7-9), Salandit 10% (8-10), Pancham 5% (8-10), Litwick 5% (8-10), Meditite 4% (8-10), Scraggy 4% (9-10), Chimchar 1% (9-10), Tepig 1% (9-10) |


## Gym 1 to Gym 2 (Brian), cap 27

### Rusturf Tunnel  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Drilbur 20% (11-13), Aron 20% (11-13), Phanpy 10% (12-14), Mudbray 10% (12-14), Bronzor 10% (12-14), Cufant 10% (13-15), Klink 5% (13-15), Honedge 5% (13-15), Orthworm 4% (13-15), Tinkatink 4% (14-15), Carbink 1% (14-15), Turtwig 1% (14-15) |

### Dewford Town  (23 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Wingull 20% (11-13), Spheal 20% (11-13), Snorunt 10% (12-14), Ducklett 10% (12-14), Swinub 10% (12-14), Vanillite 10% (13-15), Snom 5% (13-15), Wooper 5% (13-15), Eiscue Ice 4% (13-15), Cramorant 4% (14-15), Squirtle 1% (14-15), Piplup 1% (14-15) |
| Surf | Tentacruel 60% (42-44), Pelipper 30% (43-45), Wailmer 5% (44-46), Lumineon 3% (45-46), Mantine 2% (46) |
| Old Rod | Spheal 70% (11-13), Shellder 30% (12-14) |
| Good Rod | Tentacool 60% (21-23), Carvanha 20% (22-24), Magikarp 20% (23-25) |
| Super Rod | Sharpedo 40% (51-53), Gyarados 40% (52-54), Tentacruel 15% (53-55), Lumineon 4% (54-56), Mantine 1% (55-56) |

### Route 106  (10 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (42-44), Wailmer 30% (43-45), Staryu 5% (44-46), Qwilfish 3% (45-46), **Scream Tail 2% (46) Paradox** |
| Old Rod | Remoraid 70% (11-13), Chinchou 30% (12-14) |
| Good Rod | Remoraid 60% (21-23), Qwilfish 20% (22-24), Horsea 20% (23-25) |
| Super Rod | Octillery 40% (51-53), Seadra 40% (52-54), Qwilfish 15% (53-55), Staryu 4% (54-56), Wailmer 1% (55-56) |

### Granite Cave 1F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Zubat 20% (12-14), Makuhita 20% (12-14), Geodude 10% (13-15), Timburr 10% (13-15), Rockruff 10% (13-15), Sableye 10% (14-16), Clobbopus 5% (14-16), Mienfoo 5% (14-16), Glimmet 4% (14-16), Noibat 4% (15-16), Gible 1% (15-16), Chespin 1% (15-16) |

### Granite Cave (Salman's room)  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Zubat 20% (15-17), Aron 20% (15-17), Mawile 10% (16-18), Sableye 10% (16-18), Baltoy 10% (16-18), Orthworm 10% (16-18), Roggenrola 5% (17-18), Onix 5% (17-18), Bronzor 4% (17-18), Noibat 4% (17-18), Cranidos 1% (17-18), Charmander 1% (17-18) |

### Granite Cave B1F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Zubat 20% (13-15), Makuhita 20% (13-15), Roggenrola 10% (14-16), Sableye 10% (14-16), Mawile 10% (14-16), Aron 10% (15-17), Pawniard 5% (15-17), Dunsparce 5% (15-17), Riolu 4% (15-17), Klefki 4% (16-17), Deino 1% (16-17), Litten 1% (16-17) |

### Granite Cave B2F  (17 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Zubat 20% (14-16), Onix 20% (14-16), Sableye 10% (15-17), Mawile 10% (15-17), Aron 10% (15-17), Silicobra 10% (16-18), Larvitar 5% (16-18), Sandile 5% (16-18), Nacli 4% (16-18), Tyrunt 4% (17-18), Axew 1% (17-18), Scorbunny 1% (17-18) |
| Rock Smash | Graveler 60% (26-29), Nosepass 30% (27-30), Boldore 5% (28-31), Binacle 4% (29-32), Naclstack 1% (30-32) |

### Route 115  (24 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Swablu 20% (14-16), Taillow 20% (14-16), Jigglypuff 10% (15-17), Wingull 10% (15-17), Pidove 10% (15-17), Squawkabilly 10% (16-18), Farfetch'd 5% (16-18), Ducklett 5% (16-18), Pikipek 4% (16-18), Hawlucha 4% (17-18), Popplio 1% (17-18), Munchlax 1% (17-18) |
| Surf | Pelipper 60% (42-44), Tentacruel 30% (43-45), Cramorant 5% (44-46), Bruxish 3% (45-46), Kingler 2% (46) |
| Old Rod | Tympole 70% (11-13), Skrelp 30% (12-14) |
| Good Rod | Finizen 60% (21-23), Krabby 20% (22-24), Tentacool 20% (23-25) |
| Super Rod | Kingler 40% (51-53), Bruxish 40% (52-54), Cramorant 15% (53-55), Sharpedo 4% (54-56), Dondozo 1% (55-56) |


## Gym 2 to Gym 3 (Gandhar), cap 35

### Route 109  (13 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (42-44), Pelipper 30% (43-45), Wailmer 5% (44-46), Lumineon 3% (45-46), **Iron Thorns 2% (46) Paradox** |
| Old Rod | Chewtle 70% (19-21), Arrokuda 30% (20-22) |
| Good Rod | Tentacool 60% (21-23), Carvanha 20% (22-24), Magikarp 20% (23-25) |
| Super Rod | Sharpedo 40% (51-53), Gyarados 40% (52-54), Tentacruel 15% (53-55), Lumineon 4% (54-56), Mantine 1% (55-56) |

### Slateport City  (23 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Wingull 20% (19-21), Sandygast 20% (19-21), Wiglett 10% (20-22), Binacle 10% (21-23), Shellos 10% (21-23), Inkay 10% (21-23), Skrelp 5% (21-23), Corsola 5% (22-24), Pyukumuku 4% (22-24), Mareanie 4% (23-24), Clobbopus 1% (23-24), Dhelmise 1% (23-24) |
| Surf | Pelipper 60% (42-44), Tentacruel 30% (43-45), Cramorant 5% (44-46), Bruxish 3% (45-46), Kingler 2% (46) |
| Old Rod | Mareanie 70% (19-21), Clauncher 30% (20-22) |
| Good Rod | Finizen 60% (21-23), Krabby 20% (22-24), Tentacool 20% (23-25) |
| Super Rod | Kingler 40% (51-53), Bruxish 40% (52-54), Cramorant 15% (53-55), Sharpedo 4% (54-56), Samurott 1% (55-56) |

### Verdanturf Town  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Loudred 20% (20-22), Skitty 20% (20-22), Glameow 10% (21-23), Purrloin 10% (22-24), Buneary 10% (22-24), Audino 10% (22-24), Miltank 5% (22-24), Chatot 5% (23-25), Smeargle 4% (23-25), Tandemaus 4% (24-25), Dedenne 1% (24-25), Minccino 1% (24-25) |

### Route 110  (20 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Electrike 20% (19-21), Plusle 20% (19-21), Minun 10% (20-22), Gulpin 10% (20-22), Mareep 10% (21-23), Magnemite 10% (21-23), Blitzle 5% (21-23), Helioptile 5% (22-24), Togedemaru 4% (22-24), Tynamo 4% (23-24), **Scream Tail 2% (24) Paradox** |
| Surf | Tentacruel 60% (42-44), Wailmer 30% (43-45), Staryu 5% (44-46), Qwilfish 3% (45-46), **Scream Tail 2% (46) Paradox** |
| Old Rod | Magikarp 70% (19-21), Remoraid 30% (20-22) |
| Good Rod | Remoraid 60% (21-23), Qwilfish 20% (22-24), Horsea 20% (23-25) |
| Super Rod | Octillery 40% (51-53), Seadra 40% (52-54), Qwilfish 15% (53-55), Staryu 4% (54-56), Wailmer 1% (55-56) |

### Route 117  (19 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Volbeat 20% (20-22), Illumise 20% (20-22), Budew 10% (21-23), Nuzleaf 10% (21-23), Marill 10% (22-24), Deerling 10% (22-24), Flabébé 5% (22-24), Capsakid 5% (23-25), Applin 4% (23-25), Tangela 4% (24-25), **Iron Treads 2% (25) Paradox** |
| Surf | Quagsire 60% (42-44), Azumarill 30% (43-45), Floatzel 5% (44-46), Whiscash 3% (45-46), **Iron Treads 2% (46) Paradox** |
| Old Rod | Magikarp 70% (19-21), Barboach 30% (20-22) |
| Good Rod | Barboach 80% (21-25), Magikarp 20% (22-24) |
| Super Rod | Gyarados 40% (51-53), Whiscash 40% (52-54), Azumarill 15% (53-55), Floatzel 4% (54-56), Dragonair 1% (55-56) |

### Route 118  (21 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Linoone 20% (21-23), Wattrel 20% (21-23), Staravia 10% (22-24), Furret 10% (22-24), Fletchinder 10% (23-25), Eldegoss 10% (23-25), Crabrawler 5% (23-25), Kecleon 5% (24-26), Girafarig 4% (24-26), Rufflet 4% (25-26), **Brute Bonnet 2% (26) Paradox** |
| Surf | Tentacruel 60% (42-44), Pelipper 30% (43-45), Clawitzer 5% (44-46), Barraskewda 3% (45-46), **Brute Bonnet 2% (46) Paradox** |
| Old Rod | Magikarp 70% (19-21), Wishiwashi 30% (20-22) |
| Good Rod | Arrokuda 60% (21-23), Clauncher 20% (22-24), Wishiwashi 20% (23-25) |
| Super Rod | Barraskewda 40% (51-53), Clawitzer 40% (52-54), Gyarados 15% (53-55), Wishiwashi 4% (54-56), Relicanth 1% (55-56) |


## Gym 3 to Gym 4 (Natalyn), cap 39

### Fallarbor Town  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Spinda 20% (26-28), Clefairy 20% (26-28), Noctowl 10% (27-29), Skarmory 10% (28-30), Xatu 10% (28-30), Solrock 10% (28-30), Lunatone 5% (28-30), Elgyem 5% (29-31), Chingling 4% (29-31), Bronzor 4% (30-31), Baltoy 1% (30-31), Porygon 1% (30-31) |

### Lavaridge Town  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Numel 20% (28-30), Ponyta 20% (28-30), Growlithe 10% (29-31), Houndour 10% (30-32), Slugma 10% (30-32), Darumaka 10% (30-32), Torkoal 5% (30-32), Magby 5% (31-33), Charcadet 4% (31-33), Salandit 4% (32-33), Heatmor 1% (32-33), Fletchinder 1% (32-33) |

### Route 112  (11 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Numel 20% (26-28), Machop 20% (26-28), Houndour 10% (27-29), Litwick 10% (27-29), Sizzlipede 10% (28-30), Charcadet 10% (28-30), Salandit 5% (28-30), Torkoal 5% (29-31), Slugma 4% (29-31), Litleo 4% (30-31), **Slither Wing 2% (31) Paradox** |

### Fiery Path  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Numel 20% (26-28), Koffing 20% (26-28), Alolan Grimer 10% (27-29), Slugma 10% (28-30), Torkoal 10% (28-30), Carkol 10% (28-30), Heatmor 5% (28-30), Varoom 5% (29-31), Magby 4% (29-31), Turtonator 4% (30-31), Quilava 1% (30-31), Larvesta 1% (30-31) |

### Route 113  (11 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Spinda 20% (27-29), Slugma 20% (27-29), Skarmory 10% (28-30), Alolan Sandshrew 10% (28-30), Alolan Vulpix 10% (29-31), Snover 10% (29-31), Cubchoo 5% (29-31), Bergmite 5% (30-32), Snom 4% (30-32), Cetoddle 4% (31-32), **Iron Jugulis 2% (32) Paradox** |

### Route 114  (22 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Swablu 20% (27-29), Lombre 20% (27-29), Seviper 10% (28-30), Zangoose 10% (28-30), Croagunk 10% (29-31), Shiinotic 10% (29-31), Toedscool 5% (29-31), Goomy 5% (30-32), Dolliv 4% (30-32), Stunky 4% (31-32), **Iron Thorns 2% (32) Paradox** |
| Surf | Masquerain 63% (42-46), Azumarill 30% (43-45), Ludicolo 5% (44-46), **Iron Thorns 2% (46) Paradox** |
| Old Rod | Magikarp 70% (26-28), Goldeen 30% (27-29) |
| Good Rod | Goldeen 80% (28-32), Magikarp 20% (29-31) |
| Super Rod | Seaking 40% (51-53), Gyarados 41% (52-56), Ludicolo 15% (53-55), Araquanid 4% (54-56) |
| Rock Smash | Graveler 64% (26-32), Nosepass 31% (27-32), Dwebble 5% (28-31) |

### Meteor Falls 1F (entrance)  (22 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (26-28), Solrock 20% (26-28), Lunatone 10% (27-29), Noibat 10% (28-30), Clefairy 10% (28-30), Elgyem 10% (28-30), Bronzor 5% (28-30), Chingling 5% (29-31), Sigilyph 4% (29-31), Beldum 4% (30-31), Jangmo-o 1% (30-31), Bagon 1% (30-31) |
| Surf | Quagsire 60% (42-44), Seismitoad 30% (43-45), Floatzel 5% (44-46), Clodsire 3% (45-46), Araquanid 2% (46) |
| Old Rod | Magikarp 70% (26-28), Barboach 30% (27-29) |
| Good Rod | Barboach 80% (28-32), Magikarp 20% (29-31) |
| Super Rod | Gyarados 40% (51-53), Whiscash 40% (52-54), Seismitoad 15% (53-55), Floatzel 4% (54-56), Dragonair 1% (55-56) |

### Jagged Pass  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Numel 20% (28-30), Spoink 20% (28-30), Machoke 10% (29-31), Gligar 10% (30-32), Skiddo 10% (30-32), Cufant 10% (30-32), Hippopotas 5% (30-32), Rhyhorn 5% (31-33), Naclstack 4% (31-33), Stufful 4% (32-33), Falinks 1% (32-33), Thwackey 1% (32-33) |


## Gym 4 to Gym 5 (Max), cap 49

### Route 111 (desert grass; Rock Smash from Gym 3)  (20 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Sandslash 20% (32-34), Trapinch 20% (32-34), Cacnea 10% (33-35), Krokorok 10% (33-35), Silicobra 10% (34-36), Hippopotas 10% (34-36), Baltoy 5% (34-36), Maractus 5% (35-37), Sandygast 4% (35-37), Sandaconda 4% (36-37), **Sandy Shocks 2% (37) Paradox** |
| Surf | Azumarill 65% (42-46), Quagsire 30% (43-45), Whiscash 3% (45-46), **Sandy Shocks 2% (46) Paradox** |
| Old Rod | Magikarp 70% (32-34), Barboach 30% (33-35) |
| Good Rod | Barboach 80% (34-38), Magikarp 20% (35-37) |
| Super Rod | Gyarados 41% (51-56), Whiscash 40% (52-54), Quagsire 15% (53-55), Azumarill 4% (54-56) |
| Rock Smash | Graveler 60% (32-35), Boldore 30% (33-36), Sandslash 5% (34-37), Trapinch 4% (35-38), Shuckle 1% (36-38) |

### Mirage Tower 1F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Sandslash 20% (33-35), Trapinch 20% (33-35), Cacnea 10% (34-36), Baltoy 10% (34-36), Yamask 10% (34-36), Sigilyph 10% (34-36), Sandygast 5% (35-36), Alolan Marowak 5% (35-36), Cranidos 4% (35-36), Amaura 4% (35-36), Bayleef 1% (35-36), Gabite 1% (35-36) |

### Mirage Tower 2F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Sandslash 20% (34-36), Trapinch 20% (34-36), Cacnea 10% (35-37), Baltoy 10% (35-37), Yamask 10% (35-37), Sigilyph 10% (35-37), Sandygast 5% (36-37), Alolan Marowak 5% (36-37), Cranidos 4% (36-37), Amaura 4% (36-37), Bayleef 1% (36-37), Gabite 1% (36-37) |

### Mirage Tower 3F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Sandslash 20% (35-37), Trapinch 20% (35-37), Cacnea 10% (36-38), Baltoy 10% (36-38), Yamask 10% (36-38), Sigilyph 10% (36-38), Sandygast 5% (37-38), Alolan Marowak 5% (37-38), Cranidos 4% (37-38), Amaura 4% (37-38), Bayleef 1% (37-38), Gabite 1% (37-38) |

### Mirage Tower 4F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Sandslash 20% (35-37), Trapinch 20% (35-37), Cacnea 10% (36-38), Baltoy 10% (36-38), Yamask 10% (36-38), Sigilyph 10% (36-38), Sandygast 5% (37-38), Alolan Marowak 5% (37-38), Cranidos 4% (37-38), Amaura 4% (37-38), Bayleef 1% (37-38), Gabite 1% (37-38) |


## Gym 5 to Gym 6 (Raiie), cap 54

### Route 105  (11 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (42-44), Pelipper 30% (43-45), Clawitzer 5% (44-46), Barraskewda 3% (45-46), **Iron Bundle 2% (46) Paradox** |
| Old Rod | Magikarp 70% (40-42), Wishiwashi 30% (41-43) |
| Good Rod | Arrokuda 60% (42-44), Clauncher 20% (43-45), Wishiwashi 20% (44-46) |
| Super Rod | Barraskewda 40% (51-53), Clawitzer 40% (52-54), Gyarados 15% (53-55), Wishiwashi 4% (54-56), Relicanth 1% (55-56) |

### Route 107  (11 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Pelipper 60% (42-44), Tentacruel 30% (43-45), Cramorant 5% (44-46), Bruxish 3% (45-46), **Iron Treads 2% (46) Paradox** |
| Old Rod | Tentacool 70% (40-42), Finizen 30% (41-43) |
| Good Rod | Finizen 60% (42-44), Krabby 20% (43-45), Tentacool 20% (44-46) |
| Super Rod | Kingler 40% (51-53), Bruxish 40% (52-54), Cramorant 15% (53-55), Sharpedo 4% (54-56), Dondozo 1% (55-56) |

### Route 108  (10 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Pelipper 60% (42-44), Tentacruel 30% (43-45), Toxapex 5% (44-46), Cramorant 3% (45-46), **Iron Jugulis 2% (46) Paradox** |
| Old Rod | Tentacool 70% (40-42), Wishiwashi 30% (41-43) |
| Good Rod | Wishiwashi 60% (42-44), Toxapex 20% (43-45), Tentacool 20% (44-46) |
| Super Rod | Barraskewda 40% (51-53), Wishiwashi 40% (52-54), Toxapex 15% (53-55), Dhelmise 4% (54-56), Dondozo 1% (55-56) |

### Abandoned Ship B1F  (8 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (42-44), Jellicent 30% (43-45), Pyukumuku 5% (44-46), Toxapex 3% (45-46), Dhelmise 2% (46) |
| Old Rod | Tentacool 70% (40-42), Magikarp 30% (41-43) |
| Good Rod | Tentacool 80% (42-46), Magikarp 20% (43-45) |
| Super Rod | Jellicent 40% (51-53), Tentacruel 40% (52-54), Toxapex 15% (53-55), Dhelmise 4% (54-56), Gyarados 1% (55-56) |

### New Mauville entrance  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Magneton 20% (40-42), Voltorb 20% (40-42), Electrode 10% (41-43), Klang 10% (41-43), Galvantula 10% (41-43), Pawmo 10% (42-44), Electabuzz 5% (42-44), Manectric 5% (42-44), Eelektrik 4% (42-44), Toxtricity 4% (43-44), Dedenne 1% (43-44), Rotom 1% (43-44) |

### New Mauville inside  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Magneton 20% (42-44), Voltorb 20% (42-44), Electrode 10% (43-45), Klang 10% (43-45), Galvantula 10% (43-45), Pawmo 10% (44-46), Electabuzz 5% (44-46), Manectric 5% (44-46), Eelektrik 4% (44-46), Toxtricity 4% (45-46), Dedenne 1% (45-46), Rotom 1% (45-46) |

### Route 119  (20 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Linoone 20% (40-42), Gloom 20% (40-42), Tropius 10% (41-43), Kecleon 10% (41-43), Amoonguss 10% (42-44), Lurantis 10% (42-44), Gogoat 5% (43-45), Charjabug 5% (43-45), Breloom 4% (44-46), Carnivine 4% (44-46), **Iron Hands 2% (46) Paradox** |
| Surf | Quagsire 60% (42-44), Seismitoad 30% (43-45), Floatzel 5% (44-46), Clodsire 3% (45-46), **Iron Hands 2% (46) Paradox** |
| Old Rod | Magikarp 70% (40-42), Barboach 30% (41-43) |
| Good Rod | Barboach 80% (42-46), Magikarp 20% (43-45) |
| Super Rod | Gyarados 40% (51-53), Whiscash 40% (52-54), Seismitoad 15% (53-55), Floatzel 4% (54-56), Dragonair 1% (55-56) |

### Route 120  (21 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Mightyena 20% (41-43), Gloom 20% (41-43), Nuzleaf 10% (42-44), Skuntank 10% (42-44), Boltund 10% (43-45), Murkrow 10% (43-45), Grafaiai 5% (44-46), Absol 5% (44-46), Zoroark 4% (45-47), Lycanroc Midday 4% (45-47), **Iron Moth 2% (47) Paradox** |
| Surf | Azumarill 60% (42-44), Palpitoad 30% (43-45), Masquerain 5% (44-46), Poliwhirl 3% (45-46), **Iron Moth 2% (46) Paradox** |
| Old Rod | Magikarp 70% (40-42), Goldeen 30% (41-43) |
| Good Rod | Goldeen 80% (42-46), Magikarp 20% (43-45) |
| Super Rod | Seaking 40% (51-53), Gyarados 40% (52-54), Golduck 15% (53-55), Palpitoad 4% (54-56), Dragonair 1% (55-56) |

### Fortree City  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Swellow 20% (41-43), Tropius 20% (41-43), Noctowl 10% (42-44), Staraptor 10% (43-45), Unfezant 10% (43-45), Toucannon 10% (43-45), Corviknight 5% (43-45), Oricorio Baile 5% (44-46), Altaria 4% (44-46), Bombirdier 4% (45-46), Flamigo 1% (45-46), Skarmory 1% (45-46) |


## Gym 6 to Gym 7 (Myko & Tiff), cap 69

### Route 121  (19 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Linoone 20% (47-49), Gloom 20% (47-49), Banette 10% (48-50), Kecleon 10% (48-50), Pelipper 10% (49-51), Oranguru 10% (49-51), Passimian 5% (50-52), Drampa 5% (50-52), Wyrdeer 4% (51-53), Pawmot 4% (51-53), **Flutter Mane 2% (53) Paradox** |
| Surf | Tentacruel 60% (48-51), Pelipper 30% (49-52), Wailord 5% (50-53), Lanturn 3% (51-54), **Flutter Mane 2% (55) Paradox** |
| Old Rod | Magikarp 70% (46-48), Tentacool 30% (47-49) |
| Good Rod | Lanturn 60% (48-50), Sharpedo 20% (49-51), Tentacruel 20% (50-52) |
| Super Rod | Gyarados 40% (51-53), Sharpedo 40% (52-54), Lanturn 15% (53-55), Wailord 4% (54-56), Dragalge 1% (55-56) |

### Safari Zone South  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Eevee 20% (47-49), Bewear 20% (48-50), Chansey 10% (48-50), Cyclizar 10% (49-51), Scyther 10% (49-51), Lycanroc Dusk 10% (49-51), Heracross 5% (50-52), Ditto 5% (51-53), Growlithe Hisui 4% (51-53), Zoroark Hisui 4% (51-53), Dragonair 1% (52-53), Porygon 1% (52-53) |

### Safari Zone Southwest  (22 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Sliggoo 20% (47-49), Clodsire 20% (48-50), Zangoose 10% (48-50), Seviper 10% (49-51), Hawlucha 10% (49-51), Lilligant Hisui 10% (49-51), Sneasel Hisui 5% (50-52), Sawk 5% (51-53), Throh 4% (51-53), Breloom 4% (51-53), Togekiss 1% (52-53), Lucario 1% (52-53) |
| Surf | Lapras 60% (48-51), Dragonair 30% (49-52), Slowbro Galar 5% (50-53), Milotic 3% (51-54), Tatsugiri Curly 2% (52-55) |
| Old Rod | Feebas 70% (46-48), Dratini 30% (47-49) |
| Good Rod | Dratini 60% (48-50), Feebas 20% (49-51), Basculin White Striped 20% (50-52) |
| Super Rod | Dragonair 40% (51-53), Milotic 40% (52-54), Lapras 15% (53-55), Kingdra 4% (54-56), Dragonite 1% (55-56) |

### Safari Zone North  (17 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Gabite 20% (48-50), Shelgon 20% (49-51), Pupitar 10% (49-51), Metang 10% (50-52), Fraxure 10% (50-52), Hakamo-o 10% (50-52), Arctibax 5% (51-53), Zweilous 5% (52-54), Drakloak 4% (52-54), Larvesta 4% (52-54), Tyrantrum 1% (53-54), Aurorus 1% (53-54) |
| Rock Smash | Carbink 60% (46-49), Shuckle 30% (47-50), Shieldon 5% (48-51), Cranidos 4% (49-52), Relicanth 1% (50-52) |

### Safari Zone Northwest  (23 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Absol 20% (48-50), Zoroark 20% (49-51), Ursaring 10% (49-51), Wyrdeer 10% (50-52), Mimikyu 10% (50-52), Rotom 10% (50-52), Spiritomb 5% (51-53), Kleavor 5% (52-54), Ursaluna 4% (52-54), Sneasler 4% (52-54), Froslass 1% (53-54), Gallade 1% (53-54) |
| Surf | Dondozo 60% (48-51), Slowking Galar 30% (49-52), Lapras 5% (50-53), Basculegion M 3% (51-54), Tatsugiri Droopy 2% (52-55) |
| Old Rod | Feebas 70% (46-48), Qwilfish Hisui 30% (47-49) |
| Good Rod | Qwilfish Hisui 60% (48-50), Feebas 20% (49-51), Basculin White Striped 20% (50-52) |
| Super Rod | Overqwil 40% (51-53), Basculegion M 40% (52-54), Milotic 15% (53-55), Dondozo 4% (54-56), Kingdra 1% (55-56) |

### Route 122  (10 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Pelipper 60% (48-51), Tentacruel 30% (49-52), Toxapex 5% (50-53), Cramorant 3% (51-54), **Iron Moth 2% (55) Paradox** |
| Old Rod | Tentacool 70% (46-48), Wishiwashi 30% (47-49) |
| Good Rod | Wishiwashi 60% (48-50), Toxapex 20% (49-51), Tentacool 20% (50-52) |
| Super Rod | Barraskewda 40% (51-53), Wishiwashi 40% (52-54), Toxapex 15% (53-55), Dhelmise 4% (54-56), Dondozo 1% (55-56) |

### Lilycove City  (21 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Pelipper 20% (48-50), Persian 20% (48-50), Purugly 10% (49-51), Indeedee F 10% (50-52), Delcatty 10% (50-52), Lopunny 10% (50-52), Cinccino 5% (50-52), Bellossom 5% (51-53), Wigglytuff 4% (51-53), Gardevoir 4% (52-53), Gallade 1% (52-53), Togekiss 1% (52-53) |
| Surf | Tentacruel 60% (48-51), Pelipper 30% (49-52), Wailord 5% (50-53), Lanturn 3% (51-54), Mantine 2% (52-55) |
| Old Rod | Magikarp 70% (46-48), Tentacool 30% (47-49) |
| Good Rod | Lanturn 60% (48-50), Sharpedo 20% (49-51), Tentacruel 20% (50-52) |
| Super Rod | Gyarados 40% (51-53), Sharpedo 40% (52-54), Lanturn 15% (53-55), Wailord 4% (54-56), Inteleon 1% (55-56) |

### Mt. Pyre 1F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Dusclops 20% (48-50), Banette 20% (48-50), Haunter 10% (49-51), Lampent 10% (49-51), Drifblim 10% (49-51), Misdreavus 10% (50-52), Palossand 5% (50-52), Polteageist 5% (50-52), Houndstone 4% (50-52), Gourgeist 4% (51-52), Mimikyu 1% (51-52), Spiritomb 1% (51-52) |

### Mt. Pyre 2F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Dusclops 20% (48-50), Banette 20% (48-50), Haunter 10% (49-51), Lampent 10% (50-52), Drifblim 10% (50-52), Misdreavus 10% (50-52), Palossand 5% (50-52), Polteageist 5% (51-53), Houndstone 4% (51-53), Gourgeist 4% (52-53), Mimikyu 1% (52-53), Spiritomb 1% (52-53) |

### Mt. Pyre 3F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Dusclops 20% (49-51), Banette 20% (49-51), Haunter 10% (50-52), Lampent 10% (50-52), Drifblim 10% (50-52), Misdreavus 10% (51-53), Palossand 5% (51-53), Polteageist 5% (51-53), Houndstone 4% (51-53), Gourgeist 4% (52-53), Mimikyu 1% (52-53), Spiritomb 1% (52-53) |

### Mt. Pyre 4F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Dusclops 20% (49-51), Banette 20% (49-51), Haunter 10% (50-52), Lampent 10% (51-53), Drifblim 10% (51-53), Misdreavus 10% (51-53), Palossand 5% (51-53), Polteageist 5% (52-54), Houndstone 4% (52-54), Gourgeist 4% (53-54), Mimikyu 1% (53-54), Spiritomb 1% (53-54) |

### Mt. Pyre 5F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Dusclops 20% (50-52), Banette 20% (50-52), Haunter 10% (51-53), Lampent 10% (51-53), Drifblim 10% (51-53), Misdreavus 10% (52-54), Palossand 5% (52-54), Polteageist 5% (52-54), Houndstone 4% (52-54), Gourgeist 4% (53-54), Mimikyu 1% (53-54), Spiritomb 1% (53-54) |

### Mt. Pyre 6F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Dusclops 20% (50-52), Banette 20% (50-52), Haunter 10% (51-53), Lampent 10% (52-54), Drifblim 10% (52-54), Misdreavus 10% (52-54), Palossand 5% (52-54), Polteageist 5% (53-55), Houndstone 4% (53-55), Gourgeist 4% (54-55), Mimikyu 1% (54-55), Spiritomb 1% (54-55) |

### Mt. Pyre exterior  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Medicham 20% (48-50), Vulpix 20% (48-50), Pelipper 10% (49-51), Noctowl 10% (50-52), Grumpig 10% (50-52), Gothitelle 10% (50-52), Talonflame 5% (50-52), Florges 5% (51-53), Rabsca 4% (51-53), Ninetales 4% (52-53), Mismagius 1% (52-53), Serperior 1% (52-53) |

### Mt. Pyre summit  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Dusclops 20% (51-53), Banette 20% (51-53), Chimecho 10% (52-54), Drifblim 10% (53-55), Mismagius 10% (53-55), Altaria 10% (53-55), Trevenant 5% (53-55), Polteageist 5% (54-56), Sinistcha 4% (54-56), Annihilape 4% (55-56), Aegislash 1% (55-56), Spiritomb 1% (55-56) |

### Route 123  (21 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Mightyena 20% (48-50), Gloom 20% (48-50), Kecleon 10% (49-51), Dubwool 10% (49-51), Lokix 10% (50-52), Leavanny 10% (50-52), Gumshoos 5% (51-53), Staraptor 5% (51-53), Shiftry 4% (52-54), Toxicroak 4% (52-54), **Brute Bonnet 2% (54) Paradox** |
| Surf | Azumarill 60% (48-51), Quagsire 30% (49-52), Golduck 5% (50-53), Swanna 3% (51-54), **Brute Bonnet 2% (55) Paradox** |
| Old Rod | Magikarp 70% (46-48), Goldeen 30% (47-49) |
| Good Rod | Goldeen 60% (48-50), Whiscash 20% (49-51), Magikarp 20% (50-52) |
| Super Rod | Gyarados 40% (51-53), Seaking 40% (52-54), Whiscash 15% (53-55), Golduck 4% (54-56), Dragonair 1% (55-56) |

### Magma Hideout 1F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Graveler 20% (51-53), Torkoal 20% (51-53), Magcargo 10% (52-54), Camerupt 10% (52-54), Coalossal 10% (52-54), Centiskorch 10% (53-55), Heatmor 5% (53-55), Magmar 5% (53-55), Garganacl 4% (53-55), Turtonator 4% (54-55), Salazzle 1% (54-55), Larvesta 1% (54-55) |

### Magma Hideout 2F room 1  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Graveler 20% (51-53), Torkoal 20% (51-53), Magcargo 10% (52-54), Camerupt 10% (53-55), Coalossal 10% (53-55), Centiskorch 10% (53-55), Heatmor 5% (53-55), Magmar 5% (54-56), Garganacl 4% (54-56), Turtonator 4% (55-56), Salazzle 1% (55-56), Larvesta 1% (55-56) |

### Magma Hideout 2F room 2  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Graveler 20% (52-54), Torkoal 20% (52-54), Magcargo 10% (53-55), Camerupt 10% (53-55), Coalossal 10% (53-55), Centiskorch 10% (54-56), Heatmor 5% (54-56), Magmar 5% (54-56), Garganacl 4% (54-56), Turtonator 4% (55-56), Salazzle 1% (55-56), Larvesta 1% (55-56) |

### Magma Hideout 2F room 3  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Graveler 20% (52-54), Torkoal 20% (52-54), Magcargo 10% (53-55), Camerupt 10% (53-55), Coalossal 10% (53-55), Centiskorch 10% (54-56), Heatmor 5% (54-56), Magmar 5% (54-56), Garganacl 4% (54-56), Turtonator 4% (55-56), Salazzle 1% (55-56), Larvesta 1% (55-56) |

### Magma Hideout 3F room 1  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Graveler 20% (52-54), Torkoal 20% (52-54), Magcargo 10% (53-55), Camerupt 10% (54-56), Coalossal 10% (54-56), Centiskorch 10% (54-56), Heatmor 5% (54-56), Magmar 5% (55-57), Garganacl 4% (55-57), Turtonator 4% (56-57), Salazzle 1% (56-57), Larvesta 1% (56-57) |

### Magma Hideout 3F room 2  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Graveler 20% (53-55), Torkoal 20% (53-55), Magcargo 10% (54-56), Camerupt 10% (54-56), Coalossal 10% (54-56), Centiskorch 10% (55-57), Heatmor 5% (55-57), Magmar 5% (55-57), Garganacl 4% (55-57), Turtonator 4% (56-57), Salazzle 1% (56-57), Larvesta 1% (56-57) |

### Magma Hideout 3F room 3  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Graveler 20% (53-55), Torkoal 20% (53-55), Magcargo 10% (54-56), Camerupt 10% (54-56), Coalossal 10% (54-56), Centiskorch 10% (55-57), Heatmor 5% (55-57), Magmar 5% (55-57), Garganacl 4% (55-57), Turtonator 4% (56-57), Salazzle 1% (56-57), Larvesta 1% (56-57) |

### Magma Hideout 4F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Graveler 20% (53-55), Torkoal 20% (53-55), Magcargo 10% (54-56), Camerupt 10% (54-56), Coalossal 10% (54-56), Centiskorch 10% (55-57), Heatmor 5% (55-57), Magmar 5% (55-57), Garganacl 4% (55-57), Turtonator 4% (56-57), Salazzle 1% (56-57), Larvesta 1% (56-57) |

### Route 124  (10 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (48-51), Wailmer 30% (49-52), Staryu 5% (50-53), Qwilfish 3% (51-54), **Iron Bundle 2% (55) Paradox** |
| Old Rod | Magikarp 70% (46-48), Remoraid 30% (47-49) |
| Good Rod | Remoraid 60% (48-50), Qwilfish 20% (49-51), Horsea 20% (50-52) |
| Super Rod | Octillery 40% (51-53), Seadra 40% (52-54), Qwilfish 15% (53-55), Staryu 4% (54-56), Wailmer 1% (55-56) |

### Mossdeep City  (21 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Pelipper 20% (50-52), Bronzong 20% (50-52), Claydol 10% (51-53), Beheeyem 10% (52-54), Sigilyph 10% (52-54), Orbeetle 10% (52-54), Reuniclus 5% (52-54), Gothitelle 5% (53-55), Magneton 4% (53-55), Porygon2 4% (54-55), Metang 1% (54-55), Espathra 1% (54-55) |
| Surf | Pelipper 60% (48-51), Tentacruel 30% (49-52), Toxapex 5% (50-53), Cramorant 3% (51-54), Lapras 2% (52-55) |
| Old Rod | Tentacool 70% (46-48), Wishiwashi 30% (47-49) |
| Good Rod | Wishiwashi 60% (48-50), Toxapex 20% (49-51), Tentacool 20% (50-52) |
| Super Rod | Barraskewda 40% (51-53), Wishiwashi 40% (52-54), Toxapex 15% (53-55), Dhelmise 4% (54-56), Quaquaval 1% (55-56) |

### Route 125  (10 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Pelipper 60% (48-51), Tentacruel 30% (49-52), Toxapex 5% (50-53), Cramorant 3% (51-54), **Slither Wing 2% (55) Paradox** |
| Old Rod | Tentacool 70% (46-48), Wishiwashi 30% (47-49) |
| Good Rod | Wishiwashi 60% (48-50), Toxapex 20% (49-51), Tentacool 20% (50-52) |
| Super Rod | Barraskewda 40% (51-53), Wishiwashi 40% (52-54), Toxapex 15% (53-55), Dhelmise 4% (54-56), Dondozo 1% (55-56) |

### Shoal Cave entrance  (17 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (52-54), Sealeo 20% (52-54), Glalie 10% (53-55), Beartic 10% (53-55), Cryogonal 10% (53-55), Avalugg 10% (54-56), Piloswine 5% (54-56), Delibird 5% (54-56), Frosmoth 4% (54-56), Alolan Sandslash 4% (55-56), Walrein 1% (55-56), Lapras 1% (55-56) |
| Surf | Sealeo 60% (48-51), Tentacruel 30% (49-52), Walrein 5% (50-53), Dewgong 3% (51-54), Lapras 2% (52-55) |
| Old Rod | Magikarp 70% (46-48), Tentacool 30% (47-49) |
| Good Rod | Tentacool 80% (48-52), Magikarp 20% (49-51) |
| Super Rod | Gyarados 40% (51-53), Tentacruel 40% (52-54), Walrein 15% (53-55), Dewgong 4% (54-56), Lapras 1% (55-56) |

### Shoal Cave inner room  (17 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (52-54), Sealeo 20% (52-54), Glalie 10% (53-55), Beartic 10% (54-56), Cryogonal 10% (54-56), Avalugg 10% (54-56), Piloswine 5% (54-56), Delibird 5% (55-57), Frosmoth 4% (55-57), Alolan Sandslash 4% (56-57), Walrein 1% (56-57), Lapras 1% (56-57) |
| Surf | Sealeo 60% (48-51), Tentacruel 30% (49-52), Walrein 5% (50-53), Dewgong 3% (51-54), Lapras 2% (52-55) |
| Old Rod | Magikarp 70% (46-48), Tentacool 30% (47-49) |
| Good Rod | Tentacool 80% (48-52), Magikarp 20% (49-51) |
| Super Rod | Gyarados 40% (51-53), Tentacruel 40% (52-54), Walrein 15% (53-55), Dewgong 4% (54-56), Lapras 1% (55-56) |

### Shoal Cave stairs room  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (53-55), Sealeo 20% (53-55), Glalie 10% (54-56), Beartic 10% (54-56), Cryogonal 10% (54-56), Avalugg 10% (55-57), Piloswine 5% (55-57), Delibird 5% (55-57), Frosmoth 4% (55-57), Alolan Sandslash 4% (56-57), Walrein 1% (56-57), Lapras 1% (56-57) |

### Shoal Cave lower room  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (53-55), Sealeo 20% (53-55), Glalie 10% (54-56), Beartic 10% (55-57), Cryogonal 10% (55-57), Avalugg 10% (55-57), Piloswine 5% (55-57), Delibird 5% (56-58), Frosmoth 4% (56-58), Alolan Sandslash 4% (57-58), Walrein 1% (57-58), Lapras 1% (57-58) |

### Shoal Cave ice room  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (54-56), Sealeo 20% (54-56), Glalie 10% (55-57), Beartic 10% (55-57), Cryogonal 10% (55-57), Avalugg 10% (56-58), Piloswine 5% (56-58), Delibird 5% (56-58), Frosmoth 4% (56-58), Alolan Sandslash 4% (57-58), Walrein 1% (57-58), Lapras 1% (57-58) |

### Route 126  (10 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (48-51), Pelipper 30% (49-52), Wailord 5% (50-53), Lanturn 3% (51-54), **Iron Hands 2% (55) Paradox** |
| Old Rod | Magikarp 70% (46-48), Tentacool 30% (47-49) |
| Good Rod | Lanturn 60% (48-50), Sharpedo 20% (49-51), Tentacruel 20% (50-52) |
| Super Rod | Gyarados 40% (51-53), Sharpedo 40% (52-54), Lanturn 15% (53-55), Wailord 4% (54-56), Dragalge 1% (55-56) |

### Route 127  (11 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (48-51), Pelipper 30% (49-52), Clawitzer 5% (50-53), Barraskewda 3% (51-54), **Sandy Shocks 2% (55) Paradox** |
| Old Rod | Magikarp 70% (46-48), Wishiwashi 30% (47-49) |
| Good Rod | Arrokuda 60% (48-50), Clauncher 20% (49-51), Wishiwashi 20% (50-52) |
| Super Rod | Barraskewda 40% (51-53), Clawitzer 40% (52-54), Gyarados 15% (53-55), Wishiwashi 4% (54-56), Relicanth 1% (55-56) |


## Gym 7 to Gym 8 (Meggie), cap 75

### Underwater (Route 124, Dive)  (5 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Dive | Clamperl 60% (60-63), Lanturn 30% (61-64), Alomomola 5% (62-65), Cursola 3% (63-66), Relicanth 2% (64-66) |

### Underwater (Route 126, Dive)  (5 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Dive | Clamperl 60% (60-63), Lanturn 30% (61-64), Corsola 5% (62-65), Dhelmise 3% (63-66), Relicanth 2% (64-66) |

### Route 128  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (60-62), Pelipper 30% (61-63), Lapras 5% (62-64), Clawitzer 3% (63-65), **Walking Wake 2% (65) Paradox** |
| Old Rod | Magikarp 70% (58-60), Arrokuda 30% (59-61) |
| Good Rod | Arrokuda 60% (60-62), Clauncher 20% (61-63), Magikarp 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Barraskewda 40% (63-65), Clawitzer 15% (64-66), Dragalge 4% (65-66), Kingdra 1% (66) |

### Seafloor Cavern entrance  (10 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Pelipper 60% (60-62), Tentacruel 30% (61-63), Toxapex 5% (62-64), Cramorant 3% (63-65), Lapras 2% (64-65) |
| Old Rod | Tentacool 70% (58-60), Wishiwashi 30% (59-61) |
| Good Rod | Wishiwashi 60% (60-62), Toxapex 20% (61-63), Tentacool 20% (62-64) |
| Super Rod | Barraskewda 40% (62-64), Wishiwashi 40% (63-65), Toxapex 15% (64-66), Dhelmise 4% (65-66), Dondozo 1% (66) |

### Seafloor Cavern room 1  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (60-62), Barbaracle 20% (61-63), Gastrodon 10% (61-63), Golisopod 10% (62-64), Clawitzer 10% (62-64), Kabutops 10% (62-64), Omastar 5% (63-65), Carracosta 5% (64-66), Crobat 4% (64-66), Noivern 4% (64-66), Drednaw 1% (65-66), Garganacl 1% (65-66) |

### Seafloor Cavern room 2  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (60-62), Barbaracle 20% (61-63), Gastrodon 10% (61-63), Golisopod 10% (62-64), Clawitzer 10% (62-64), Kabutops 10% (62-64), Omastar 5% (63-65), Carracosta 5% (64-66), Crobat 4% (64-66), Noivern 4% (64-66), Drednaw 1% (65-66), Garganacl 1% (65-66) |

### Seafloor Cavern room 3  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (60-62), Barbaracle 20% (61-63), Gastrodon 10% (61-63), Golisopod 10% (62-64), Clawitzer 10% (62-64), Kabutops 10% (62-64), Omastar 5% (63-65), Carracosta 5% (64-66), Crobat 4% (64-66), Noivern 4% (64-66), Drednaw 1% (65-66), Garganacl 1% (65-66) |

### Seafloor Cavern room 4  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (60-62), Barbaracle 20% (61-63), Gastrodon 10% (61-63), Golisopod 10% (62-64), Clawitzer 10% (62-64), Kabutops 10% (62-64), Omastar 5% (63-65), Carracosta 5% (64-66), Crobat 4% (64-66), Noivern 4% (64-66), Drednaw 1% (65-66), Garganacl 1% (65-66) |

### Seafloor Cavern room 5  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (60-62), Barbaracle 20% (61-63), Gastrodon 10% (61-63), Golisopod 10% (62-64), Clawitzer 10% (62-64), Kabutops 10% (62-64), Omastar 5% (63-65), Carracosta 5% (64-66), Crobat 4% (64-66), Noivern 4% (64-66), Drednaw 1% (65-66), Garganacl 1% (65-66) |

### Seafloor Cavern room 6  (19 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 24% (60-66), Barbaracle 24% (61-66), Gastrodon 10% (61-63), Golisopod 10% (62-64), Crobat 11% (62-66), Kabutops 10% (62-64), Omastar 5% (63-65), Carracosta 5% (64-66), Noivern 1% (65-66) |
| Surf | Tentacruel 60% (60-62), Pelipper 30% (61-63), Wailord 5% (62-64), Lanturn 3% (63-65), Mantine 2% (64-65) |
| Old Rod | Magikarp 70% (58-60), Tentacool 30% (59-61) |
| Good Rod | Lanturn 60% (60-62), Sharpedo 20% (61-63), Tentacruel 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Sharpedo 40% (63-65), Lanturn 15% (64-66), Wailord 4% (65-66), Dragalge 1% (66) |

### Seafloor Cavern room 7  (19 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 24% (60-66), Barbaracle 24% (61-66), Gastrodon 10% (61-63), Golisopod 10% (62-64), Crobat 11% (62-66), Kabutops 10% (62-64), Omastar 5% (63-65), Carracosta 5% (64-66), Noivern 1% (65-66) |
| Surf | Tentacruel 60% (60-62), Pelipper 30% (61-63), Wailord 5% (62-64), Lanturn 3% (63-65), Mantine 2% (64-65) |
| Old Rod | Magikarp 70% (58-60), Tentacool 30% (59-61) |
| Good Rod | Lanturn 60% (60-62), Sharpedo 20% (61-63), Tentacruel 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Sharpedo 40% (63-65), Lanturn 15% (64-66), Wailord 4% (65-66), Dragalge 1% (66) |

### Seafloor Cavern room 8  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (60-62), Barbaracle 20% (61-63), Gastrodon 10% (61-63), Golisopod 10% (62-64), Clawitzer 10% (62-64), Kabutops 10% (62-64), Omastar 5% (63-65), Carracosta 5% (64-66), Crobat 4% (64-66), Noivern 4% (64-66), Drednaw 1% (65-66), Garganacl 1% (65-66) |

### Sootopolis City  (21 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Slowbro 20% (60-62), Slowking 20% (61-63), Golduck 10% (61-63), Politoed 10% (62-64), Ludicolo 10% (62-64), Whimsicott 10% (62-64), Azumarill 5% (63-65), Altaria 5% (64-66), Lilligant 4% (64-66), Swanna 4% (64-66), Drampa 1% (65-66), Goodra 1% (65-66) |
| Surf | Gyarados 60% (60-62), Luvdisc 30% (61-63), Milotic 5% (62-64), Lapras 3% (63-65), Kingdra 2% (64-65) |
| Old Rod | Magikarp 70% (58-60), Feebas 30% (59-61) |
| Good Rod | Magikarp 60% (60-62), Feebas 20% (61-63), Luvdisc 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Dragonair 40% (63-65), Milotic 15% (64-66), Kingdra 4% (65-66), Dragonite 1% (66) |

### Cave of Origin entrance  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (62-64), Sableye 20% (62-64), Mawile 10% (63-65), Crobat 10% (63-65), Golurk 10% (63-65), Cursola 10% (64-66), Dusknoir 5% (64-66), Chandelure 5% (64-66), Ceruledge 4% (64-66), Armarouge 4% (65-66), Goodra 1% (65-66), Dragapult 1% (65-66) |

### Cave of Origin 1F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (63-65), Sableye 20% (63-65), Mawile 10% (64-66), Crobat 10% (65-67), Golurk 10% (65-67), Cursola 10% (65-67), Dusknoir 5% (65-67), Chandelure 5% (66-68), Ceruledge 4% (66-68), Armarouge 4% (67-68), Goodra 1% (67-68), Dragapult 1% (67-68) |

### Sky Pillar 1F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Crobat 20% (64-66), Claydol 20% (64-66), Banette 10% (65-67), Altaria 10% (65-67), Sableye 10% (65-67), Flygon 10% (66-68), Noivern 5% (66-68), Kommo-o 5% (66-68), Dragonite 4% (66-68), Baxcalibur 4% (67-68), Salamence 1% (67-68), Hydreigon 1% (67-68) |

### Sky Pillar 3F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Crobat 20% (65-67), Claydol 20% (65-67), Banette 10% (66-68), Altaria 10% (66-68), Sableye 10% (66-68), Flygon 10% (67-69), Noivern 5% (67-69), Kommo-o 5% (67-69), Dragonite 4% (67-69), Baxcalibur 4% (68-69), Salamence 1% (68-69), Hydreigon 1% (68-69) |

### Sky Pillar 5F  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Crobat 20% (66-68), Claydol 20% (66-68), Banette 10% (67-69), Altaria 10% (67-69), Sableye 10% (67-69), Flygon 10% (68-70), Noivern 5% (68-70), Kommo-o 5% (68-70), Dragonite 4% (68-70), Baxcalibur 4% (69-70), Salamence 1% (69-70), Hydreigon 1% (69-70) |

### Meteor Falls 1F (Waterfall side)  (20 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 25% (60-64), Solrock 25% (60-65), Lunatone 10% (61-63), Bronzong 10% (62-64), Beheeyem 10% (62-64), Sigilyph 10% (62-64), Flygon 4% (63-65), Kommo-o 4% (64-65), Salamence 1% (64-65), Dragapult 1% (64-65) |
| Surf | Quagsire 60% (60-62), Seismitoad 30% (61-63), Floatzel 5% (62-64), Clodsire 3% (63-65), Araquanid 2% (64-65) |
| Old Rod | Magikarp 70% (58-60), Barboach 30% (59-61) |
| Good Rod | Barboach 80% (60-64), Magikarp 20% (61-63) |
| Super Rod | Gyarados 40% (62-64), Whiscash 40% (63-65), Seismitoad 15% (64-66), Floatzel 4% (65-66), Dragonair 1% (66) |

### Meteor Falls B1F room 1  (20 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 25% (61-65), Solrock 25% (61-66), Lunatone 10% (62-64), Bronzong 10% (63-65), Beheeyem 10% (63-65), Sigilyph 10% (63-65), Flygon 4% (64-66), Kommo-o 4% (65-66), Salamence 1% (65-66), Dragapult 1% (65-66) |
| Surf | Quagsire 60% (60-62), Seismitoad 30% (61-63), Floatzel 5% (62-64), Clodsire 3% (63-65), Araquanid 2% (64-65) |
| Old Rod | Magikarp 70% (58-60), Barboach 30% (59-61) |
| Good Rod | Barboach 80% (60-64), Magikarp 20% (61-63) |
| Super Rod | Gyarados 40% (62-64), Whiscash 40% (63-65), Seismitoad 15% (64-66), Floatzel 4% (65-66), Dragonair 1% (66) |

### Meteor Falls B1F room 2 (dragon den)  (20 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Golbat 20% (62-64), Solrock 30% (62-66), Flygon 10% (63-65), Altaria 10% (64-66), Bronzong 10% (64-66), Kommo-o 5% (64-66), Goodra 5% (65-67), Dragapult 4% (65-67), Salamence 5% (66-67), Dragonite 1% (66-67) |
| Surf | Quagsire 60% (60-62), Seismitoad 30% (61-63), Floatzel 5% (62-64), Clodsire 3% (63-65), Araquanid 2% (64-65) |
| Old Rod | Magikarp 70% (58-60), Barboach 30% (59-61) |
| Good Rod | Barboach 80% (60-64), Magikarp 20% (61-63) |
| Super Rod | Gyarados 40% (62-64), Whiscash 40% (63-65), Seismitoad 15% (64-66), Floatzel 4% (65-66), Dragonair 1% (66) |

### Route 129  (11 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (60-62), Pelipper 30% (61-63), Wailord 5% (62-64), Bruxish 3% (63-65), **Iron Leaves 2% (65) Paradox** |
| Old Rod | Tentacool 70% (58-60), Finizen 30% (59-61) |
| Good Rod | Finizen 60% (60-62), Bruxish 20% (61-63), Tentacruel 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Dragalge 40% (63-65), Wailord 15% (64-66), Kingdra 4% (65-66), Dondozo 1% (66) |

### Route 130 (+ Mirage Island grass)  (18 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Wynaut 40% (58-60), Wobbuffet 20% (59-61), Chimecho 20% (60-62), Mr. Mime 5% (61-63), Hatterene 5% (61-63), Indeedee 4% (62-64), Espathra 4% (62-64), **Roaring Moon 2% (64) Paradox** |
| Surf | Tentacruel 60% (60-62), Wailord 30% (61-63), Starmie 5% (62-64), Kingler 3% (63-65), **Roaring Moon 2% (65) Paradox** |
| Old Rod | Magikarp 70% (58-60), Krabby 30% (59-61) |
| Good Rod | Krabby 60% (60-62), Staryu 20% (61-63), Magikarp 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Kingler 40% (63-65), Starmie 15% (64-66), Kingdra 4% (65-66), Milotic 1% (66) |

### Route 131  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (60-62), Pelipper 30% (61-63), Lapras 5% (62-64), Clawitzer 3% (63-65), **Iron Valiant 2% (65) Paradox** |
| Old Rod | Magikarp 70% (58-60), Arrokuda 30% (59-61) |
| Good Rod | Arrokuda 60% (60-62), Clauncher 20% (61-63), Magikarp 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Barraskewda 40% (63-65), Clawitzer 15% (64-66), Dragalge 4% (65-66), Kingdra 1% (66) |

### Pacifidlog Town  (10 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (60-62), Pelipper 30% (61-63), Wailord 5% (62-64), Bruxish 3% (63-65), Dondozo 2% (64-65) |
| Old Rod | Tentacool 70% (58-60), Finizen 30% (59-61) |
| Good Rod | Finizen 60% (60-62), Bruxish 20% (61-63), Tentacruel 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Dragalge 40% (63-65), Wailord 15% (64-66), Kingdra 4% (65-66), Dondozo 1% (66) |

### Route 132  (11 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (60-62), Pelipper 30% (61-63), Wailord 5% (62-64), Bruxish 3% (63-65), **Gouging Fire 2% (65) Paradox** |
| Old Rod | Tentacool 70% (58-60), Finizen 30% (59-61) |
| Good Rod | Finizen 60% (60-62), Bruxish 20% (61-63), Tentacruel 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Dragalge 40% (63-65), Wailord 15% (64-66), Kingdra 4% (65-66), Dondozo 1% (66) |

### Route 133  (11 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (60-62), Wailord 30% (61-63), Starmie 5% (62-64), Kingler 3% (63-65), **Raging Bolt 2% (65) Paradox** |
| Old Rod | Magikarp 70% (58-60), Krabby 30% (59-61) |
| Good Rod | Krabby 60% (60-62), Staryu 20% (61-63), Magikarp 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Kingler 40% (63-65), Starmie 15% (64-66), Kingdra 4% (65-66), Milotic 1% (66) |

### Route 134  (12 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (60-62), Pelipper 30% (61-63), Lapras 5% (62-64), Clawitzer 3% (63-65), **Iron Boulder 2% (65) Paradox** |
| Old Rod | Magikarp 70% (58-60), Arrokuda 30% (59-61) |
| Good Rod | Arrokuda 60% (60-62), Clauncher 20% (61-63), Magikarp 20% (62-64) |
| Super Rod | Gyarados 40% (62-64), Barraskewda 40% (63-65), Clawitzer 15% (64-66), Dragalge 4% (65-66), Kingdra 1% (66) |

### Abandoned Ship hidden floor (Dive)  (8 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Surf | Tentacruel 60% (60-62), Jellicent 30% (61-63), Pyukumuku 5% (62-64), Toxapex 3% (63-65), Dhelmise 2% (64-65) |
| Old Rod | Tentacool 70% (58-60), Magikarp 30% (59-61) |
| Good Rod | Tentacool 80% (60-64), Magikarp 20% (61-63) |
| Super Rod | Jellicent 40% (62-64), Tentacruel 40% (63-65), Toxapex 15% (64-66), Dhelmise 4% (65-66), Gyarados 1% (66) |


## Victory Road, cap 95

### Ever Grande City  (23 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Arcanine 20% (70-72), Ninetales 20% (71-73), Gardevoir 10% (71-73), Gallade 10% (72-74), Lucario 10% (72-74), Togekiss 10% (72-74), Blissey 5% (73-75), Magnezone 5% (74-76), Electivire 4% (74-76), Magmortar 4% (74-76), Roserade 1% (75-76), Porygon Z 1% (75-76) |
| Surf | Tentacruel 60% (72-74), Pelipper 30% (73-75), Lapras 5% (74-76), Clawitzer 3% (75-77), Barraskewda 2% (76-77) |
| Old Rod | Magikarp 70% (70-72), Arrokuda 30% (71-73) |
| Good Rod | Arrokuda 60% (72-74), Clauncher 20% (73-75), Magikarp 20% (74-76) |
| Super Rod | Gyarados 40% (74-76), Barraskewda 40% (75-77), Clawitzer 15% (76-78), Dragalge 4% (77-78), Kingdra 1% (78) |

### Victory Road 1F  (11 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Crobat 20% (70-72), Hariyama 20% (70-72), Aggron 10% (71-73), Exploud 10% (71-73), Medicham 10% (72-74), Lucario 10% (72-74), Glimmora 5% (72-74), Tinkaton 5% (73-75), Mawile 4% (73-75), Garchomp 4% (74-75), **Iron Crown 2% (75) Paradox** |

### Victory Road B1F  (16 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Crobat 20% (72-74), Hariyama 20% (72-74), Aggron 10% (73-75), Sableye 10% (73-75), Conkeldurr 10% (74-76), Golurk 10% (74-76), Kingambit 5% (74-76), Excadrill 5% (75-77), Duraludon 4% (75-77), Metagross 4% (76-77), **Great Tusk 2% (77) Paradox** |
| Rock Smash | Golem 60% (70-73), Gigalith 30% (71-74), Garganacl 5% (72-75), Carbink 4% (73-76), Coalossal 1% (74-76) |

### Victory Road B2F  (20 species)

| Method | Pokemon (chance, levels) |
|---|---|
| Grass / cave | Crobat 24% (73-78), Hariyama 24% (73-78), Sableye 10% (74-76), Medicham 10% (75-77), Aggron 10% (75-77), Exploud 10% (75-77), Bisharp 5% (75-77), Haxorus 6% (76-78), Dragapult 1% (77-78) |
| Surf | Azumarill 60% (72-74), Quagsire 30% (73-75), Golduck 5% (74-76), Swanna 3% (75-77), Politoed 2% (76-77) |
| Old Rod | Magikarp 70% (70-72), Goldeen 30% (71-73) |
| Good Rod | Goldeen 60% (72-74), Whiscash 20% (73-75), Magikarp 20% (74-76) |
| Super Rod | Gyarados 40% (74-76), Seaking 40% (75-77), Whiscash 15% (76-78), Golduck 4% (77-78), Dragonair 1% (78) |
