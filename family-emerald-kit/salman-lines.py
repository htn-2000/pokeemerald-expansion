# Salman (Gym 1): visiting from Saudi Arabia; an old coworker from Baker Hughes, where you both worked under Brian.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/salman-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

GYM = "data/maps/RustboroCity_Gym/scripts.inc"
swap(GYM, "RustboroCity_Gym_Text_RoxanneIntro", [
    "Ahlan wa sahlan! I am SALMAN!\\p",
    "I flew all the way from SAUDI\\n",
    "ARABIA to give you a good fight.\\p",
    "Remember our days at BAKER HUGHES,\\n",
    "working together under BRIAN?\\p",
    "He taught us never to back down\\n",
    "from a hard job.\\p",
    "So show me what you've learned,\\n",
    "my friend. Yalla!$"])
swap(GYM, "RustboroCity_Gym_Text_RoxanneDefeat", [
    "Mashallah! You've grown strong.\\p",
    "BRIAN would be proud of you.\\p",
    "He runs the DEWFORD GYM now,\\n",
    "so expect him to be waiting.\\p",
    "The winner earns this, my friend.\\p",
    "Please accept the official POKéMON\\n",
    "LEAGUE STONE BADGE.$"])
swap(GYM, "RustboroCity_Gym_Text_RoxannePostBattle", [
    "Go on to DEWFORD and challenge\\n",
    "BRIAN. Tell him SALMAN says\\l",
    "salaam!\\p",
    "I'll be cheering for you from\\n",
    "back home. Ma'a salama!$"])
swap("data/maps/RustboroCity/scripts.inc", "RustboroCity_Text_GymSign", [
    "RUSTBORO CITY POKéMON GYM\\n",
    "LEADER: SALMAN\\p",
    "“ROCK-solid, all the way from\\n",
    "SAUDI ARABIA!”$"])
swap("data/maps/RustboroCity_House2/scripts.inc", "RustboroCity_House2_Text_RoxanneKnowsALot", [
    "SALMAN, the GYM LEADER, really knows\\n",
    "a lot about POKéMON.\\p",
    "He's really strong, too!$"])
print("Updated Salman's lines, the gym sign, and the Rustboro house NPC.")
