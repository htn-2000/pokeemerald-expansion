@ HOA's black-market shop in Mauville's back alley (added by hoa-shop.py)

HoaShop_EventScript_Hoa::
	lock
	faceplayer
	goto_if_not_defeated TRAINER_VIVI, HoaShop_EventScript_NotYet
	goto_if_ge VAR_UNUSED_0x40FB, 4, HoaShop_EventScript_SoldOut
	goto_if_ne VAR_UNUSED_0x40FB, 0, HoaShop_EventScript_Welcome
	msgbox HoaShop_Text_FirstMeet, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_Open

HoaShop_EventScript_Welcome::
	msgbox HoaShop_Text_Welcome, MSGBOX_DEFAULT
HoaShop_EventScript_Open::
	showmoneybox 0, 0
HoaShop_EventScript_Menu::
	message HoaShop_Text_WhatYouWant
	waitmessage
	dynmultipush HoaShop_Text_Opt0, 0
	dynmultipush HoaShop_Text_Opt1, 1
	dynmultipush HoaShop_Text_Opt2, 2
	dynmultipush HoaShop_Text_Opt3, 3
	dynmultipush HoaShop_Text_Opt4, 4
	dynmultipush HoaShop_Text_Opt5, 5
	dynmultipush HoaShop_Text_Opt6, 6
	dynmultipush HoaShop_Text_Opt7, 7
	dynmultipush HoaShop_Text_Opt8, 8
	dynmultipush HoaShop_Text_Opt9, 9
	dynmultipush HoaShop_Text_Opt10, 10
	dynmultipush HoaShop_Text_OptLeave, 11
	dynmultistack 17, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	switch VAR_RESULT
	case 0, HoaShop_EventScript_Item0
	case 1, HoaShop_EventScript_Item1
	case 2, HoaShop_EventScript_Item2
	case 3, HoaShop_EventScript_Item3
	case 4, HoaShop_EventScript_Item4
	case 5, HoaShop_EventScript_Item5
	case 6, HoaShop_EventScript_Item6
	case 7, HoaShop_EventScript_Item7
	case 8, HoaShop_EventScript_Item8
	case 9, HoaShop_EventScript_Item9
	case 10, HoaShop_EventScript_Item10
	goto HoaShop_EventScript_Leave

HoaShop_EventScript_Item0::
	msgbox HoaShop_Text_Pitch0, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 50000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_LIFE_ORB
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 50000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_LIFE_ORB
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_Item1::
	msgbox HoaShop_Text_Pitch1, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask1, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 20000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_CHOICE_BAND
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 20000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_CHOICE_BAND
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_Item2::
	msgbox HoaShop_Text_Pitch2, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask2, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 20000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_CHOICE_SPECS
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 20000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_CHOICE_SPECS
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_Item3::
	msgbox HoaShop_Text_Pitch3, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask3, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 20000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_CHOICE_SCARF
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 20000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_CHOICE_SCARF
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_Item4::
	msgbox HoaShop_Text_Pitch4, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask4, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 8000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_FLAME_ORB
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 8000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_FLAME_ORB
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_Item5::
	msgbox HoaShop_Text_Pitch5, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask5, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 8000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_TOXIC_ORB
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 8000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_TOXIC_ORB
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_Item6::
	msgbox HoaShop_Text_Pitch6, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask6, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 10000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_BLACK_SLUDGE
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 10000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_BLACK_SLUDGE
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_Item7::
	msgbox HoaShop_Text_Pitch7, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask7, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 5000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_STICKY_BARB
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 5000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_STICKY_BARB
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_Item8::
	msgbox HoaShop_Text_Pitch8, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask8, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 3000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_IRON_BALL
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 3000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_IRON_BALL
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_Item9::
	msgbox HoaShop_Text_Pitch9, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask9, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 3000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_LAGGING_TAIL
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 3000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_LAGGING_TAIL
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_Item10::
	msgbox HoaShop_Text_Pitch10, MSGBOX_DEFAULT
	msgbox HoaShop_Text_Ask10, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
	checkmoney 3000
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
	checkitemspace ITEM_RING_TARGET
	goto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
	removemoney 3000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	msgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
	giveitem ITEM_RING_TARGET
	addvar VAR_UNUSED_0x40FB, 1
	goto HoaShop_EventScript_AfterBuy

