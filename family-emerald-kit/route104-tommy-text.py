# Youngster Billy -> Youngster Tommy (Route 104): new intro, defeat and post-battle lines.
# Run from the pokeemerald-expansion folder: python3 /path/to/route104-tommy-text.py
# Team edit: in src/data/trainers.party, TRAINER_BILLY gets Magikarp 6 (Splash, Tackle)
# and Magikarp 7 @ Oran Berry (Splash, Tackle), both Swift Swim. The Name line is in rename-cast.sh.
p = "data/text/trainers.inc"
s = open(p, encoding="utf-8").read()
old = '''Route104_Text_BillyIntro:
	.string "Leaving footprints in the sand is\\n"
	.string "so fun!$"

Route104_Text_BillyDefeat:
	.string "Waah! I got sand in my runners!\\n"
	.string "They're all gritty!$"

Route104_Text_BillyPostBattle:
	.string "I want to leave my footprints in\\n"
	.string "the sand everywhere, but they\\l"
	.string "disappear quickly…$"
'''
new = '''Route104_Text_BillyIntro:
	.string "My big brother gave me these\\n"
	.string "MAGIKARP to beat you with!$"

Route104_Text_BillyDefeat:
	.string "Waah! My brother said they'd\\n"
	.string "get really strong someday!$"

Route104_Text_BillyPostBattle:
	.string "Maybe I should go fishing with\\n"
	.string "my brother and train them more…$"
'''
assert s.count(old) == 1, "Billy's text was not found exactly once"
open(p, "w", encoding="utf-8").write(s.replace(old, new))
print("Updated Youngster Tommy's text.")

# Rustboro Gym's Youngster Tommy is the same kid, now with his real team.
import re
g = "data/maps/RustboroCity_Gym/scripts.inc"
s = open(g, encoding="utf-8").read()
def swap(s, label, body):
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    return pat.sub(lambda m: label + ":\n" + body, s)
s = swap(s, "RustboroCity_Gym_Text_TommyIntro",
    '\t.string "That wasn\'t very nice back there!\\n"\n'
    '\t.string "Now I have my real team!$"\n')
s = swap(s, "RustboroCity_Gym_Text_TommyDefeat",
    '\t.string "Not again! My real team, too?!$"\n')
open(g, "w", encoding="utf-8").write(s)
print("Updated Gym Tommy's text.")
