MagmaHideout_3F_2R_MapScripts::
	.byte 0

MagmaHideout_3F_2R_EventScript_Grunt10::
	trainerbattle_single TRAINER_GRUNT_MAGMA_HIDEOUT_10, MagmaHideout_3F_2R_Text_Grunt10Intro, MagmaHideout_3F_2R_Text_Grunt10Defeat
	msgbox MagmaHideout_3F_2R_Text_Grunt10PostBattle, MSGBOX_AUTOCLOSE
	end

MagmaHideout_3F_2R_Text_Grunt10Intro:
	.string "I understand everything our leader\n"
	.string "says. But you know what?\p"
	.string "Digging up an ancient POKéMON,\n"
	.string "stealing a METEORITE…\p"
	.string "and now fighting his own kid? I\n"
	.string "think we've gone too far.$"

MagmaHideout_3F_2R_Text_Grunt10Defeat:
	.string "Yeah, I think we are doing something\n"
	.string "wrong somehow.$"

MagmaHideout_3F_2R_Text_Grunt10PostBattle:
	.string "Losing to you cleared my mind.\p"
	.string "Next time I see the BOSS, I'm\n"
	.string "going to ask him what we're really\l"
	.string "doing.\p"
	.string "…Maybe you should ask him, too.$"

