#!/usr/bin/env python3
"""HOA's black-market shop (Heston 2026-12-05, thread "Add Hoa's shady item shop").

HOA (the Winstrate with the PIKACHU family, Route 111 group house) runs a side hustle in the back
alley left of the MAUVILLE GAME CORNER (tile 1,13, a dead-end nook north of the Game Corner fence).
She sells powerful items that come with a catch. Rules:
  * She only deals with you after you beat her in the Winstrate fight (TRAINER_VIVI).
  * You can buy at most 3 items from her, ever (VAR_UNUSED_0x40FB: 0 = not met, 1-4 = met + bought).
  * LIFE ORB is very expensive.
Her line in the Winstrate house gets a hint about the alley.

Run from the pokeemerald-expansion folder, after route-trainer-lines.py (run-all.sh runs it just
before release-1.0.py):
    python3 /path/to/hoa-shop.py
"""
import json, os, struct, sys

if not os.path.exists("data/event_scripts.s"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")
INC = "data/scripts/hoa_shop.inc"
if os.path.exists(INC):
    sys.exit("HOA's shop already added (data/scripts/hoa_shop.inc exists).")

VAR = "VAR_UNUSED_0x40FB"
MAP = "MauvilleCity"
X, Y = 1, 13
GFX = "OBJ_EVENT_GFX_HOA"           # HOA's own walker (install-sprites.py, v1.0.4)
LIMIT = 3

# (item constant, street name shown in her menu, price, pitch lines). The real item name only shows
# when it lands in the bag (Heston 2026-12-05 asked for shadier names). Pitch = what it does + the catch, in HOA's voice.
ITEMS = [
    ("ITEM_LIFE_ORB", "CURSED ORB", 50000,
     ["HOA: Ooh, the good stuff. Every hit\\n", "lands about 30% harder.\\p",
      "But it eats a little HP every time\\n", "you attack. And don't ask why it glows.$"]),
    ("ITEM_CHOICE_BAND", "GRUDGE BAND", 20000,
     ["HOA: Pumps ATTACK way up.\\p",
      "The catch? Your POKéMON gets stuck\\n", "on one move until it switches out.$"]),
    ("ITEM_CHOICE_SPECS", "SHADY SPECS", 20000,
     ["HOA: Pumps SP. ATK way up.\\p",
      "The catch? Your POKéMON gets stuck\\n", "on one move until it switches out.$"]),
    ("ITEM_CHOICE_SCARF", "ZOOMY SCARF", 20000,
     ["HOA: Makes your POKéMON way faster.\\p",
      "The catch? It gets stuck on one move\\n", "until it switches out.$"]),
    ("ITEM_FLAME_ORB", "HOT ROCK", 8000,
     ["HOA: It burns whoever holds it.\\n", "That's not a bug, that's the point.\\p",
      "A POKéMON with GUTS gets stronger\\n", "when it's burned. Anyone else, ouch.$"]),
    ("ITEM_TOXIC_ORB", "FUNKY ORB", 8000,
     ["HOA: Badly poisons whoever holds it.\\p",
      "Sounds dumb, right? Not with POISON\\n", "HEAL or GUTS. Anyone else, ouch.$"]),
    ("ITEM_BLACK_SLUDGE", "MYSTERY GOO", 10000,
     ["HOA: A POISON type holding this heals\\n", "a bit every turn.\\p",
      "Give it to anything else and it gets\\n", "hurt every turn instead. Gross, huh?$"]),
    ("ITEM_STICKY_BARB", "HOT POTATO", 5000,
     ["HOA: Hurts whoever holds it, every\\n", "single turn.\\p",
      "But if a foe touches your POKéMON,\\n", "it sticks to them instead. Hehe.$"]),
    ("ITEM_IRON_BALL", "BOWLING BALL", 3000,
     ["HOA: Cuts SPEED in half and drags\\n", "the holder down to the ground.\\p",
      "Junk on your own POKéMON. Now TRICK\\n", "it onto a foe… that's the move.$"]),
    ("ITEM_LAGGING_TAIL", "NAP TAIL", 3000,
     ["HOA: The holder always moves last.\\p",
      "Terrible to hold. Great to TRICK\\n", "onto a fast foe.$"]),
    ("ITEM_RING_TARGET", "KICK ME SIGN", 3000,
     ["HOA: Takes away the holder's type\\n", "immunities.\\p",
      "Hand it to a foe with TRICK, and\\n", "now GROUND moves hit flyers. Hehe.$"]),
]


def text(label, lines):
    return "%s:\n%s\n" % (label, "".join('\t.string "%s"\n' % l for l in lines))


s = ["@ HOA's black-market shop in Mauville's back alley (added by hoa-shop.py)\n\n"]
s.append("""HoaShop_EventScript_Hoa::
\tlock
\tfaceplayer
\tgoto_if_not_defeated TRAINER_VIVI, HoaShop_EventScript_NotYet
\tgoto_if_ge {var}, {done}, HoaShop_EventScript_SoldOut
\tgoto_if_ne {var}, 0, HoaShop_EventScript_Welcome
\tmsgbox HoaShop_Text_FirstMeet, MSGBOX_DEFAULT
\tsetvar {var}, 1
\tgoto HoaShop_EventScript_Open

HoaShop_EventScript_Welcome::
\tmsgbox HoaShop_Text_Welcome, MSGBOX_DEFAULT
HoaShop_EventScript_Open::
\tshowmoneybox 0, 0
HoaShop_EventScript_Menu::
\tmessage HoaShop_Text_WhatYouWant
\twaitmessage
""".format(var=VAR, done=LIMIT + 1))
for i, it in enumerate(ITEMS):
    s.append("\tdynmultipush HoaShop_Text_Opt%d, %d\n" % (i, i))
s.append("\tdynmultipush HoaShop_Text_OptLeave, %d\n" % len(ITEMS))
s.append("\tdynmultistack 17, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n")
s.append("\tswitch VAR_RESULT\n")
for i, it in enumerate(ITEMS):
    s.append("\tcase %d, HoaShop_EventScript_Item%d\n" % (i, i))
s.append("\tgoto HoaShop_EventScript_Leave\n\n")

for i, (item, name, price, _) in enumerate(ITEMS):
    s.append("""HoaShop_EventScript_Item{i}::
\tmsgbox HoaShop_Text_Pitch{i}, MSGBOX_DEFAULT
\tmsgbox HoaShop_Text_Ask{i}, MSGBOX_YESNO
\tgoto_if_eq VAR_RESULT, NO, HoaShop_EventScript_NoDeal
\tcheckmoney {price}
\tgoto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoMoney
\tcheckitemspace {item}
\tgoto_if_eq VAR_RESULT, FALSE, HoaShop_EventScript_NoRoom
\tremovemoney {price}
\tupdatemoneybox
\tplayse SE_SHOP
\twaitse
\thidemoneybox
\tmsgbox HoaShop_Text_Deal, MSGBOX_DEFAULT
\tgiveitem {item}
\taddvar {var}, 1
\tgoto HoaShop_EventScript_AfterBuy

""".format(i=i, item=item, price=price, var=VAR))

s.append("""HoaShop_EventScript_AfterBuy::
\tgoto_if_ge {var}, {done}, HoaShop_EventScript_LastOne
\tgoto_if_eq {var}, {two_left}, HoaShop_EventScript_TwoLeft
\tmsgbox HoaShop_Text_OneLeft, MSGBOX_DEFAULT
\tgoto HoaShop_EventScript_Open

HoaShop_EventScript_TwoLeft::
\tmsgbox HoaShop_Text_TwoLeft, MSGBOX_DEFAULT
\tgoto HoaShop_EventScript_Open

HoaShop_EventScript_LastOne::
\tmsgbox HoaShop_Text_LastOne, MSGBOX_DEFAULT
\trelease
\tend

HoaShop_EventScript_NoDeal::
\tmsgbox HoaShop_Text_NoDeal, MSGBOX_DEFAULT
\tgoto HoaShop_EventScript_Menu

HoaShop_EventScript_NoMoney::
\tmsgbox HoaShop_Text_NoMoney, MSGBOX_DEFAULT
\tgoto HoaShop_EventScript_Menu

HoaShop_EventScript_NoRoom::
\tmsgbox HoaShop_Text_NoRoom, MSGBOX_DEFAULT
\tgoto HoaShop_EventScript_Menu

HoaShop_EventScript_Leave::
\thidemoneybox
\tmsgbox HoaShop_Text_Leave, MSGBOX_DEFAULT
\trelease
\tend

HoaShop_EventScript_NotYet::
\tmsgbox HoaShop_Text_NotYet, MSGBOX_DEFAULT
\trelease
\tend

HoaShop_EventScript_SoldOut::
\tmsgbox HoaShop_Text_SoldOut, MSGBOX_DEFAULT
\trelease
\tend

""".format(var=VAR, done=LIMIT + 1, two_left=2))

T = []
T.append(text("HoaShop_Text_NotYet", [
    "…What? This alley's closed.\\p",
    "I don't deal with strangers.\\n",
    "I live out on ROUTE 111.\\p",
    "Beat me there, and maybe\\n",
    "we'll talk.$"]))
T.append(text("HoaShop_Text_FirstMeet", [
    "HOA: Psst! Hey. Yeah, you.\\p",
    "You beat my PIKACHU family on\\n",
    "ROUTE 111. So I guess you're cool.\\p",
    "Don't tell JACOB about this.\\n",
    "He thinks I sell PIKACHU stickers.\\p",
    "I've got stuff they don't sell at\\n",
    "the MART. Strong stuff…\\l",
    "Every piece has a catch, though.\\p",
    "And here's my rule: three items.\\n",
    "That's it. Ever.\\p",
    "After that, I never saw you.$"]))
T.append(text("HoaShop_Text_Welcome", [
    "HOA: Back already? Keep your\\n",
    "voice down.$"]))
T.append(text("HoaShop_Text_WhatYouWant", ["What'll it be?$"]))
for i, (item, name, price, pitch) in enumerate(ITEMS):
    T.append(text("HoaShop_Text_Opt%d" % i, [name + "$"]))
    T.append(text("HoaShop_Text_Pitch%d" % i, pitch))
    T.append(text("HoaShop_Text_Ask%d" % i, [
        "The %s is ¥%s.\\n" % (name, "{:,}".format(price)), "Deal?$"]))
T.append(text("HoaShop_Text_OptLeave", ["LEAVE$"]))
T.append(text("HoaShop_Text_Deal", [
    "HOA: Pleasure doing business.\\n",
    "You didn't get this from me.$"]))
T.append(text("HoaShop_Text_TwoLeft", [
    "HOA: Two more. Choose wisely.$"]))
T.append(text("HoaShop_Text_OneLeft", [
    "HOA: One more, and then I'm gone.\\n",
    "Make it count.$"]))
T.append(text("HoaShop_Text_LastOne", [
    "HOA: And that's three.\\n",
    "We're done. Forever.\\p",
    "I'd say come visit, but I don't\\n",
    "exist. Shh!$"]))
T.append(text("HoaShop_Text_NoDeal", [
    "HOA: Your loss. It'll be gone\\n",
    "tomorrow.\\p",
    "…It won't. But still.$"]))
T.append(text("HoaShop_Text_NoMoney", [
    "HOA: You can't afford that.\\n",
    "No credit. No IOUs. No crying.$"]))
T.append(text("HoaShop_Text_NoRoom", [
    "HOA: Your BAG's stuffed.\\n",
    "Make some room first.$"]))
T.append(text("HoaShop_Text_Leave", [
    "HOA: Go. And you never saw me.$"]))
T.append(text("HoaShop_Text_SoldOut", [
    "HOA: Who are you? Never seen you\\n",
    "before in my life.\\p",
    "…Go on, shoo! You'll blow\\n",
    "my cover!$"]))
s += T
open(INC, "w", encoding="utf-8").write("".join(s))
with open("data/event_scripts.s", "a", encoding="utf-8") as f:
    f.write('\t.include "data/scripts/hoa_shop.inc"\n')

# Put HOA in the alley.
p = "data/maps/%s/map.json" % MAP
j = json.load(open(p, encoding="utf-8"))
taken = [(o["x"], o["y"]) for o in j.get("object_events", [])]
assert (X, Y) not in taken, "Mauville alley tile is taken - tell Claude."
layouts = json.load(open("data/layouts/layouts.json"))["layouts"]
L = next(l for l in layouts if l.get("id") == j["layout"])
b = open(L["blockdata_filepath"], "rb").read()
v = struct.unpack_from("<H", b, 2 * (Y * L["width"] + X))[0]
assert not (v >> 10) & 3, "Mauville alley tile is a wall - tell Claude."
j["object_events"].append({
    "graphics_id": GFX, "x": X, "y": Y, "elevation": v >> 12,
    "movement_type": "MOVEMENT_TYPE_LOOK_AROUND", "movement_range_x": 0, "movement_range_y": 0,
    "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
    "script": "HoaShop_EventScript_Hoa", "flag": "0"})
open(p, "w", encoding="utf-8").write(json.dumps(j, indent=2) + "\n")

# Hint in the Winstrate house (her line there was written by route-trainer-lines.py).
H = "data/maps/Route111_WinstrateFamilysHouse/scripts.inc"
src = open(H, encoding="utf-8").read()
old = '\t.string "win. Just you wait!$"\n'
new = ('\t.string "win. Just you wait!\\p"\n'
       '\t.string "…Psst. If you\'re ever in MAUVILLE,\\n"\n'
       '\t.string "check the alley by the GAME CORNER.\\p"\n'
       '\t.string "No reason.$"\n')
assert src.count(old) == 1, "HOA's Winstrate house line not found - tell Claude."
open(H, "w", encoding="utf-8").write(src.replace(old, new))
print("HOA's shop added to Mauville (%d items, limit %d)." % (len(ITEMS), LIMIT))
