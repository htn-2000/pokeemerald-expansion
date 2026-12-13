@ GUIDE NPC in every Pokemon Center (added by pc-guide.py)

PcGuide_EventScript_Guide::
	lock
	faceplayer
	msgbox PcGuide_Text_Hello, MSGBOX_DEFAULT
PcGuide_EventScript_Menu::
	message PcGuide_Text_WhatToKnow
	waitmessage
	dynmultipush PcGuide_Text_OptCaps, 0
	dynmultipush PcGuide_Text_OptEvo, 1
	dynmultipush PcGuide_Text_OptRegional, 2
	dynmultipush PcGuide_Text_OptTutors, 3
	dynmultipush PcGuide_Text_OptForget, 4
	dynmultipush PcGuide_Text_OptHyper, 10
	dynmultipush PcGuide_Text_OptStones, 5
	call_if_set FLAG_BADGE02_GET, PcGuide_EventScript_PushParadox
	dynmultipush PcGuide_Text_OptMega, 7
	call_if_set FLAG_BADGE05_GET, PcGuide_EventScript_PushPortals
	dynmultipush PcGuide_Text_OptBye, 9
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	switch VAR_RESULT
	case 0, PcGuide_EventScript_Caps
	case 1, PcGuide_EventScript_Evo
	case 2, PcGuide_EventScript_Regional
	case 3, PcGuide_EventScript_Tutors
	case 4, PcGuide_EventScript_Forget
	case 10, PcGuide_EventScript_Hyper
	case 5, PcGuide_EventScript_Stones
	case 6, PcGuide_EventScript_Paradox
	case 7, PcGuide_EventScript_Mega
	case 8, PcGuide_EventScript_Portals
	goto PcGuide_EventScript_Bye

PcGuide_EventScript_PushParadox::
	dynmultipush PcGuide_Text_OptParadox, 6
	return

PcGuide_EventScript_PushPortals::
	dynmultipush PcGuide_Text_OptPortals, 8
	return

PcGuide_EventScript_Bye::
	msgbox PcGuide_Text_Bye, MSGBOX_DEFAULT
	release
	end

PcGuide_EventScript_Again::
	goto PcGuide_EventScript_Menu

PcGuide_EventScript_Caps::
	goto_if_set FLAG_BADGE08_GET, PcGuide_EventScript_Cap8
	goto_if_set FLAG_BADGE07_GET, PcGuide_EventScript_Cap7
	goto_if_set FLAG_BADGE06_GET, PcGuide_EventScript_Cap6
	goto_if_set FLAG_BADGE05_GET, PcGuide_EventScript_Cap5
	goto_if_set FLAG_BADGE04_GET, PcGuide_EventScript_Cap4
	goto_if_set FLAG_BADGE03_GET, PcGuide_EventScript_Cap3
	goto_if_set FLAG_BADGE02_GET, PcGuide_EventScript_Cap2
	goto_if_set FLAG_BADGE01_GET, PcGuide_EventScript_Cap1
	goto PcGuide_EventScript_Cap0
PcGuide_EventScript_Cap0::
	msgbox PcGuide_Text_Cap0, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Cap1::
	msgbox PcGuide_Text_Cap1, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Cap2::
	msgbox PcGuide_Text_Cap2, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Cap3::
	msgbox PcGuide_Text_Cap3, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Cap4::
	msgbox PcGuide_Text_Cap4, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Cap5::
	msgbox PcGuide_Text_Cap5, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Cap6::
	msgbox PcGuide_Text_Cap6, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Cap7::
	msgbox PcGuide_Text_Cap7, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Cap8::
	msgbox PcGuide_Text_Cap8, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_Evo::
	msgbox PcGuide_Text_Evo, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_Regional::
	msgbox PcGuide_Text_Regional, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_Tutors::
	msgbox PcGuide_Text_Tutors, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_Stones::
	msgbox PcGuide_Text_Stones, MSGBOX_DEFAULT
	goto_if_set FLAG_BADGE04_GET, PcGuide_EventScript_Stones4
	goto_if_set FLAG_BADGE03_GET, PcGuide_EventScript_Stones3
	goto_if_set FLAG_BADGE02_GET, PcGuide_EventScript_Stones2
	msgbox PcGuide_Text_Stones0, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Stones2::
	msgbox PcGuide_Text_Stones2, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Stones3::
	msgbox PcGuide_Text_Stones3, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Stones4::
	msgbox PcGuide_Text_Stones4, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_Paradox::
	msgbox PcGuide_Text_Paradox, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_Mega::
	goto_if_unset FLAG_BADGE05_GET, PcGuide_EventScript_Mega0
	msgbox PcGuide_Text_Mega, MSGBOX_DEFAULT
	goto_if_set FLAG_BADGE08_GET, PcGuide_EventScript_Mega8
	goto_if_set FLAG_BADGE07_GET, PcGuide_EventScript_Mega7
	goto_if_set FLAG_BADGE06_GET, PcGuide_EventScript_Mega6
	msgbox PcGuide_Text_Mega5, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Mega0::
	msgbox PcGuide_Text_Mega0, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Mega6::
	msgbox PcGuide_Text_Mega6, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Mega7::
	msgbox PcGuide_Text_Mega7, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_Mega8::
	msgbox PcGuide_Text_Mega8, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_Portals::
	msgbox PcGuide_Text_Portals, MSGBOX_DEFAULT
	goto_if_set FLAG_UNUSED_0x020, PcGuide_EventScript_Again
	msgbox PcGuide_Text_PortalClue, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

