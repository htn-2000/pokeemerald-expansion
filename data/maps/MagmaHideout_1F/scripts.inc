MagmaHideout_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MagmaHideout_1F_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Story_MagmaHideout_1F_OnFrame
	.byte 0

MagmaHideout_1F_OnTransition:
	setvar VAR_JAGGED_PASS_ASH_WEATHER, 0
	end

MagmaHideout_1F_EventScript_Grunt1::
	trainerbattle_single TRAINER_GRUNT_MAGMA_HIDEOUT_1, MagmaHideout_1F_Text_Grunt1Intro, MagmaHideout_1F_Text_Grunt1Defeat
	msgbox MagmaHideout_1F_Text_Grunt1PostBattle, MSGBOX_AUTOCLOSE
	end

MagmaHideout_1F_EventScript_Grunt2::
	trainerbattle_single TRAINER_GRUNT_MAGMA_HIDEOUT_2, MagmaHideout_1F_Text_Grunt2Intro, MagmaHideout_1F_Text_Grunt2Defeat
	msgbox MagmaHideout_1F_Text_Grunt2PostBattle, MSGBOX_AUTOCLOSE
	end

MagmaHideout_1F_Text_Grunt1Intro:
	.string "I'm always late to roll call, so I\n"
	.string "always get this corner.\p"
	.string "…Hey! You're the BOSS's kid! He's\n"
	.string "going to be SO mad you got in!$"

MagmaHideout_1F_Text_Grunt1Defeat:
	.string "I'm always late for training sessions,\n"
	.string "too!\p"
	.string "I hate to say it, but I'm wimpy…$"

MagmaHideout_1F_Text_Grunt1PostBattle:
	.string "The BOSS is tough on everyone.\n"
	.string "Says it's because he cares.\p"
	.string "Probably tougher on you, huh?$"

MagmaHideout_1F_Text_Grunt2Intro:
	.string "Our leader told us to dig into MT.\n"
	.string "CHIMNEY, and we found something\l"
	.string "huge!\p"
	.string "I'll tell you if you beat me!\n"
	.string "…Wait, the BOSS said not to tell\l"
	.string "YOU anything.$"

MagmaHideout_1F_Text_Grunt2Defeat:
	.string "Arrgh!\n"
	.string "Taken down!$"

MagmaHideout_1F_Text_Grunt2PostBattle:
	.string "I'm not telling. You'll find out\n"
	.string "when you get there.\p"
	.string "Your dad likes his surprises. Must\n"
	.string "run in the family.$"


Story_MagmaHideout_1F_OnFrame:
	map_script_2 VAR_UNUSED_0x40F9, 0, Story_Hideout_Intro
	.2byte 0
