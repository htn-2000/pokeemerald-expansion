@ BRIAN's gift KUBFU outside the Magma Hideout (brian-kubfu.py)

Story_Jagged_ShowBrian::
	setflag FLAG_UNUSED_0x03A
	goto_if_unset FLAG_GROUDON_AWAKENED_MAGMA_HIDEOUT, Story_Return
	goto_if_set FLAG_UNUSED_0x039, Story_Return
	clearflag FLAG_UNUSED_0x03A
	@ He only walks up to you when you come out of the hideout
	getplayerxy VAR_0x8004, VAR_0x8005
	goto_if_ne VAR_0x8004, 16, Story_Return
	goto_if_lt VAR_0x8005, 18, Story_Return
	goto_if_gt VAR_0x8005, 19, Story_Return
	setvar VAR_TEMP_2, 1
	return

Story_Jagged_BrianMeets::
	lockall
	setvar VAR_TEMP_2, 0
	playse SE_PIN
	applymovement LOCALID_STORY_JAGGED_BRIAN, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_STORY_JAGGED_BRIAN, Common_Movement_Delay48
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	applymovement LOCALID_STORY_JAGGED_BRIAN, Story_Movement_BrianWalkUp
	waitmovement 0
	goto Story_Jagged_BrianGift

Story_Jagged_BrianTalk::
	lockall
	faceplayer
Story_Jagged_BrianGift::
	msgbox Story_Text_BrianKubfuBefore, MSGBOX_DEFAULT
	givemon SPECIES_KUBFU, 60
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Story_Jagged_BrianNoRoom
	removeobject LOCALID_STORY_JAGGED_KUBFU
	call_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, Story_Jagged_KubfuParty
	call_if_eq VAR_RESULT, MON_GIVEN_TO_PC, Story_Jagged_KubfuPC
	setflag FLAG_UNUSED_0x039
	msgbox Story_Text_BrianKubfuAfter, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_STORY_JAGGED_BRIAN
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Story_Jagged_BrianNoRoom::
	msgbox Story_Text_BrianKubfuNoRoom, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

Story_Jagged_KubfuParty::
	call Story_Jagged_KubfuFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Story_Jagged_KubfuDone
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
Story_Jagged_KubfuDone::
	setvar VAR_RESULT, MON_GIVEN_TO_PARTY  @ the caller checks it again for the PC
	return

Story_Jagged_KubfuPC::
	msgbox Story_Text_BrianKubfuPC, MSGBOX_DEFAULT
	call Story_Jagged_KubfuFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	call_if_eq VAR_RESULT, YES, Story_Jagged_NameKubfuInBox
	setvar VAR_TEMP_TRANSFERRED_SPECIES, SPECIES_KUBFU
	call Common_EventScript_TransferredToPC
	return

@ Common_EventScript_NameReceivedBoxMon also does faceplayer, which would turn the player around
@ here because nobody was talked to.
Story_Jagged_NameKubfuInBox::
	fadescreen FADE_TO_BLACK
	setvar VAR_0x8004, PC_MON_CHOSEN
	special ChangePokemonNickname
	return

Story_Jagged_KubfuFanfare::
	bufferspeciesname STR_VAR_2, SPECIES_KUBFU
	playfanfare MUS_OBTAIN_ITEM
	message Story_Text_ObtainedGiftMon
	waitmessage
	waitfanfare
	bufferspeciesname STR_VAR_1, SPECIES_KUBFU
	return

Story_Movement_BrianWalkUp:
	walk_up
	step_end

Story_Text_BrianKubfuBefore:
	.string "BRIAN: At ease, {PLAYER}.\p"
	.string "The whole mountain shook. I\n"
	.string "figured that was you and your\l"
	.string "father.\p"
	.string "You stood your ground against your\n"
	.string "own family, and you kept your\l"
	.string "head. No GYM can teach that.\p"
	.string "SENECA said that people learn\n"
	.string "while they teach. He was right. I\l"
	.string "learned plenty back when you\l"
	.string "worked for me.\p"
	.string "I think you're ready for your own\n"
	.string "student now.$"

Story_Text_BrianKubfuAfter:
	.string "BRIAN: That KUBFU trains at my\n"
	.string "GYM. It gets knocked down a lot,\l"
	.string "and it gets up every time.\p"
	.string "One day it will have to pick a\n"
	.string "path.\p"
	.string "A DUSK STONE teaches it to end a\n"
	.string "fight with a single strike.\p"
	.string "A DAWN STONE teaches it to flow\n"
	.string "like water and never stop\l"
	.string "striking.\p"
	.string "Don't rush it. In jiu-jitsu, a\n"
	.string "black belt is just a white belt\l"
	.string "who never quit.\p"
	.string "Take care of your student,\n"
	.string "{PLAYER}. Keep moving forward.$"

Story_Text_BrianKubfuNoRoom:
	.string "BRIAN: You've got no room for a\n"
	.string "student right now.\p"
	.string "Make some space. I'll hold this\n"
	.string "position.$"

Story_Text_BrianKubfuPC:
	.string "Your party is full, so KUBFU will\n"
	.string "wait for you in the PC.$"