@ FORGET A MOVE: the Lilycove Move Deleter's steps, free, HMs included.
PcGuide_EventScript_Forget::
	msgbox PcGuide_Text_ForgetIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PcGuide_EventScript_Again
PcGuide_EventScript_ForgetChoose::
	msgbox PcGuide_Text_ForgetWhichMon, MSGBOX_DEFAULT
	chooseboxmon SELECT_PC_MON_MOVE_DELETER
	waitstate
	goto_if_eq VAR_0x8004, PARTY_NOTHING_CHOSEN, PcGuide_EventScript_Again
	special IsSelectedMonEgg
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_ForgetEgg
	special GetNumMovesSelectedMonHas
	goto_if_eq VAR_RESULT, 1, PcGuide_EventScript_ForgetOnlyOne
	msgbox PcGuide_Text_ForgetWhichMove, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	special MoveDeleterChooseMoveToForget
	fadescreen FADE_FROM_BLACK
	goto_if_eq VAR_0x8005, MAX_MON_MOVES, PcGuide_EventScript_ForgetChoose
	special BufferMoveDeleterNicknameAndMove
	msgbox PcGuide_Text_ForgetConfirm, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PcGuide_EventScript_Again
	special IsLastMonThatKnowsSurf
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_ForgetSurf
	special MoveDeleterForgetMove
	playfanfare MUS_MOVE_DELETED
	waitfanfare
	msgbox PcGuide_Text_ForgetDone, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_ForgetEgg::
	msgbox PcGuide_Text_ForgetEgg, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_ForgetOnlyOne::
	special BufferMoveDeleterNicknameAndMove
	msgbox PcGuide_Text_ForgetOnlyOne, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again
PcGuide_EventScript_ForgetSurf::
	special BufferMoveDeleterNicknameAndMove
	msgbox PcGuide_Text_ForgetSurf, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_Text_Hello:
	.string "GUIDE: Hey there! This region plays\n"
	.string "by a few new rules.$"

PcGuide_Text_WhatToKnow:
	.string "What do you want to know?$"

PcGuide_Text_OptCaps:
	.string "LEVEL CAPS$"

PcGuide_Text_OptEvo:
	.string "EVOLUTION$"

PcGuide_Text_OptRegional:
	.string "REGIONAL FORMS$"

PcGuide_Text_OptTutors:
	.string "MOVE TUTORS$"

PcGuide_Text_OptForget:
	.string "FORGET A MOVE$"

PcGuide_Text_OptStones:
	.string "STONES$"

PcGuide_Text_OptParadox:
	.string "PARADOX POKéMON$"

PcGuide_Text_OptMega:
	.string "MEGA STONES$"

PcGuide_Text_OptPortals:
	.string "PORTALS$"

PcGuide_Text_OptBye:
	.string "BYE$"

PcGuide_Text_Bye:
	.string "GUIDE: Good luck out there!$"

PcGuide_Text_Cap0:
	.string "GUIDE: Your POKéMON can't grow past\n"
	.string "Lv 18 until you beat SALMAN.\p"
	.string "RARE CANDY and EXP stop at the\n"
	.string "cap too.$"

PcGuide_Text_Cap1:
	.string "GUIDE: Your POKéMON can't grow past\n"
	.string "Lv 26 until you beat BRIAN.\p"
	.string "RARE CANDY and EXP stop at the\n"
	.string "cap too.$"

PcGuide_Text_Cap2:
	.string "GUIDE: Your POKéMON can't grow past\n"
	.string "Lv 34 until you beat GANDHAR.\p"
	.string "RARE CANDY and EXP stop at the\n"
	.string "cap too.$"

PcGuide_Text_Cap3:
	.string "GUIDE: Your POKéMON can't grow past\n"
	.string "Lv 42 until you beat NATALYN.\p"
	.string "RARE CANDY and EXP stop at the\n"
	.string "cap too.$"

