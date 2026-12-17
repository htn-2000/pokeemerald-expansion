MossdeepCity_Mart_MapScripts::
	.byte 0

MossdeepCity_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	call MossdeepCity_Mart_Pokemart_Tiered
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
MossdeepCity_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	pokemartlistend

MossdeepCity_Mart_EventScript_Woman::
	msgbox MossdeepCity_Mart_Text_ReviveIsFantastic, MSGBOX_NPC
	end

MossdeepCity_Mart_EventScript_Boy::
	msgbox MossdeepCity_Mart_Text_MaxRepelLastsLongest, MSGBOX_NPC
	end

MossdeepCity_Mart_EventScript_Sailor::
	msgbox MossdeepCity_Mart_Text_NetAndDiveBallsRare, MSGBOX_NPC
	end

MossdeepCity_Mart_Text_ReviveIsFantastic:
	.string "REVIVE is fantastic!\p"
	.string "Give it to a fainted POKéMON,\n"
	.string "and the POKéMON will arise.\p"
	.string "But be careful, REVIVE doesn't restore\n"
	.string "the used-up PP of moves.$"

MossdeepCity_Mart_Text_MaxRepelLastsLongest:
	.string "MAX REPEL keeps all weak POKéMON away.\p"
	.string "Out of all the REPEL sprays, it lasts\n"
	.string "the longest.$"

MossdeepCity_Mart_Text_NetAndDiveBallsRare:
	.string "The NET and DIVE BALLS are rare POKé\n"
	.string "BALLS that are only made in MOSSDEEP.\p"
	.string "A NET BALL is effective against\n"
	.string "BUG-type and WATER-type POKéMON.\p"
	.string "A DIVE BALL works best on POKéMON\n"
	.string "at the bottom of the sea.$"


MossdeepCity_Mart_Pokemart_Tiered::
	goto_if_set FLAG_BADGE08_GET, MossdeepCity_Mart_Pokemart_EventScript_Badge8
	goto_if_set FLAG_BADGE07_GET, MossdeepCity_Mart_Pokemart_EventScript_Badge7
	goto_if_set FLAG_BADGE06_GET, MossdeepCity_Mart_Pokemart_EventScript_Badge6
	goto_if_set FLAG_BADGE05_GET, MossdeepCity_Mart_Pokemart_EventScript_Badge5
	goto_if_set FLAG_BADGE04_GET, MossdeepCity_Mart_Pokemart_EventScript_Badge4
	goto_if_set FLAG_BADGE03_GET, MossdeepCity_Mart_Pokemart_EventScript_Badge3
	goto_if_set FLAG_BADGE02_GET, MossdeepCity_Mart_Pokemart_EventScript_Badge2
	pokemart MossdeepCity_Mart_Pokemart
	return

MossdeepCity_Mart_Pokemart_EventScript_Badge2::
	pokemart MossdeepCity_Mart_Pokemart_Badge2
	return

	.align 2
MossdeepCity_Mart_Pokemart_Badge2:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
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

MossdeepCity_Mart_Pokemart_EventScript_Badge3::
	pokemart MossdeepCity_Mart_Pokemart_Badge3
	return

	.align 2
MossdeepCity_Mart_Pokemart_Badge3:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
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

MossdeepCity_Mart_Pokemart_EventScript_Badge4::
	pokemart MossdeepCity_Mart_Pokemart_Badge4
	return

	.align 2
MossdeepCity_Mart_Pokemart_Badge4:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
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

MossdeepCity_Mart_Pokemart_EventScript_Badge5::
	pokemart MossdeepCity_Mart_Pokemart_Badge5
	return

	.align 2
MossdeepCity_Mart_Pokemart_Badge5:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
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
	.2byte ITEM_SCOLIPITE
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

MossdeepCity_Mart_Pokemart_EventScript_Badge6::
	pokemart MossdeepCity_Mart_Pokemart_Badge6
	return

	.align 2
MossdeepCity_Mart_Pokemart_Badge6:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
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
	.2byte ITEM_SCOLIPITE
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

MossdeepCity_Mart_Pokemart_EventScript_Badge7::
	pokemart MossdeepCity_Mart_Pokemart_Badge7
	return

	.align 2
MossdeepCity_Mart_Pokemart_Badge7:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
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
	.2byte ITEM_SCOLIPITE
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
	.2byte ITEM_BEAST_BALL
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
	.2byte ITEM_VICTREEBELITE
	.2byte ITEM_AERODACTYLITE
	.2byte ITEM_PINSIRITE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend

MossdeepCity_Mart_Pokemart_EventScript_Badge8::
	pokemart MossdeepCity_Mart_Pokemart_Badge8
	return

	.align 2
MossdeepCity_Mart_Pokemart_Badge8:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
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
	.2byte ITEM_SCOLIPITE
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
	.2byte ITEM_BEAST_BALL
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
	.2byte ITEM_VICTREEBELITE
	.2byte ITEM_AERODACTYLITE
	.2byte ITEM_PINSIRITE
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
	.2byte ITEM_KANGASKHANITE
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_LEEK
	.2byte ITEM_THICK_CLUB
	pokemartlistend
