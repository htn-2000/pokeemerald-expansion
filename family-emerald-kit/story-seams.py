# Story seams (Heston 2026-12-02).
# 1. Move-in: the player is coming BACK to Littleroot, the family's old home, after years away
#    (that's why Petalburg remembers "the four kids", Max watched you grow up, and Birch's wife says
#    "look how big you've gotten"). The moving truck stays; the caretaker's lines now say "back home".
# 2. STEVEN leftovers in the main story: Mossdeep (King's Rock kid, house pointer) now point at TATE,
#    whose hideout is Steven's old house; the Fortree stone hunter met SALMAN (who studies stones).
#    Post-game Steven (Meteor Falls cave, Victory Road rematch) is left alone on purpose.
# (3. Why the parents lead opposite teams: TATE explains it in his Mossdeep hideout, in brothers-lines.py.)
# (4. Wally: already handled by wally-cleanup.py and jody-tutorial.py; his Verdanturf house and PokéNav
#     calls can't happen anymore, so nothing is left to change.)
# Run from the pokeemerald-expansion folder, after rewrite-family.py and before balance-fixes.py:
#   python3 /path/to/story-seams.py
import re

W = 34  # max characters per text line

def width(t):
    return len(re.sub(r"\{PLAYER\}", "XXXXXXX", re.sub(r"\{(?!PLAYER)[A-Z_]+\}", "", t)))

def wrap(boxes):
    out = []
    for bi, box in enumerate(boxes):
        lines, cur = [], ""
        for word in box.split(" "):
            if cur and width(cur + " " + word) > W:
                lines.append(cur); cur = word
            else:
                cur = (cur + " " + word) if cur else word
        lines.append(cur)
        for li, l in enumerate(lines):
            if li < len(lines) - 1:
                out.append(l + ("\\n" if li == 0 else "\\l"))
            else:
                out.append(l + ("$" if bi == len(boxes) - 1 else "\\p"))
    return out

def swap(mapname, label, boxes):
    path = "data/maps/%s/scripts.inc" % mapname
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    body = wrap(boxes)
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

# ---------------- 1. Coming home to Littleroot ----------------
swap("LittlerootTown", "LittlerootTown_Text_OurNewHomeLetsGoInside", [
    "CARETAKER: {PLAYER}, we're here, honey!",
    "It must be tiring riding with our things in the moving truck.",
    "Well… we're back. LITTLEROOT TOWN.",
    "It's been years, hasn't it? Your parents' old house, right where they left it.",
    "It hasn't changed a bit. I think you have, though.",
    "Your old room is still yours, {PLAYER}! Let's go inside."])
swap("LittlerootTown_BrendansHouse_1F", "PlayersHouse_1F_Text_MoversPokemonGoSetClock", [
    "The mover's POKéMON do all the work of moving us back in. This is so convenient!",
    "{PLAYER}, your old room is upstairs. Go check it out, dear!",
    "Your parents left you a new clock before they went away. Don't forget to set it!"])
swap("LittlerootTown_BrendansHouse_2F", "PlayersHouse_2F_Text_HowDoYouLikeYourRoom", [
    "CARETAKER: {PLAYER}, how does it feel to be back in your old room?",
    "Everything's put away neatly, just like when you were little!",
    "They finished moving everything in downstairs, too. POKéMON movers are so convenient!",
    "Oh, you should make sure that everything's all there on your desk."])

# ---------------- 2. STEVEN leftovers ----------------
swap("MossdeepCity", "MossdeepCity_Text_WantKingsRockStevenGaveMe", [
    "I got this from TATE, the guy in the house over there, but I don't know what it's good for.",
    "I think it's called KING'S ROCK. Do you want it?"])
swap("MossdeepCity", "MossdeepCity_Text_YouCanKeepIt", [
    "Why would you want it? You're weird.",
    "You can keep it, but keep it a secret from TATE."])
swap("MossdeepCity", "MossdeepCity_Text_StevensHouseOverThere", [
    "TATE's place is right over there! He calls it his “hideout.” Everybody knows it's there."])
swap("FortreeCity_House3", "FortreeCity_House3_Text_MetStevenHadAmazingPokemon", [
    "While speaking about POKéDEXES, I remembered something.",
    "I met this TRAINER, SALMAN, when I was searching for rare stones. He'd come all the way from overseas.",
    "Hoo, boy, he had some amazing POKéMON with him.",
    "They weren't just rare, they were trained to terrifying extremes!",
    "He might even be stronger than the GYM LEADER in this town…"])
print("Closed the story seams (homecoming, Steven leftovers).")
