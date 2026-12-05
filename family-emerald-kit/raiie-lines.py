# Raiie (Gym 6): Heston's long-time friend. Reserved, has played many games with him, always has his back,
# spends her time taking care of family, glad to be out for a battle once in a while.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/raiie-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

GYM = "data/maps/FortreeCity_Gym/scripts.inc"
swap(GYM, "FortreeCity_Gym_Text_WinonaIntro", [
    "Oh, hey, {PLAYER}.\\p",
    "I'm RAIIE, the LEADER here.\\n",
    "You already knew that, though.\\p",
    "I'm usually home taking care of\\n",
    "my family these days.\\p",
    "So it's nice to get out for a\\n",
    "battle once in a while.\\p",
    "Just like all those games we\\n",
    "played. Ready?$"])
swap(GYM, "FortreeCity_Gym_Text_WinonaDefeat", [
    "…Yeah. You were always good\\n",
    "at this.\\p",
    "Here. You earned this BADGE.$"])
swap(GYM, "FortreeCity_Gym_Text_WinonaPostBattle", [
    "Whatever comes next, I've got\\n",
    "your back. Like always.\\p",
    "Let's play something again soon.$"])
print("Updated Raiie's lines.")
