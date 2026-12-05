MagmaHideout_2F_1R_MapScripts::
	.byte 0

MagmaHideout_2F_1R_EventScript_Grunt14::
	trainerbattle_single TRAINER_GRUNT_MAGMA_HIDEOUT_14, MagmaHideout_2F_1R_Text_Grunt14Intro, MagmaHideout_2F_1R_Text_Grunt14Defeat
	msgbox MagmaHideout_2F_1R_Text_Grunt14PostBattle, MSGBOX_AUTOCLOSE
	end

MagmaHideout_2F_1R_EventScript_Grunt3::
	trainerbattle_single TRAINER_GRUNT_MAGMA_HIDEOUT_3, MagmaHideout_2F_1R_Text_Grunt3Intro, MagmaHideout_2F_1R_Text_Grunt3Defeat
	msgbox MagmaHideout_2F_1R_Text_Grunt3PostBattle, MSGBOX_AUTOCLOSE
	end

MagmaHideout_2F_1R_EventScript_Grunt4::
	trainerbattle_single TRAINER_GRUNT_MAGMA_HIDEOUT_4, MagmaHideout_2F_1R_Text_Grunt4Intro, MagmaHideout_2F_1R_Text_Grunt4Defeat
	msgbox MagmaHideout_2F_1R_Text_Grunt4PostBattle, MSGBOX_AUTOCLOSE
	end

MagmaHideout_2F_1R_EventScript_Grunt5::
	trainerbattle_single TRAINER_GRUNT_MAGMA_HIDEOUT_5, MagmaHideout_2F_1R_Text_Grunt5Intro, MagmaHideout_2F_1R_Text_Grunt5Defeat
	msgbox MagmaHideout_2F_1R_Text_Grunt5PostBattle, MSGBOX_AUTOCLOSE
	end

MagmaHideout_2F_1R_Text_Grunt14Intro:
	.string "You're not in uniform… Wait. That\n"
	.string "face. You're the BOSS's kid!\p"
	.string "He said if you showed up, we'd\n"
	.string "better not lose. Battle me!$"

MagmaHideout_2F_1R_Text_Grunt14Defeat:
	.string "Aiyiyi… He's going to hear about\n"
	.string "this…$"

MagmaHideout_2F_1R_Text_Grunt14PostBattle:
	.string "Between you and me… he keeps a\n"
	.string "photo of you on his desk.\p"
	.string "Don't you dare tell him I said\n"
	.string "that.$"

MagmaHideout_2F_1R_Text_Grunt3Intro:
	.string "Hold it! You think I'll just let\n"
	.string "the BOSS's kid waltz by?$"

MagmaHideout_2F_1R_Text_Grunt3Defeat:
	.string "Ooh wow!\n"
	.string "I concede!$"

MagmaHideout_2F_1R_Text_Grunt3PostBattle:
	.string "Maybe I should've just let you go.\n"
	.string "You were going to anyway.$"

MagmaHideout_2F_1R_Text_Grunt4Intro:
	.string "Ahah! An intruder! …An intruder\n"
	.string "who looks just like the BOSS.$"

MagmaHideout_2F_1R_Text_Grunt4Defeat:
	.string "Graaah!$"

MagmaHideout_2F_1R_Text_Grunt4PostBattle:
	.string "Same eyebrows. Same scowl. It's\n"
	.string "kind of creepy.$"

MagmaHideout_2F_1R_Text_Grunt5Intro:
	.string "Oh, oh! It's the kid everyone's\n"
	.string "talking about!$"

MagmaHideout_2F_1R_Text_Grunt5Defeat:
	.string "Mutter…$"

MagmaHideout_2F_1R_Text_Grunt5PostBattle:
	.string "MR. TOMAS says he's known the BOSS\n"
	.string "for twenty years.\p"
	.string "Says he used to see you running\n"
	.string "around the old office.$"

