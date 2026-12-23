EverGrandeCity_ChampionsRoom_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EverGrandeCity_ChampionsRoom_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, EverGrandeCity_ChampionsRoom_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, EverGrandeCity_ChampionsRoom_OnFrame
	.byte 0

EverGrandeCity_ChampionsRoom_OnTransition:
	call Common_EventScript_SetupRivalGfxId
	end

EverGrandeCity_ChampionsRoom_OnWarp:
	map_script_2 VAR_TEMP_1, 0, EverGrandeCity_ChampionsRoom_EventScript_PlayerTurnNorth
	.2byte 0

EverGrandeCity_ChampionsRoom_EventScript_PlayerTurnNorth::
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

EverGrandeCity_ChampionsRoom_OnFrame:
	map_script_2 VAR_TEMP_1, 0, EverGrandeCity_ChampionsRoom_EventScript_EnterRoom
	.2byte 0

EverGrandeCity_ChampionsRoom_EventScript_EnterRoom::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkUp4
	waitmovement 0
	delay 40
	applymovement LOCALID_PLAYER, EverGrandeCity_ChampionsRoom_Movement_PlayerApproachWallace
	waitmovement 0
	setvar VAR_TEMP_1, 1
	goto EverGrandeCity_ChampionsRoom_EventScript_Wallace
	releaseall
	end

EverGrandeCity_ChampionsRoom_Movement_PlayerApproachWallace:
	walk_up
	walk_up
	step_end

EverGrandeCity_ChampionsRoom_EventScript_Wallace::
	playse SE_M_GUST
	playbgm MUS_NOCTURNE20, FALSE
	msgbox Story_Text_ChampionWhisper, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 2
	delay 30
	msgbox EverGrandeCity_ChampionsRoom_Text_IntroSpeech, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_WALLACE, EverGrandeCity_ChampionsRoom_Text_Defeat
	goto EverGrandeCity_ChampionsRoom_EventScript_Defeated
	end

EverGrandeCity_ChampionsRoom_EventScript_Defeated::
	playse SE_DOOR
	setmetatile 6, 1, METATILE_EliteFour_OpenDoorChampion_Frame, FALSE
	setmetatile 6, 2, METATILE_EliteFour_OpenDoorChampion_Opening, FALSE
	special DrawWholeMapView
	msgbox EverGrandeCity_ChampionsRoom_Text_PostBattleSpeech, MSGBOX_DEFAULT
	closemessage
	playse SE_DOOR
	playbgm MUS_NIMROD, FALSE
	specialvar VAR_RESULT, Script_GetPlayerCharacter
	call_if_ne VAR_RESULT, PLAYER_TATE, EverGrandeCity_ChampionsRoom_EventScript_TateCongrats
	specialvar VAR_RESULT, Script_GetPlayerCharacter
	call_if_ne VAR_RESULT, PLAYER_KIP, EverGrandeCity_ChampionsRoom_EventScript_KipCongrats
	addobject LOCALID_CHAMPIONS_ROOM_QUOC
	applymovement LOCALID_CHAMPIONS_ROOM_QUOC, EverGrandeCity_ChampionsRoom_Movement_QUOCRunIn
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_QUOCCongrats, MSGBOX_DEFAULT
	closemessage
	addobject LOCALID_CHAMPIONS_ROOM_SHANA
	applymovement LOCALID_CHAMPIONS_ROOM_SHANA, EverGrandeCity_ChampionsRoom_Movement_SHANARunIn
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_SHANACongrats, MSGBOX_DEFAULT
	closemessage
	addobject LOCALID_CHAMPIONS_ROOM_GSANDY
	applymovement LOCALID_CHAMPIONS_ROOM_GSANDY, EverGrandeCity_ChampionsRoom_Movement_GSANDYRunIn
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_GSANDYCongrats, MSGBOX_DEFAULT
	closemessage
	goto EverGrandeCity_ChampionsRoom_EventScript_BirchArrivesExitForHoF
	end

