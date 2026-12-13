# Heston's friends as route trainers (drafted 2026-12-01). Same format as winstrate-sets-draft.py:
# (Pokemon, level, item, ability, moves). All IVs 31, neutral natures (no Nature lines).
# Each friend takes over an existing vanilla trainer slot; the Name line rename is in rename-cast.sh.
# Every Pokemon holds a low-tier item (Heston 2026-12-01: custom trainers get full-team low-tier items).
# Deliberate exceptions Heston asked for: Eviolite on Croconaw, Eevee (x2) and Jigglypuff;
# Paolo's Cyndaquil is a Lv 1 "FEAR" set (Focus Sash + Endeavor + Quick Attack), 
# Holly also has a Mismagius (added 2026-12-01).
T = {}
SLOT = {}

# Seg 2 (Brian, cap 27), Route 116: Lass Janice -> DESTINEE. A mini "starters" team.
SLOT["F1"] = "TRAINER_JANICE"
T["F1"] = ("Destinee", "", [
 ("Psyduck",   20, "Twisted Spoon",        "Damp",       ["Water Gun", "Confusion", "Disable", "Scratch"]),
 ("Meowth",    20, "Silk Scarf",        "Technician", ["Fake Out", "Bite", "Fury Swipes", "Pay Day"]),
 ("Squirtle",  20, "Oran Berry","Torrent",    ["Water Gun", "Rapid Spin", "Bite", "Withdraw"]),
 ("Bulbasaur", 20, "Miracle Seed",        "Overgrow",   ["Razor Leaf", "Leech Seed", "Poison Powder", "Growl"]),
 ("Charmander",20, "Charcoal",  "Blaze",      ["Ember", "Fire Fang", "Dragon Breath", "Scratch"])])

# Seg 4 (Natalyn, cap 39), Route 117: Pkmn Breeder Lydia -> AUDREY. Applin line = Appletun (Sweet Apple).
SLOT["F2"] = "TRAINER_LYDIA_1"
T["F2"] = ("Audrey", "", [
 ("Eevee",    34, "Eviolite", "Adaptability", ["Swift", "Bite", "Charm", "Quick Attack"]),
 ("Appletun", 35, "Miracle Seed",       "Thick Fat",    ["Apple Acid", "Dragon Pulse", "Recover", "Growth"]),
 ("Flareon",  36, "Charcoal",       "Flash Fire",   ["Fire Fang", "Lava Plume", "Bite", "Quick Attack"])])

# Seg 6 (Raiie, cap 54), Route 118 across the water: Bird Keeper Chester -> PAOLO.
SLOT["F3"] = "TRAINER_CHESTER"
T["F3"] = ("Paolo", "", [
 ("Cyndaquil", 1,  "Focus Sash", "Flash Fire",  ["Endeavor", "Quick Attack"]),
 ("Croconaw",  47, "Eviolite",   "Sheer Force", ["Liquidation", "Ice Fang", "Crunch", "Swords Dance"]),
 ("Blaziken",  49, "Charcoal",         "Speed Boost", ["Blaze Kick", "Close Combat", "Thunder Punch", "Bulk Up"])])

# Seg 6, Route 118 (near Paolo): Aroma Lady Rose -> LINH.
SLOT["F4"] = "TRAINER_ROSE_1"
T["F4"] = ("Linh", "", [
 ("Jigglypuff", 48, "Eviolite", "Competitive", ["Hyper Voice", "Sing", "Wish", "Protect"]),
 ("Kirlia",     49, "Twisted Spoon",       "Trace",       ["Psychic", "Dazzling Gleam", "Calm Mind", "Shadow Ball"]),
 ("Clefable",   50, "Pixie Plate",       "Magic Guard", ["Moonblast", "Thunderbolt", "Calm Mind", "Moonlight"])])

# Seg 7 (Myko & Tiff, cap 69), Route 121: Pokefan Vanessa -> HOLLY. A bulky stall team.
SLOT["F5"] = "TRAINER_VANESSA"
T["F5"] = ("Holly", "", [
 ("Eevee",   59, "Eviolite", "Adaptability",  ["Wish", "Protect", "Charm", "Double-Edge"]),
 ("Mismagius", 60, "Spell Tag", "Levitate",     ["Shadow Ball", "Dazzling Gleam", "Mystical Fire", "Nasty Plot"]),
 ("Umbreon", 60, "Black Glasses",       "Inner Focus",   ["Foul Play", "Wish", "Protect", "Toxic"]),
 ("Blissey", 61, "Sitrus Berry",       "Natural Cure",  ["Seismic Toss", "Soft-Boiled", "Thunder Wave", "Heal Bell"])])

