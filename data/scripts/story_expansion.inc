@ Story expansion (story-expansion.py). Generated; edit the script, not this file.

Story_EventScript_NeryBadgeLine::
	goto_if_set FLAG_BADGE08_GET, Story_EventScript_NeryBadge8
	goto_if_set FLAG_BADGE07_GET, Story_EventScript_NeryBadge7
	goto_if_set FLAG_BADGE06_GET, Story_EventScript_NeryBadge6
	goto_if_set FLAG_BADGE05_GET, Story_EventScript_NeryBadge5
	goto_if_set FLAG_BADGE04_GET, Story_EventScript_NeryBadge4
	goto_if_set FLAG_BADGE03_GET, Story_EventScript_NeryBadge3
	goto_if_set FLAG_BADGE02_GET, Story_EventScript_NeryBadge2
	msgbox PlayersHouse_1F_Text_YouShouldRestABit, MSGBOX_DEFAULT
	return

Story_EventScript_NeryBadge2::
	msgbox Story_Text_NeryBadge2, MSGBOX_DEFAULT
	return

Story_Text_NeryBadge2:
	.string "NERY: Look at you, all sunburnt\n"
	.string "from DEWFORD! Sit. Rest. I'll take\l"
	.string "care of your POKéMON.$"

Story_EventScript_NeryBadge3::
	msgbox Story_Text_NeryBadge3, MSGBOX_DEFAULT
	return

Story_Text_NeryBadge3:
	.string "NERY: Your mother used to come\n"
	.string "home smelling like the sea, too.\p"
	.string "…Rest a bit, honey.$"

Story_EventScript_NeryBadge4::
	msgbox Story_Text_NeryBadge4, MSGBOX_DEFAULT
	return

Story_Text_NeryBadge4:
	.string "NERY: I heard about MT. CHIMNEY.\p"
	.string "…I'm not going to ask. Just rest.$"

Story_EventScript_NeryBadge5::
	msgbox Story_Text_NeryBadge5, MSGBOX_DEFAULT
	return

Story_Text_NeryBadge5:
	.string "NERY: MAX called. He said you've\n"
	.string "changed.\p"
	.string "I told him that's what kids do.\n"
	.string "Rest, honey.$"

Story_EventScript_NeryBadge6::
	msgbox Story_Text_NeryBadge6, MSGBOX_DEFAULT
	return

Story_Text_NeryBadge6:
	.string "NERY: Your brothers used to fight\n"
	.string "over that chair. Now nobody sits\l"
	.string "in it.\p"
	.string "Sit. Rest.$"

Story_EventScript_NeryBadge7::
	msgbox Story_Text_NeryBadge7, MSGBOX_DEFAULT
	return

Story_Text_NeryBadge7:
	.string "NERY: Seven BADGES… I still have\n"
	.string "your first drawing on the fridge.\p"
	.string "Rest up, honey.$"

Story_EventScript_NeryBadge8::
	msgbox Story_Text_NeryBadge8, MSGBOX_DEFAULT
	return

Story_Text_NeryBadge8:
	.string "NERY: Whatever happens at the\n"
	.string "LEAGUE, this house will be here.\p"
	.string "So will I.$"

Story_EventScript_TruckWhisper::
	playse SE_M_GUST
	msgbox Story_Text_TruckWhisper, MSGBOX_DEFAULT
	closemessage
	return

Story_Text_TruckWhisper:
	.string "…\p"
	.string "-A wind blows in through the open\n"
	.string "door…-\p"
	.string "???: …Welcome back.$"

Story_EventScript_ParentsLetter::
	msgbox Story_Text_ParentsLetter, MSGBOX_SIGN
	end

Story_Text_ParentsLetter:
	.string "It's a letter.\p"
	.string "“Our dear {PLAYER}, work is taking\n"
	.string "us away again.\p"
	.string "We're sorry we can't be there when\n"
	.string "you move back in. Be good. Eat\l"
	.string "something.\p"
	.string "Love, Mom and Dad.”\p"
	.string "…The handwriting changes halfway\n"
	.string "through. Two different pens.$"

Story_EventScript_FamilyPhoto::
	msgbox Story_Text_FamilyPhoto, MSGBOX_SIGN
	end