EverGrandeCity_ChampionsRoom_EventScript_TateCongrats::
	addobject LOCALID_CHAMPIONS_ROOM_TATE
	applymovement LOCALID_CHAMPIONS_ROOM_TATE, EverGrandeCity_ChampionsRoom_Movement_TATERunIn
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_TATECongrats, MSGBOX_DEFAULT
	closemessage
	return

EverGrandeCity_ChampionsRoom_EventScript_KipCongrats::
	addobject LOCALID_CHAMPIONS_ROOM_KIP
	applymovement LOCALID_CHAMPIONS_ROOM_KIP, EverGrandeCity_ChampionsRoom_Movement_KIPRunIn
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_KIPCongrats, MSGBOX_DEFAULT
	closemessage
	return

EverGrandeCity_ChampionsRoom_EventScript_HestonBecomesLight::
	msgbox EverGrandeCity_ChampionsRoom_Text_LightFades, MSGBOX_DEFAULT
	closemessage
	playse SE_M_MOONLIGHT
	delay 30
	removeobject LOCALID_CHAMPIONS_ROOM_WALLACE
	addobject LOCALID_CHAMPIONS_ROOM_LIGHT
	waitse
	msgbox EverGrandeCity_ChampionsRoom_Text_LightFollowMe, MSGBOX_DEFAULT
	closemessage
	return

@ Tate's and Kip's routes: the light object wears Heston's sprite, so he walks in with his brother
EverGrandeCity_ChampionsRoom_EventScript_BrotherLeadsTheWay::
	removeobject LOCALID_CHAMPIONS_ROOM_WALLACE
	addobject LOCALID_CHAMPIONS_ROOM_LIGHT
	msgbox EverGrandeCity_ChampionsRoom_Text_LightFollowMe, MSGBOX_DEFAULT
	closemessage
	return

EverGrandeCity_ChampionsRoom_EventScript_PlayMayMusic::
	playbgm MUS_ENCOUNTER_MAY, FALSE
	return

EverGrandeCity_ChampionsRoom_EventScript_PlayBrendanMusic::
	playbgm MUS_ENCOUNTER_BRENDAN, FALSE
	return

EverGrandeCity_ChampionsRoom_EventScript_MayAdvice::
	msgbox EverGrandeCity_ChampionsRoom_Text_MayAdvice, MSGBOX_DEFAULT
	delay 40
	playse SE_PIN
	applymovement LOCALID_CHAMPIONS_ROOM_RIVAL, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_CHAMPIONS_ROOM_RIVAL, Common_Movement_Delay48
	waitmovement 0
	call EverGrandeCity_ChampionsRoom_EventScript_RivalLookBackAndForth
	msgbox EverGrandeCity_ChampionsRoom_Text_MayItsAlreadyOver, MSGBOX_DEFAULT
	goto EverGrandeCity_ChampionsRoom_EventScript_BirchArrivesExitForHoF
	end

EverGrandeCity_ChampionsRoom_EventScript_BrendanAdvice::
	msgbox EverGrandeCity_ChampionsRoom_Text_BrendanAdvice, MSGBOX_DEFAULT
	delay 40
	playse SE_PIN
	applymovement LOCALID_CHAMPIONS_ROOM_RIVAL, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_CHAMPIONS_ROOM_RIVAL, Common_Movement_Delay48
	waitmovement 0
	call EverGrandeCity_ChampionsRoom_EventScript_RivalLookBackAndForth
	msgbox EverGrandeCity_ChampionsRoom_Text_BrendanYouveWon, MSGBOX_DEFAULT
	goto EverGrandeCity_ChampionsRoom_EventScript_BirchArrivesExitForHoF
	end

