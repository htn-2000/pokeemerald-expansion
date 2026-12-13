# Wally leftovers after the Mauville fight (now the rival's Envy fight):
# - Wally and his uncle never move into Wanda's house in Verdanturf. Wanda keeps her tunnel story.
# - Wally never registers in (or calls) the POKéNAV.
# - Scott, who watches the Mauville fight, can't quite tell who you were battling.
# Run from the pokeemerald-expansion folder, after rename-cast.sh and rival-lines.py:
#   python3 /path/to/wally-cleanup.py
import re

def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

def replace_once(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == 1, "expected exactly one match in " + path + ":\n" + old
    open(path, "w", encoding="utf-8").write(s.replace(old, new))

MAU = "data/maps/MauvilleCity/scripts.inc"
replace_once(MAU,
    "\tclearflag FLAG_HIDE_VERDANTURF_TOWN_WANDAS_HOUSE_WALLY\n"
    "\tclearflag FLAG_HIDE_VERDANTURF_TOWN_WANDAS_HOUSE_WALLYS_UNCLE\n", "")
replace_once(MAU,
    "\tsetvar VAR_WALLY_CALL_STEP_COUNTER, 0\n"
    "\tsetflag FLAG_ENABLE_FIRST_WALLY_POKENAV_CALL\n", "")
swap(MAU, "MauvilleCity_Text_ScottYouDidntHoldBack", [
    "SCOTT: Hehe…\\n",
    "I was watching that match!\\p",
    "…Huh? Who were you battling\\n",
    "just now?\\p",
    "I could've sworn I saw someone…\\n",
    "Must be the city lights.\\p",
    "Anyway, you didn't hold anything\\n",
    "back. That's what a real POKéMON\\l",
    "battle is all about!\\p",
    "I idolize TRAINERS like that!\\p",
    "… … … … … …\\n",
    "I'll be cheering for you!$"])

WAN = "data/maps/VerdanturfTown_WandasHouse/scripts.inc"
W = "VerdanturfTown_WandasHouse_Text_"
swap(WAN, W + "MeetWanda", [
    "WANDA: Oh, hi! You must be a\\n",
    "TRAINER passing through.\\p",
    "I'm WANDA. My boyfriend's digging\\n",
    "a tunnel all the way from RUSTBORO\\l",
    "just to see me!\\p",
    "Isn't that sweet?\\n",
    "A little crazy, but sweet.$"])
swap(WAN, W + "DontWorryAboutWally", [
    "WANDA: Love finds a way, huh?\\n",
    "Even through solid rock!$"])
swap(WAN, W + "IfAnythingHappenedToWally", [
    "My daughter and her boyfriend are\\n",
    "inseparable now.\\p",
    "Young love… It reminds me of when\\n",
    "I was her age.$"])
swap(WAN, W + "WallyWasInEverGrande", [
    "I heard you made it all the way to\\n",
    "VICTORY ROAD! My, my!$"])

print("Cleaned up Wally's leftover scenes.")
