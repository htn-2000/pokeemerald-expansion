N={}
N['JERRY_1']=(2,[("Meditite",22,"Quick Claw","Pure Power",["Force Palm","Confusion","Fake Out","Detect"]),
 ("Kadabra",22,"Twisted Spoon","Synchronize",["Psybeam","Kinesis","Reflect","Teleport"]),
 ("Monferno",23,"Charcoal","Iron Fist",["Flame Wheel","Mach Punch","Fury Swipes","Taunt"])])
N['DAWSON']=(2,[("Vulpix",22,"Charcoal","Flash Fire",["Incinerate","Quick Attack","Confuse Ray","Ember"]),
 ("Linoone",22,"Silk Scarf","Pickup",["Headbutt","Pin Missile","Covet","Tail Whip"]),
 ("Mightyena",23,"Rocky Helmet","Intimidate",["Bite","Fire Fang","Ice Fang","Howl"])])
N['LUNG']=(4,[("Shedinja",34,"Spell Tag","Wonder Guard",["Shadow Sneak","Shadow Claw","Dig","Confuse Ray"]),
 ("Frogadier",34,"Mystic Water","Torrent",["Water Pulse","Smack Down","Lick","Quick Attack"]),
 ("Crobat",34,"Poison Barb","Inner Focus",["Poison Fang","Air Cutter","Bite","Steel Wing"]),
 ("Ninjask",35,"Wide Lens","Speed Boost",["Bug Bite","Aerial Ace","Dig","Swords Dance"])])
N['CHARLOTTE']=(4,[("Shiinotic",34,"Fairy Feather","Effect Spore",["Dazzling Gleam","Giga Drain","Moonlight","Strength Sap"]),
 ("Seviper",34,"Poison Barb","Shed Skin",["Venoshock","Flamethrower","Giga Drain","Glare"]),
 ("Ludicolo",34,"Mystic Water","Swift Swim",["Bubble Beam","Giga Drain","Fake Out","Rain Dance"]),
 ("Altaria",35,"Wise Glasses","Natural Cure",["Dragon Breath","Disarming Voice","Flamethrower","Roost"])])
N['BECKY']=(5,[("Hippowdon",44,"Smooth Rock","Sand Stream",["Earthquake","Crunch","Yawn","Slack Off"]),
 ("Sandslash",44,"Soft Sand","Sand Rush",["Earthquake","Rock Slide","Brick Break","Swords Dance"]),
 ("Cacturne",44,"Black Glasses","Water Absorb",["Seed Bomb","Sucker Punch","Brick Break","Swords Dance"]),
 ("Flygon",45,"Dragon Fang","Levitate",["Dragon Claw","Earthquake","Rock Slide","Dragon Dance"])])
N['DARRIN']=(6,[("Pelipper",49,"Damp Rock","Drizzle",["Surf","Air Slash","Ice Beam","Roost"]),
 ("Tentacruel",49,"Poison Barb","Clear Body",["Sludge Wave","Surf","Ice Beam","Toxic"]),
 ("Floatzel",49,"Sea Incense","Swift Swim",["Waterfall","Ice Punch","Aqua Jet","Bulk Up"]),
 ("Gyarados",50,"Mystic Water","Intimidate",["Waterfall","Crunch","Ice Fang","Rain Dance"])])
N['DONALD']=(6,[("Beautifly",49,"Sharp Beak","Swarm",["Bug Buzz","Aerial Ace","Giga Drain","Quiver Dance"]),
 ("Galvantula",49,"Magnet","Compound Eyes",["Thunder","Bug Buzz","Giga Drain","Sticky Web"]),
 ("Heracross",49,"Black Belt","Guts",["Megahorn","Brick Break","Rock Slide","Swords Dance"]),
 ("Scizor",50,"Silver Powder","Technician",["Bullet Punch","X-Scissor","Aerial Ace","Swords Dance"])])
N['CHIP']=(6,[("Claydol",49,"Soft Sand","Levitate",["Earth Power","Psychic","Ancient Power","Cosmic Power"]),
 ("Sigilyph",49,"Sharp Beak","Magic Guard",["Air Slash","Psychic","Ice Beam","Cosmic Power"]),
 ("Golurk",49,"Spell Tag","Iron Fist",["Earthquake","Shadow Punch","Ice Punch","Curse"]),
 ("Cofagrigus",50,"Weakness Policy","Mummy",["Shadow Ball","Dark Pulse","Will-O-Wisp","Nasty Plot"])])
N['NICOLAS_1']=(9,[("Kingdra",80,"Mystic Water","Sniper",["Surf","Dragon Pulse","Ice Beam","Focus Energy"]),
 ("Flygon",80,"Soft Sand","Levitate",["Earthquake","Dragon Claw","Rock Slide","Dragon Dance"]),
 ("Altaria",81,"Sitrus Berry","Natural Cure",["Moonblast","Dragon Pulse","Flamethrower","Roost"]),
 ("Haxorus",81,"Hard Stone","Mold Breaker",["Dragon Claw","Earthquake","Rock Slide","Dragon Dance"]),
 ("Salamence",82,"Dragon Fang","Intimidate",["Dragon Claw","Earthquake","Aerial Ace","Dragon Dance"])])
PRE={'Monferno':('Chimchar',),'Kirlia':('Ralts',),'Kadabra':('Abra',),'Ninetales':('Vulpix',),'Linoone':('Zigzagoon',),'Mightyena':('Poochyena',),'Shedinja':('Nincada',),'Frogadier':('Froakie',),'Golbat':('Zubat',),'Crobat':('Golbat','Zubat'),'Ninjask':('Nincada',),'Shiinotic':('Morelull',),'Ludicolo':('Lombre','Lotad'),'Altaria':('Swablu',),'Hippowdon':('Hippopotas',),'Sandslash':('Sandshrew',),'Cacturne':('Cacnea',),'Flygon':('Vibrava','Trapinch'),'Pelipper':('Wingull',),'Tentacruel':('Tentacool',),'Floatzel':('Buizel',),'Gyarados':('Magikarp',),'Beautifly':('Silcoon','Wurmple'),'Galvantula':('Joltik',),'Scizor':('Scyther',),'Claydol':('Baltoy',),'Golurk':('Golett',),'Cofagrigus':('Yamask',),'Kingdra':('Seadra','Horsea'),'Haxorus':('Fraxure','Axew'),'Salamence':('Shelgon','Bagon')}
if __name__=='__main__':
    import sys; sys.path.insert(0,'../pb')
    from legal import check
    from core import SP,resolve
    from bosses import key
    for t,(seg,team) in N.items():
        for sp,l,it,ab,mv in team:
            s=resolve(key(sp)); bad=check(sp,l,mv,PRE.get(sp,()))
            abok=key(ab) in SP[s]['abil']
            if bad or not abok: print(t,sp,'illegal',bad,'' if abok else ('ability! '+str(SP[s]['abil'])))
    from exp import score
    for t,(seg,team) in N.items(): print(t,seg,score(team,seg,[],N=150))