Story_Text_FamilyPhoto:
	.string "A family photo. Mom, Dad, TATE,\n"
	.string "KIP and you.\p"
	.string "Everyone is laughing except Dad,\n"
	.string "who is trying very hard not to.$"

Story_EventScript_TrioPhoto::
	msgbox Story_Text_TrioPhoto, MSGBOX_SIGN
	end

Story_Text_TrioPhoto:
	.string "Four kids in front of PETALBURG\n"
	.string "GYM: you, MAX, MEGGIE and ARIZ.\p"
	.string "On the back: “Friends forever.”\n"
	.string "The ink has faded.$"

Story_EventScript_GivePawniard::
	specialvar VAR_RESULT, Script_GetPlayerCharacter
	goto_if_eq VAR_RESULT, PLAYER_KIP, Story_EventScript_GiveFuecoco
	givemon SPECIES_PAWNIARD, 20
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, Story_EventScript_PawniardParty
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, Story_EventScript_PawniardPC
	msgbox Story_Text_PawniardNoRoom, MSGBOX_DEFAULT
	return

Story_EventScript_PawniardParty::
	call Story_EventScript_PawniardFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Story_Return
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	return

Story_EventScript_PawniardPC::
	msgbox Story_Text_PawniardPCLine, MSGBOX_DEFAULT
	call Story_EventScript_PawniardFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	call_if_eq VAR_RESULT, YES, Common_EventScript_NameReceivedBoxMon
	call Common_EventScript_TransferredToPC
	return

Story_EventScript_PawniardFanfare::
	bufferspeciesname STR_VAR_2, SPECIES_PAWNIARD
	playfanfare MUS_OBTAIN_ITEM
	message Story_Text_ObtainedGiftMon
	waitmessage
	waitfanfare
	bufferspeciesname STR_VAR_1, SPECIES_PAWNIARD
	return

Story_EventScript_GiveOnix::
	specialvar VAR_RESULT, Script_GetPlayerCharacter
	goto_if_eq VAR_RESULT, PLAYER_TATE, Story_EventScript_GiveFuecoco
	givemon SPECIES_ONIX, 20
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, Story_EventScript_OnixParty
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, Story_EventScript_OnixPC
	msgbox Story_Text_OnixNoRoom, MSGBOX_DEFAULT
	return

Story_EventScript_OnixParty::
	call Story_EventScript_OnixFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Story_Return
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	return

Story_EventScript_OnixPC::
	msgbox Story_Text_OnixPCLine, MSGBOX_DEFAULT
	call Story_EventScript_OnixFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	call_if_eq VAR_RESULT, YES, Common_EventScript_NameReceivedBoxMon
	call Common_EventScript_TransferredToPC
	return

Story_EventScript_OnixFanfare::
	bufferspeciesname STR_VAR_2, SPECIES_ONIX
	playfanfare MUS_OBTAIN_ITEM
	message Story_Text_ObtainedGiftMon
	waitmessage
	waitfanfare
	bufferspeciesname STR_VAR_1, SPECIES_ONIX
	return

@ Heston's gift, in place of the one from the brother you're playing
Story_EventScript_GiveFuecoco::
	givemon SPECIES_FUECOCO, 20
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, Story_EventScript_FuecocoParty
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, Story_EventScript_FuecocoPC
	msgbox Story_Text_FuecocoNoRoom, MSGBOX_DEFAULT
	return

Story_EventScript_FuecocoParty::
	call Story_EventScript_FuecocoFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Story_Return
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	return

Story_EventScript_FuecocoPC::
	msgbox Story_Text_FuecocoPCLine, MSGBOX_DEFAULT
	call Story_EventScript_FuecocoFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	call_if_eq VAR_RESULT, YES, Story_EventScript_NameFuecocoInBox
	setvar VAR_TEMP_TRANSFERRED_SPECIES, SPECIES_FUECOCO
	call Common_EventScript_TransferredToPC
	return

@ Common_EventScript_NameReceivedBoxMon without the faceplayer: nobody was talked to here
Story_EventScript_NameFuecocoInBox::
	fadescreen FADE_TO_BLACK
	setvar VAR_0x8004, PC_MON_CHOSEN
	special ChangePokemonNickname
	return