EverGrandeCity_ChampionsRoom_EventScript_BirchArrivesExitForHoF::
	closemessage
	addobject LOCALID_CHAMPIONS_ROOM_BIRCH
	applymovement LOCALID_CHAMPIONS_ROOM_BIRCH, EverGrandeCity_ChampionsRoom_Movement_BirchArrives
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_BirchArriveRatePokedex, MSGBOX_DEFAULT
	call ProfBirch_EventScript_RatePokedex
	msgbox EverGrandeCity_ChampionsRoom_Text_BirchCongratulations, MSGBOX_DEFAULT
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	applymovement LOCALID_CHAMPIONS_ROOM_WALLACE, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	delay 20
	applymovement LOCALID_CHAMPIONS_ROOM_WALLACE, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_WallaceComeWithMe, MSGBOX_DEFAULT
	closemessage
	specialvar VAR_RESULT, Script_GetPlayerCharacter
	call_if_eq VAR_RESULT, PLAYER_HESTON, EverGrandeCity_ChampionsRoom_EventScript_HestonBecomesLight
	call_if_ne VAR_RESULT, PLAYER_HESTON, EverGrandeCity_ChampionsRoom_EventScript_BrotherLeadsTheWay
	delay 30
	applymovement LOCALID_CHAMPIONS_ROOM_LIGHT, EverGrandeCity_ChampionsRoom_Movement_WallaceExitStart
	applymovement LOCALID_PLAYER, EverGrandeCity_ChampionsRoom_Movement_PlayerExitStart
	applymovement LOCALID_CHAMPIONS_ROOM_BIRCH, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	delay 20
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_WallaceWaitOutside, MSGBOX_DEFAULT
	msgbox EverGrandeCity_ChampionsRoom_Text_MayCongratulations, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CHAMPIONS_ROOM_LIGHT, EverGrandeCity_ChampionsRoom_Movement_WallaceExit
	applymovement LOCALID_PLAYER, EverGrandeCity_ChampionsRoom_Movement_PlayerExit
	waitmovement 0
	setflag FLAG_HIDE_PETALBURG_GYM_GREETER
	warp MAP_EVER_GRANDE_CITY_HALL_OF_FAME, 7, 16
	waitstate
	releaseall
	end

EverGrandeCity_ChampionsRoom_EventScript_MayCongratulations::
	msgbox EverGrandeCity_ChampionsRoom_Text_MayCongratulations, MSGBOX_DEFAULT
	return

EverGrandeCity_ChampionsRoom_EventScript_BrendanCongratulations::
	msgbox EverGrandeCity_ChampionsRoom_Text_BrendanCongratulations, MSGBOX_DEFAULT
	return

EverGrandeCity_ChampionsRoom_EventScript_RivalApproachPlayer::
	applymovement LOCALID_CHAMPIONS_ROOM_RIVAL, EverGrandeCity_ChampionsRoom_Movement_RivalApproachPlayer
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	return

EverGrandeCity_ChampionsRoom_EventScript_RivalLookBackAndForth::
	applymovement LOCALID_CHAMPIONS_ROOM_RIVAL, EverGrandeCity_ChampionsRoom_Movement_RivalLookBackAndForth
	waitmovement 0
	return

EverGrandeCity_ChampionsRoom_Movement_PlayerExitStart:
	walk_up
	walk_up
	step_end

EverGrandeCity_ChampionsRoom_Movement_PlayerExit:
	walk_up
	delay_16
	walk_up
	delay_8
	set_invisible
	step_end

EverGrandeCity_ChampionsRoom_Movement_RivalApproachPlayer:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_left
	walk_up
	walk_in_place_faster_right
	step_end

EverGrandeCity_ChampionsRoom_Movement_RivalLookBackAndForth:
	walk_in_place_faster_up
	delay_16
	walk_in_place_faster_right
	delay_16
	walk_in_place_faster_up
	delay_8
	walk_in_place_faster_right
	delay_16
	step_end