# Seg 3 (Gandhar, cap 35), Route 110: Pokefan Isabel -> MICHELLE.
# (Note: the Winstrate Vicky is also renamed MICHELLE.)
SLOT["F6"] = "TRAINER_ISABEL_1"
T["F6"] = ("Michelle", "", [
 ("Clefairy", 28, "Eviolite",     "Magic Guard", ["Disarming Voice", "Sing", "Life Dew", "Charm"]),
 ("Marill",   29, "Mystic Water", "Thick Fat",   ["Bubble Beam", "Rollout", "Defense Curl", "Aqua Ring"]),
 ("Servine",  30, "Miracle Seed", "Overgrow",    ["Leaf Blade", "Slam", "Leech Seed", "Coil"])])

# Seg 7 (Myko & Tiff, cap 69), Route 123: Cooltrainer Wendy -> BROOKLYNN. Semi-competitive, Garchomp ace (no Mega).
SLOT["F7"] = "TRAINER_WENDY"
T["F7"] = ("Brooklynn", "", [
 ("Rotom-Wash",  62, "Mystic Water",  "Levitate",   ["Hydro Pump", "Volt Switch", "Will-O-Wisp", "Thunderbolt"]),
 ("Corviknight", 62, "Sharp Beak",    "Pressure",   ["Brave Bird", "Body Press", "Roost", "Bulk Up"]),
 ("Volcarona",   63, "Silver Powder", "Flame Body", ["Quiver Dance", "Fiery Dance", "Bug Buzz", "Giga Drain"]),
 ("Kingambit",   63, "Black Glasses", "Defiant",    ["Kowtow Cleave", "Iron Head", "Sucker Punch", "Swords Dance"]),
 ("Garchomp",    64, "Dragon Fang",   "Rough Skin", ["Earthquake", "Dragon Claw", "Stone Edge", "Swords Dance"])])

# Seg 7 since 1.0.8 (sea open before Myko & Tiff; levels -6). Route 128: Cooltrainer Ruben -> TRISTAN. Garchomp ace (no Mega).
SLOT["F8"] = "TRAINER_RUBEN"
T["F8"] = ("Tristan", "", [
 ("Clawitzer", 60, "Mystic Water", "Mega Launcher", ["Water Pulse", "Dark Pulse", "Aura Sphere", "Dragon Pulse"]),
 ("Chandelure", 60, "Charcoal", "Flash Fire", ["Shadow Ball", "Flamethrower", "Energy Ball", "Calm Mind"]),
 ("Mimikyu", 61, "Spell Tag", "Disguise", ["Play Rough", "Shadow Claw", "Shadow Sneak", "Swords Dance"]),
 ("Zeraora", 62, "Magnet", "Volt Absorb", ["Plasma Fists", "Close Combat", "Knock Off", "Bulk Up"]),
 ("Garchomp", 63, "Soft Sand", "Rough Skin", ["Earthquake", "Dragon Claw", "Fire Fang", "Swords Dance"])])

# Seg 8 (Meggie, cap 75), Route 128: Fisherman Wayne -> WYNN (Heston 2026-12-02). Kip's high school
# best bud with Tristan; studying construction management; always down for a bite. Mew ace (no Mega).
SLOT["F9"] = "TRAINER_WAYNE"
T["F9"] = ("Wynn", "", [
 ("Whimsicott", 60, "Miracle Seed", "Prankster", ["Moonblast", "Energy Ball", "Tailwind", "Encore"]),
 ("Sylveon", 61, "Fairy Feather", "Pixilate", ["Hyper Voice", "Shadow Ball", "Calm Mind", "Psyshock"]),
 ("Zoroark-Hisui", 61, "Spell Tag", "Illusion", ["Bitter Malice", "Hyper Voice", "Focus Blast", "Nasty Plot"]),
 ("Snorlax", 62, "Sitrus Berry", "Thick Fat", ["Body Slam", "Crunch", "High Horsepower", "Curse"]),
 ("Mew", 63, "Twisted Spoon", "Synchronize", ["Psychic", "Aura Sphere", "Flamethrower", "Nasty Plot"])])

