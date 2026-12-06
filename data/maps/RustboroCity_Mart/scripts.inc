RustboroCity_Mart_MapScripts::
	.byte 0

RustboroCity_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	goto_if_unset FLAG_MET_DEVON_EMPLOYEE, RustboroCity_Mart_EventScript_PokemartBasic
	goto_if_set FLAG_MET_DEVON_EMPLOYEE, RustboroCity_Mart_EventScript_PokemartExpanded
	end

RustboroCity_Mart_EventScript_PokemartBasic::
	call RustboroCity_Mart_Pokemart_Basic_Tiered
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
RustboroCity_Mart_Pokemart_Basic:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	pokemartlistend

RustboroCity_Mart_EventScript_PokemartExpanded::
	call RustboroCity_Mart_Pokemart_Expanded_Tiered
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
RustboroCity_Mart_Pokemart_Expanded:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_REPEAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	pokemartlistend

RustboroCity_Mart_EventScript_PokefanF::
	msgbox RustboroCity_Mart_Text_BuyingHealsInCaseOfShroomish, MSGBOX_NPC
	end

RustboroCity_Mart_EventScript_Boy::
	msgbox RustboroCity_Mart_Text_ShouldBuySuperPotionsInstead, MSGBOX_NPC
	end

RustboroCity_Mart_EventScript_BugCatcher::
	msgbox RustboroCity_Mart_Text_GettingEscapeRopeJustInCase, MSGBOX_NPC
	end

RustboroCity_Mart_Text_BuyingHealsInCaseOfShroomish:
	.string "I'm buying some PARLYZ HEALS and\n"
	.string "ANTIDOTES.\p"
	.string "Just in case I run into SHROOMISH\n"
	.string "in PETALBURG WOODS.$"

RustboroCity_Mart_Text_ShouldBuySuperPotionsInstead:
	.string "My POKéMON evolved. It has a lot\n"
	.string "of HP now.\p"
	.string "I should buy SUPER POTIONS for it\n"
	.string "instead of ordinary POTIONS.\p"
	.string "…Just enough of them, though.\n"
	.string "Wealth isn't having a lot. It's\l"
	.string "needing a little.$"

RustboroCity_Mart_Text_GettingEscapeRopeJustInCase:
	.string "I'm getting an ESCAPE ROPE just in\n"
	.string "case I get lost in a cave.\p"
	.string "I just need to use it to get back to\n"
	.string "the entrance.$"


RustboroCity_Mart_Pokemart_Basic_Tiered::
	goto_if_set FLAG_BADGE08_GET, RustboroCity_Mart_Pokemart_Basic_EventScript_Badge8
	goto_if_set FLAG_BADGE07_GET, RustboroCity_Mart_Pokemart_Basic_EventScript_Badge7
	goto_if_set FLAG_BADGE06_GET, RustboroCity_Mart_Pokemart_Basic_EventScript_Badge6
	goto_if_set FLAG_BADGE05_GET, RustboroCity_Mart_Pokemart_Basic_EventScript_Badge5
	goto_if_set FLAG_BADGE04_GET, RustboroCity_Mart_Pokemart_Basic_EventScript_Badge4
	goto_if_set FLAG_BADGE03_GET, RustboroCity_Mart_Pokemart_Basic_EventScript_Badge3
	goto_if_set FLAG_BADGE02_GET, RustboroCity_Mart_Pokemart_Basic_EventScript_Badge2
	pokemart RustboroCity_Mart_Pokemart_Basic
	return

RustboroCity_Mart_Pokemart_Basic_EventScript_Badge2::
	pokemart RustboroCity_Mart_Pokemart_Basic_Badge2
	return

	.align 2
RustboroCity_Mart_Pokemart_Basic_Badge2:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Basic_EventScript_Badge3::
	pokemart RustboroCity_Mart_Pokemart_Basic_Badge3
	return

	.align 2
RustboroCity_Mart_Pokemart_Basic_Badge3:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Basic_EventScript_Badge4::
	pokemart RustboroCity_Mart_Pokemart_Basic_Badge4
	return

	.align 2
RustboroCity_Mart_Pokemart_Basic_Badge4:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Basic_EventScript_Badge5::
	pokemart RustboroCity_Mart_Pokemart_Basic_Badge5
	return

	.align 2
