# Victory Road puzzle trainers (drafted 2026-12-01). Same format as friends-sets-draft.py:
# (Pokemon, level, item, ability, moves). All IVs 31, neutral natures (no Nature lines).
# All 16 are vanilla Cooltrainers (singles); names unchanged. Each team is built around one strategy.
# 16 of Heston's 20 strategies, picked at random (dropped: dual screens, Baton Pass, Contrary, Belly Drum).
# First 8 trainers (1F + start of B1F): 4 Pokemon, Lv 80-84. Last 8: 5 Pokemon, Lv 84-88.
# Items: 2 per team (regular-trainer rule). Only item-dependent strategies break it:
# Michelle (Orbs) and Julie (Trick items). Weather rocks count toward the 2.
T = {}
SLOT = {}
STRAT = {}

# ---------- First 8: 4 Pokemon ----------
SLOT["V1"] = "TRAINER_EDGAR"; STRAT["V1"] = "Sun"
T["V1"] = ("Edgar", "", [
 ("Torkoal",        80, "Heat Rock",    "Drought",     ["Lava Plume", "Solar Beam", "Yawn", "Stealth Rock"]),
 ("Venusaur",       80, "",             "Chlorophyll", ["Solar Beam", "Sludge Bomb", "Growth", "Synthesis"]),
 ("Heliolisk",      80, "",             "Solar Power", ["Thunderbolt", "Weather Ball", "Grass Knot", "Volt Switch"]),
 ("Lilligant-Hisui",81, "Miracle Seed", "Chlorophyll", ["Close Combat", "Leaf Blade", "Victory Dance", "Ice Spinner"])])

SLOT["V2"] = "TRAINER_ALBERT"; STRAT["V2"] = "Grassy Terrain"
T["V2"] = ("Albert", "", [
 ("Rillaboom", 81, "Miracle Seed", "Grassy Surge",  ["Grassy Glide", "Wood Hammer", "Knock Off", "U-turn"]),
 ("Breloom",   80, "",             "Technician",    ["Mach Punch", "Bullet Seed", "Spore", "Rock Tomb"]),
 ("Amoonguss", 80, "Rocky Helmet", "Regenerator",   ["Giga Drain", "Sludge Bomb", "Stun Spore", "Synthesis"]),
 ("Hydrapple", 80, "",             "Regenerator",   ["Dragon Pulse", "Giga Drain", "Earth Power", "Nasty Plot"])])

SLOT["V3"] = "TRAINER_HOPE"; STRAT["V3"] = "Tailwind"
T["V3"] = ("Hope", "", [
 ("Whimsicott", 81, "",            "Prankster",  ["Tailwind", "Moonblast", "Energy Ball", "Memento"]),
 ("Talonflame", 81, "",            "Gale Wings", ["Tailwind", "Brave Bird", "Flare Blitz", "U-turn"]),
 ("Haxorus",    81, "Dragon Fang", "Mold Breaker", ["Dragon Claw", "Earthquake", "Poison Jab", "Iron Tail"]),
 ("Kleavor",    82, "Hard Stone",  "Sharpness",  ["Stone Axe", "X-Scissor", "Close Combat", "Night Slash"])])

SLOT["V4"] = "TRAINER_QUINCY"; STRAT["V4"] = "Rain"
T["V4"] = ("Quincy", "", [
 ("Politoed",    81, "Damp Rock",    "Drizzle",    ["Hydro Pump", "Ice Beam", "Hypnosis", "Rain Dance"]),
 ("Ludicolo",    81, "",             "Swift Swim", ["Surf", "Giga Drain", "Ice Beam", "Fake Out"]),
 ("Toxicroak",   81, "",             "Dry Skin",   ["Drain Punch", "Gunk Shot", "Sucker Punch", "Ice Punch"]),
 ("Barraskewda", 82, "Mystic Water", "Swift Swim", ["Liquidation", "Close Combat", "Psychic Fangs", "Crunch"])])

SLOT["V5"] = "TRAINER_KATELYNN"; STRAT["V5"] = "Encore and Taunt"
T["V5"] = ("Katelynn", "", [
 ("Liepard",     82, "",               "Prankster", ["Encore", "Foul Play", "Thunder Wave", "U-turn"]),
 ("Grimmsnarl",  82, "",               "Prankster", ["Taunt", "Spirit Break", "Darkest Lariat", "Thunder Wave"]),
 ("Weavile",     82, "Never-Melt Ice", "Pressure",  ["Knock Off", "Ice Spinner", "Ice Shard", "Low Kick"]),
 ("Meowscarada", 83, "Miracle Seed",   "Overgrow",  ["Flower Trick", "Play Rough", "U-turn", "Sucker Punch"])])