Story_EventScript_FuecocoFanfare::
	bufferspeciesname STR_VAR_2, SPECIES_FUECOCO
	playfanfare MUS_OBTAIN_ITEM
	message Story_Text_ObtainedGiftMon
	waitmessage
	waitfanfare
	bufferspeciesname STR_VAR_1, SPECIES_FUECOCO
	return

Story_Text_PawniardPCLine:
	.string "KIP: Your party's packed, huh?\n"
	.string "Figures. You never could travel\l"
	.string "light.\p"
	.string "I'll send it to your PC. Don't\n"
	.string "leave it in there forever.$"

Story_Text_PawniardNoRoom:
	.string "KIP: …No room anywhere? Not even\n"
	.string "your BOXES?\p"
	.string "Unbelievable, CHINESE. Guess this\n"
	.string "one stays with me.$"

Story_Text_OnixPCLine:
	.string "TATE: Whoa, full house! Look at\n"
	.string "you, Mr. Popular.\p"
	.string "I'll beam it to your PC. Go say hi\n"
	.string "to it sometime, MONKEY.$"

Story_Text_OnixNoRoom:
	.string "TATE: Party full AND your BOXES\n"
	.string "are full? MONKEY, that's a lot of\l"
	.string "friends.\p"
	.string "Guess this one stays with me. It\n"
	.string "likes the city anyway.$"

Story_Text_ObtainedGiftMon:
	.string "{PLAYER} received the {STR_VAR_2}!$"

Story_Return::
	return

Story_Slateport_PlaceGuide::
	call_if_eq VAR_UNUSED_0x40F7, 1, Story_Slateport_Place1
	call_if_eq VAR_UNUSED_0x40F7, 2, Story_Slateport_Place2
	call_if_eq VAR_UNUSED_0x40F7, 3, Story_Slateport_Place3
	call_if_eq VAR_UNUSED_0x40F7, 4, Story_Slateport_Place4
	return

Story_Slateport_Place1::
	setobjectxyperm LOCALID_STORY_SLATEPORT_KIP, 19, 52
	setobjectmovementtype LOCALID_STORY_SLATEPORT_KIP, MOVEMENT_TYPE_FACE_RIGHT
	return

Story_Slateport_Place2::
	setobjectxyperm LOCALID_STORY_SLATEPORT_KIP, 15, 53
	setobjectmovementtype LOCALID_STORY_SLATEPORT_KIP, MOVEMENT_TYPE_FACE_RIGHT
	return

Story_Slateport_Place3::
	setobjectxyperm LOCALID_STORY_SLATEPORT_KIP, 25, 40
	setobjectmovementtype LOCALID_STORY_SLATEPORT_KIP, MOVEMENT_TYPE_FACE_RIGHT
	return

Story_Slateport_Place4::
	setobjectxyperm LOCALID_STORY_SLATEPORT_KIP, 28, 28
	setobjectmovementtype LOCALID_STORY_SLATEPORT_KIP, MOVEMENT_TYPE_FACE_RIGHT
	return

Story_Slateport_TourStart::
	lockall
	setvar VAR_UNUSED_0x40F7, 1
	clearflag FLAG_UNUSED_0x030
	warpsilent MAP_SLATEPORT_CITY, 20, 52
	waitstate
	releaseall
	end

Story_Slateport_Stop1::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	playse SE_PIN
	applymovement LOCALID_STORY_SLATEPORT_KIP, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Story_Text_SlateportTour1, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x40F7, 2
	warpsilent MAP_SLATEPORT_CITY, 16, 53
	waitstate
	releaseall
	end

Story_Text_SlateportTour1:
	.string "KIP: Yo. CHINESE. Over here.\p"
	.string "Heard you were back in HOENN. Back\n"
	.string "in LITTLEROOT, even. NERY told me.\l"
	.string "Had to see for myself.\p"
	.string "…You look older. Still skinny.\p"
	.string "TATE's off being fancy somewhere,\n"
	.string "so you're stuck with me. Come on.\l"
	.string "I'll show you around.$"

Story_Slateport_Stop2::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Story_Text_SlateportTour2, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x40F7, 3
	warpsilent MAP_SLATEPORT_CITY, 26, 40
	waitstate
	releaseall
	end

