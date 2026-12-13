SkyPillar_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SkyPillar_1F_OnTransition
	.byte 0

SkyPillar_1F_OnTransition:
	call SkyPillar_EventScript_MagmaStandVisibility
	call_if_lt VAR_SKY_PILLAR_STATE, 2, SkyPillar_1F_EventScript_CleanFloor
	end

SkyPillar_1F_EventScript_CleanFloor::
	setmaplayoutindex LAYOUT_SKY_PILLAR_1F_CLEAN
	return

SkyPillar_1F_EventScript_MagmaGrunt4::
	trainerbattle_single TRAINER_GRUNT_SKY_PILLAR_3, SkyPillar_1F_Text_MagmaGrunt4Intro, SkyPillar_1F_Text_MagmaGrunt4Defeat
	msgbox SkyPillar_1F_Text_MagmaGrunt4PostBattle, MSGBOX_AUTOCLOSE
	end

SkyPillar_1F_Text_MagmaGrunt4Intro:
	.string "A thousand-year-old tower, and I'm\n"
	.string "stuck guarding the stairs!$"

SkyPillar_1F_Text_MagmaGrunt4Defeat:
	.string "The stairs… are yours…$"

SkyPillar_1F_Text_MagmaGrunt4PostBattle:
	.string "Who are all these LEADERS? Did you\n"
	.string "invite the whole region?!$"

SkyPillar_1F_EventScript_SalmanGrunt::
	lock
	msgbox SkyPillar_1F_Text_SalmanGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_1F_Text_SalmanGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "This guy came all the way from\n"
	.string "SAUDI ARABIA for this?! Who does\l"
	.string "that?!$"

SkyPillar_1F_EventScript_Salman::
	lock
	msgbox SkyPillar_1F_Text_Salman, MSGBOX_DEFAULT
	release
	end

SkyPillar_1F_Text_Salman:
	.string "SALMAN: My friend! These stones\n"
	.string "have stood for a thousand years.\p"
	.string "They will not fall today. Go!$"

SkyPillar_1F_EventScript_BrianGrunt::
	lock
	msgbox SkyPillar_1F_Text_BrianGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_1F_Text_BrianGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "He keeps quoting generals at me!\n"
	.string "Stop it! I can't concentrate!$"

SkyPillar_1F_EventScript_Brian::
	lock
	msgbox SkyPillar_1F_Text_Brian, MSGBOX_DEFAULT
	release
	end

SkyPillar_1F_Text_Brian:
	.string "BRIAN: “Lead me, follow me, or get\n"
	.string "out of my way.”\p"
	.string "…Patton. Today, you lead. Go!$"