SLOT["V6"] = "TRAINER_SAMUEL"; STRAT["V6"] = "Gravity"
T["V6"] = ("Samuel", "", [
 ("Sigilyph",   82, "",            "Magic Guard",  ["Gravity", "Hypnosis", "Air Slash", "Psychic"]),
 ("Mamoswine",  82, "",            "Thick Fat",    ["Earthquake", "Icicle Crash", "Stone Edge", "Ice Shard"]),
 ("Electivire", 82, "Magnet",      "Motor Drive",  ["Thunder", "Cross Chop", "Ice Punch", "Earthquake"]),
 ("Dragonite",  83, "Dragon Fang", "Inner Focus",  ["Dragon Claw", "Dynamic Punch", "Earthquake", "Extreme Speed"])])

SLOT["V7"] = "TRAINER_SHANNON"; STRAT["V7"] = "Hazards and phazing"
T["V7"] = ("Shannon", "", [
 ("Garganacl",    83, "",             "Purifying Salt", ["Stealth Rock", "Salt Cure", "Body Press", "Recover"]),
 ("Skarmory",     83, "Rocky Helmet", "Sturdy",         ["Spikes", "Whirlwind", "Brave Bird", "Roost"]),
 ("Glimmora",     83, "",             "Toxic Debris",   ["Power Gem", "Sludge Wave", "Mortal Spin", "Earth Power"]),
 ("Goodra-Hisui", 84, "Metal Coat",   "Gooey",          ["Dragon Tail", "Heavy Slam", "Fire Blast", "Thunderbolt"])])

SLOT["V8"] = "TRAINER_MICHELLE"; STRAT["V8"] = "Status abusers (item-dependent: Orbs)"
T["V8"] = ("Michelle", "", [
 ("Heracross", 83, "Flame Orb", "Guts",        ["Close Combat", "Megahorn", "Facade", "Stone Edge"]),
 ("Drifblim",  83, "Flame Orb", "Flare Boost", ["Shadow Ball", "Air Slash", "Thunderbolt", "Calm Mind"]),
 ("Zangoose",  83, "Toxic Orb", "Toxic Boost", ["Facade", "Close Combat", "Night Slash", "Quick Attack"]),
 ("Ursaluna",  84, "Flame Orb", "Guts",        ["Facade", "Headlong Rush", "Crunch", "Swords Dance"])])

# ---------- Last 8: 5 Pokemon ----------
SLOT["V9"] = "TRAINER_MITCHELL"; STRAT["V9"] = "Sticky Web"
T["V9"] = ("Mitchell", "", [
 ("Ribombee",        84, "",            "Shield Dust",  ["Sticky Web", "Moonblast", "Stun Spore", "U-turn"]),
 ("Galvantula",      84, "",            "Compound Eyes",["Thunder", "Bug Buzz", "Energy Ball", "Volt Switch"]),
 ("Lycanroc",        84, "",            "Keen Eye",     ["Accelerock", "Stone Edge", "Close Combat", "Psychic Fangs"]),
 ("Cinderace",       84, "Charcoal",    "Blaze",        ["Pyro Ball", "Low Kick", "Sucker Punch", "U-turn"]),
 ("Noivern",         85, "Dragon Fang", "Infiltrator",  ["Boomburst", "Dragon Pulse", "Flamethrower", "Hurricane"])])

SLOT["V10"] = "TRAINER_HALLE"; STRAT["V10"] = "Snow and Aurora Veil"
T["V10"] = ("Halle", "", [
 ("Abomasnow",      84, "Icy Rock",       "Snow Warning", ["Aurora Veil", "Blizzard", "Wood Hammer", "Ice Shard"]),
 ("Beartic",        84, "",               "Slush Rush",   ["Icicle Crash", "Close Combat", "Aqua Jet", "Swords Dance"]),
 ("Arctozolt",      84, "",               "Slush Rush",   ["Bolt Beak", "Blizzard", "Low Kick", "Stone Edge"]),
 ("Sandslash-Alola",84, "",               "Slush Rush",   ["Triple Axel", "Iron Head", "Earthquake", "Rapid Spin"]),
 ("Cetitan",        85, "Never-Melt Ice", "Slush Rush",   ["Ice Spinner", "Earthquake", "Heavy Slam", "Liquidation"])])

SLOT["V11"] = "TRAINER_VITO"; STRAT["V11"] = "Psychic Terrain"
T["V11"] = ("Vito", "", [
 ("Indeedee",  85, "Terrain Extender", "Psychic Surge", ["Expanding Force", "Shadow Ball", "Energy Ball", "Calm Mind"]),
 ("Espeon",    85, "",                 "Magic Bounce",  ["Expanding Force", "Dazzling Gleam", "Morning Sun", "Calm Mind"]),
 ("Gallade",   85, "",                 "Sharpness",     ["Psycho Cut", "Sacred Sword", "Leaf Blade", "Night Slash"]),
 ("Bruxish",   85, "",                 "Strong Jaw",    ["Psychic Fangs", "Wave Crash", "Crunch", "Ice Fang"]),
 ("Armarouge", 86, "Twisted Spoon",    "Flash Fire",    ["Armor Cannon", "Expanding Force", "Aura Sphere", "Calm Mind"])])