Story_Text_SlateportTour2:
	.string "KIP: SLATEPORT MARKET. Dad used to\n"
	.string "bring us here every Sunday. Back\l"
	.string "when he was home on Sundays.\p"
	.string "He'd buy fish for Mom, even though\n"
	.string "he hates fish.\p"
	.string "And she'd make him steak, even\n"
	.string "though she hates steak.\p"
	.string "Then they'd argue about it the\n"
	.string "whole way home. …Good times.$"

Story_Slateport_Stop3::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Story_Text_SlateportTour3, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x40F7, 4
	warpsilent MAP_SLATEPORT_CITY, 29, 28
	waitstate
	releaseall
	end

Story_Text_SlateportTour3:
	.string "KIP: STERN's SHIPYARD. Guy builds\n"
	.string "subs to explore the bottom of the\l"
	.string "sea.\p"
	.string "Mom used to say the sea is where\n"
	.string "everything starts. Dad said the\l"
	.string "land is where everything lives.\p"
	.string "Same fight, every dinner.\p"
	.string "…You know, they used to… … …\p"
	.string "Forget it. Not my story to tell.\n"
	.string "Ask TATE. He likes talking.$"

Story_Slateport_Stop4::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Story_Text_SlateportTour4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox Story_Text_SlateportGift, MSGBOX_DEFAULT
	call Story_EventScript_GivePawniard
	msgbox Story_Text_SlateportOutro, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_STORY_SLATEPORT_KIP
	setflag FLAG_UNUSED_0x030
	setvar VAR_UNUSED_0x40F7, 5
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Story_Text_SlateportTour4:
	.string "KIP: That's the OCEANIC MUSEUM.\n"
	.string "Mom loved that place.\p"
	.string "…Huh. Look at that line.\p"
	.string "TEAM AQUA. They've been all over\n"
	.string "the news lately.\p"
	.string "… … …$"

Story_Text_SlateportGift:
	.string "KIP: Here. Before I forget.\p"
	.string "Mine's a PAWNIARD. Same as my\n"
	.string "first one.\p"
	.string "Stubborn. Hard-headed. It'll fit\n"
	.string "right in with you.$"

Story_Text_SlateportOutro:
	.string "KIP: Don't go easy on it. It hates\n"
	.string "that.\p"
	.string "…And if you go in there today,\n"
	.string "keep your eyes open, CHINESE.\p"
	.string "TATE's in MAUVILLE this week. Go\n"
	.string "find him. He'll talk your ear off.$"

Story_Mauville_PlaceGuide::
	call_if_eq VAR_UNUSED_0x40F7, 6, Story_Mauville_Place1
	call_if_eq VAR_UNUSED_0x40F7, 7, Story_Mauville_Place2
	call_if_eq VAR_UNUSED_0x40F7, 8, Story_Mauville_Place3
	return

Story_Mauville_Place1::
	setobjectxyperm LOCALID_STORY_MAUVILLE_TATE, 16, 15
	setobjectmovementtype LOCALID_STORY_MAUVILLE_TATE, MOVEMENT_TYPE_FACE_RIGHT
	return

Story_Mauville_Place2::
	setobjectxyperm LOCALID_STORY_MAUVILLE_TATE, 7, 14
	setobjectmovementtype LOCALID_STORY_MAUVILLE_TATE, MOVEMENT_TYPE_FACE_RIGHT
	return

Story_Mauville_Place3::
	setobjectxyperm LOCALID_STORY_MAUVILLE_TATE, 34, 6
	setobjectmovementtype LOCALID_STORY_MAUVILLE_TATE, MOVEMENT_TYPE_FACE_RIGHT
	return

Story_Mauville_TourStart::
	lockall
	setvar VAR_UNUSED_0x40F7, 6
	clearflag FLAG_UNUSED_0x031
	warpsilent MAP_MAUVILLE_CITY, 17, 15
	waitstate
	releaseall
	end

Story_Mauville_Stop1::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	playse SE_PIN
	applymovement LOCALID_STORY_MAUVILLE_TATE, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Story_Text_MauvilleTour1, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x40F7, 7
	warpsilent MAP_MAUVILLE_CITY, 8, 14
	waitstate
	releaseall
	end

Story_Text_MauvilleTour1:
	.string "TATE: MONKEY! Down here!\p"
	.string "Look at you. KIP said you got old.\n"
	.string "He lied. Same old big brother.\p"
	.string "Bet he dragged you around\n"
	.string "SLATEPORT and grunted the whole\l"
	.string "time.\p"
	.string "Welcome to MAUVILLE! Best city in\n"
	.string "HOENN. Everything under one roof.\p"
	.string "Come on. Let me show you the good\n"
	.string "stuff.$"

