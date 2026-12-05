Test_Setup::
	givemon SPECIES_MEWTWO, 100, item=ITEM_MEWTWONITE_Y, move1=MOVE_AURA_SPHERE, move2=MOVE_SHADOW_BALL, move3=MOVE_EARTH_POWER, move4=MOVE_FLAMETHROWER
	givemon SPECIES_RAYQUAZA, 100
	setflag FLAG_SYS_POKEMON_GET
	setflag FLAG_SYS_POKEDEX_GET
	setflag FLAG_SYS_POKENAV_GET
	setflag FLAG_SYS_B_DASH
	setflag FLAG_RECEIVED_RUNNING_SHOES
	setflag FLAG_BADGE01_GET
	setflag FLAG_BADGE02_GET
	setflag FLAG_BADGE03_GET
	setflag FLAG_BADGE04_GET
	end

Test_BoatCall::
	lockall
	pokenavcall Route104_Text_DadPokenavCall
	waitmessage
	delay 30
	msgbox Route104_Text_RegisteredDadInPokenav, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

Test_MegaMons::
	givemon SPECIES_VENUSAUR, 60
	givemon SPECIES_LUCARIO, 60
	end

Test_Surfer::
	givemon SPECIES_LAPRAS, 60, move1=MOVE_SURF, move2=MOVE_ICE_BEAM
	setflag FLAG_BADGE05_GET
	end

Test_RockSmash::
	lockall
	special RockSmashWildEncounter
	goto_if_eq VAR_RESULT, FALSE, Test_RockSmashEnd
	waitstate
Test_RockSmashEnd::
	releaseall
	end