RustboroCity_Mart_Pokemart_Basic_Badge5:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_SCEPTILITE
	.2byte ITEM_BLAZIKENITE
	.2byte ITEM_SWAMPERTITE
	.2byte ITEM_BEEDRILLITE
	.2byte ITEM_PIDGEOTITE
	.2byte ITEM_STARAPTITE
	.2byte ITEM_AUDINITE
	.2byte ITEM_MANECTITE
	.2byte ITEM_HOUNDOOMINITE
	.2byte ITEM_CAMERUPTITE
	.2byte ITEM_SHARPEDONITE
	.2byte ITEM_GLALITITE
	.2byte ITEM_ABOMASITE
	.2byte ITEM_CHIMECHITE
	.2byte ITEM_PYROARITE
	.2byte ITEM_MEOWSTICITE
	.2byte ITEM_MALAMARITE
	.2byte ITEM_BARBARACITE
	.2byte ITEM_DRAGALGITE
	.2byte ITEM_EELEKTROSSITE
	.2byte ITEM_CRABOMINITE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Basic_EventScript_Badge6::
	pokemart RustboroCity_Mart_Pokemart_Basic_Badge6
	return

	.align 2
RustboroCity_Mart_Pokemart_Basic_Badge6:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_SCEPTILITE
	.2byte ITEM_BLAZIKENITE
	.2byte ITEM_SWAMPERTITE
	.2byte ITEM_BEEDRILLITE
	.2byte ITEM_PIDGEOTITE
	.2byte ITEM_STARAPTITE
	.2byte ITEM_AUDINITE
	.2byte ITEM_MANECTITE
	.2byte ITEM_HOUNDOOMINITE
	.2byte ITEM_CAMERUPTITE
	.2byte ITEM_SHARPEDONITE
	.2byte ITEM_GLALITITE
	.2byte ITEM_ABOMASITE
	.2byte ITEM_CHIMECHITE
	.2byte ITEM_PYROARITE
	.2byte ITEM_MEOWSTICITE
	.2byte ITEM_MALAMARITE
	.2byte ITEM_BARBARACITE
	.2byte ITEM_DRAGALGITE
	.2byte ITEM_EELEKTROSSITE
	.2byte ITEM_CRABOMINITE
	.2byte ITEM_SABLENITE
	.2byte ITEM_FROSLASSITE
	.2byte ITEM_AMPHAROSITE
	.2byte ITEM_ALTARIANITE
	.2byte ITEM_STEELIXITE
	.2byte ITEM_AGGRONITE
	.2byte ITEM_SKARMORITE
	.2byte ITEM_SCRAFTINITE
	.2byte ITEM_FALINKSITE
	.2byte ITEM_HAWLUCHANITE
	.2byte ITEM_SCOVILLAINITE
	.2byte ITEM_GLIMMORANITE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Basic_EventScript_Badge7::
	pokemart RustboroCity_Mart_Pokemart_Basic_Badge7
	return

	.align 2
