SkyPillar_Top_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, SkyPillar_Top_OnResume
	map_script MAP_SCRIPT_ON_TRANSITION, SkyPillar_Top_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, SkyPillar_Top_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, SkyPillar_Top_OnFrame
	.byte 0

SkyPillar_Top_OnResume:
	call_if_set FLAG_SYS_CTRL_OBJ_DELETE, SkyPillar_Top_EventScript_TryRemoveRayquaza
	end

SkyPillar_Top_EventScript_TryRemoveRayquaza::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, Common_EventScript_NopReturn
	removeobject VAR_LAST_TALKED
	return

SkyPillar_Top_OnTransition:
	call SkyPillar_EventScript_MagmaStandVisibility
	call_if_lt VAR_SKY_PILLAR_STATE, 2, SkyPillar_Top_EventScript_SetCleanLayout
	call_if_ge VAR_SKY_PILLAR_STATE, 2, SkyPillar_Top_EventScript_TryShowRayquaza
	end

SkyPillar_Top_EventScript_SetCleanLayout::
	setmaplayoutindex LAYOUT_SKY_PILLAR_TOP_CLEAN
	setobjectmovementtype LOCALID_RAYQUAZA_SLEEPING, MOVEMENT_TYPE_FACE_DOWN
	return

SkyPillar_Top_EventScript_TryShowRayquaza::
	call_if_unset FLAG_DEFEATED_RAYQUAZA, SkyPillar_Top_EventScript_ShowRayquaza
	return

SkyPillar_Top_EventScript_ShowRayquaza::
	clearflag FLAG_HIDE_SKY_PILLAR_TOP_RAYQUAZA_STILL
	return

SkyPillar_Top_OnWarp:
	map_script_2 VAR_SKY_PILLAR_STATE, 0, SkyPillar_Top_EventScript_RayquazaFaceDown
	.2byte 0

SkyPillar_Top_EventScript_RayquazaFaceDown::
	turnobject LOCALID_RAYQUAZA_SLEEPING, DIR_SOUTH
	end

SkyPillar_Top_EventScript_Rayquaza::
	lockall
	waitse
	playmoncry SPECIES_RAYQUAZA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_RAYQUAZA, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, SkyPillar_Top_EventScript_DefeatedRayquaza
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, SkyPillar_Top_EventScript_RanFromRayquaza
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, SkyPillar_Top_EventScript_RanFromRayquaza
	setflag FLAG_DEFEATED_RAYQUAZA
	releaseall
	end

SkyPillar_Top_EventScript_DefeatedRayquaza::
	setflag FLAG_DEFEATED_RAYQUAZA
	goto SkyPillar_Top_EventScript_DefeatedRayquaza2
	end

SkyPillar_Top_EventScript_RanFromRayquaza::
	setvar VAR_0x8004, SPECIES_RAYQUAZA
	goto SkyPillar_Top_EventScript_RanFromRayquaza2
	end

SkyPillar_Top_EventScript_DefeatedRayquaza2::
	fadescreenswapbuffers FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	fadescreenswapbuffers FADE_FROM_BLACK
	releaseall
	end

SkyPillar_Top_EventScript_RanFromRayquaza2::
	fadescreenswapbuffers FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	fadescreenswapbuffers FADE_FROM_BLACK
	bufferspeciesname STR_VAR_1, VAR_0x8004
	msgbox gText_LegendaryFlewAway, MSGBOX_DEFAULT
	releaseall
	end

SkyPillar_Top_EventScript_AwakenRayquaza::
	lockall
	fadeoutbgm 1
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, SkyPillar_Top_Movement_CameraPanUp
	waitmovement 0
	special RemoveCameraObject
	applymovement LOCALID_RAYQUAZA_SLEEPING, SkyPillar_Top_Movement_RayquazaStir
	waitmovement 0
	waitse
	playmoncry SPECIES_RAYQUAZA, CRY_MODE_ENCOUNTER
	setvar VAR_0x8004, 1  @ vertical pan
	setvar VAR_0x8005, 1  @ horizontal pan
	setvar VAR_0x8006, 8  @ num shakes
	setvar VAR_0x8007, 3  @ shake delay
	special ShakeCamera
	waitstate
	waitse
	playmoncry SPECIES_RAYQUAZA, CRY_MODE_ENCOUNTER
	setvar VAR_0x8004, 1  @ vertical pan
	setvar VAR_0x8005, 2  @ horizontal pan
	setvar VAR_0x8006, 8  @ num shakes
	setvar VAR_0x8007, 5  @ shake delay
	special ShakeCamera
	waitstate
	waitmoncry
	applymovement LOCALID_RAYQUAZA_SLEEPING, SkyPillar_Top_Movement_RayquazaFlyOff
	waitmovement 0
	removeobject LOCALID_RAYQUAZA_SLEEPING
	msgbox SkyPillar_Top_Text_RayquazaFlewOff, MSGBOX_DEFAULT
	closemessage
	delay 20
	fadeinbgm 1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, SkyPillar_Top_Movement_CameraPanDown
	waitmovement 0
	special RemoveCameraObject
	setvar VAR_SOOTOPOLIS_CITY_STATE, 5
	setvar VAR_SKY_PILLAR_STATE, 1
	setvar VAR_SKY_PILLAR_RAYQUAZA_CRY_DONE, 1
	releaseall
	end

@ Rayquaza has unusual movement frames
@ See comments, or sAnimTable_Rayquaza
SkyPillar_Top_Movement_RayquazaStir:
	delay_16
	walk_in_place_fast_left  @ Coiled, awake
	delay_16
	delay_16
	delay_16
	delay_16
	delay_16
	walk_in_place_left  @ Coiled, mouth open
	delay_16
	walk_in_place_right  @ Normal, awake
	delay_16
	delay_16
	delay_16
	delay_16
	delay_16
	delay_16
	step_end

