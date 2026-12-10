SkyPillar_Entrance_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SkyPillar_Entrance_OnTransition
	.byte 0

SkyPillar_Entrance_OnTransition:
	call SkyPillar_EventScript_MagmaStandVisibility
	setflag FLAG_LANDMARK_SKY_PILLAR
	end

SkyPillar_Entrance_EventScript_MagmaGrunt1::
	trainerbattle_single TRAINER_GRUNT_UNUSED, SkyPillar_Entrance_Text_MagmaGrunt1Intro, SkyPillar_Entrance_Text_MagmaGrunt1Defeat
	msgbox SkyPillar_Entrance_Text_MagmaGrunt1PostBattle, MSGBOX_AUTOCLOSE
	end

SkyPillar_Entrance_Text_MagmaGrunt1Intro:
	.string "The BOSS said nobody climbs today!\n"
	.string "Not even his kid!$"

SkyPillar_Entrance_Text_MagmaGrunt1Defeat:
	.string "Ugh… The BOSS is gonna be mad.$"

SkyPillar_Entrance_Text_MagmaGrunt1PostBattle:
	.string "Your friends are tough… Who ARE\n"
	.string "these people?!$"

SkyPillar_Entrance_EventScript_MagmaGrunt2::
	trainerbattle_single TRAINER_GRUNT_SKY_PILLAR_1, SkyPillar_Entrance_Text_MagmaGrunt2Intro, SkyPillar_Entrance_Text_MagmaGrunt2Defeat
	msgbox SkyPillar_Entrance_Text_MagmaGrunt2PostBattle, MSGBOX_AUTOCLOSE
	end

SkyPillar_Entrance_Text_MagmaGrunt2Intro:
	.string "Your friends are holding the cave?\n"
	.string "Fine! I'll hold YOU!$"

SkyPillar_Entrance_Text_MagmaGrunt2Defeat:
	.string "I can't hold anything…$"

SkyPillar_Entrance_Text_MagmaGrunt2PostBattle:
	.string "Go on… The BOSS is waiting at the\n"
	.string "top.$"

SkyPillar_Entrance_EventScript_JacobGrunt::
	lock
	msgbox SkyPillar_Entrance_Text_JacobGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_Entrance_Text_JacobGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "Who invited the party guy?! This\n"
	.string "is a serious operation!$"

SkyPillar_Entrance_EventScript_Jacob::
	lock
	msgbox SkyPillar_Entrance_Text_Jacob, MSGBOX_DEFAULT
	release
	end

SkyPillar_Entrance_Text_Jacob:
	.string "JACOB: Yo! Heard there was a\n"
	.string "party. Didn't think it'd be this\l"
	.string "many red hoods.\p"
	.string "…We've got the cave. Go!$"

SkyPillar_Entrance_EventScript_SamiGrunt::
	lock
	msgbox SkyPillar_Entrance_Text_SamiGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_Entrance_Text_SamiGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "There's a whole HOUSE of them?!\n"
	.string "How many roommates do you people\l"
	.string "have?!$"

SkyPillar_Entrance_EventScript_Sami::
	lock
	msgbox SkyPillar_Entrance_Text_Sami, MSGBOX_DEFAULT
	release
	end

SkyPillar_Entrance_Text_Sami:
	.string "SAMI: KIP called the whole house!\n"
	.string "Go on, we'll hold the door!$"

SkyPillar_Entrance_EventScript_HoaGrunt::
	lock
	msgbox SkyPillar_Entrance_Text_HoaGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_Entrance_Text_HoaGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "I don't owe her money! …Do I?$"

SkyPillar_Entrance_EventScript_Hoa::
	lock
	msgbox SkyPillar_Entrance_Text_Hoa, MSGBOX_DEFAULT
	release
	end

SkyPillar_Entrance_Text_Hoa:
	.string "HOA: These MAGMA guys owe me money\n"
	.string "anyway.\p"
	.string "…Kidding. Mostly. Go!$"

SkyPillar_Entrance_EventScript_MichelleGrunt::
	lock
	msgbox SkyPillar_Entrance_Text_MichelleGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_Entrance_Text_MichelleGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "She keeps asking if I want to play\n"
	.string "a board game. I'm in the middle of\l"
	.string "a FIGHT!$"

SkyPillar_Entrance_EventScript_Michelle::
	lock
	msgbox SkyPillar_Entrance_Text_Michelle, MSGBOX_DEFAULT
	release
	end

SkyPillar_Entrance_Text_Michelle:
	.string "MICHELLE: I tagged along again! Is\n"
	.string "this a board game night?\p"
	.string "…No? Okay, GO!$"

SkyPillar_EventScript_MagmaStandVisibility::
	setflag FLAG_UNUSED_0x038
	call_if_eq VAR_SOOTOPOLIS_CITY_STATE, 3, SkyPillar_EventScript_ShowMagmaStand
	call_if_eq VAR_SOOTOPOLIS_CITY_STATE, 4, SkyPillar_EventScript_ShowMagmaStand
	return

SkyPillar_EventScript_ShowMagmaStand::
	clearflag FLAG_UNUSED_0x038
	return

SkyPillar_EventScript_FriendHeal::
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	return

SkyPillar_EventScript_BusyMagmaGrunt::
	lock
	msgbox SkyPillar_Text_BusyMagmaGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_Text_BusyMagmaGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!$"