RustboroCity_Mart_Pokemart_Basic_Badge7:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_SCEPTILITE
	.2byte ITEM_BLAZIKENITE
	.2byte ITEM_SWAMPERTITE
	.2byte ITEM_BEEDRILLITE
	.2byte ITEM_PIDGEOTITE
	.2byte ITEM_STARAPTITE
	.2byte ITEM_AUDINITE
	.2byte ITEM_MANECTITE
	.2byte ITEM_HOUNDOOMINITE
	.2byte ITEM_CAMERUPTITE
	.2byte ITEM_SHARPEDONITE
	.2byte ITEM_GLALITITE
	.2byte ITEM_ABOMASITE
	.2byte ITEM_CHIMECHITE
	.2byte ITEM_PYROARITE
	.2byte ITEM_MEOWSTICITE
	.2byte ITEM_MALAMARITE
	.2byte ITEM_BARBARACITE
	.2byte ITEM_DRAGALGITE
	.2byte ITEM_EELEKTROSSITE
	.2byte ITEM_CRABOMINITE
	.2byte ITEM_SABLENITE
	.2byte ITEM_FROSLASSITE
	.2byte ITEM_AMPHAROSITE
	.2byte ITEM_ALTARIANITE
	.2byte ITEM_STEELIXITE
	.2byte ITEM_AGGRONITE
	.2byte ITEM_SKARMORITE
	.2byte ITEM_SCRAFTINITE
	.2byte ITEM_FALINKSITE
	.2byte ITEM_HAWLUCHANITE
	.2byte ITEM_SCOVILLAINITE
	.2byte ITEM_GLIMMORANITE
	.2byte ITEM_VENUSAURITE
	.2byte ITEM_CHARIZARDITE_X
	.2byte ITEM_CHARIZARDITE_Y
	.2byte ITEM_BLASTOISINITE
	.2byte ITEM_MEGANIUMITE
	.2byte ITEM_FERALIGITE
	.2byte ITEM_EMBOARITE
	.2byte ITEM_CHESNAUGHTITE
	.2byte ITEM_DELPHOXITE
	.2byte ITEM_GRENINJITE
	.2byte ITEM_GARDEVOIRITE
	.2byte ITEM_GALLADITE
	.2byte ITEM_LUCARIONITE
	.2byte ITEM_LUCARIONITE_Z
	.2byte ITEM_LOPUNNITE
	.2byte ITEM_HERACRONITE
	.2byte ITEM_SCIZORITE
	.2byte ITEM_ABSOLITE
	.2byte ITEM_ABSOLITE_Z
	.2byte ITEM_CLEFABLITE
	.2byte ITEM_RAICHUNITE_X
	.2byte ITEM_RAICHUNITE_Y
	.2byte ITEM_GYARADOSITE
	.2byte ITEM_EXCADRITE
	.2byte ITEM_STARMINITE
	.2byte ITEM_BANETTITE
	.2byte ITEM_CHANDELURITE
	.2byte ITEM_DRAMPANITE
	.2byte ITEM_TATSUGIRINITE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Basic_EventScript_Badge8::
	pokemart RustboroCity_Mart_Pokemart_Basic_Badge8
	return

	.align 2
RustboroCity_Mart_Pokemart_Basic_Badge8:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_SCEPTILITE
	.2byte ITEM_BLAZIKENITE
	.2byte ITEM_SWAMPERTITE
	.2byte ITEM_BEEDRILLITE
	.2byte ITEM_PIDGEOTITE
	.2byte ITEM_STARAPTITE
	.2byte ITEM_AUDINITE
	.2byte ITEM_MANECTITE
	.2byte ITEM_HOUNDOOMINITE
	.2byte ITEM_CAMERUPTITE
	.2byte ITEM_SHARPEDONITE
	.2byte ITEM_GLALITITE
	.2byte ITEM_ABOMASITE
	.2byte ITEM_CHIMECHITE
	.2byte ITEM_PYROARITE
	.2byte ITEM_MEOWSTICITE
	.2byte ITEM_MALAMARITE
	.2byte ITEM_BARBARACITE
	.2byte ITEM_DRAGALGITE
	.2byte ITEM_EELEKTROSSITE
	.2byte ITEM_CRABOMINITE
	.2byte ITEM_SABLENITE
	.2byte ITEM_FROSLASSITE
	.2byte ITEM_AMPHAROSITE
	.2byte ITEM_ALTARIANITE
	.2byte ITEM_STEELIXITE
	.2byte ITEM_AGGRONITE
	.2byte ITEM_SKARMORITE
	.2byte ITEM_SCRAFTINITE
	.2byte ITEM_FALINKSITE
	.2byte ITEM_HAWLUCHANITE
	.2byte ITEM_SCOVILLAINITE
	.2byte ITEM_GLIMMORANITE
	.2byte ITEM_VENUSAURITE
	.2byte ITEM_CHARIZARDITE_X
	.2byte ITEM_CHARIZARDITE_Y
	.2byte ITEM_BLASTOISINITE
	.2byte ITEM_MEGANIUMITE
	.2byte ITEM_FERALIGITE
	.2byte ITEM_EMBOARITE
	.2byte ITEM_CHESNAUGHTITE
	.2byte ITEM_DELPHOXITE
	.2byte ITEM_GRENINJITE
	.2byte ITEM_GARDEVOIRITE
	.2byte ITEM_GALLADITE
	.2byte ITEM_LUCARIONITE
	.2byte ITEM_LUCARIONITE_Z
	.2byte ITEM_LOPUNNITE
	.2byte ITEM_HERACRONITE
	.2byte ITEM_SCIZORITE
	.2byte ITEM_ABSOLITE
	.2byte ITEM_ABSOLITE_Z
	.2byte ITEM_CLEFABLITE
	.2byte ITEM_RAICHUNITE_X
	.2byte ITEM_RAICHUNITE_Y
	.2byte ITEM_GYARADOSITE
	.2byte ITEM_EXCADRITE
	.2byte ITEM_STARMINITE
	.2byte ITEM_BANETTITE
	.2byte ITEM_CHANDELURITE
	.2byte ITEM_DRAMPANITE
	.2byte ITEM_TATSUGIRINITE
	.2byte ITEM_ALAKAZITE
	.2byte ITEM_GENGARITE
	.2byte ITEM_MAWILITE
	.2byte ITEM_MEDICHAMITE
	.2byte ITEM_TYRANITARITE
	.2byte ITEM_SALAMENCITE
	.2byte ITEM_METAGROSSITE
	.2byte ITEM_GARCHOMPITE
	.2byte ITEM_GARCHOMPITE_Z
	.2byte ITEM_DRAGONINITE
	.2byte ITEM_BAXCALIBRITE
	.2byte ITEM_SLOWBRONITE
	.2byte ITEM_GOLURKITE
	.2byte ITEM_GOLISOPITE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Expanded_Tiered::
	goto_if_set FLAG_BADGE08_GET, RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge8
	goto_if_set FLAG_BADGE07_GET, RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge7
	goto_if_set FLAG_BADGE06_GET, RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge6
	goto_if_set FLAG_BADGE05_GET, RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge5
	goto_if_set FLAG_BADGE04_GET, RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge4
	goto_if_set FLAG_BADGE03_GET, RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge3
	goto_if_set FLAG_BADGE02_GET, RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge2
	pokemart RustboroCity_Mart_Pokemart_Expanded
	return

RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge2::
	pokemart RustboroCity_Mart_Pokemart_Expanded_Badge2
	return

	.align 2
RustboroCity_Mart_Pokemart_Expanded_Badge2:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_REPEAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge3::
	pokemart RustboroCity_Mart_Pokemart_Expanded_Badge3
	return

	.align 2
RustboroCity_Mart_Pokemart_Expanded_Badge3:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_REPEAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge4::
	pokemart RustboroCity_Mart_Pokemart_Expanded_Badge4
	return

	.align 2
RustboroCity_Mart_Pokemart_Expanded_Badge4:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_REPEAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge5::
	pokemart RustboroCity_Mart_Pokemart_Expanded_Badge5
	return

	.align 2
RustboroCity_Mart_Pokemart_Expanded_Badge5:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_REPEAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_SCEPTILITE
	.2byte ITEM_BLAZIKENITE
	.2byte ITEM_SWAMPERTITE
	.2byte ITEM_BEEDRILLITE
	.2byte ITEM_PIDGEOTITE
	.2byte ITEM_STARAPTITE
	.2byte ITEM_AUDINITE
	.2byte ITEM_MANECTITE
	.2byte ITEM_HOUNDOOMINITE
	.2byte ITEM_CAMERUPTITE
	.2byte ITEM_SHARPEDONITE
	.2byte ITEM_GLALITITE
	.2byte ITEM_ABOMASITE
	.2byte ITEM_CHIMECHITE
	.2byte ITEM_PYROARITE
	.2byte ITEM_MEOWSTICITE
	.2byte ITEM_MALAMARITE
	.2byte ITEM_BARBARACITE
	.2byte ITEM_DRAGALGITE
	.2byte ITEM_EELEKTROSSITE
	.2byte ITEM_CRABOMINITE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge6::
	pokemart RustboroCity_Mart_Pokemart_Expanded_Badge6
	return

	.align 2
