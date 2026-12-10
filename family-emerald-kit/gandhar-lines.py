# Gandhar (Gym 3): Heston's lifelong friend. Engineer, career driven, laid back, loves motorcycles and a good time.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/gandhar-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

GYM = "data/maps/MauvilleCity_Gym/scripts.inc"
swap(GYM, "MauvilleCity_Gym_Text_WattsonIntro", [
    "Ayy, look who finally rolled in!\\p",
    "It's me, GANDHAR! We go way back,\\n",
    "so you know I don't stress much.\\p",
    "I engineer stuff all week and ride\\n",
    "my motorcycle all weekend.\\p",
    "Wired up this whole GYM myself.\\n",
    "Not bad, huh?\\p",
    "Alright, no pressure. Let's just\\n",
    "have a good time with this one!$"])
swap(GYM, "MauvilleCity_Gym_Text_WattsonDefeat", [
    "Haha, okay, okay! You got me!\\p",
    "No hard feelings. That was the\\n",
    "most fun I've had all week!\\p",
    "Here, you earned this BADGE!$"])
swap(GYM, "MauvilleCity_Gym_Text_WattsonPostBattle", [
    "You're really going places, huh?\\p",
    "Just don't forget to slow down\\n",
    "and enjoy the ride sometimes.$"])
swap(GYM, "MauvilleCity_Gym_Text_WattsonGoForthAndEndeavor", [
    "Catch you later!\\n",
    "Ride safe out there, alright?$"])
print("Updated Gandhar's lines.")
