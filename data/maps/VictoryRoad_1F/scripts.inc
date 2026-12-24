VictoryRoad_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, VictoryRoad_1F_OnTransition
	.byte 0

VictoryRoad_1F_OnTransition:
	setflag FLAG_UNUSED_0x037  @ Shana only walks in for Tate's and Kip's parents battle
	call_if_eq VAR_VICTORY_ROAD_1F_STATE, 1, VictoryRoad_1F_EventScript_SetEntranceWallyPos1
	call_if_eq VAR_VICTORY_ROAD_1F_STATE, 2, VictoryRoad_1F_EventScript_SetEntranceWallyPos2
	end

VictoryRoad_1F_EventScript_SetEntranceWallyPos1::
	setobjectxyperm LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, 2, 24
	setobjectmovementtype LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, MOVEMENT_TYPE_FACE_DOWN
	return

VictoryRoad_1F_EventScript_SetEntranceWallyPos2::
	setobjectxyperm LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, 3, 24
	setobjectmovementtype LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, MOVEMENT_TYPE_FACE_DOWN
	return

VictoryRoad_1F_EventScript_WallyBattleTrigger1::
	lockall
	setvar VAR_0x8008, 1
	specialvar VAR_RESULT, Script_GetPlayerCharacter
	goto_if_ne VAR_RESULT, PLAYER_HESTON, VictoryRoad_1F_EventScript_ParentsBattle
	addobject LOCALID_VICTORY_ROAD_ENTRANCE_WALLY
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, VictoryRoad_1F_Movement_WallyApproachPlayer1
	waitmovement 0
	goto VictoryRoad_1F_EventScript_WallyEntranceBattle
	end

VictoryRoad_1F_EventScript_WallyBattleTrigger2::
	lockall
	setvar VAR_0x8008, 2
	specialvar VAR_RESULT, Script_GetPlayerCharacter
	goto_if_ne VAR_RESULT, PLAYER_HESTON, VictoryRoad_1F_EventScript_ParentsBattle
	addobject LOCALID_VICTORY_ROAD_ENTRANCE_WALLY
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, VictoryRoad_1F_Movement_WallyApproachPlayer2
	waitmovement 0
	goto VictoryRoad_1F_EventScript_WallyEntranceBattle
	end

VictoryRoad_1F_EventScript_WallyEntranceBattle::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	playbgm MUS_NOCTURNE20, FALSE
	msgbox VictoryRoad_1F_Text_WallyNotGoingToLoseAnymore, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_WALLY_VR_1, VictoryRoad_1F_Text_WallyEntranceDefeat
	msgbox VictoryRoad_1F_Text_WallyPostEntranceBattle, MSGBOX_DEFAULT
	clearflag FLAG_HIDE_VICTORY_ROAD_ENTRANCE_WALLY
	copyobjectxytoperm LOCALID_VICTORY_ROAD_ENTRANCE_WALLY
	setflag FLAG_DEFEATED_WALLY_VICTORY_ROAD
	copyvar VAR_VICTORY_ROAD_1F_STATE, VAR_0x8008
	releaseall
	end

@ Tate's and Kip's routes: Quoc and Shana fight together and make up
VictoryRoad_1F_EventScript_ParentsBattle::
	specialvar VAR_RESULT, CountPartyNonEggMons
	goto_if_le VAR_RESULT, 1, VictoryRoad_1F_EventScript_ParentsNeedTwoMons
	addobject LOCALID_VICTORY_ROAD_ENTRANCE_WALLY
	addobject LOCALID_VICTORY_ROAD_ENTRANCE_SHANA
	call_if_eq VAR_0x8008, 1, VictoryRoad_1F_EventScript_ParentsApproach1
	call_if_eq VAR_0x8008, 2, VictoryRoad_1F_EventScript_ParentsApproach2
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	playbgm MUS_NOCTURNE20, FALSE
	msgbox VictoryRoad_1F_Text_ParentsBicker, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox VictoryRoad_1F_Text_ParentsChallenge, MSGBOX_DEFAULT
	trainerbattle_two_trainers TRAINER_WALLY_VR_1, VictoryRoad_1F_Text_QuocDefeat, TRAINER_BRENDAN_PLACEHOLDER, VictoryRoad_1F_Text_ShanaDefeat
	playbgm MUS_QUOC_AND_SHANA_MAKE_UP, FALSE
	msgbox VictoryRoad_1F_Text_ParentsLaugh, MSGBOX_DEFAULT
	closemessage
	call_if_eq VAR_0x8008, 1, VictoryRoad_1F_EventScript_ParentsFaceEachOther1
	call_if_eq VAR_0x8008, 2, VictoryRoad_1F_EventScript_ParentsFaceEachOther2
	delay 30
	msgbox VictoryRoad_1F_Text_ParentsMakeUp, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, Common_Movement_WalkInPlaceFasterUp
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_SHANA, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox VictoryRoad_1F_Text_ParentsGoodbye, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_VICTORY_ROAD_ENTRANCE_WALLY
	removeobject LOCALID_VICTORY_ROAD_ENTRANCE_SHANA
	fadescreen FADE_FROM_BLACK
	fadedefaultbgm
	setflag FLAG_DEFEATED_WALLY_VICTORY_ROAD
	setvar VAR_VICTORY_ROAD_1F_STATE, 3
	releaseall
	end