# Seg 2 (Brian, cap 27), Route 116: School Kid KAREN keeps her vanilla slot and name (Heston 2026-12-02).
# Maushold is under its normal evolution level on purpose (his pick); no Population Bomb this early.
SLOT["F10"] = "TRAINER_KAREN_1"
T["F10"] = ("Karen", "", [
 ("Cutiefly", 18, "Silver Powder", "Shield Dust", ["Fairy Wind", "Struggle Bug", "Stun Spore", "Absorb"]),
 ("Clefairy", 19, "Oran Berry",    "Magic Guard", ["Disarming Voice", "Sing", "Encore", "Pound"]),
 ("Maushold", 20, "Silk Scarf",    "Technician",  ["Double Hit", "Super Fang", "Bullet Seed", "Echoed Voice"])])

# Seg 8 (Myko & Tiff to Meggie, cap 74), Route 132: Cooltrainer Jonathan -> JACOB, the Winstrate,
# now with his real team (Heston 2026-12-02: reuse a Gym 7-8 trainer, no new fight). Scaled like
# Tristan/Wynn. Darkrai + Krookodile were Heston's picks; Tyranitar and Excadrill locked in by him
# 2026-12-02 (sandstorm theme, a nod to his desert home on Route 111).
SLOT["F11"] = "TRAINER_JONATHAN"
T["F11"] = ("Jacob (real team)", "", [
 ("Tyranitar", 60, "Smooth Rock", "Sand Stream", ["Stone Edge", "Crunch", "Earthquake", "Stealth Rock"]),
 ("Excadrill", 61, "Metal Coat", "Sand Rush", ["Iron Head", "Earthquake", "Rock Slide", "Swords Dance"]),
 ("Krookodile", 62, "Soft Sand", "Intimidate", ["Earthquake", "Knock Off", "Close Combat", "Bulk Up"]),
 ("Darkrai", 63, "Black Glasses", "Bad Dreams", ["Dark Pulse", "Sludge Bomb", "Focus Blast", "Nasty Plot"])])

# Seg 3 (Gandhar split, cap 34), Route 118 west (near Mauville): Guitarist Dalton -> BRETT
# 1.0.8 (Heston 2026-12-06): this bank is open before Gandhar, so Brett is 27-29 (was 34-36). Same team.
# (Heston 2026-12-02). High school orchestra friend; cool, passionate, into politics.
# Braviary (the eagle) is his ace. Tinkatuff and Wartortle sit at natural pre-evolution levels.
SLOT["F12"] = "TRAINER_DALTON_1"
T["F12"] = ("Brett", "", [
 ("Tinkatuff", 27, "Metal Coat",  "Mold Breaker", ["Play Rough", "Brutal Swing", "Metal Claw", "Draining Kiss"]),
 ("Wartortle", 28, "Mystic Water","Torrent",      ["Water Pulse", "Bite", "Rapid Spin", "Protect"]),
 ("Braviary",  29, "Sharp Beak",  "Sheer Force",  ["Aerial Ace", "Crush Claw", "Rock Slide", "Hone Claws"])])

# Seg 4 (Gandhar to Natalyn, cap 38), Route 113: Picnicker Sophie -> EVELYN (Heston 2026-12-02).
# Eevee @ Eviolite again (Heston's running pattern for friends).
SLOT["F13"] = "TRAINER_SOPHIE"
T["F13"] = ("Evelyn", "", [
 ("Eevee", 36, "Eviolite", "Adaptability", ["Take Down", "Bite", "Charm", "Swift"]),
 ("Sylveon", 37, "Fairy Feather", "Pixilate", ["Draining Kiss", "Swift", "Calm Mind", "Shadow Ball"]),
 ("Crocalor", 38, "Charcoal", "Blaze", ["Fire Fang", "Incinerate", "Snarl", "Hyper Voice"])])

# Seg 5 (Natalyn to Max, cap 48), Route 111 (north): Picnicker Celia -> THAO (Heston 2026-12-02).
# Eevee @ Eviolite, of course.
SLOT["F14"] = "TRAINER_CELIA"
T["F14"] = ("Thao", "", [
 ("Eevee",     41, "Eviolite",     "Adaptability", ["Take Down", "Bite", "Charm", "Quick Attack"]),
 ("Leafeon",   42, "Miracle Seed", "Leaf Guard",   ["Leaf Blade", "Quick Attack", "Swords Dance", "Bite"]),
 ("Sinistcha", 43, "Spell Tag",    "Hospitality",  ["Matcha Gotcha", "Shadow Ball", "Calm Mind", "Stun Spore"])])