SkyPillar_Top_Movement_RayquazaFlyOff:
	delay_16
	walk_in_place_down  @ Coiled, asleep
	delay_8
	walk_in_place_right  @ Normal, awake
	delay_8
	walk_faster_up  @ Fly up
	slide_up
	slide_up
	slide_up
	slide_up
	slide_up
	slide_up
	step_end

SkyPillar_Top_Movement_CameraPanUp:
	walk_slow_up
	walk_slow_up
	walk_slow_up
	step_end

SkyPillar_Top_Movement_CameraPanDown:
	walk_slow_down
	walk_slow_down
	walk_slow_down
	step_end

SkyPillar_Top_Text_RayquazaFlewOff:
	.string "The awakened RAYQUAZA flew off…$"

SkyPillar_Top_OnFrame:
	map_script_2 VAR_UNUSED_0x40FC, 0, SkyPillar_Top_EventScript_MagmaStandoff
	.2byte 0

SkyPillar_Top_EventScript_MagmaStandoff::
	lockall
	setvar VAR_UNUSED_0x40FC, 1
	goto_if_ne VAR_SOOTOPOLIS_CITY_STATE, 4, SkyPillar_Top_EventScript_MagmaStandoffEnd
	delay 20
	msgbox SkyPillar_Top_Text_ArizIveGotTomas, MSGBOX_DEFAULT
	msgbox SkyPillar_Top_Text_TomasTooLate, MSGBOX_DEFAULT
	closemessage
SkyPillar_Top_EventScript_MagmaStandoffEnd:
	releaseall
	end

SkyPillar_Top_EventScript_Ariz::
	lock
	msgbox SkyPillar_Top_Text_ArizTalk, MSGBOX_DEFAULT
	release
	end

SkyPillar_Top_EventScript_Tomas::
	lock
	msgbox SkyPillar_Top_Text_TomasTalk, MSGBOX_DEFAULT
	release
	end

SkyPillar_Top_EventScript_Quoc::
	trainerbattle_single TRAINER_QUOC_SKY_PILLAR, SkyPillar_Top_Text_QuocIntro, SkyPillar_Top_Text_QuocDefeat, SkyPillar_Top_EventScript_QuocDefeated
	msgbox SkyPillar_Top_Text_QuocGoOn, MSGBOX_NPC
	end

SkyPillar_Top_EventScript_QuocDefeated::
	msgbox SkyPillar_Top_Text_QuocProud, MSGBOX_DEFAULT
	msgbox SkyPillar_Top_Text_TomasAlright, MSGBOX_DEFAULT
	msgbox SkyPillar_Top_Text_ArizGo, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SKY_PILLAR_QUOC, SkyPillar_Top_Movement_QuocStepAside
	waitmovement 0
	clearflag FLAG_HIDE_SOOTOPOLIS_CITY_MAXIE
	release
	end

SkyPillar_Top_Movement_QuocStepAside:
	walk_up
	walk_left
	face_right
	step_end

SkyPillar_Top_Text_ArizIveGotTomas:
	.string "ARIZ: …{PLAYER}.\p"
	.string "…I've got TOMAS.\p"
	.string "…Go.$"

SkyPillar_Top_Text_TomasTooLate:
	.string "TOMAS: Hehehe… The BOSS's kid.\n"
	.string "You're too late!$"

SkyPillar_Top_Text_ArizTalk:
	.string "ARIZ: …Go. Your dad's waiting.$"

SkyPillar_Top_Text_TomasTalk:
	.string "TOMAS: Can't you see I'm a little\n"
	.string "busy with your hooded friend\l"
	.string "here?!$"

SkyPillar_Top_Text_QuocIntro:
	.string "QUOC: So. You came all this way.\n"
	.string "Up a tower. In this weather. Your\l"
	.string "mother would have a fit.\p"
	.string "KYOGRE is weak. You saw to that\n"
	.string "yourself.\p"
	.string "Now GROUDON finishes it, cleanly.\n"
	.string "No sky dragon. No interruptions.\p"
	.string "Years, I've fought for this. A\n"
	.string "world with more land for my kids\l"
	.string "to grow up on.\p"
	.string "…And you're the last thing in the\n"
	.string "way. Of course you are.\p"
	.string "One last time. Let me remind you\n"
	.string "who's in charge of this house!$"

SkyPillar_Top_Text_QuocDefeat:
	.string "…Hah.$"

SkyPillar_Top_Text_QuocProud:
	.string "QUOC: …Hahaha… HAHAHAHA!\p"
	.string "Look at this little… Beaten by my\n"
	.string "own kid. Again!\p"
	.string "…What am I doing? Fighting my own\n"
	.string "kid on top of a tower, for a world\l"
	.string "I said was for my kids.\p"
	.string "I've been a fool. A stubborn old\n"
	.string "fool.\p"
	.string "…I knew you were a CHINESE MONKEY.\p"
	.string "…I'm proud of you, kid. I really\n"
	.string "am.\p"
	.string "Go on. Wake it up. Your old man\n"
	.string "will clean up the mess.$"

SkyPillar_Top_Text_TomasAlright:
	.string "TOMAS: BOSS…? …Hehe. Yeah.\n"
	.string "Alright.$"

SkyPillar_Top_Text_ArizGo:
	.string "ARIZ: … … …\p"
	.string "…Go.$"

SkyPillar_Top_Text_QuocGoOn:
	.string "QUOC: Go on. Wake it up.$"