RustboroCity_Mart_Pokemart_Expanded_Badge6:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_REPEAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_SCEPTILITE
	.2byte ITEM_BLAZIKENITE
	.2byte ITEM_SWAMPERTITE
	.2byte ITEM_BEEDRILLITE
	.2byte ITEM_PIDGEOTITE
	.2byte ITEM_STARAPTITE
	.2byte ITEM_AUDINITE
	.2byte ITEM_MANECTITE
	.2byte ITEM_HOUNDOOMINITE
	.2byte ITEM_CAMERUPTITE
	.2byte ITEM_SHARPEDONITE
	.2byte ITEM_GLALITITE
	.2byte ITEM_ABOMASITE
	.2byte ITEM_CHIMECHITE
	.2byte ITEM_PYROARITE
	.2byte ITEM_MEOWSTICITE
	.2byte ITEM_MALAMARITE
	.2byte ITEM_BARBARACITE
	.2byte ITEM_DRAGALGITE
	.2byte ITEM_EELEKTROSSITE
	.2byte ITEM_CRABOMINITE
	.2byte ITEM_SABLENITE
	.2byte ITEM_FROSLASSITE
	.2byte ITEM_AMPHAROSITE
	.2byte ITEM_ALTARIANITE
	.2byte ITEM_STEELIXITE
	.2byte ITEM_AGGRONITE
	.2byte ITEM_SKARMORITE
	.2byte ITEM_SCRAFTINITE
	.2byte ITEM_FALINKSITE
	.2byte ITEM_HAWLUCHANITE
	.2byte ITEM_SCOVILLAINITE
	.2byte ITEM_GLIMMORANITE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge7::
	pokemart RustboroCity_Mart_Pokemart_Expanded_Badge7
	return

	.align 2
RustboroCity_Mart_Pokemart_Expanded_Badge7:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_REPEAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_SCEPTILITE
	.2byte ITEM_BLAZIKENITE
	.2byte ITEM_SWAMPERTITE
	.2byte ITEM_BEEDRILLITE
	.2byte ITEM_PIDGEOTITE
	.2byte ITEM_STARAPTITE
	.2byte ITEM_AUDINITE
	.2byte ITEM_MANECTITE
	.2byte ITEM_HOUNDOOMINITE
	.2byte ITEM_CAMERUPTITE
	.2byte ITEM_SHARPEDONITE
	.2byte ITEM_GLALITITE
	.2byte ITEM_ABOMASITE
	.2byte ITEM_CHIMECHITE
	.2byte ITEM_PYROARITE
	.2byte ITEM_MEOWSTICITE
	.2byte ITEM_MALAMARITE
	.2byte ITEM_BARBARACITE
	.2byte ITEM_DRAGALGITE
	.2byte ITEM_EELEKTROSSITE
	.2byte ITEM_CRABOMINITE
	.2byte ITEM_SABLENITE
	.2byte ITEM_FROSLASSITE
	.2byte ITEM_AMPHAROSITE
	.2byte ITEM_ALTARIANITE
	.2byte ITEM_STEELIXITE
	.2byte ITEM_AGGRONITE
	.2byte ITEM_SKARMORITE
	.2byte ITEM_SCRAFTINITE
	.2byte ITEM_FALINKSITE
	.2byte ITEM_HAWLUCHANITE
	.2byte ITEM_SCOVILLAINITE
	.2byte ITEM_GLIMMORANITE
	.2byte ITEM_VENUSAURITE
	.2byte ITEM_CHARIZARDITE_X
	.2byte ITEM_CHARIZARDITE_Y
	.2byte ITEM_BLASTOISINITE
	.2byte ITEM_MEGANIUMITE
	.2byte ITEM_FERALIGITE
	.2byte ITEM_EMBOARITE
	.2byte ITEM_CHESNAUGHTITE
	.2byte ITEM_DELPHOXITE
	.2byte ITEM_GRENINJITE
	.2byte ITEM_GARDEVOIRITE
	.2byte ITEM_GALLADITE
	.2byte ITEM_LUCARIONITE
	.2byte ITEM_LUCARIONITE_Z
	.2byte ITEM_LOPUNNITE
	.2byte ITEM_HERACRONITE
	.2byte ITEM_SCIZORITE
	.2byte ITEM_ABSOLITE
	.2byte ITEM_ABSOLITE_Z
	.2byte ITEM_CLEFABLITE
	.2byte ITEM_RAICHUNITE_X
	.2byte ITEM_RAICHUNITE_Y
	.2byte ITEM_GYARADOSITE
	.2byte ITEM_EXCADRITE
	.2byte ITEM_STARMINITE
	.2byte ITEM_BANETTITE
	.2byte ITEM_CHANDELURITE
	.2byte ITEM_DRAMPANITE
	.2byte ITEM_TATSUGIRINITE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

