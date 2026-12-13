# Victory Road trainer lines (drafted 2026-12-01).
# Cooltrainer MICHELLE (B1F) is the game's third Michelle, and she knows it.
# Run from the pokeemerald-expansion folder: python3 /path/to/victory-road-lines.py
import re

W = 34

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

def swap(path, label, boxes):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    body = wrap(boxes)
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

B1 = "data/maps/VictoryRoad_B1F/scripts.inc"
swap(B1, "VictoryRoad_B1F_Text_MichelleIntro", [
    "…",
    "Yes, there are two other MICHELLES in this game.",
    "No, I am not tied to a real person.",
    "Just… let's just get this over with."])
swap(B1, "VictoryRoad_B1F_Text_MichelleDefeat", [
    "…Of course.",
    "The other two lost to you too, didn't they?"])
swap(B1, "VictoryRoad_B1F_Text_MichellePostBattle", [
    "…Don't look at me like that.",
    "Nobody remembers the third MICHELLE.",
    "Not even the person who made this game.",
    "…The LEAGUE's that way. Go."])

print("Victory Road lines updated.")
