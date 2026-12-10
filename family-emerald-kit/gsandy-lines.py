# G. Sandy (Elite Four #1, Ghost; Sidney's slot). "G." is for Grandma: Heston's grandmother on his mom's side
# (so Shana, the Team Aqua leader, is her daughter, and Quoc of Team Magma is her son-in-law).
# Warm and cheerful; an older conservative woman who loves a simple life. Gentle banter about that,
# her current (ghostly) state, and the choices the player's parents made.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/gsandy-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

ROOM = "data/maps/EverGrandeCity_SidneysRoom/scripts.inc"
swap(ROOM, "EverGrandeCity_SidneysRoom_Text_IntroSpeech", [
    "Oh! There's my grandbaby!\\p",
    "Come here, let G. SANDY look at you.\\n",
    "So skinny! Are you eating enough?\\p",
    "All I ever wanted was a simple life.\\n",
    "A garden, a porch, Sunday church.\\p",
    "Then your mother runs off with\\n",
    "TEAM AQUA to flood the whole world!\\p",
    "And your father and his volcanoes…\\n",
    "I told her that man was trouble.\\p",
    "Well! Now that I've got all the time\\n",
    "in the world, I took up GHOSTS.\\p",
    "Don't make that face, sweetie.\\n",
    "Grandma's still got some fight in her!$"])
swap(ROOM, "EverGrandeCity_SidneysRoom_Text_Defeat", [
    "Oh my! Look at you go, sweetie!$"])
swap(ROOM, "EverGrandeCity_SidneysRoom_Text_PostBattleSpeech", [
    "You grew up so well, sweetie.\\p",
    "Your parents made their choices,\\n",
    "but you turned out just fine.\\p",
    "Go on now, don't keep them waiting.\\n",
    "And eat something!$"])
print("Updated G. Sandy's lines.")