Story_Mauville_Stop2::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Story_Text_MauvilleTour2, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x40F7, 8
	warpsilent MAP_MAUVILLE_CITY, 35, 6
	waitstate
	releaseall
	end

Story_Text_MauvilleTour2:
	.string "TATE: The GAME CORNER. Mom made\n"
	.string "you promise never to let me in\l"
	.string "here.\p"
	.string "…So naturally, it's the first\n"
	.string "stop.\p"
	.string "Dad used to win us dolls here. Mom\n"
	.string "pretended to be mad, then put\l"
	.string "every one on the shelf.\p"
	.string "They're all still in a box\n"
	.string "somewhere in LITTLEROOT. She never\l"
	.string "threw a single one away.$"

Story_Mauville_Stop3::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Story_Text_MauvilleTour3, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox Story_Text_MauvilleGift, MSGBOX_DEFAULT
	call Story_EventScript_GiveOnix
	msgbox Story_Text_MauvilleOutro, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_STORY_MAUVILLE_TATE
	setflag FLAG_UNUSED_0x031
	setvar VAR_UNUSED_0x40F7, 9
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Story_Text_MauvilleTour3:
	.string "TATE: RYDEL's CYCLES. Got my first\n"
	.string "bike here. Rode it straight into a\l"
	.string "fountain.\p"
	.string "…Okay. Real talk for a second,\n"
	.string "MONKEY.\p"
	.string "Mom and Dad? It's a long story.\n"
	.string "You were away for the worst of it.\l"
	.string "I'll fill you in soon.\p"
	.string "For now, just know they both love\n"
	.string "us. Even when it doesn't look like\l"
	.string "it.$"

Story_Text_MauvilleGift:
	.string "TATE: Almost forgot. Got you\n"
	.string "something.\p"
	.string "This ONIX hatched at our old\n"
	.string "place, way back. One day it'll be\l"
	.string "a STEELIX.\p"
	.string "Tough as steel. Like my big\n"
	.string "brother.$"

Story_Text_MauvilleOutro:
	.string "TATE: Take care of it, MONKEY.\n"
	.string "It's family now.\p"
	.string "Now go get that BADGE. GANDHAR\n"
	.string "won't go easy on you. …Probably.\p"
	.string "See you around. Higher up than\n"
	.string "this, next time.$"

Story_Jagged_ShowKip::
	goto_if_unset FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY, Story_Return
	goto_if_ne VAR_UNUSED_0x40F8, 0, Story_Return
	clearflag FLAG_UNUSED_0x032
	return

Story_Jagged_Kip::
	goto_if_unset FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY, Story_End
	lockall
	playse SE_PIN
	applymovement LOCALID_STORY_JAGGED_KIP, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Story_Text_JaggedKip, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_STORY_JAGGED_KIP
	setflag FLAG_UNUSED_0x032
	setvar VAR_UNUSED_0x40F8, 1
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Story_End::
	end

Story_Text_JaggedKip:
	.string "KIP: Yo. CHINESE.\p"
	.string "So now you know. Mom's AQUA, Dad's\n"
	.string "MAGMA. Family business, I guess.\p"
	.string "…Yeah, I knew. TATE too. We\n"
	.string "figured you'd find out on your\l"
	.string "own. You always do.\p"
	.string "If the old man ever tries\n"
	.string "something big, call me. I'll be\l"
	.string "there.\p"
	.string "Now quit standing around. Go get\n"
	.string "your BADGES.$"

