SkyPillar_4F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, CaveHole_CheckFallDownHole
	map_script MAP_SCRIPT_ON_TRANSITION, SkyPillar_4F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, SkyPillar_4F_SetHoleWarp
	.byte 0

SkyPillar_4F_OnTransition:
	call SkyPillar_EventScript_MagmaStandVisibility
	call_if_lt VAR_SKY_PILLAR_STATE, 2, SkyPillar_4F_EventScript_CleanFloor
#ifdef UBFIX
	setvar VAR_ICE_STEP_COUNT, 1
#else
	copyvar VAR_ICE_STEP_COUNT, 1, warn=FALSE
#endif
	end

SkyPillar_4F_EventScript_CleanFloor::
	setmaplayoutindex LAYOUT_SKY_PILLAR_4F_CLEAN
	return

SkyPillar_4F_SetHoleWarp:
	setstepcallback STEP_CB_CRACKED_FLOOR
	setholewarp MAP_SKY_PILLAR_3F
	end

SkyPillar_4F_EventScript_MagmaGrunt7::
	trainerbattle_single TRAINER_GRUNT_SKY_PILLAR_6, SkyPillar_4F_Text_MagmaGrunt7Intro, SkyPillar_4F_Text_MagmaGrunt7Defeat
	msgbox SkyPillar_4F_Text_MagmaGrunt7PostBattle, MSGBOX_AUTOCLOSE
	end

SkyPillar_4F_Text_MagmaGrunt7Intro:
	.string "Two floors left, kid! You'll never\n"
	.string "make it!$"

SkyPillar_4F_Text_MagmaGrunt7Defeat:
	.string "You made it past me, at least…$"

SkyPillar_4F_Text_MagmaGrunt7PostBattle:
	.string "The BOSS said this was our last\n"
	.string "stand. …Feels like it.$"

