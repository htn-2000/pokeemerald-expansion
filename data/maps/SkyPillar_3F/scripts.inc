SkyPillar_3F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SkyPillar_3F_OnTransition
	.byte 0

SkyPillar_3F_OnTransition:
	call SkyPillar_EventScript_MagmaStandVisibility
	call_if_lt VAR_SKY_PILLAR_STATE, 2, SkyPillar_3F_EventScript_CleanFloor
	end

SkyPillar_3F_EventScript_CleanFloor::
	setmaplayoutindex LAYOUT_SKY_PILLAR_3F_CLEAN
	return

SkyPillar_3F_EventScript_MagmaGrunt6::
	trainerbattle_single TRAINER_GRUNT_SKY_PILLAR_5, SkyPillar_3F_Text_MagmaGrunt6Intro, SkyPillar_3F_Text_MagmaGrunt6Defeat
	msgbox SkyPillar_3F_Text_MagmaGrunt6PostBattle, MSGBOX_AUTOCLOSE
	end

SkyPillar_3F_Text_MagmaGrunt6Intro:
	.string "You beat us at the SPACE CENTER.\n"
	.string "Not here!$"

SkyPillar_3F_Text_MagmaGrunt6Defeat:
	.string "Not here either…$"

SkyPillar_3F_Text_MagmaGrunt6PostBattle:
	.string "MR. TOMAS went up ahead. Somebody\n"
	.string "in a hood was chasing him.$"

SkyPillar_3F_EventScript_MaxGrunt::
	lock
	msgbox SkyPillar_3F_Text_MaxGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_3F_Text_MaxGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "He hasn't said a word in ten\n"
	.string "minutes. It's terrifying.$"

SkyPillar_3F_EventScript_Max::
	lock
	msgbox SkyPillar_3F_Text_Max, MSGBOX_DEFAULT
	release
	end

SkyPillar_3F_Text_Max:
	.string "MAX: …Go.\p"
	.string "I promised your parents I'd look\n"
	.string "out for you.\p"
	.string "…This counts.$"

SkyPillar_3F_EventScript_RaiieGrunt::
	lock
	msgbox SkyPillar_3F_Text_RaiieGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_3F_Text_RaiieGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "Every time I attack, he just\n"
	.string "blocks it. Like he's done this a\l"
	.string "thousand times.$"

SkyPillar_3F_EventScript_Raiie::
	lock
	msgbox SkyPillar_3F_Text_Raiie, MSGBOX_DEFAULT
	release
	end

SkyPillar_3F_Text_Raiie:
	.string "RAIIE: Told you. I've got your\n"
	.string "back. Like always.\p"
	.string "Go.$"

SkyPillar_3F_EventScript_MeggieGrunt::
	lock
	msgbox SkyPillar_3F_Text_MeggieGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_3F_Text_MeggieGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "She says the hooded guy ran past\n"
	.string "here like a kid on a field trip.\l"
	.string "Who IS he?!$"

SkyPillar_3F_EventScript_Meggie::
	lock
	msgbox SkyPillar_3F_Text_Meggie, MSGBOX_DEFAULT
	release
	end

SkyPillar_3F_Text_Meggie:
	.string "MEGGIE: Hey! ARIZ ran up ahead.\n"
	.string "Just like old times, huh?\p"
	.string "…Go on. He'll need you.$"