Story_Hideout_Intro::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	playbgm MUS_VS_KIP, FALSE
	msgbox Story_Text_HideoutIntro, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_STORY_HIDEOUT_INTRO_TATE
	removeobject LOCALID_STORY_HIDEOUT_INTRO_KIP
	removeobject LOCALID_STORY_HIDEOUT_INTRO_SALMAN
	removeobject LOCALID_STORY_HIDEOUT_INTRO_BRIAN
	setflag FLAG_UNUSED_0x034
	clearflag FLAG_UNUSED_0x033
	addobject LOCALID_STORY_HIDEOUT_1F_ALLY
	addobject LOCALID_STORY_HIDEOUT_1F_ALLYMON
	addobject LOCALID_STORY_HIDEOUT_1F_FOEMON
	addobject LOCALID_STORY_HIDEOUT_1F_FOE
	setvar VAR_UNUSED_0x40F9, 1
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Story_Text_HideoutIntro:
	.string "TATE: MONKEY! Wait up!\p"
	.string "KIP: You weren't gonna go in there\n"
	.string "alone, were you?\p"
	.string "SALMAN: Assalamu alaikum, my\n"
	.string "friend! TATE called us. We came as\l"
	.string "fast as we could.\p"
	.string "BRIAN: Never go into a fight\n"
	.string "without support. We'll hold the\l"
	.string "flanks.\p"
	.string "BRIAN: You go find your father.\p"
	.string "TATE: Spread out! MONKEY, straight\n"
	.string "up the middle!$"

Story_Hideout_SALMAN::
	msgbox Story_Text_HideoutSALMAN, MSGBOX_NPC
	end

Story_Text_HideoutSALMAN:
	.string "SALMAN: Yalla, my friend! Go on!\p"
	.string "A falcon never lets go of its\n"
	.string "prey. I've got this one!$"

Story_Hideout_Foe0::
	msgbox Story_Text_HideoutFoe0, MSGBOX_SIGN
	end

Story_Text_HideoutFoe0:
	.string "MAGMA GRUNT: Not now, kid! This\n"
	.string "one's a monster!$"

Story_Hideout_BRIAN::
	msgbox Story_Text_HideoutBRIAN, MSGBOX_NPC
	end

Story_Text_HideoutBRIAN:
	.string "BRIAN: Don't wait on me! Keep\n"
	.string "moving forward.\p"
	.string "I'll hold this flank. Go!$"

Story_Hideout_Foe1::
	msgbox Story_Text_HideoutFoe1, MSGBOX_SIGN
	end

Story_Text_HideoutFoe1:
	.string "MAGMA GRUNT: Who ARE these\n"
	.string "people?! The BOSS never said\l"
	.string "anything about this!$"

Story_Hideout_TATE::
	msgbox Story_Text_HideoutTATE, MSGBOX_NPC
	end

Story_Text_HideoutTATE:
	.string "TATE: Yo, MONKEY! Dad's up ahead.\p"
	.string "…Go talk some sense into him. I\n"
	.string "got this clown.$"

Story_Hideout_Foe2::
	msgbox Story_Text_HideoutFoe2, MSGBOX_SIGN
	end

Story_Text_HideoutFoe2:
	.string "MAGMA GRUNT: Ugh! Is the BOSS's\n"
	.string "whole family here?!$"

Story_Hideout_KIP::
	msgbox Story_Text_HideoutKIP, MSGBOX_NPC
	end

Story_Text_HideoutKIP:
	.string "KIP: Go, CHINESE! Dad's through\n"
	.string "there.\p"
	.string "…Give him one for me.$"

Story_Hideout_Foe3::
	msgbox Story_Text_HideoutFoe3, MSGBOX_SIGN
	end

Story_Text_HideoutFoe3:
	.string "MAGMA GRUNT: I signed up to dig\n"
	.string "holes, not fight your brother!$"

Story_EventScript_QuocDesk::
	msgbox Story_Text_QuocDesk, MSGBOX_SIGN
	end

Story_EventScript_ShanaDesk::
	msgbox Story_Text_ShanaDesk, MSGBOX_SIGN
	end

Story_Text_QuocDesk:
	.string "It's QUOC's desk. Maps of HOENN,\n"
	.string "covered in red marker.\p"
	.string "A photo of you is taped to the\n"
	.string "monitor. Underneath, in marker:\l"
	.string "“MY KID.”\p"
	.string "There's a sticky note, too: “Call\n"
	.string "home.” It's been crossed out and\l"
	.string "rewritten many times.$"

Story_Text_ShanaDesk:
	.string "It's SHANA's desk. It's covered in\n"
	.string "letters.\p"
	.string "Every one starts “Dear {PLAYER},”…\n"
	.string "None of them were ever sent.\p"
	.string "The top one just says: “I'm sorry\n"
	.string "I wasn't there for your first\l"
	.string "POKéMON.”$"