RustboroCity_Mart_Pokemart_Expanded_EventScript_Badge8::
	pokemart RustboroCity_Mart_Pokemart_Expanded_Badge8
	return

	.align 2
RustboroCity_Mart_Pokemart_Expanded_Badge8:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_REPEAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_SCEPTILITE
	.2byte ITEM_BLAZIKENITE
	.2byte ITEM_SWAMPERTITE
	.2byte ITEM_BEEDRILLITE
	.2byte ITEM_PIDGEOTITE
	.2byte ITEM_STARAPTITE
	.2byte ITEM_AUDINITE
	.2byte ITEM_MANECTITE
	.2byte ITEM_HOUNDOOMINITE
	.2byte ITEM_CAMERUPTITE
	.2byte ITEM_SHARPEDONITE
	.2byte ITEM_GLALITITE
	.2byte ITEM_ABOMASITE
	.2byte ITEM_CHIMECHITE
	.2byte ITEM_PYROARITE
	.2byte ITEM_MEOWSTICITE
	.2byte ITEM_MALAMARITE
	.2byte ITEM_BARBARACITE
	.2byte ITEM_DRAGALGITE
	.2byte ITEM_EELEKTROSSITE
	.2byte ITEM_CRABOMINITE
	.2byte ITEM_SABLENITE
	.2byte ITEM_FROSLASSITE
	.2byte ITEM_AMPHAROSITE
	.2byte ITEM_ALTARIANITE
	.2byte ITEM_STEELIXITE
	.2byte ITEM_AGGRONITE
	.2byte ITEM_SKARMORITE
	.2byte ITEM_SCRAFTINITE
	.2byte ITEM_FALINKSITE
	.2byte ITEM_HAWLUCHANITE
	.2byte ITEM_SCOVILLAINITE
	.2byte ITEM_GLIMMORANITE
	.2byte ITEM_VENUSAURITE
	.2byte ITEM_CHARIZARDITE_X
	.2byte ITEM_CHARIZARDITE_Y
	.2byte ITEM_BLASTOISINITE
	.2byte ITEM_MEGANIUMITE
	.2byte ITEM_FERALIGITE
	.2byte ITEM_EMBOARITE
	.2byte ITEM_CHESNAUGHTITE
	.2byte ITEM_DELPHOXITE
	.2byte ITEM_GRENINJITE
	.2byte ITEM_GARDEVOIRITE
	.2byte ITEM_GALLADITE
	.2byte ITEM_LUCARIONITE
	.2byte ITEM_LUCARIONITE_Z
	.2byte ITEM_LOPUNNITE
	.2byte ITEM_HERACRONITE
	.2byte ITEM_SCIZORITE
	.2byte ITEM_ABSOLITE
	.2byte ITEM_ABSOLITE_Z
	.2byte ITEM_CLEFABLITE
	.2byte ITEM_RAICHUNITE_X
	.2byte ITEM_RAICHUNITE_Y
	.2byte ITEM_GYARADOSITE
	.2byte ITEM_EXCADRITE
	.2byte ITEM_STARMINITE
	.2byte ITEM_BANETTITE
	.2byte ITEM_CHANDELURITE
	.2byte ITEM_DRAMPANITE
	.2byte ITEM_TATSUGIRINITE
	.2byte ITEM_ALAKAZITE
	.2byte ITEM_GENGARITE
	.2byte ITEM_MAWILITE
	.2byte ITEM_MEDICHAMITE
	.2byte ITEM_TYRANITARITE
	.2byte ITEM_SALAMENCITE
	.2byte ITEM_METAGROSSITE
	.2byte ITEM_GARCHOMPITE
	.2byte ITEM_GARCHOMPITE_Z
	.2byte ITEM_DRAGONINITE
	.2byte ITEM_BAXCALIBRITE
	.2byte ITEM_SLOWBRONITE
	.2byte ITEM_GOLURKITE
	.2byte ITEM_GOLISOPITE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend
