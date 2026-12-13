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
# Gym Guy (v1.0.13): his advice still talked about Flannery's FIRE types.
swap(GYM, "LavaridgeTown_Gym_1F_Text_GymGuideAdvice", [
    "Hey, how's it going, CHAMPION-\\n",
    "bound {PLAYER}?\\p",
    "LAVARIDGE's GYM LEADER NATALYN\\n",
    "uses PSYCHIC-type POKéMON.\\p",
    "Her mind games will tie you up\\n",
    "in knots if you're not ready.\\p",
    "Hit back with BUG, GHOST, or DARK\\n",
    "moves, and keep your FIGHTING and\\l",
    "POISON types on the bench!\\p",
    "Watch out for her ace, though.\\n",
    "It's part FAIRY, so save a GHOST\\l",
    "or STEEL move for that one!$"])
swap(GYM, "LavaridgeTown_Gym_1F_Text_GymGuidePostVictory", [
    "Whoa! My head's still spinning\\n",
    "from that battle!$"])
# v1.0.14: her gym trainers still spoke Flannery's FIRE lines. The hot sand stays (it's still Lavaridge),
# but now they meditate in it.
# All gym trainer texts live in the 1F scripts.inc; the label prefix says which floor they stand on.
for prefix, label, body in [
    ("LavaridgeTown_Gym_1F", "Cole", {"Intro": ["Shh… I'm meditating in the hot\\n", "sand. Mind over matter!$"],
                   "Defeat": ["My focus… melted away…$"],
                   "PostBattle": ["Burying yourself in hot sand\\n", "clears the mind.\\p",
                                  "NATALYN says a calm mind is the\\n", "strongest move there is.$"]}),
    ("LavaridgeTown_Gym_1F", "Axle", {"Intro": ["I'm trying to empty my mind.\\n", "Don't come along and fill it up!$"],
                   "Defeat": ["I hope NATALYN reads your mind\\n", "and beats you to it!$"]}),
    ("LavaridgeTown_Gym_B1F", "Keegan", {"Defeat": ["Lose your focus, and you lose.\\n", "Simple as that…$"],
                     "PostBattle": ["Your skill is real…\\n", "But our LEADER NATALYN is sharp.\\p",
                                    "If you let your mind wander, she'll\\n", "see right through you.$"]}),
    ("LavaridgeTown_Gym_1F", "Gerald", {"Intro": ["Can your POKéMON stand up to\\n", "a mind stronger than theirs?$"],
                     "Defeat": ["My mind went totally blank…$"],
                     "PostBattle": ["They say a strong mind beats\\n", "strong muscles.\\p",
                                    "Your POKéMON beat me, so they\\n", "must have both!$"]}),
    ("LavaridgeTown_Gym_B1F", "Jeff", {"Intro": ["I already saw this battle in a\\n", "vision. I win. Sorry!$"],
                   "Defeat": ["My vision… was wrong?!$"],
                   "PostBattle": ["Well, so what? I say so what?\\n", "Visions are just a rough draft!\\p",
                                  "…Don't tell NATALYN I said that!$"]}),
]:
    for part, lines in body.items():
        swap(GYM, prefix + "_Text_" + label + part, lines)
g = open(GYM, encoding="utf-8").read()
assert g.count("giveitem ITEM_TM_OVERHEAT") == 2, "expected two Overheat gifts"
open(GYM, "w", encoding="utf-8").write(g.replace("giveitem ITEM_TM_OVERHEAT", "giveitem ITEM_TM_CALM_MIND"))
print("Updated Natalyn's lines and her TM (now Calm Mind).")