Story_R128_Yes::
	msgbox Story_Text_R128Yes, MSGBOX_DEFAULT
	return

Story_R128_No::
	msgbox Story_Text_R128No, MSGBOX_DEFAULT
	return

Story_Text_R128Forgive:
	.string "-Forgive her?-$"

Story_Text_R128Yes:
	.string "SHANA: …Thank you, sweetie.\p"
	.string "That's more than I deserve.$"

Story_Text_R128No:
	.string "SHANA: …That's fair.\p"
	.string "I'll earn it. I promise.$"

Story_Text_ChampionWhisper:
	.string "…\p"
	.string "-A wind blows through the\n"
	.string "CHAMPION's room…-\p"
	.string "-The whispers are coming from\n"
	.string "right in front of you.-$"

Story_DinnerB_Setup::
	goto_if_ne VAR_UNUSED_0x40FA, 1, Story_Return
	clearflag FLAG_UNUSED_0x035
	setflag FLAG_HIDE_PLAYERS_HOUSE_DAD
	setobjectxyperm LOCALID_PLAYERS_HOUSE_1F_MOM, 4, 5
	setobjectmovementtype LOCALID_PLAYERS_HOUSE_1F_MOM, MOVEMENT_TYPE_FACE_DOWN
	return

Story_DinnerB_Start::
	lockall
	setvar VAR_UNUSED_0x40FA, 1
	warpsilent MAP_LITTLEROOT_TOWN_BRENDANS_HOUSE_1F, 4, 8
	waitstate
	releaseall
	end

Story_DinnerB_Scene::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	call Story_EventScript_DinnerTalk
	fadescreen FADE_TO_BLACK
	setflag FLAG_UNUSED_0x035
	setflag FLAG_UNUSED_0x036
	clearflag FLAG_HIDE_PLAYERS_HOUSE_DAD
	setvar VAR_UNUSED_0x40FA, 2
	msgbox Story_Text_NextMorning, MSGBOX_DEFAULT
	closemessage
	warpsilent MAP_LITTLEROOT_TOWN_BRENDANS_HOUSE_2F, 7, 1
	waitstate
	releaseall
	end

Story_DinnerB_Gate::
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, PlayersHouse_1F_EventScript_GetSSTicketAndSeeLatiTV
	goto_if_unset FLAG_UNUSED_0x036, Story_DinnerB_Start
	goto PlayersHouse_1F_EventScript_GetSSTicketAndSeeLatiTV
	end

Story_DinnerM_Setup::
	goto_if_ne VAR_UNUSED_0x40FA, 1, Story_Return
	clearflag FLAG_UNUSED_0x035
	setflag FLAG_HIDE_PLAYERS_HOUSE_DAD
	setobjectxyperm LOCALID_PLAYERS_HOUSE_1F_MOM, 6, 5
	setobjectmovementtype LOCALID_PLAYERS_HOUSE_1F_MOM, MOVEMENT_TYPE_FACE_DOWN
	return

Story_DinnerM_Start::
	lockall
	setvar VAR_UNUSED_0x40FA, 1
	warpsilent MAP_LITTLEROOT_TOWN_MAYS_HOUSE_1F, 6, 8
	waitstate
	releaseall
	end

Story_DinnerM_Scene::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	call Story_EventScript_DinnerTalk
	fadescreen FADE_TO_BLACK
	setflag FLAG_UNUSED_0x035
	setflag FLAG_UNUSED_0x036
	clearflag FLAG_HIDE_PLAYERS_HOUSE_DAD
	setvar VAR_UNUSED_0x40FA, 2
	msgbox Story_Text_NextMorning, MSGBOX_DEFAULT
	closemessage
	warpsilent MAP_LITTLEROOT_TOWN_MAYS_HOUSE_2F, 1, 1
	waitstate
	releaseall
	end

Story_DinnerM_Gate::
	checkplayergender
	goto_if_eq VAR_RESULT, MALE, PlayersHouse_1F_EventScript_GetSSTicketAndSeeLatiTV
	goto_if_unset FLAG_UNUSED_0x036, Story_DinnerM_Start
	goto PlayersHouse_1F_EventScript_GetSSTicketAndSeeLatiTV
	end

