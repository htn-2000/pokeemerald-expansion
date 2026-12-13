SkyPillar_5F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SkyPillar_5F_OnTransition
	.byte 0

SkyPillar_5F_OnTransition:
	call SkyPillar_EventScript_MagmaStandVisibility
	call_if_lt VAR_SKY_PILLAR_STATE, 2, SkyPillar_5F_EventScript_CleanFloor
	return

SkyPillar_5F_EventScript_CleanFloor::
	setmaplayoutindex LAYOUT_SKY_PILLAR_5F_CLEAN
	return

SkyPillar_5F_EventScript_MagmaGrunt8::
	trainerbattle_single TRAINER_GRUNT_SKY_PILLAR_7, SkyPillar_5F_Text_MagmaGrunt8Intro, SkyPillar_5F_Text_MagmaGrunt8Defeat
	msgbox SkyPillar_5F_Text_MagmaGrunt8PostBattle, MSGBOX_AUTOCLOSE
	end

SkyPillar_5F_Text_MagmaGrunt8Intro:
	.string "This is it! The last line before\n"
	.string "the BOSS! For TEAM MAGMA!$"

SkyPillar_5F_Text_MagmaGrunt8Defeat:
	.string "TEAM MAGMA… forever…$"

SkyPillar_5F_Text_MagmaGrunt8PostBattle:
	.string "Go on. He's waiting for you. …He\n"
	.string "always was.$"

SkyPillar_5F_EventScript_MykoGrunt::
	lock
	msgbox SkyPillar_5F_Text_MykoGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_5F_EventScript_TiffGrunt::
	lock
	msgbox SkyPillar_5F_Text_TiffGrunt, MSGBOX_DEFAULT
	release
	end

SkyPillar_5F_Text_MykoGrunt:
	.string "Out of my way, kid! Can't you see\n"
	.string "I'm busy?!\p"
	.string "These two keep healing MY POKéMON\n"
	.string "too… Whose side are they on?!$"

SkyPillar_5F_Text_TiffGrunt:
	.string "She told me to drink more water\n"
	.string "and sleep eight hours.\p"
	.string "…I haven't slept in three days.\n"
	.string "TEAM MAGMA doesn't do weekends.$"

SkyPillar_5F_EventScript_MykoTiff::
	lock
	msgbox SkyPillar_5F_Text_Tiff, MSGBOX_DEFAULT
	call SkyPillar_EventScript_FriendHeal
	msgbox SkyPillar_5F_Text_Myko, MSGBOX_DEFAULT
	release
	end

SkyPillar_5F_Text_Tiff:
	.string "TIFF: There you are! Hold still.\n"
	.string "Doctor's orders!$"

SkyPillar_5F_Text_Myko:
	.string "MYKO: All patched up. Go get your\n"
	.string "dad.\p"
	.string "…Then PHO.$"

