EverGrandeCity_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EverGrandeCity_OnTransition
	.byte 0

EverGrandeCity_OnTransition:
	call_if_set FLAG_SYS_WEATHER_CTRL, Common_EventScript_SetAbnormalWeather
	end

EverGrandeCity_EventScript_VictoryRoadSign::
	msgbox EverGrandeCity_Text_EnteringVictoryRoad, MSGBOX_SIGN
	end

EverGrandeCity_EventScript_CitySign::
	msgbox EverGrandeCity_Text_CitySign, MSGBOX_SIGN
	end

EverGrandeCity_EventScript_PokemonLeagueSign::
	msgbox EverGrandeCity_Text_EnteringPokemonLeague, MSGBOX_SIGN
	end

EverGrandeCity_EventScript_SetVisitedEverGrande::
	setflag FLAG_VISITED_EVER_GRANDE_CITY
	setvar VAR_TEMP_1, 1
	end

EverGrandeCity_Text_EnteringVictoryRoad:
	.string "ENTERING VICTORY ROAD$"

EverGrandeCity_Text_EnteringPokemonLeague:
	.string "ENTERING POKéMON LEAGUE\n"
	.string "CENTER GATE$"

EverGrandeCity_Text_CitySign:
	.string "EVER GRANDE CITY\p"
	.string "“The paradise of flowers, the sea,\n"
	.string "and POKéMON.”$"


EverGrandeCity_EventScript_VictoryRoadGuide::
	msgbox EverGrandeCity_Text_VictoryRoadGuide, MSGBOX_NPC
	end

EverGrandeCity_EventScript_VictoryRoadGuideStop::
	lockall
	playse SE_PIN
	applymovement LOCALID_EVER_GRANDE_VR_GUIDE, Common_Movement_ExclamationMark
	waitmovement 0
	turnobject LOCALID_EVER_GRANDE_VR_GUIDE, DIR_EAST
	turnobject LOCALID_PLAYER, DIR_WEST
	msgbox EverGrandeCity_Text_VictoryRoadGuide, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x409B, 1
	releaseall
	end

EverGrandeCity_Text_VictoryRoadGuide:
	.string "Hey there, champ to be!\p"
	.string "You've got all 8 BADGES now and\n"
	.string "it's time for the challenge…\p"
	.string "be-before the challenge… yup.\p"
	.string "Here's the deal: Every TRAINER in\n"
	.string "here represents some sort of\l"
	.string "strategy.\p"
	.string "Some are going to be easier to\n"
	.string "deal with, some are going to be\l"
	.string "harder.\p"
	.string "I would recommend using some of\n"
	.string "that good ol' documentation so you\l"
	.string "don't go in here blind.\p"
	.string "Or go blind - why not? It's your\n"
	.string "call, champ!\p"
	.string "Best of luck!$"