SLOT["V12"] = "TRAINER_OWEN"; STRAT["V12"] = "Unaware walls"
T["V12"] = ("Owen", "", [
 ("Quagsire",  85, "",             "Unaware",     ["Earthquake", "Liquidation", "Toxic", "Recover"]),
 ("Clodsire",  85, "",             "Unaware",     ["Poison Jab", "Earthquake", "Toxic Spikes", "Recover"]),
 ("Toxapex",   85, "",             "Regenerator", ["Scald", "Toxic", "Haze", "Recover"]),
 ("Mandibuzz", 85, "Rocky Helmet", "Overcoat",    ["Foul Play", "Roost", "U-turn", "Taunt"]),
 ("Dondozo",   86, "Sitrus Berry", "Unaware",     ["Wave Crash", "Body Press", "Curse", "Rest"])])

SLOT["V13"] = "TRAINER_CAROLINE"; STRAT["V13"] = "Destiny Bond and Perish Body"
T["V13"] = ("Caroline", "", [
 ("Froslass",   86, "",          "Cursed Body", ["Destiny Bond", "Shadow Ball", "Ice Beam", "Will-O-Wisp"]),
 ("Cursola",    86, "Spell Tag", "Perish Body", ["Shadow Ball", "Power Gem", "Strength Sap", "Hydro Pump"]),
 ("Pyukumuku",  86, "",          "Innards Out", ["Toxic", "Recover", "Counter", "Mirror Coat"]),
 ("Dusknoir",   86, "",          "Pressure",    ["Poltergeist", "Shadow Sneak", "Earthquake", "Destiny Bond"]),
 ("Houndstone", 87, "Spell Tag", "Fluffy",      ["Last Respects", "Play Rough", "Crunch", "Will-O-Wisp"])])

SLOT["V14"] = "TRAINER_JULIE"; STRAT["V14"] = "Trick with bad items (item-dependent)"
T["V14"] = ("Julie", "", [
 ("Klefki",        86, "Sticky Barb", "Prankster", ["Switcheroo", "Play Rough", "Thunder Wave", "Foul Play"]),
 ("Delphox",       86, "Flame Orb",   "Magician",  ["Trick", "Flamethrower", "Psyshock", "Grass Knot"]),
 ("Lopunny",       86, "Iron Ball",   "Klutz",     ["Switcheroo", "High Jump Kick", "Return", "Fake Out"]),
 ("Mr. Rime",      86, "Lagging Tail","Screen Cleaner", ["Trick", "Freeze-Dry", "Psychic", "Focus Blast"]),
 ("Slowking-Galar",87, "Toxic Orb",   "Regenerator", ["Trick", "Sludge Bomb", "Psychic", "Flamethrower"])])

SLOT["V15"] = "TRAINER_FELIX"; STRAT["V15"] = "Perish Song trap"
T["V15"] = ("Felix", "", [
 ("Gengar",     87, "",             "Cursed Body",  ["Mean Look", "Perish Song", "Shadow Ball", "Protect"]),
 ("Altaria",    87, "",             "Natural Cure", ["Perish Song", "Dragon Pulse", "Roost", "Protect"]),
 ("Lapras",     87, "Sitrus Berry", "Water Absorb", ["Perish Song", "Freeze-Dry", "Hydro Pump", "Protect"]),
 ("Gothitelle", 87, "",             "Shadow Tag",   ["Psychic", "Thunderbolt", "Protect", "Calm Mind"]),
 ("Aegislash",  88, "Spell Tag",    "Stance Change",["King's Shield", "Shadow Ball", "Shadow Sneak", "Sacred Sword"])])

SLOT["V16"] = "TRAINER_DIANNE"; STRAT["V16"] = "Trick Room"
T["V16"] = ("Dianne", "", [
 ("Hatterene",  87, "",           "Magic Bounce", ["Trick Room", "Psychic", "Draining Kiss", "Shadow Ball"]),
 ("Reuniclus",  87, "",           "Magic Guard",  ["Trick Room", "Psyshock", "Focus Blast", "Recover"]),
 ("Conkeldurr", 87, "",           "Iron Fist",    ["Drain Punch", "Mach Punch", "Ice Punch", "Knock Off"]),
 ("Rhyperior",  87, "Hard Stone", "Solid Rock",   ["Earthquake", "Stone Edge", "Megahorn", "Ice Punch"]),
 ("Copperajah", 88, "Metal Coat", "Sheer Force",  ["Iron Head", "High Horsepower", "Play Rough", "Rock Slide"])])