VictoryRoad_1F_EventScript_ParentsNeedTwoMons::
	msgbox VictoryRoad_1F_Text_ParentsNeedTwoMons, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, VictoryRoad_1F_Movement_PlayerStepBack
	waitmovement 0
	releaseall
	end

VictoryRoad_1F_EventScript_ParentsApproach1::
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, VictoryRoad_1F_Movement_WallyApproachPlayer1
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_SHANA, VictoryRoad_1F_Movement_WallyApproachPlayer1
	waitmovement LOCALID_VICTORY_ROAD_ENTRANCE_WALLY
	waitmovement LOCALID_VICTORY_ROAD_ENTRANCE_SHANA
	return

VictoryRoad_1F_EventScript_ParentsApproach2::
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, VictoryRoad_1F_Movement_WallyApproachPlayer2
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_SHANA, VictoryRoad_1F_Movement_ShanaApproachPlayer2
	waitmovement LOCALID_VICTORY_ROAD_ENTRANCE_WALLY
	waitmovement LOCALID_VICTORY_ROAD_ENTRANCE_SHANA
	return

VictoryRoad_1F_EventScript_ParentsFaceEachOther1::
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, Common_Movement_WalkInPlaceFasterRight
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_SHANA, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	return

VictoryRoad_1F_EventScript_ParentsFaceEachOther2::
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_WALLY, Common_Movement_WalkInPlaceFasterLeft
	applymovement LOCALID_VICTORY_ROAD_ENTRANCE_SHANA, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	return

VictoryRoad_1F_Movement_PlayerStepBack:
	walk_down
	step_end

VictoryRoad_1F_Movement_ShanaApproachPlayer2:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_up
	step_end

VictoryRoad_1F_Movement_WallyApproachPlayer1:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_up
	step_end

VictoryRoad_1F_Movement_WallyApproachPlayer2:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_up
	step_end

@ This Wally appears near the entrance once his battle is triggered and remains there until the Hall of Fame is entered
VictoryRoad_1F_EventScript_EntranceWally::
	msgbox VictoryRoad_1F_Text_WallyPostEntranceBattle, MSGBOX_NPC
	end

@ This Wally appears and remains at the exit after the Hall of Fame is entered
VictoryRoad_1F_EventScript_ExitWally::
	trainerbattle_single TRAINER_WALLY_VR_2, VictoryRoad_1F_Text_WallyIntro, VictoryRoad_1F_Text_WallyDefeat
	specialvar VAR_RESULT, ShouldTryRematchBattle
	goto_if_eq VAR_RESULT, TRUE, VictoryRoad_1F_EventScript_RematchWally
	msgbox VictoryRoad_1F_Text_WallyPostBattle, MSGBOX_AUTOCLOSE
	end

VictoryRoad_1F_EventScript_RematchWally::
	trainerbattle_rematch TRAINER_WALLY_VR_2, VictoryRoad_1F_Text_WallyIntro, VictoryRoad_1F_Text_WallyDefeat
	msgbox VictoryRoad_1F_Text_WallyPostBattle, MSGBOX_AUTOCLOSE
	end

VictoryRoad_1F_EventScript_Edgar::
	trainerbattle_single TRAINER_EDGAR, VictoryRoad_1F_Text_EdgarIntro, VictoryRoad_1F_Text_EdgarDefeat
	msgbox VictoryRoad_1F_Text_EdgarPostBattle, MSGBOX_AUTOCLOSE
	end

VictoryRoad_1F_EventScript_Albert::
	trainerbattle_single TRAINER_ALBERT, VictoryRoad_1F_Text_AlbertIntro, VictoryRoad_1F_Text_AlbertDefeat
	msgbox VictoryRoad_1F_Text_AlbertPostBattle, MSGBOX_AUTOCLOSE
	end

VictoryRoad_1F_EventScript_Hope::
	trainerbattle_single TRAINER_HOPE, VictoryRoad_1F_Text_HopeIntro, VictoryRoad_1F_Text_HopeDefeat
	msgbox VictoryRoad_1F_Text_HopePostBattle, MSGBOX_AUTOCLOSE
	end

VictoryRoad_1F_EventScript_Quincy::
	trainerbattle_single TRAINER_QUINCY, VictoryRoad_1F_Text_QuincyIntro, VictoryRoad_1F_Text_QuincyDefeat
	msgbox VictoryRoad_1F_Text_QuincyPostBattle, MSGBOX_AUTOCLOSE
	end