PcGuide_Text_Cap4:
	.string "GUIDE: Your POKéMON can't grow past\n"
	.string "Lv 50 until you beat MAX.\p"
	.string "RARE CANDY and EXP stop at the\n"
	.string "cap too.$"

PcGuide_Text_Cap5:
	.string "GUIDE: Your POKéMON can't grow past\n"
	.string "Lv 56 until you beat RAIIE.\p"
	.string "RARE CANDY and EXP stop at the\n"
	.string "cap too.$"

PcGuide_Text_Cap6:
	.string "GUIDE: Your POKéMON can't grow past\n"
	.string "Lv 70 until you beat MYKO & TIFF.\p"
	.string "RARE CANDY and EXP stop at the\n"
	.string "cap too.$"

PcGuide_Text_Cap7:
	.string "GUIDE: Your POKéMON can't grow past\n"
	.string "Lv 78 until you beat MEGGIE.\p"
	.string "RARE CANDY and EXP stop at the\n"
	.string "cap too.$"

PcGuide_Text_Cap8:
	.string "GUIDE: Eight BADGES! Your cap is\n"
	.string "Lv 100 now, for VICTORY ROAD and\l"
	.string "the POKéMON LEAGUE.$"

PcGuide_Text_Evo:
	.string "GUIDE: Nobody here needs a trade or\n"
	.string "a friendship check.\p"
	.string "POKéMON that used to need those now\n"
	.string "evolve by level or with a stone.\p"
	.string "KADABRA, HAUNTER and friends evolve\n"
	.string "at Lv 36. MACHOKE at Lv 32.$"

PcGuide_Text_Regional:
	.string "GUIDE: Want a different look? Use a\n"
	.string "stone instead of the level-up.\p"
	.string "SUN STONE gives the ALOLAN form.\n"
	.string "SHINY STONE, the GALARIAN form.\l"
	.string "DUSK STONE, the HISUIAN form.\p"
	.string "Saving one for a stone? Press B to\n"
	.string "stop the level-up evolution.$"

PcGuide_Text_Tutors:
	.string "GUIDE: Forgot a move? Open a POKéMON's\n"
	.string "MOVES page in its summary to\l"
	.string "relearn it any time.\p"
	.string "Tutors around HOENN teach special\n"
	.string "moves, once each: SLATEPORT,\l"
	.string "MAUVILLE, VERDANTURF, LAVARIDGE,\l"
	.string "FALLARBOR, FORTREE, LILYCOVE,\l"
	.string "MOSSDEEP, SOOTOPOLIS, PACIFIDLOG.$"

PcGuide_Text_Stones:
	.string "GUIDE: POKé MARTS sell evolution\n"
	.string "stones for ¥1,000.\p"
	.string "2 BADGES: FIRE, WATER, THUNDER, LEAF.\n"
	.string "3 BADGES: MOON, SUN, ICE.\l"
	.string "4 BADGES: SHINY, DUSK, DAWN.$"

PcGuide_Text_Stones0:
	.string "Come back with 2 BADGES for the\n"
	.string "first ones.$"

PcGuide_Text_Stones2:
	.string "You can buy the FIRE, WATER,\n"
	.string "THUNDER and LEAF STONES now.\l"
	.string "MOON, SUN and ICE come next BADGE.$"

PcGuide_Text_Stones3:
	.string "You can buy seven kinds now.\n"
	.string "SHINY, DUSK and DAWN come next BADGE.$"

PcGuide_Text_Stones4:
	.string "Every stone is on the shelves now.$"

PcGuide_Text_Paradox:
	.string "GUIDE: Keep your eyes open on the\n"
	.string "routes.\p"
	.string "About 1 in 50 wild POKéMON is a\n"
	.string "strange ancient or futuristic one.\p"
	.string "The further you travel, the stronger\n"
	.string "they get.$"

PcGuide_Text_Mega0:
	.string "GUIDE: MEGA STONES? MAX holds the key\n"
	.string "to that one.$"

PcGuide_Text_Mega:
	.string "GUIDE: With the MEGA RING, every new\n"
	.string "BADGE puts stronger MEGA STONES on\l"
	.string "the shelves, up to the eighth.$"

PcGuide_Text_Mega5:
	.string "Right now: your first partner's stone\n"
	.string "and lighter ones like BEEDRILLITE.\p"
	.string "Next BADGE: sturdier ones like\n"
	.string "AGGRONITE.$"

PcGuide_Text_Mega6:
	.string "Sturdier ones like AGGRONITE are in.\n"
	.string "Next BADGE: big hitters like\l"
	.string "GARDEVOIRITE.$"

