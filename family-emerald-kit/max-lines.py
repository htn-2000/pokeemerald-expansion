# Max (Gym 5): one of Heston's three former best friends (with Meggie and Ariz), from a past life that has moved on.
# His lines are short, reserved and a little reminiscent: the friendship is behind them.
# Run from the pokeemerald-expansion folder, AFTER rewrite-family.py (this overrides its Max battle lines).
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

GYM = "data/maps/PetalburgCity_Gym/scripts.inc"
swap(GYM, "PetalburgCity_Gym_Text_NormanIntro", [
    "MAX: {PLAYER}.\\p",
    "Four BADGES. Like we always said\\n",
    "we'd get, back then.\\p",
    "Let's just battle.$"])
swap(GYM, "PetalburgCity_Gym_Text_NormanDefeat", [
    "…You've changed.\\p",
    "Here. Take this.$"])
swap(GYM, "PetalburgCity_Gym_Text_DadHappyAndSad", [
    "MAX: Take care of yourself.$"])
swap(GYM, "PetalburgCity_Gym_Text_DadGoingToKeepTraining", [
    "MAX: …Good luck, {PLAYER}.$"])
print("Updated Max's battle lines.")