HoaShop_EventScript_AfterBuy::
	goto_if_ge VAR_UNUSED_0x40FB, 4, HoaShop_EventScript_LastOne
	goto_if_eq VAR_UNUSED_0x40FB, 2, HoaShop_EventScript_TwoLeft
	msgbox HoaShop_Text_OneLeft, MSGBOX_DEFAULT
	goto HoaShop_EventScript_Open

HoaShop_EventScript_TwoLeft::
	msgbox HoaShop_Text_TwoLeft, MSGBOX_DEFAULT
	goto HoaShop_EventScript_Open

HoaShop_EventScript_LastOne::
	msgbox HoaShop_Text_LastOne, MSGBOX_DEFAULT
	release
	end

HoaShop_EventScript_NoDeal::
	msgbox HoaShop_Text_NoDeal, MSGBOX_DEFAULT
	goto HoaShop_EventScript_Menu

HoaShop_EventScript_NoMoney::
	msgbox HoaShop_Text_NoMoney, MSGBOX_DEFAULT
	goto HoaShop_EventScript_Menu

HoaShop_EventScript_NoRoom::
	msgbox HoaShop_Text_NoRoom, MSGBOX_DEFAULT
	goto HoaShop_EventScript_Menu

HoaShop_EventScript_Leave::
	hidemoneybox
	msgbox HoaShop_Text_Leave, MSGBOX_DEFAULT
	release
	end

HoaShop_EventScript_NotYet::
	msgbox HoaShop_Text_NotYet, MSGBOX_DEFAULT
	release
	end

HoaShop_EventScript_SoldOut::
	msgbox HoaShop_Text_SoldOut, MSGBOX_DEFAULT
	release
	end

HoaShop_Text_NotYet:
	.string "…What? This alley's closed.\p"
	.string "I don't deal with strangers.\n"
	.string "I live out on ROUTE 111.\p"
	.string "Beat me there, and maybe\n"
	.string "we'll talk.$"

HoaShop_Text_FirstMeet:
	.string "HOA: Psst! Hey. Yeah, you.\p"
	.string "You beat my PIKACHU family on\n"
	.string "ROUTE 111. So I guess you're cool.\p"
	.string "Don't tell JACOB about this.\n"
	.string "He thinks I sell PIKACHU stickers.\p"
	.string "I've got stuff they don't sell at\n"
	.string "the MART. Strong stuff…\l"
	.string "Every piece has a catch, though.\p"
	.string "And here's my rule: three items.\n"
	.string "That's it. Ever.\p"
	.string "After that, I never saw you.$"

HoaShop_Text_Welcome:
	.string "HOA: Back already? Keep your\n"
	.string "voice down.$"

HoaShop_Text_WhatYouWant:
	.string "What'll it be?$"

HoaShop_Text_Opt0:
	.string "CURSED ORB$"

HoaShop_Text_Pitch0:
	.string "HOA: Ooh, the good stuff. Every hit\n"
	.string "lands about 30% harder.\p"
	.string "But it eats a little HP every time\n"
	.string "you attack. And don't ask why it glows.$"

HoaShop_Text_Ask0:
	.string "The CURSED ORB is ¥50,000.\n"
	.string "Deal?$"

HoaShop_Text_Opt1:
	.string "GRUDGE BAND$"

HoaShop_Text_Pitch1:
	.string "HOA: Pumps ATTACK way up.\p"
	.string "The catch? Your POKéMON gets stuck\n"
	.string "on one move until it switches out.$"

HoaShop_Text_Ask1:
	.string "The GRUDGE BAND is ¥20,000.\n"
	.string "Deal?$"

HoaShop_Text_Opt2:
	.string "SHADY SPECS$"

HoaShop_Text_Pitch2:
	.string "HOA: Pumps SP. ATK way up.\p"
	.string "The catch? Your POKéMON gets stuck\n"
	.string "on one move until it switches out.$"

HoaShop_Text_Ask2:
	.string "The SHADY SPECS is ¥20,000.\n"
	.string "Deal?$"

HoaShop_Text_Opt3:
	.string "ZOOMY SCARF$"

HoaShop_Text_Pitch3:
	.string "HOA: Makes your POKéMON way faster.\p"
	.string "The catch? It gets stuck on one move\n"
	.string "until it switches out.$"

HoaShop_Text_Ask3:
	.string "The ZOOMY SCARF is ¥20,000.\n"
	.string "Deal?$"

HoaShop_Text_Opt4:
	.string "HOT ROCK$"