EverGrandeCity_ChampionsRoom_Movement_RivalFollows:
	walk_right
	walk_up
	step_end

EverGrandeCity_ChampionsRoom_Movement_WallaceExitStart:
	walk_up
	walk_up
	walk_in_place_faster_down
	step_end

EverGrandeCity_ChampionsRoom_Movement_WallaceExit:
	walk_up
	delay_8
	set_invisible
	step_end

EverGrandeCity_ChampionsRoom_Movement_BirchArrives:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

EverGrandeCity_ChampionsRoom_Text_IntroSpeech:
	.string "HESTON: Hello, {PLAYER}.\p"
	.string "I'm glad you made it here.\p"
	.string "You see, you've experienced many\n"
	.string "friends, family, and acquaintances.\p"
	.string "But you've also faced many\n"
	.string "challenges on the road to get here.\p"
	.string "The spirit of adventure…\n"
	.string "the pleasures of gluttony…\p"
	.string "The pain of sadness…\n"
	.string "the nerve of envy…\p"
	.string "The blood of your anger…\n"
	.string "The coldness of isolation…\p"
	.string "And finally… the desire to be\n"
	.string "greater than yourself… Ambition.\p"
	.string "Today, you overcome those emotions.\n"
	.string "You overcome the greatest enemy\l"
	.string "to being the best version you\l"
	.string "can be.\p"
	.string "Yourself.$"

EverGrandeCity_ChampionsRoom_Text_Defeat:
	.string "HESTON: …\p"
	.string "So this is what it feels like\n"
	.string "to finally beat yourself.\p"
	.string "Well done, {PLAYER}.$"

EverGrandeCity_ChampionsRoom_Text_PostBattleSpeech:
	.string "HESTON: Every emotion you faced…\n"
	.string "you didn't run from any of them.\p"
	.string "You carried them all this way, and\n"
	.string "you let them make you stronger.\p"
	.string "A falcon from across the sea. A\n"
	.string "teacher on the mat.\p"
	.string "A brother at your side, and one\n"
	.string "waiting at the top.\p"
	.string "A father who finally laughed. A\n"
	.string "mother who let go.\p"
	.string "And an old friend who finally said\n"
	.string "something.\p"
	.string "You're not the person who started\n"
	.string "this journey anymore.\p"
	.string "You're better.\p"
	.string "And so, I now proclaim you to be\n"
	.string "the new HOENN region…$"

EverGrandeCity_ChampionsRoom_Text_MayAdvice:
	.string "MAY: {PLAYER}{KUN}!\p"
	.string "Here's some advice before you challenge\n"
	.string "the CHAMPION…$"

EverGrandeCity_ChampionsRoom_Text_MayItsAlreadyOver:
	.string "MAY: Huh?\n"
	.string "What, what, what?\p"
	.string "{PLAYER}{KUN}…\n"
	.string "Could it be that…\l"
	.string "It's already over?$"

EverGrandeCity_ChampionsRoom_Text_BrendanAdvice:
	.string "BRENDAN: {PLAYER}!\p"
	.string "How would you like some advice before\n"
	.string "you challenge the CHAMPION?…$"

EverGrandeCity_ChampionsRoom_Text_BrendanYouveWon:
	.string "BRENDAN: {PLAYER}…\p"
	.string "Are you trying to tell me…\n"
	.string "You've beaten the CHAMPION?$"

EverGrandeCity_ChampionsRoom_Text_BirchArriveRatePokedex:
	.string "PROF. BIRCH: See?\n"
	.string "What did I tell you all?\p"
	.string "Didn't I tell you that you don't need\n"
	.string "to worry about {PLAYER}{KUN}?\p"
	.string "… … … … … … … …\n"
	.string "{PLAYER}{KUN}, you've finally done it.\p"
	.string "When I heard that you defeated MAX\n"
	.string "at the PETALBURG GYM,\l"
	.string "I thought perhaps you had a chance…\p"
	.string "But to think you've actually become\n"
	.string "the CHAMPION!\p"
	.string "Ah, yes!\p"
	.string "What became of your POKéDEX?\n"
	.string "Here, let me see.$"

