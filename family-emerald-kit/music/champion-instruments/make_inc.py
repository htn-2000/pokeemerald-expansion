"""Writes custom_champ.inc from custom_boss.inc (orchestra + kit + guitars): new drum keys, choir 52, low brass 57, heroic brass 61."""
import re, os
H = os.path.dirname(os.path.abspath(__file__)); s = open(H + "/../orchestra-instruments/custom_boss.inc").read()
kit = open(H + "/../rival-instruments/custom_rival.inc").read(); kit = kit[kit.index("voice_group rival_drumset"):kit.index("voice_group custom_rival")].rstrip().split("\n")
for key, name, rel in ((37,"bdrum",240), (44,"gong",252), (49,"anvil",235)): kit[key - 35] = f"\tvoice_directsound_no_resample 60, 64, DirectSoundWaveData_champ_{name}, 255, 0, 255, {rel}"
kit[0] = kit[0].replace("rival_drumset", "champ_drumset")
ks = lambda n, roots, a, r: f"voice_group champ_{n}_keysplit\n" + "".join(f"\tvoice_directsound 60, 0, DirectSoundWaveData_champ_{n}_{x}, {a}, 0, 255, {r}\n" for x in roots)
L = s[s.index("voice_group custom_boss"):].replace("custom_boss", "custom_champ").rstrip("\n").split("\n")
L[1] = "\tvoice_keysplit_all voicegroup_champ_drumset"
for p, n in ((52,"choir"), (57,"lobrass"), (61,"hibrass")): L[p + 1] = f"\tvoice_keysplit voicegroup_champ_{n}_keysplit, keysplit_champ_{n} @ {p} champ"
open(H + "/custom_champ.inc", "w").write("@ custom_champ: custom_boss plus champion-instruments (program 0 keys 37 bass drum, 44 gong, 49 anvil; 52 choir, 57 low brass, 61 heroic brass)\n"
  + "\n".join(kit) + "\n\n" + ks("lobrass", (41,48,53,60), 255, 195) + "\n" + ks("hibrass", (60,67,74,77), 255, 195) + "\n" + ks("choir", (55,62,69), 90, 215) + "\n" + "\n".join(L) + "\n")
open(H + "/keysplits_champ.inc", "w").write("keysplit champ_lobrass, 24\n\tsplit 0, 45\n\tsplit 1, 51\n\tsplit 2, 57\n\tsplit 3, 108\n\nkeysplit champ_hibrass, 24\n\tsplit 0, 64\n\tsplit 1, 71\n\tsplit 2, 76\n\tsplit 3, 108\n\nkeysplit champ_choir, 24\n\tsplit 0, 59\n\tsplit 1, 66\n\tsplit 2, 108\n")