VictoryRoad_1F_EventScript_Katelynn::
	trainerbattle_single TRAINER_KATELYNN, VictoryRoad_1F_Text_KatelynnIntro, VictoryRoad_1F_Text_KatelynnDefeat
	msgbox VictoryRoad_1F_Text_KatelynnPostBattle, MSGBOX_AUTOCLOSE
	end

VictoryRoad_1F_Text_WallyNotGoingToLoseAnymore:
	.string "…\p"
	.string "…\p"
	.string "…\p"
	.string "???: …When it's all said and\n"
	.string "done…\p"
	.string "It will be MY name on the wall.\p"
	.string "It will be MY generation that\n"
	.string "stretches.\p"
	.string "For every adventure…\n"
	.string "and every desire to consume…\p"
	.string "For every tear…\n"
	.string "For every yearn…\p"
	.string "For every snap…\n"
	.string "And for every second alone.\p"
	.string "Nothing will get in the way.\p"
	.string "I will WIN.$"

VictoryRoad_1F_Text_WallyEntranceDefeat:
	.string "…How?\n"
	.string "…Why do you feel so familiar?$"

VictoryRoad_1F_Text_WallyPostEntranceBattle:
	.string "???: …Go on. The LEAGUE is\n"
	.string "waiting.\p"
	.string "…And so am I.$"

VictoryRoad_1F_Text_WallyIntro:
	.string "STEVEN: So you're the CHAMPION\n"
	.string "of this HOENN.\p"
	.string "Where I come from, that title\n"
	.string "belongs to me.\p"
	.string "I crossed a long way to see who\n"
	.string "stands in my place here.\p"
	.string "Show me what kind of CHAMPION\n"
	.string "you are!$"

VictoryRoad_1F_Text_WallyDefeat:
	.string "I see…\n"
	.string "This world chose well.$"

VictoryRoad_1F_Text_WallyPostBattle:
	.string "STEVEN: In my world, I stand where\n"
	.string "you stand now.\p"
	.string "Here, it belongs to you.\n"
	.string "Take good care of it, CHAMPION.$"

VictoryRoad_1F_Text_EdgarIntro:
	.string "I've made it this far a couple times,\n"
	.string "but the last stretch is so long…$"

VictoryRoad_1F_Text_EdgarDefeat:
	.string "My dream ends here again…$"

VictoryRoad_1F_Text_EdgarPostBattle:
	.string "You've made it this far. Keep the\n"
	.string "momentum going and become the\l"
	.string "CHAMPION! If anyone can, it's you!$"

VictoryRoad_1F_Text_AlbertIntro:
	.string "I didn't come all this way to lose now.\n"
	.string "That possibility doesn't exist!$"

VictoryRoad_1F_Text_AlbertDefeat:
	.string "Impossible…\n"
	.string "I lost?$"

VictoryRoad_1F_Text_AlbertPostBattle:
	.string "I lost here…\p"
	.string "That means I lack the\n"
	.string "qualifications to become the\l"
	.string "CHAMPION…\p"
	.string "Vaulting ambition, which o'erleaps\n"
	.string "itself… and falls on the other\l"
	.string "side. That's me.$"

VictoryRoad_1F_Text_HopeIntro:
	.string "This seemingly infinite and harsh road\n"
	.string "lives up to its name of VICTORY.$"

VictoryRoad_1F_Text_HopeDefeat:
	.string "Your battle style is fantastic…$"

VictoryRoad_1F_Text_HopePostBattle:
	.string "You seem to have the potential for\n"
	.string "becoming the CHAMPION.$"

VictoryRoad_1F_Text_QuincyIntro:
	.string "What is the VICTORY ROAD?\n"
	.string "I'll tell you if you win!$"

VictoryRoad_1F_Text_QuincyDefeat:
	.string "Okay!\n"
	.string "Well done!$"

VictoryRoad_1F_Text_QuincyPostBattle:
	.string "Getting through here\n"
	.string "safely--that's the final test for\l"
	.string "any TRAINER aiming to become the\l"
	.string "POKéMON CHAMPION.\p"
	.string "That's why it's called the VICTORY\n"
	.string "ROAD.\p"
	.string "Success isn't final. Failure isn't\n"
	.string "fatal. It's the courage to\l"
	.string "continue that counts.$"

VictoryRoad_1F_Text_KatelynnIntro:
	.string "I have nothing to say to anyone\n"
	.string "that's come this far. Come on!$"

VictoryRoad_1F_Text_KatelynnDefeat:
	.string "This is a disgrace…$"

VictoryRoad_1F_Text_KatelynnPostBattle:
	.string "Humph, go right on ahead. See if I\n"
	.string "care.\p"
	.string "Ambition is the last refuge of the\n"
	.string "failure. …I read that. I didn't\l"
	.string "like it.$"
