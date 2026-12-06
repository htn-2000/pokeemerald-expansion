MagmaHideout_3F_1R_MapScripts::
	.byte 0

MagmaHideout_3F_1R_EventScript_Grunt9::
	trainerbattle_single TRAINER_GRUNT_MAGMA_HIDEOUT_9, MagmaHideout_3F_1R_Text_Grunt9Intro, MagmaHideout_3F_1R_Text_Grunt9Defeat
	msgbox MagmaHideout_3F_1R_Text_Grunt9PostBattle, MSGBOX_AUTOCLOSE
	end

MagmaHideout_3F_1R_EventScript_Grunt16::
	trainerbattle_single TRAINER_GRUNT_MAGMA_HIDEOUT_16, MagmaHideout_3F_1R_Text_Grunt16Intro, MagmaHideout_3F_1R_Text_Grunt16Defeat
	msgbox MagmaHideout_3F_1R_Text_Grunt16PostBattle, MSGBOX_AUTOCLOSE
	end

MagmaHideout_3F_1R_Text_Grunt9Intro:
	.string "What did I do to deserve this\n"
	.string "guard post? My left ear is burning\l"
	.string "up!$"

MagmaHideout_3F_1R_Text_Grunt9Defeat:
	.string "I'm getting heat exhaustion…$"

MagmaHideout_3F_1R_Text_Grunt9PostBattle:
	.string "The BOSS has worked out here with\n"
	.string "MR. TOMAS since before TEAM MAGMA\l"
	.string "existed.\p"
	.string "Back then it was just a business.\n"
	.string "Now look at it.$"

MagmaHideout_3F_1R_Text_Grunt16Intro:
	.string "We joined to help our leader\n"
	.string "achieve his vision.\p"
	.string "I don't care if you're his kid. No\n"
	.string "one interferes with us!$"

MagmaHideout_3F_1R_Text_Grunt16Defeat:
	.string "You're not to be trusted at all!$"

MagmaHideout_3F_1R_Text_Grunt16PostBattle:
	.string "Listen. TEAM MAGMA is right!\p"
	.string "Don't listen to your mom's team.\n"
	.string "Don't believe their lies!$"