Story_EventScript_DinnerTalk::
	msgbox Story_Text_Dinner1, MSGBOX_DEFAULT
	closemessage
	delay 30
	msgbox Story_Text_Dinner2, MSGBOX_DEFAULT
	closemessage
	delay 40
	playse SE_M_GUST
	msgbox Story_Text_Dinner3, MSGBOX_DEFAULT
	closemessage
	delay 60
	return

Story_Text_Dinner1:
	.string "NERY: There you are! Sit, sit.\n"
	.string "Everyone's here.\p"
	.string "-For the first time in years,\n"
	.string "every chair at the table is full.-\p"
	.string "TATE: Champion sleeps in, huh,\n"
	.string "MONKEY?\p"
	.string "KIP: He earned it. …Don't tell him\n"
	.string "I said that.\p"
	.string "SHANA: I made fish, sweetie.\p"
	.string "QUOC: And I made steak.\p"
	.string "SHANA: …Of course you did.\p"
	.string "QUOC: The land feeds the family,\n"
	.string "SHANA.\p"
	.string "SHANA: The sea feeds the land,\n"
	.string "dear.\p"
	.string "NERY: Surf and turf, then! Nobody\n"
	.string "floods or erupts anything at my\l"
	.string "table.\p"
	.string "QUOC: …Hahaha! Fair enough.$"

Story_Text_Dinner2:
	.string "G. SANDY: Ho ho! Now THIS is a\n"
	.string "simple life. A full table!\p"
	.string "SHANA: {PLAYER}… eat something. You\n"
	.string "look skinny.\p"
	.string "QUOC: Hey! That's my line!\p"
	.string "G. SANDY: Ho ho! You both got that\n"
	.string "line from ME.\p"
	.string "-Everyone laughs.-$"

Story_Text_Dinner3:
	.string "-Somewhere, very softly, a\n"
	.string "familiar voice…-\p"
	.string "???: …Welcome home.$"

Story_Text_NextMorning:
	.string "-The next morning…-$"

Story_EventScript_AngerIntro::
	specialvar VAR_RESULT, Script_GetPlayerCharacter
	goto_if_eq VAR_RESULT, PLAYER_HESTON, Story_EventScript_HestonAngerIntro
	msgbox Story_Text_AngerRest, MSGBOX_DEFAULT
	return

Story_EventScript_HestonAngerIntro::
	msgbox Story_Text_AngerDots, MSGBOX_DEFAULT
	playse SE_THUNDER
	msgbox Story_Text_AngerCrack, MSGBOX_DEFAULT
	msgbox Story_Text_AngerDots, MSGBOX_DEFAULT
	playse SE_THUNDER
	msgbox Story_Text_AngerSnap, MSGBOX_DEFAULT
	msgbox Story_Text_AngerDots, MSGBOX_DEFAULT
	msgbox Story_Text_AngerRest, MSGBOX_DEFAULT
	return

Story_Text_AngerDots:
	.string "…$"

Story_Text_AngerCrack:
	.string "-CRACK-$"

Story_Text_AngerSnap:
	.string "-SNAP-$"

Story_Text_AngerRest:
	.string "???: I give… I give…\p"
	.string "Just so they can all be free…\p"
	.string "WHO POURS INTO MY CUP?\p"
	.string "WHO NOTICES WHEN I'VE POURED\n"
	.string "OUT MY LAST DROP?\p"
	.string "I GIVE MY LAST DROP…\n"
	.string "THEY LOOK AT ME.\p"
	.string "THEY COMPLAIN THAT THEIR CUP\n"
	.string "ISN'T AS FULL AS IT COULD BE.\p"
	.string "WHEN MINE IS EMPTY.$"

Story_EventScript_Whale52::
	fadeoutbgm 1
	msgbox Story_Text_SeaQuiet, MSGBOX_DEFAULT
	closemessage
	delay 30
	playmoncry SPECIES_WAILORD, CRY_MODE_WEAK
	msgbox Story_Text_Sings52, MSGBOX_DEFAULT
	waitmoncry
	msgbox Story_Text_NothingBack, MSGBOX_DEFAULT
	closemessage
	delay 60
	fadedefaultbgm
	return

Story_Text_SeaQuiet:
	.string "-The sea goes quiet…-$"

Story_Text_Sings52:
	.string "-Somewhere far out, something\n"
	.string "sings at 52 hertz…-$"

Story_Text_NothingBack:
	.string "-…and nothing sings back.-$"

