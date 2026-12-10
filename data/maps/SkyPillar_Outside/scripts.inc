SkyPillar_Outside_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SkyPillar_Outside_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, SkyPillar_Outside_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, SkyPillar_Outside_OnFrame
	.byte 0

SkyPillar_Outside_OnTransition:
	call SkyPillar_EventScript_MagmaStandVisibility
	call_if_eq VAR_SOOTOPOLIS_CITY_STATE, 3, SkyPillar_Outside_EventScript_HideMapNamePopup
	call_if_ge VAR_SOOTOPOLIS_CITY_STATE, 4, SkyPillar_Outside_EventScript_CheckSetAbnormalWeather
	end

SkyPillar_Outside_EventScript_HideMapNamePopup::
	setflag FLAG_HIDE_MAP_NAME_POPUP
	return

SkyPillar_Outside_EventScript_CheckSetAbnormalWeather::
	call_if_set FLAG_SYS_WEATHER_CTRL, Common_EventScript_SetAbnormalWeather
	return

SkyPillar_Outside_OnLoad:
	call_if_set FLAG_WALLACE_GOES_TO_SKY_PILLAR, SkyPillar_Outside_EventScript_OpenDoor
	end

SkyPillar_Outside_EventScript_OpenDoor::
	setmetatile 14, 4, METATILE_Pacifidlog_SkyPillar_DoorOpen_Top, FALSE
	setmetatile 14, 5, METATILE_Pacifidlog_SkyPillar_DoorOpen_Bottom, FALSE
	return

SkyPillar_Outside_OnFrame:
	map_script_2 VAR_SOOTOPOLIS_CITY_STATE, 3, SkyPillar_Outside_EventScript_WallaceScene
	.2byte 0

SkyPillar_Outside_EventScript_WallaceScene::
	lockall
	applymovement LOCALID_SKY_PILLAR_WALLACE, SkyPillar_Outside_Movement_WallaceApproachPlayer
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox SkyPillar_Outside_Text_OpenedDoorToSkyPillar, MSGBOX_DEFAULT
	closemessage
	delay 30
	setvar VAR_0x8004, 1  @ vertical pan
	setvar VAR_0x8005, 1  @ horizontal pan
	setvar VAR_0x8006, 8  @ num shakes
	setvar VAR_0x8007, 3  @ shake delay
	special ShakeCamera
	waitstate
	delay 40
	msgbox SkyPillar_Outside_Text_EarthquakeNotMomentToWaste, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, SkyPillar_Outside_Movement_PlayerClimbSkyPillar
	applymovement LOCALID_SKY_PILLAR_WALLACE, SkyPillar_Outside_Movement_WallaceClimbSkyPillar
	waitmovement 0
	setvar VAR_0x8004, 1   @ vertical pan
	setvar VAR_0x8005, 3   @ horizontal pan
	setvar VAR_0x8006, 20  @ num shakes
	setvar VAR_0x8007, 5   @ shake delay
	special ShakeCamera
	waitstate
	delay 20
	applymovement LOCALID_SKY_PILLAR_WALLACE, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	delay 10
	applymovement LOCALID_SKY_PILLAR_WALLACE, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	delay 20
	applymovement LOCALID_SKY_PILLAR_WALLACE, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	delay 30
	msgbox SkyPillar_Outside_Text_SituationGettingWorse, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_SYS_WEATHER_CTRL
	setweather WEATHER_ABNORMAL
	doweather
	special WaitWeather
	delay 30
	msgbox SkyPillar_Outside_Text_GotToGoBackForSootopolis, MSGBOX_DEFAULT
	closemessage
	playse SE_EXIT
	fadescreenswapbuffers FADE_TO_BLACK
	clearflag FLAG_HIDE_MAP_NAME_POPUP
	setvar VAR_SOOTOPOLIS_CITY_STATE, 4
	removeobject LOCALID_SKY_PILLAR_WALLACE
	clearflag FLAG_HIDE_SOOTOPOLIS_CITY_WALLACE
	fadescreenswapbuffers FADE_FROM_BLACK
	releaseall
	end

SkyPillar_Outside_Movement_WallaceApproachPlayer:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_right
	walk_right
	walk_right
	step_end

SkyPillar_Outside_Movement_WallaceClimbSkyPillar:
	walk_left
	walk_left
	walk_left
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

SkyPillar_Outside_Movement_PlayerClimbSkyPillar:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_up
	walk_up
	walk_up
	step_end

SkyPillar_Outside_EventScript_Wallace::
	end

SkyPillar_Outside_EventScript_ClosedDoor::
	msgbox SkyPillar_Outside_Text_DoorIsClosed, MSGBOX_SIGN
	end

SkyPillar_Outside_Text_DoorIsClosed:
	.string "The door is closed.$"

SkyPillar_Outside_Text_OpenedDoorToSkyPillar:
	.string "ARIZ: …Sorry. Left you behind.\p"
	.string "…Old habit.\p"
	.string "…The door's open. Let's go.$"

SkyPillar_Outside_Text_EarthquakeNotMomentToWaste:
	.string "ARIZ: …Earthquake.\p"
	.string "…Hurry.$"

SkyPillar_Outside_Text_SituationGettingWorse:
	.string "ARIZ: …It's getting worse.$"

SkyPillar_Outside_Text_GotToGoBackForSootopolis:
	.string "ARIZ: …They're already inside.\n"
	.string "MAGMA.\p"
	.string "…I'll go ahead.\p"
	.string "…Catch up.$"

SkyPillar_Outside_EventScript_MagmaGrunt3::
	trainerbattle_single TRAINER_GRUNT_SKY_PILLAR_2, SkyPillar_Outside_Text_MagmaGrunt3Intro, SkyPillar_Outside_Text_MagmaGrunt3Defeat
	msgbox SkyPillar_Outside_Text_MagmaGrunt3PostBattle, MSGBOX_AUTOCLOSE
	end

SkyPillar_Outside_Text_MagmaGrunt3Intro:
	.string "Nobody goes through this door!\n"
	.string "BOSS's orders!$"

SkyPillar_Outside_Text_MagmaGrunt3Defeat:
	.string "The door… is yours…$"

SkyPillar_Outside_Text_MagmaGrunt3PostBattle:
	.string "Your dad's been up there for\n"
	.string "hours. Just staring at the sky.$"

SkyPillar_Outside_EventScript_DestineeGrunt::
	lock
	msgbox SkyPillar_Outside_Text_DestineeGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_Outside_Text_DestineeGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "Why is she so LOUD?! I can't even\n"
	.string "hear my own POKéMON!$"

SkyPillar_Outside_EventScript_Destinee::
	lock
	msgbox SkyPillar_Outside_Text_Destinee, MSGBOX_DEFAULT
	release
	end

SkyPillar_Outside_Text_Destinee:
	.string "DESTINEE: WOOO! Is THIS what you\n"
	.string "do on weekends?!\p"
	.string "Go, go, GO! I've got this one!$"

SkyPillar_Outside_EventScript_PaoloGrunt::
	lock
	msgbox SkyPillar_Outside_Text_PaoloGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_Outside_Text_PaoloGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "He keeps saying he's a teacher. Is\n"
	.string "this a field trip?!$"

SkyPillar_Outside_EventScript_Paolo::
	lock
	msgbox SkyPillar_Outside_Text_Paolo, MSGBOX_DEFAULT
	release
	end

SkyPillar_Outside_Text_Paolo:
	.string "PAOLO: MONEY MAN! A tower climb\n"
	.string "AND a fight? Best field trip ever.\p"
	.string "Go, we've got the door!$"

SkyPillar_Outside_EventScript_LinhGrunt::
	lock
	msgbox SkyPillar_Outside_Text_LinhGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_Outside_Text_LinhGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "She asked if my POKéMON wanted a\n"
	.string "snack. …It kind of does.$"

SkyPillar_Outside_EventScript_Linh::
	lock
	faceplayer
	msgbox SkyPillar_Outside_Text_Linh, MSGBOX_DEFAULT
	call SkyPillar_EventScript_FriendHeal
	msgbox SkyPillar_Outside_Text_LinhAfter, MSGBOX_DEFAULT
	release
	end

SkyPillar_Outside_Text_Linh:
	.string "LINH: Oh! Hi! Your POKéMON look so\n"
	.string "tired. Let me fix that!$"

SkyPillar_Outside_Text_LinhAfter:
	.string "LINH: Okay! Now go be a hero.\p"
	.string "PAOLO, don't climb anything!$"

SkyPillar_Outside_EventScript_AudreyGrunt::
	lock
	msgbox SkyPillar_Outside_Text_AudreyGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_Outside_Text_AudreyGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "She's been complaining about her\n"
	.string "boss this whole fight. …Honestly?\l"
	.string "Same.$"

SkyPillar_Outside_EventScript_Audrey::
	lock
	msgbox SkyPillar_Outside_Text_Audrey, MSGBOX_DEFAULT
	release
	end

SkyPillar_Outside_Text_Audrey:
	.string "AUDREY: I took a sick day for\n"
	.string "this. If HR asks, I was never\l"
	.string "here.\p"
	.string "…Go!$"

