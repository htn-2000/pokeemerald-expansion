# Myko & Tiff (Gym 7, Fairy double battle): a fun couple Heston has known for over a decade.
# Casual and laid back, work in the medical field, love gaming and their Vietnamese heritage.
# Heston met Myko in gym class. (They were twins in the original; now a couple.)
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/myko-tiff-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

GYM = "data/maps/MossdeepCity_Gym/scripts.inc"
swap(GYM, "MossdeepCity_Gym_Text_TateAndLizaIntro", [
    "MYKO: Ayy, {PLAYER}! Long time!\\p",
    "TIFF: Hiii! Surprised it's us?\\p",
    "MYKO: Last time was ROUTE 104, huh?\\n",
    "Me and little bro TOMMY, fishing.\\p",
    "Those MAGIKARP grew up, by the way.\\p",
    "TIFF: And my little TANDEMAUS grew\\n",
    "up into a MAUSHOLD! Look at them!\\p",
    "MYKO: We go way further back, though.\\n",
    "Ever since gym class.\\p",
    "TIFF: Now we both work in medicine.\\n",
    "The shifts are so long!\\p",
    "MYKO: So battles are how we unwind.\\n",
    "Like a good co-op game.\\p",
    "TIFF: Winners buy PHO after?\\p",
    "MYKO: Deal. Let's go!$"])
swap(GYM, "MossdeepCity_Gym_Text_TateAndLizaDefeat", [
    "MYKO: Aw, man! GG, {PLAYER}.\\p",
    "TIFF: GG! Okay, PHO's on us.\\p",
    "MYKO: And you earned this, too.$"])
swap(GYM, "MossdeepCity_Gym_Text_TateAndLizaPostBattle", [
    "MYKO: Doctor's orders: rest up and\\n",
    "heal your POKéMON before the\\l",
    "next one.\\p",
    "TIFF: And come visit us sometime!\\n",
    "We'll cook you something good.$"])
swap(GYM, "MossdeepCity_Gym_Text_TateAndLizaNeedTwoMons", [
    "MYKO: Whoa, hold up. This is a\\n",
    "double battle.\\p",
    "TIFF: You need at least two POKéMON\\n",
    "that can fight. Come back ready!$"])
# v1.0.14: Gym Guy and two gym trainers still called this a PSYCHIC gym.
swap(GYM, "MossdeepCity_Gym_Text_GymGuideAdvice", [
    "Yo, how's it going, CHAMPION-bound\\n",
    "{PLAYER}?\\p",
    "MYKO and TIFF use FAIRY-type\\n",
    "POKéMON, two at a time.\\p",
    "POISON and STEEL moves cut right\\n",
    "through them. Leave your DRAGONS\\l",
    "at home!\\p",
    "Careful, though. MYKO has a\\n",
    "GYARADOS and TIFF has a MAUSHOLD,\\l",
    "so bring more than FAIRY counters!\\p",
    "Those two have been together a\\n",
    "long time. Their teamwork is tight,\\l",
    "so show them yours. Go for it!$"])
swap(GYM, "MossdeepCity_Gym_Text_NateIntro", [
    "Hohoho.\\p",
    "You need me to show you how tenacious\\n",
    "the FAIRY type can be.$"])
swap(GYM, "MossdeepCity_Gym_Text_MaceyPostBattle", [
    "Humph! You may be strong, but you're\\n",
    "not suitable for the FAIRY type!\\p",
    "The way you battle is somehow brutal!$"])
print("Updated Myko and Tiff's lines.")