EverGrandeCity_ChampionsRoom_Text_BirchCongratulations:
	.string "PROF. BIRCH: Anyways,\n"
	.string "congratulations!\p"
	.string "Now, go proudly into the final room!$"

EverGrandeCity_ChampionsRoom_Text_WallaceComeWithMe:
	.string "HESTON: {PLAYER}…\p"
	.string "No. Let me say it properly.\p"
	.string "The new CHAMPION!$"

EverGrandeCity_ChampionsRoom_Text_WallaceWaitOutside:
	.string "-Only those who have become\n"
	.string "CHAMPIONS may pass…-\p"
	.string "-…The rest must wait here…-$"

EverGrandeCity_ChampionsRoom_Text_MayCongratulations:
	.string "TATE: Go get 'em, MONKEY!\p"
	.string "KIP: Don't trip on the way in,\n"
	.string "CHINESE!$"

EverGrandeCity_ChampionsRoom_Text_BrendanCongratulations:
	.string "BRENDAN: Whaaaat?! … … … … …\n"
	.string "… … … … … … … …\p"
	.string "It can't be helped if that's the rule.\p"
	.string "{PLAYER}, way to go!\n"
	.string "Congratulations!$"


EverGrandeCity_ChampionsRoom_Movement_TATERunIn:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	walk_in_place_faster_left
	step_end

EverGrandeCity_ChampionsRoom_Text_TATECongrats:
	.string "TATE: MONKEY!! You actually did it!\p"
	.string "I always said you'd end up on top.\n"
	.string "Guess you just had to climb there\l"
	.string "yourself!$"

EverGrandeCity_ChampionsRoom_Movement_KIPRunIn:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_up
	walk_fast_up
	walk_in_place_faster_left
	step_end

EverGrandeCity_ChampionsRoom_Text_KIPCongrats:
	.string "KIP: Hah! CHINESE, you did it!\p"
	.string "Guess all those times you knocked\n"
	.string "me down were just practice.$"

EverGrandeCity_ChampionsRoom_Movement_QUOCRunIn:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_in_place_faster_right
	step_end

EverGrandeCity_ChampionsRoom_Text_QUOCCongrats:
	.string "QUOC: {PLAYER}…\p"
	.string "I wasn't there for much of your\n"
	.string "journey. I know that.\p"
	.string "But I'm here now.\n"
	.string "And I've never been prouder.$"

EverGrandeCity_ChampionsRoom_Movement_SHANARunIn:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_in_place_faster_right
	step_end

EverGrandeCity_ChampionsRoom_Text_SHANACongrats:
	.string "SHANA: Oh, my baby…\n"
	.string "Look at you!\p"
	.string "We left to chase our own dreams…\n"
	.string "and you went and caught yours.\p"
	.string "I'm so proud of you, {PLAYER}.$"

EverGrandeCity_ChampionsRoom_Movement_GSANDYRunIn:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_left
	walk_fast_up
	walk_in_place_faster_up
	step_end

EverGrandeCity_ChampionsRoom_Text_GSANDYCongrats:
	.string "G. SANDY: Ho ho! Well, would you\n"
	.string "look at that!\p"
	.string "All that fuss and running around,\n"
	.string "and my eldest beats you all\l"
	.string "to it!\p"
	.string "Now come home soon, dear.\n"
	.string "I'll make your favorite.$"


EverGrandeCity_ChampionsRoom_Text_LightFades:
	.string "-HESTON's form begins to glow…-\p"
	.string "-…and fades into a soft ball\n"
	.string "of light.-$"

EverGrandeCity_ChampionsRoom_Text_LightFollowMe:
	.string "-…Follow me…-$"
