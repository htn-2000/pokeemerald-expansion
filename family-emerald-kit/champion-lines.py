# Champion Heston (Wallace's slot): the final challenge is yourself. The opening speech names the seven
# emotions from the ??? rival fights, in order, then reveals the enemy: yourself.
# Opening speech wording is Heston's own. {PLAYER} is the name the player picks (Heston, if he names himself).
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/champion-lines.py
import re
def swap(path, label, body):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

ROOM = "data/maps/EverGrandeCity_ChampionsRoom/scripts.inc"
swap(ROOM, "EverGrandeCity_ChampionsRoom_Text_IntroSpeech", [
    "HESTON: Hello, {PLAYER}.\\p",
    "I'm glad you made it here.\\p",
    "You see, you've experienced many\\n",
    "friends, family, and acquaintances.\\p",
    "But you've also faced many\\n",
    "challenges on the road to get here.\\p",
    "The spirit of adventure…\\n",
    "the pleasures of gluttony…\\p",
    "The pain of sadness…\\n",
    "the nerve of envy…\\p",
    "The blood of your anger…\\n",
    "The coldness of isolation…\\p",
    "And finally… the desire to be\\n",
    "greater than yourself… Ambition.\\p",
    "Today, you overcome those emotions.\\n",
    "You overcome the greatest enemy\\l",
    "to being the best version you\\l",
    "can be.\\p",
    "Yourself.$"])
swap(ROOM, "EverGrandeCity_ChampionsRoom_Text_Defeat", [
    "HESTON: …\\p",
    "So this is what it feels like\\n",
    "to finally beat yourself.\\p",
    "Well done, {PLAYER}.$"])
# Birch walks in right after this speech, then the Champion finishes the sentence below.
swap(ROOM, "EverGrandeCity_ChampionsRoom_Text_PostBattleSpeech", [
    "HESTON: Every emotion you faced…\\n",
    "you didn't run from any of them.\\p",
    "You carried them all this way,\\n",
    "and you let them make you stronger.\\p",
    "The friends who stood by you…\\n",
    "the family who shaped you…\\p",
    "They were part of this victory, too.\\p",
    "You're not the person who started\\n",
    "this journey anymore.\\p",
    "You're better.\\p",
    "And so, I now proclaim you to be\\n",
    "the new HOENN region…$"])
swap(ROOM, "EverGrandeCity_ChampionsRoom_Text_WallaceComeWithMe", [
    "HESTON: {PLAYER}…\\p",
    "No. Let me say it properly.\\p",
    "The new CHAMPION!\\p",
    "Come with me.$"])
print("Updated the Champion's lines.")
