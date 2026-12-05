# Ariz (Elite Four #2, Ice; Phoebe's slot): one of Heston's three former best friends (with Max and Meggie).
# Very quiet, often just "…". The shortest lines of the group: little explanation, just battle,
# with glimpses of the old friendship.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/ariz-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

ROOM = "data/maps/EverGrandeCity_PhoebesRoom/scripts.inc"
swap(ROOM, "EverGrandeCity_PhoebesRoom_Text_IntroSpeech", [
    "…\\p",
    "…{PLAYER}.\\p",
    "…They said you'd make it.\\n",
    "How are they?\\p",
    "…Let's go.$"])
swap(ROOM, "EverGrandeCity_PhoebesRoom_Text_Defeat", [
    "…\\p",
    "…Same as back then.$"])
swap(ROOM, "EverGrandeCity_PhoebesRoom_Text_PostBattleSpeech", [
    "… … …\\p",
    "I never knew what to say.\\n",
    "At MAX's gym. At MEGGIE's. Here.\\p",
    "We were kids. Then we weren't.\\p",
    "Nobody did anything wrong.\\n",
    "We just… went different ways.\\p",
    "…I'm glad it was us, back then.\\p",
    "Go on, {PLAYER}.\\n",
    "Somebody's waiting for you.$"])
# Peaceful closure of the old-trio arc (Heston 2026-12-02): the friendship stays in the past, at peace.
print("Updated Ariz's lines.")
