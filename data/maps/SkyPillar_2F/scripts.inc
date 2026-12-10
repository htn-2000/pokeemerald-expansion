SkyPillar_2F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, CaveHole_CheckFallDownHole
	map_script MAP_SCRIPT_ON_TRANSITION, SkyPillar_2F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, SkyPillar_2F_SetHoleWarp
	.byte 0

SkyPillar_2F_OnTransition:
	call SkyPillar_EventScript_MagmaStandVisibility
	call_if_lt VAR_SKY_PILLAR_STATE, 2, SkyPillar_2F_EventScript_CleanFloor
#ifdef UBFIX
	setvar VAR_ICE_STEP_COUNT, 1
#else
	copyvar VAR_ICE_STEP_COUNT, 1, warn=FALSE
#endif
	end

SkyPillar_2F_EventScript_CleanFloor::
	setmaplayoutindex LAYOUT_SKY_PILLAR_2F_CLEAN
	return

SkyPillar_2F_SetHoleWarp:
	setstepcallback STEP_CB_CRACKED_FLOOR
	setholewarp MAP_SKY_PILLAR_1F
	end

SkyPillar_2F_EventScript_MagmaGrunt5::
	trainerbattle_single TRAINER_GRUNT_SKY_PILLAR_4, SkyPillar_2F_Text_MagmaGrunt5Intro, SkyPillar_2F_Text_MagmaGrunt5Defeat
	msgbox SkyPillar_2F_Text_MagmaGrunt5PostBattle, MSGBOX_AUTOCLOSE
	end

SkyPillar_2F_Text_MagmaGrunt5Intro:
	.string "GROUDON's going to win this! Stand\n"
	.string "aside!$"

SkyPillar_2F_Text_MagmaGrunt5Defeat:
	.string "Guess GROUDON's on its own…$"

SkyPillar_2F_Text_MagmaGrunt5PostBattle:
	.string "Even if we win… Will the BOSS be\n"
	.string "happy?$"

SkyPillar_2F_EventScript_GandharGrunt::
	lock
	msgbox SkyPillar_2F_Text_GandharGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_2F_Text_GandharGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "He parked a motorcycle INSIDE the\n"
	.string "tower! Is that even allowed?!$"

SkyPillar_2F_EventScript_Gandhar::
	lock
	msgbox SkyPillar_2F_Text_Gandhar, MSGBOX_DEFAULT
	release
	end

SkyPillar_2F_Text_Gandhar:
	.string "GANDHAR: Ha! Rode the bike all the\n"
	.string "way out here. Worth it.\p"
	.string "Go on, I'll keep these guys busy.$"

SkyPillar_2F_EventScript_NatalynGrunt::
	lock
	msgbox SkyPillar_2F_Text_NatalynGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_2F_Text_NatalynGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "She called me a princess… I don't\n"
	.string "know how to feel about that.$"

SkyPillar_2F_EventScript_Natalyn::
	lock
	msgbox SkyPillar_2F_Text_Natalyn, MSGBOX_DEFAULT
	release
	end

SkyPillar_2F_Text_Natalyn:
	.string "NATALYN: Hewwo Princess! The\n"
	.string "party's upstairs, right?\p"
	.string "GO GO GO!$"