PcGuide_Text_Mega7:
	.string "Big hitters like GARDEVOIRITE are in.\n"
	.string "Next BADGE: the strongest, like\l"
	.string "METAGROSSITE.$"

PcGuide_Text_Mega8:
	.string "Every MEGA STONE we sell is on the\n"
	.string "shelves now.$"

PcGuide_Text_Portals:
	.string "GUIDE: People have seen dark portals\n"
	.string "around HOENN.\p"
	.string "A legendary POKéMON waits inside\n"
	.string "each one. You get one try.\p"
	.string "Catch it, defeat it or run, and the\n"
	.string "portal vanishes. Say NO and it\l"
	.string "waits for you.$"

PcGuide_Text_PortalClue:
	.string "A fisherman told me the SCORCHED\n"
	.string "SLAB off ROUTE 120 hums with power.\p"
	.string "You'll need SURF to get there.$"

PcGuide_Text_ForgetIntro:
	.string "GUIDE: Stuck with an HM move? I can\n"
	.string "make a POKéMON forget any move,\l"
	.string "HMs included. Free of charge.\p"
	.string "Want me to?$"

PcGuide_Text_ForgetWhichMon:
	.string "Which POKéMON should forget a move?$"

PcGuide_Text_ForgetWhichMove:
	.string "Which move should be forgotten?$"

PcGuide_Text_ForgetConfirm:
	.string "Hm! {STR_VAR_1}'s {STR_VAR_2}?\n"
	.string "Forget it for good?$"

PcGuide_Text_ForgetDone:
	.string "Done! {STR_VAR_1} forgot\n"
	.string "{STR_VAR_2} completely.$"

PcGuide_Text_ForgetEgg:
	.string "That's an EGG! It doesn't know any\n"
	.string "moves yet.$"

PcGuide_Text_ForgetOnlyOne:
	.string "{STR_VAR_1} only knows one move.\n"
	.string "I can't take that away.$"

PcGuide_Text_ForgetSurf:
	.string "{STR_VAR_1} is the last of your\n"
	.string "POKéMON that knows SURF.\p"
	.string "Better keep it, or you'll be stuck!$"


PcGuide_EventScript_Hyper::
	msgbox PcGuide_Text_HyperIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PcGuide_EventScript_Again
	checkitem ITEM_BOTTLE_CAP
	goto_if_eq VAR_RESULT, FALSE, PcGuide_EventScript_HyperNoCap
	msgbox PcGuide_Text_HyperWhich, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, PcGuide_EventScript_Again
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, PcGuide_EventScript_HyperEgg
	canhypertrain 0, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	canhypertrain 1, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	canhypertrain 2, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	canhypertrain 3, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	canhypertrain 4, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	canhypertrain 5, VAR_0x8004
	goto_if_eq VAR_RESULT, TRUE, PcGuide_EventScript_HyperDo
	msgbox PcGuide_Text_HyperAlreadyPerfect, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_HyperDo::
	hypertrain 0, VAR_0x8004
	hypertrain 1, VAR_0x8004
	hypertrain 2, VAR_0x8004
	hypertrain 3, VAR_0x8004
	hypertrain 4, VAR_0x8004
	hypertrain 5, VAR_0x8004
	removeitem ITEM_BOTTLE_CAP
	playfanfare MUS_LEVEL_UP
	waitfanfare
	msgbox PcGuide_Text_HyperDone, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_HyperNoCap::
	msgbox PcGuide_Text_HyperNoCap, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_EventScript_HyperEgg::
	msgbox PcGuide_Text_HyperEgg, MSGBOX_DEFAULT
	goto PcGuide_EventScript_Again

PcGuide_Text_OptHyper:
	.string "HYPER TRAINING$"

PcGuide_Text_HyperIntro:
	.string "GUIDE: Bring me a BOTTLE CAP and I'll\n"
	.string "bring out a POKéMON's full potential.\p"
	.string "All six stats, one cap. POKé MARTS\n"
	.string "sell them once you have two BADGES.\p"
	.string "Want me to?$"

PcGuide_Text_HyperWhich:
	.string "Which POKéMON should I train?$"

PcGuide_Text_HyperNoCap:
	.string "GUIDE: You don't have a BOTTLE CAP.\n"
	.string "Come back when you do.$"

PcGuide_Text_HyperEgg:
	.string "GUIDE: I can't train an EGG.$"

PcGuide_Text_HyperAlreadyPerfect:
	.string "GUIDE: That one is already at its\n"
	.string "full potential. Keep your cap.$"

PcGuide_Text_HyperDone:
	.string "GUIDE: Done! Every stat is at its\n"
	.string "peak now.$"
