# Meggie (Gym 8): one of Heston's three former best friends (with Max and Ariz). Similar vibe to Max,
# but she talks a bit more, is more relaxed and forgiving, and is open to reminiscing.
# Keep her defeat line short: the original was long enough to overflow a battle text buffer.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/meggie-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

GYM = "data/maps/SootopolisCity_Gym_1F/scripts.inc"
swap(GYM, "SootopolisCity_Gym_1F_Text_JuanIntro", [
    "{PLAYER}… Wow. It's really you.\\p",
    "I'm MEGGIE. Well, you know that.\\p",
    "Remember when it was you, me, MAX,\\n",
    "and ARIZ? We were always together.\\p",
    "Things changed. People move on.\\n",
    "I'm not upset about it anymore.\\p",
    "But for old times' sake, let's\\n",
    "make this one count.$"])
swap(GYM, "SootopolisCity_Gym_1F_Text_JuanDefeat", [
    "Ha… You've really grown.\\p",
    "I'm glad I got to see it.\\n",
    "The RAIN BADGE is yours.$"])
swap(GYM, "SootopolisCity_Gym_1F_Text_JuanPostBattle", [
    "With all the BADGES, head east to\\n",
    "EVER GRANDE and the POKéMON LEAGUE.\\p",
    "I heard ARIZ is up there now.\\n",
    "Say hi for me, okay?\\p",
    "It was nice remembering, {PLAYER}.\\n",
    "Take care.$"])
print("Updated Meggie's lines.")
