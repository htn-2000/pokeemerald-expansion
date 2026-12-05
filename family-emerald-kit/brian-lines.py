# Brian (Gym 2): Heston's old boss at Baker Hughes. Finance and CFA, Brazilian Jiu-Jitsu, loves history and strategy.
# The quotes are placeholders from famous strategists; swap in Brian's own favourites.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/brian-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

GYM = "data/maps/DewfordTown_Gym/scripts.inc"
swap(GYM, "DewfordTown_Gym_Text_BrawlyIntro", [
    "I'm BRIAN, DEWFORD's GYM LEADER!\\p",
    "SALMAN told me you were coming.\\n",
    "Good. I trained you both well.\\p",
    "In finance and on the mat, the rule\\n",
    "is the same: manage your risk.\\p",
    "As SUN TZU said, every battle is\\n",
    "won before it is fought.\\p",
    "Let's see how well you prepared!$"])
swap(GYM, "DewfordTown_Gym_Text_BrawlyDefeat", [
    "Hah! You took me down like a\\n",
    "proper jiu-jitsu sweep!\\p",
    "IKE said plans are worthless, but\\n",
    "planning is everything.\\p",
    "Your planning paid off.\\n",
    "Take this GYM BADGE!$"])
swap(GYM, "DewfordTown_Gym_Text_BrawlyPostBattle", [
    # Brian's own quote (Heston 2026-12-04, Brian asked for it).
    "Here's one of my own, kid.\\p",
    "Thinking is to humans as swimming\\n",
    "is to cats.\\p",
    "They can do it… but they'd\\n",
    "prefer not to.\\p",
    "You? You thought your way through\\n",
    "my GYM. Keep swimming.$"])
print("Updated Brian's lines.")
