SeafloorCavern_Room3_MapScripts::
	.byte 0

SeafloorCavern_Room3_EventScript_Shelly::
	trainerbattle_single TRAINER_SHELLY_SEAFLOOR_CAVERN, SeafloorCavern_Room3_Text_ShellyIntro, SeafloorCavern_Room3_Text_ShellyDefeat
	msgbox SeafloorCavern_Room3_Text_ShellyPostBattle, MSGBOX_AUTOCLOSE
	end

SeafloorCavern_Room3_EventScript_Grunt5::
	trainerbattle_single TRAINER_GRUNT_SEAFLOOR_CAVERN_5, SeafloorCavern_Room3_Text_Grunt5Intro, SeafloorCavern_Room3_Text_Grunt5Defeat
	msgbox SeafloorCavern_Room3_Text_Grunt5PostBattle, MSGBOX_AUTOCLOSE
	end

SeafloorCavern_Room3_Text_ShellyIntro:
	.string "Ahahahaha! You got here without a\n"
	.string "submarine? What a child!\p"
	.string "The BOSS would be so proud… if she\n"
	.string "weren't so worried.\p"
	.string "And I still owe you for the\n"
	.string "WEATHER INSTITUTE and our HIDEOUT!\p"
	.string "Resign yourself to a little pain!$"

SeafloorCavern_Room3_Text_ShellyDefeat:
	.string "Ahahahaha!\p"
	.string "Ouch!$"

SeafloorCavern_Room3_Text_ShellyPostBattle:
	.string "Ahahahaha! You're so darn strong.\n"
	.string "Too bad you're not one of us.\p"
	.string "Go on. Your mother's waiting… even\n"
	.string "if she won't say it.$"

SeafloorCavern_Room3_Text_Grunt5Intro:
	.string "For our dream to come true, we\n"
	.string "need the power of POKéMON.\p"
	.string "But you keep using that power to\n"
	.string "stop us! Even her own kid!$"

SeafloorCavern_Room3_Text_Grunt5Defeat:
	.string "Gwah!$"

SeafloorCavern_Room3_Text_Grunt5PostBattle:
	.string "We never question the BOSS. But\n"
	.string "you do. Every single time.\p"
	.string "Maybe that's what she needed all\n"
	.string "along.$"

