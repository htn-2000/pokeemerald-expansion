# Natalyn (Gym 4, Psychic): Heston's good friend. High energy up-and-comer building her career,
# focused on growing past the party life she used to live.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/natalyn-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

GYM = "data/maps/LavaridgeTown_Gym_1F/scripts.inc"
swap(GYM, "LavaridgeTown_Gym_1F_Text_FlanneryIntro", [
    "Hewwo Princess! Welcome to my GYM!\\p",
    "I'm NATALYN, the LEADER here,\\n",
    "and I'm just getting started!\\p",
    "I used to live for the party scene.\\n",
    "Now all that energy goes into me.\\p",
    "PSYCHIC POKéMON taught me focus.\\n",
    "Every day, a better version of me!\\p",
    "So let's go! Show me everything\\n",
    "you've got!$"])
swap(GYM, "LavaridgeTown_Gym_1F_Text_FlanneryDefeat", [
    "Whoa! Okay, that was amazing!\\p",
    "Losing used to ruin my whole night.\\n",
    "Now it just shows me where to grow.\\p",
    "Thanks for pushing me.\\n",
    "For that, you deserve this.$"])
swap(GYM, "LavaridgeTown_Gym_1F_Text_FlanneryPostBattle", [
    "Honestly? I'm still pretty new at\\n",
    "this GYM LEADER thing.\\p",
    "I don't really know the LEADERS\\n",
    "past here yet, so I can't tell you\\l",
    "what's coming.\\p",
    "Whoever they are, I bet you'll\\n",
    "crush it!$"])
# Her gym now gives TM04 Calm Mind instead of TM50 Overheat (a leftover from Flannery's Fire gym).
swap(GYM, "LavaridgeTown_Gym_1F_Text_ExplainOverheat", [
    "That TM04 contains CALM MIND.\\p",
    "It raises your POKéMON's SP. ATK\\n",
    "and SP. DEF at the same time.\\p",
    "Set up, stay focused, and then\\n",
    "hit hard. Trust me, it works!$"])
g = open(GYM, encoding="utf-8").read()
assert g.count("giveitem ITEM_TM_OVERHEAT") == 2, "expected two Overheat gifts"
open(GYM, "w", encoding="utf-8").write(g.replace("giveitem ITEM_TM_OVERHEAT", "giveitem ITEM_TM_CALM_MIND"))
print("Updated Natalyn's lines and her TM (now Calm Mind).")
