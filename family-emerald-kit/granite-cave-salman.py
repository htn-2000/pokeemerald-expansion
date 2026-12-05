# Granite Cave: SALMAN takes Steven's place. Since your gym battle he's been studying the old stones
# in the caves, part of his journey from Saudi Arabia. MR. STONE funds his research, so the
# DEVON LETTER now goes to him. He still gives TM STEEL WING (a falcon's move).
# He doesn't register in the POKéNAV here (he already has a gym leader entry, and Steven's calls
# wouldn't fit him). Stand-in sprite: Roxanne's, the same one his gym uses.
# Run from the pokeemerald-expansion folder, after rename-cast.sh: python3 /path/to/granite-cave-salman.py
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

def replace_once(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == 1, "expected exactly one match in " + path + ":\n" + old
    open(path, "w", encoding="utf-8").write(s.replace(old, new))

# --- Who you're delivering to ---
swap("data/maps/RustboroCity_DevonCorp_3F/scripts.inc", "RustboroCity_DevonCorp_3F_Text_MrStoneIHaveFavor", [
    "I'm MR. STONE, the PRESIDENT of the DEVON CORPORATION.",
    "I'd just got word about you! You saved our staff not just once, but twice!",
    "I have a favor to ask of an amazing person like you.",
    "I understand that you're delivering a package to SLATEPORT's SHIPYARD.",
    "Well, on the way, could you stop off in DEWFORD TOWN?",
    "SALMAN, the GYM LEADER, is studying the stones in GRANITE CAVE. DEVON is funding his research.",
    "I was hoping that you'd deliver this LETTER to him."])
swap("data/maps/DewfordTown/scripts.inc", "Route104_Text_LandedInDewfordDeliverLetter", [
    "MR. BRINEY: Ahoy! We've hit land in DEWFORD.",
    "I suppose you're off to deliver that LETTER to, who was it now, SALMAN!"])
swap("data/maps/GraniteCave_1F/scripts.inc", "GraniteCave_1F_Text_GetsDarkAheadHereYouGo", [
    "Hey, you. It gets awfully dark ahead. It'll be tough trying to explore.",
    "That fellow who came by earlier… SALMAN, I think it was. Came all the way from SAUDI ARABIA!",
    "He knew how to use FLASH, so he ought to be all right, but…",
    "Well, for us HIKERS, helping out those that we meet is our motto.",
    "Here you go, I'll pass this on to you."])

# --- The meeting ---
R = "data/maps/GraniteCave_StevensRoom/scripts.inc"
G = "GraniteCave_StevensRoom_Text_"
replace_once("data/maps/GraniteCave_StevensRoom/map.json",
    '"graphics_id": "OBJ_EVENT_GFX_STEVEN"', '"graphics_id": "OBJ_EVENT_GFX_ROXANNE"')
swap(R, G + "ImStevenLetterForMe", [
    "SALMAN: {PLAYER}! Ahlan, my friend!",
    "Fancy meeting you down here.",
    "Since our battle, I've been exploring these caves. Some of these stones are older than the dunes back home.",
    "Oh? A LETTER for me?"])
swap(R, G + "ThankYouTakeThis", [
    "SALMAN: From MR. STONE? Shukran, {PLAYER}!",
    "You came all this way just to bring it. Let me thank you properly.",
    "This TM holds STEEL WING. It's the move my falcons love most."])
swap(R, G + "CouldBecomeChampionLetsRegister", [
    "SALMAN: Your POKéMON are getting stronger. I felt it in our battle.",
    "Keep going like this, and you might just become CHAMPION one day.",
    "When you get there, remember who gave you your first badge!"])
swap(R, G + "IveGotToHurryAlong", [
    "Now, I must get back to my research. Ma'a salama, {PLAYER}!"])
swap(R, G + "OhBagIsFull", ["Oh, your BAG is full… Next time, then."])
# No POKéNAV registration.
replace_once(R,
    "\tclosemessage\n"
    "\tdelay 30\n"
    "\tplayfanfare MUS_REGISTER_MATCH_CALL\n"
    "\tmsgbox GraniteCave_StevensRoom_Text_RegisteredSteven, MSGBOX_DEFAULT\n"
    "\twaitfanfare\n"
    "\tclosemessage\n"
    "\tdelay 30\n"
    "\tsetflag FLAG_REGISTERED_STEVEN_POKENAV\n", "")

print("Granite Cave now has SALMAN.")
