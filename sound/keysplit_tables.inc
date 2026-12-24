@ Due to the way mks4agb (Nintendo's tool) works, key split table labels can
@ appear before the actual start of the key split table data. If you look at
@ the first keysplit table (keysplit_piano), you'll notice it's offset backwards
@ by 36 bytes. This is because the key split tables don't map instruments
@ for the entire note range (0-127)--they only map subsets, and the upper
@ and lower ranges aren't necessarily 0 or 127.
@
@ For example if a key split table maps an note range of 10-20, then the key
@ split table label will be offset 10 bytes before the actual key split data
@ begins. Therefore, the notes naturally map to the key split table without
@ any extra offset calculation.

keysplit piano, 36
	split 0, 55
	split 1, 70
	split 2, 91
	split 3, 108

keysplit strings, 36
	split 0, 69
	split 1, 81
	split 2, 108

keysplit trumpet, 36
	split 0, 66
	split 1, 84
	split 2, 108

keysplit tuba, 24
	split 0, 42
	split 1, 108

keysplit french_horn, 36
	split 0, 66
	split 1, 108

keysplit oud, 24
	split 0, 53
	split 1, 60
	split 2, 67
	split 3, 108

keysplit supersaw, 24
	split 0, 68
	split 1, 108

keysplit tranh, 24
	split 0, 68
	split 1, 74
	split 2, 80
	split 3, 108

keysplit rival_power, 24
	split 0, 47
	split 1, 108

keysplit orch_piano, 12
	split 0, 31
	split 1, 37
	split 2, 43
	split 3, 49
	split 4, 55
	split 5, 61
	split 6, 67
	split 7, 73
	split 8, 79
	split 9, 85
	split 10, 108

keysplit orch_solovln, 12
	split 0, 57
	split 1, 62
	split 2, 66
	split 3, 72
	split 4, 78
	split 5, 108

keysplit orch_strings, 12
	split 0, 43
	split 1, 50
	split 2, 57
	split 3, 65
	split 4, 72
	split 5, 79
	split 6, 108

keysplit orch_violins, 12
	split 0, 58
	split 1, 65
	split 2, 72
	split 3, 79
	split 4, 108

keysplit orch_celli, 12
	split 0, 43
	split 1, 50
	split 2, 56
	split 3, 108

keysplit orch_tremolo, 12
	split 0, 63
	split 1, 72
	split 2, 108

keysplit orch_horn, 12
	split 0, 53
	split 1, 58
	split 2, 108

keysplit orch_organ, 12
	split 0, 52
	split 1, 61
	split 2, 70
	split 3, 79
	split 4, 108

keysplit orch_orgpedal, 12
	split 0, 33
	split 1, 108

keysplit orch_timpani, 12
	split 0, 44
	split 1, 108

keysplit orch_pizz, 12
	split 0, 46
	split 1, 56
	split 2, 108

keysplit orch_harp, 12
	split 0, 49
	split 1, 56
	split 2, 63
	split 3, 69
	split 4, 76
	split 5, 108

keysplit orch_trumpet, 12
	split 0, 61
	split 1, 67
	split 2, 74
	split 3, 108

keysplit orch_trombone, 12
	split 0, 50
	split 1, 57
	split 2, 108

keysplit orch_mutetpt, 12
	split 0, 67
	split 1, 74
	split 2, 108

keysplit orch_tenorsax, 12
	split 0, 62
	split 1, 68
	split 2, 74
	split 3, 108

keysplit orch_clarinet, 12
	split 0, 58
	split 1, 67
	split 2, 74
	split 3, 108

keysplit orch_flute, 12
	split 0, 73
	split 1, 81
	split 2, 108

keysplit champ_lobrass, 24
	split 0, 45
	split 1, 51
	split 2, 57
	split 3, 108

keysplit champ_hibrass, 24
	split 0, 64
	split 1, 71
	split 2, 76
	split 3, 108

keysplit champ_choir, 24
	split 0, 59
	split 1, 66
	split 2, 108