HoaShop_Text_Pitch4:
	.string "HOA: It burns whoever holds it.\n"
	.string "That's not a bug, that's the point.\p"
	.string "A POKéMON with GUTS gets stronger\n"
	.string "when it's burned. Anyone else, ouch.$"

HoaShop_Text_Ask4:
	.string "The HOT ROCK is ¥8,000.\n"
	.string "Deal?$"

HoaShop_Text_Opt5:
	.string "FUNKY ORB$"

HoaShop_Text_Pitch5:
	.string "HOA: Badly poisons whoever holds it.\p"
	.string "Sounds dumb, right? Not with POISON\n"
	.string "HEAL or GUTS. Anyone else, ouch.$"

HoaShop_Text_Ask5:
	.string "The FUNKY ORB is ¥8,000.\n"
	.string "Deal?$"

HoaShop_Text_Opt6:
	.string "MYSTERY GOO$"

HoaShop_Text_Pitch6:
	.string "HOA: A POISON type holding this heals\n"
	.string "a bit every turn.\p"
	.string "Give it to anything else and it gets\n"
	.string "hurt every turn instead. Gross, huh?$"

HoaShop_Text_Ask6:
	.string "The MYSTERY GOO is ¥10,000.\n"
	.string "Deal?$"

HoaShop_Text_Opt7:
	.string "HOT POTATO$"

HoaShop_Text_Pitch7:
	.string "HOA: Hurts whoever holds it, every\n"
	.string "single turn.\p"
	.string "But if a foe touches your POKéMON,\n"
	.string "it sticks to them instead. Hehe.$"

HoaShop_Text_Ask7:
	.string "The HOT POTATO is ¥5,000.\n"
	.string "Deal?$"

HoaShop_Text_Opt8:
	.string "BOWLING BALL$"

HoaShop_Text_Pitch8:
	.string "HOA: Cuts SPEED in half and drags\n"
	.string "the holder down to the ground.\p"
	.string "Junk on your own POKéMON. Now TRICK\n"
	.string "it onto a foe… that's the move.$"

HoaShop_Text_Ask8:
	.string "The BOWLING BALL is ¥3,000.\n"
	.string "Deal?$"

HoaShop_Text_Opt9:
	.string "NAP TAIL$"

HoaShop_Text_Pitch9:
	.string "HOA: The holder always moves last.\p"
	.string "Terrible to hold. Great to TRICK\n"
	.string "onto a fast foe.$"

HoaShop_Text_Ask9:
	.string "The NAP TAIL is ¥3,000.\n"
	.string "Deal?$"

HoaShop_Text_Opt10:
	.string "KICK ME SIGN$"

HoaShop_Text_Pitch10:
	.string "HOA: Takes away the holder's type\n"
	.string "immunities.\p"
	.string "Hand it to a foe with TRICK, and\n"
	.string "now GROUND moves hit flyers. Hehe.$"

HoaShop_Text_Ask10:
	.string "The KICK ME SIGN is ¥3,000.\n"
	.string "Deal?$"

HoaShop_Text_OptLeave:
	.string "LEAVE$"

HoaShop_Text_Deal:
	.string "HOA: Pleasure doing business.\n"
	.string "You didn't get this from me.$"

HoaShop_Text_TwoLeft:
	.string "HOA: Two more. Choose wisely.$"

HoaShop_Text_OneLeft:
	.string "HOA: One more, and then I'm gone.\n"
	.string "Make it count.$"

HoaShop_Text_LastOne:
	.string "HOA: And that's three.\n"
	.string "We're done. Forever.\p"
	.string "I'd say come visit, but I don't\n"
	.string "exist. Shh!$"

HoaShop_Text_NoDeal:
	.string "HOA: Your loss. It'll be gone\n"
	.string "tomorrow.\p"
	.string "…It won't. But still.$"

HoaShop_Text_NoMoney:
	.string "HOA: You can't afford that.\n"
	.string "No credit. No IOUs. No crying.$"

HoaShop_Text_NoRoom:
	.string "HOA: Your BAG's stuffed.\n"
	.string "Make some room first.$"

HoaShop_Text_Leave:
	.string "HOA: Go. And you never saw me.$"

HoaShop_Text_SoldOut:
	.string "HOA: Who are you? Never seen you\n"
	.string "before in my life.\p"
	.string "…Go on, shoo! You'll blow\n"
	.string "my cover!$"

