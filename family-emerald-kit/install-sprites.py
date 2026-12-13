# Installs every approved sprite from sprites-install/ into the game (2026-12-01).
#  - Trainer battle pictures: leaders, Elite Four, Champion Heston, Quoc, Shana, Tomas, Tracey, the player.
#  - New battle pictures (own slots): the 7 rival emotions, Fisherman Myko, Lady Tiff.
#  - Friends batch (v1.0.4): Jimmy, Irene, the 4 Winstrates, Linh, Paolo, Audrey, Destinee, Holly (picture + walker).
#  - Back pictures: the player, Kip (Space Center partner, in Steven's slot), Jody (catching tutorial, Wally's slot).
#  - Walking sprites: every leader / E4 / Champion / parent stand-in now shows its own 9-frame sheet with its own palette;
#    new walking sprites for Tracey, Tomas, the 7 rival emotions, Fisherman Myko and the ball of light;
#    the player's walking, running, biking, surfing, fishing, field-move, watering, decorating and diving sheets.
# Run from the pokeemerald-expansion folder AFTER the other scripts (run-all.sh does this):
#   python3 /path/to/emerald-setup/install-sprites.py
import json, os, re, shutil, sys

D = os.path.dirname(os.path.abspath(__file__))
SPR = os.path.join(D, "sprites-install")

def read(p): return open(p, encoding="utf-8").read()
def write(p, s): open(p, "w", encoding="utf-8").write(s)
def copy(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(os.path.join(SPR, src), dst)
def sub_once(p, old, new):
    s = read(p)
    assert s.count(old) == 1, "%s: expected one match of %r" % (p, old[:80])
    write(p, s.replace(old, new))
def camel(x): return "".join(w.capitalize() for w in x.replace("-", "_").split("_"))


if "OBJ_EVENT_GFX_RIVAL_ADVENTURE" in read("include/constants/event_objects.h"):
    print("Sprites are already installed on this branch - nothing to do. (The portal is a separate step: install-portal.py)")
    sys.exit(0)

# ---------------- 1. Trainer battle pictures that replace a vanilla one ----------------
FRONT = {"salman": "leader_roxanne", "brian": "leader_brawly", "gandhar": "leader_wattson",
         "natalyn": "leader_flannery", "max": "leader_norman", "raiie": "leader_winona", "meggie": "leader_juan",
         "myko-tiff": "leader_tate_and_liza", "gsandy": "elite_four_sidney", "ariz": "elite_four_phoebe",
         "tate": "elite_four_glacia", "kip": "elite_four_drake", "heston": "champion_wallace",
         "quoc": "magma_leader_maxie", "shana": "aqua_leader_archie", "tomas": "magma_admin",
         "tracey": "aqua_admin_f"}
for cid, f in FRONT.items():
    copy(cid + "/front.png", "graphics/trainers/front_pics/%s.png" % f)
# The player (Brendan's slot): front picture + its palette file.
copy("player/front.png", "graphics/trainers/front_pics/brendan.png")
copy("player/front.pal", "graphics/trainers/palettes/brendan.pal")

# ---------------- 2. Back pictures (each gets its own palette) ----------------
TH = "src/data/graphics/trainers.h"
BACK = [("player", "brendan", "Brendan", "PlayerBack"), ("kip", "steven", "Steven", "KipBack"),
        ("jody", "wally", "Wally", "JodyBack")]
decl = ""
for cid, f, sym, pal in BACK:
    copy(cid + "/back.png", "graphics/trainers/back_pics/%s.png" % f)
    copy(cid + "/back.pal", "graphics/trainers/palettes/custom_%s.pal" % cid)
    decl += 'const u16 gTrainerPalette_%s[] = INCGFX_U16("graphics/trainers/palettes/custom_%s.pal", ".gbapal");\n' % (pal, cid)
    sub_once(TH, "TRAINER_BACK_PIC(4, gTrainerBackPic_%s, gTrainerPalette_%s," % (sym, sym),
                 "TRAINER_BACK_PIC(4, gTrainerBackPic_%s, gTrainerPalette_%s," % (sym, pal))

# ---------------- 3. New battle pictures with their own slots ----------------
NEWPICS = [("rival-adventure", "RIVAL_ADVENTURE"), ("rival-gluttony", "RIVAL_GLUTTONY"),
           ("rival-sadness", "RIVAL_SADNESS"), ("rival-envy", "RIVAL_ENVY"), ("rival-anger", "RIVAL_ANGER"),
           ("rival-isolation", "RIVAL_ISOLATION"), ("rival-ambition", "RIVAL_AMBITION"),
           ("myko-fisherman", "MYKO_FISHERMAN"), ("tiff", "TIFF_LADY")]
enum, table = "", ""
for cid, const in NEWPICS:
    f = "custom_" + const.lower()
    copy(cid + "/front.png", "graphics/trainers/front_pics/%s.png" % f)
    c = camel(const)
    decl += 'const u32 gTrainerFrontPic_%s[] = INCGFX_U32("graphics/trainers/front_pics/%s.png", ".4bpp.smol");\n' % (c, f)
    decl += 'const u16 gTrainerPalette_%s[] = INCGFX_U16("graphics/trainers/front_pics/%s.png", ".gbapal");\n' % (c, f)
    enum += "    TRAINER_PIC_%s,\n" % const
    table += "    [TRAINER_PIC_%s] =\n    {\n        .frontPic = TRAINER_FRONT_PIC(gTrainerFrontPic_%s, gTrainerPalette_%s),\n    },\n" % (const, c, c)
sub_once("include/constants/trainers.h", "    TRAINER_PIC_COUNT,\n", enum + "    TRAINER_PIC_COUNT,\n")
sub_once(TH, "const struct TrainerPicInfo gTrainerPicInfo[TRAINER_PIC_COUNT] =\n{\n",
             decl + "\nconst struct TrainerPicInfo gTrainerPicInfo[TRAINER_PIC_COUNT] =\n{\n" + table)

# Which trainers use the new pictures.
sys.path.insert(0, D)
import team_drafts
PIC_FOR = {"R1": "Rival Adventure", "R2": "Rival Gluttony", "R3": "Rival Sadness", "R4": "Rival Envy",
           "R5": "Rival Anger", "R6": "Rival Isolation", "R7": "Rival Ambition"}
P = "src/data/trainers.party"
s = read(P)
def set_pic(s, tid, pic):
    pat = re.compile(r"(^=== %s ===\n(?:(?!^=== ).)*?^Pic: )[^\n]*" % tid, re.M | re.S)
    assert pat.search(s), tid + " has no Pic line"
    return pat.sub(lambda m: m.group(1) + pic, s, count=1)
for key, pic in PIC_FOR.items():
    for tid in team_drafts.RIVAL[key]:
        s = set_pic(s, tid, pic)
s = set_pic(s, "TRAINER_DARIAN", "Myko Fisherman")
s = set_pic(s, "TRAINER_CINDY_1", "Tiff Lady")
write(P, s)

# ---------------- 4. Walking sprites ----------------
EV = "include/constants/event_objects.h"
GFX = "src/data/object_events/object_event_graphics.h"
PICS = "src/data/object_events/object_event_pic_tables.h"
INFO = "src/data/object_events/object_event_graphics_info.h"
PTRS = "src/data/object_events/object_event_graphics_info_pointers.h"
MOVE = "src/event_object_movement.c"
next_tag = [0x11A0]
pal_defs, pal_entries, gfx_decls = "", "", ""

def add_sheet(cid):
    """Adds the 9-frame picture + palette for one character; returns (pic symbol, palette tag name)."""
    global pal_defs, pal_entries, gfx_decls
    c = camel(cid)
    copy(cid + "/overworld.png", "graphics/object_events/pics/people/custom/%s.png" % cid)
    copy(cid + "/overworld.pal", "graphics/object_events/palettes/custom/%s.pal" % cid)
    tag = "OBJ_EVENT_PAL_TAG_CUSTOM_" + cid.upper().replace("-", "_")
    pal_defs += "#define %-42s 0x%X\n" % (tag, next_tag[0]); next_tag[0] += 1
    gfx_decls += 'const u32 gObjectEventPic_Custom%s[] = INCGFX_U32("graphics/object_events/pics/people/custom/%s.png", ".4bpp", "-mwidth 2 -mheight 4");\n' % (c, cid)
    gfx_decls += 'const u16 gObjectEventPal_Custom%s[] = INCGFX_U16("graphics/object_events/palettes/custom/%s.pal", ".gbapal");\n' % (c, cid)
    pal_entries += "    {gObjectEventPal_Custom%s, %s},\n" % (c, tag)
    return "gObjectEventPic_Custom" + c, tag

def frames(pic):
    return "".join("    overworld_frame(%s, 2, 4, %d),\n" % (pic, i) for i in range(9))

# 4a. Existing stand-in walkers get the character's own sheet + palette (same OBJ_EVENT_GFX id, so maps need no change).
INPLACE = {"ROXANNE": "salman", "BRAWLY": "brian", "WATTSON": "gandhar", "FLANNERY": "natalyn", "NORMAN": "max",
           "WINONA": "raiie", "JUAN": "meggie", "TATE": "myko", "LIZA": "tiff", "SIDNEY": "gsandy",
           "PHOEBE": "ariz", "GLACIA": "tate", "DRAKE": "kip", "WALLACE": "heston", "MAXIE": "quoc",
           "ARCHIE": "shana"}
ptrs = read(PTRS)
info = read(INFO)
pics = read(PICS)
for gfx, cid in INPLACE.items():
    sym = re.search(r"\[OBJ_EVENT_GFX_%s\]\s*=\s*&(\w+)," % gfx, ptrs).group(1)
    m = re.search(r"(const struct ObjectEventGraphicsInfo %s = \{.*?\n\};)" % sym, info, re.S)
    block = m.group(1)
    table = re.search(r"\.images = (\w+),", block).group(1)
    pic, tag = add_sheet(cid)
    nb = re.sub(r"\.paletteTag = \w+,", ".paletteTag = %s," % tag, block)
    nb = re.sub(r"\.reflectionPaletteTag = \w+,", ".reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,", nb)
    nb = re.sub(r"\.anims = \w+,", ".anims = sAnimTable_Standard,", nb)
    info = info.replace(block, nb)
    tp = re.compile(r"(static const struct SpriteFrameImage %s\[\] = \{\n).*?(\};)" % table, re.S)
    assert tp.search(pics), table
    pics = tp.sub(lambda mm: mm.group(1) + frames(pic) + mm.group(2), pics, count=1)

# 4b. Brand-new walkers.
NEW = {"TRACEY": "tracey", "TOMAS": "tomas", "MYKO_FISHERMAN": "myko-fisherman", "BALL_OF_LIGHT": "light",
       "RIVAL_ADVENTURE": "rival-adventure", "RIVAL_GLUTTONY": "rival-gluttony", "RIVAL_SADNESS": "rival-sadness",
       "RIVAL_ENVY": "rival-envy", "RIVAL_ANGER": "rival-anger", "RIVAL_ISOLATION": "rival-isolation",
       "RIVAL_AMBITION": "rival-ambition"}
tmpl = re.search(r"const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Roxanne = \{.*?\n\};", info, re.S).group(0)
enum, ptr_add, ext = "", "", ""
for gfx, cid in NEW.items():
    c = camel(gfx)
    pic, tag = add_sheet(cid)
    pics += "\nstatic const struct SpriteFrameImage sPicTable_Custom%s[] = {\n%s};\n" % (c, frames(pic))
    b = tmpl.replace("gObjectEventGraphicsInfo_Roxanne", "gObjectEventGraphicsInfo_Custom" + c)
    b = re.sub(r"\.paletteTag = \w+,", ".paletteTag = %s," % tag, b)
    b = b.replace(".images = sPicTable_Roxanne,", ".images = sPicTable_Custom%s," % c)
    info += "\n" + b + "\n"
    enum += "    OBJ_EVENT_GFX_%s,\n" % gfx
    ext += "extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Custom%s;\n" % c
    ptr_add += "    [OBJ_EVENT_GFX_%s] = &gObjectEventGraphicsInfo_Custom%s,\n" % (gfx, c)
# Rewrite the in-place sheets' palette tags into the Roxanne template too (it was edited above) - nothing else to do.
write(INFO, info)
write(PICS, pics)
sub_once(EV, "    NUM_OBJ_EVENT_GFX,\n", enum + "    NUM_OBJ_EVENT_GFX,\n")
sub_once(EV, "// Used as a placeholder follower graphic\n",
             pal_defs + "// Used as a placeholder follower graphic\n")
ptrs = ext + ptrs
ptrs = re.sub(r"(\n    \[OBJ_EVENT_GFX_WALLACE\][^\n]*\n)", lambda m: m.group(1) + ptr_add, ptrs, count=1)
write(PTRS, ptrs)
sub_once(MOVE, "    {gObjectEventPal_RubySapphireMay,       OBJ_EVENT_PAL_TAG_RS_MAY},\n",
               "    {gObjectEventPal_RubySapphireMay,       OBJ_EVENT_PAL_TAG_RS_MAY},\n" + pal_entries)
s = read(GFX)
write(GFX, s + "\n// Custom character sprites (install-sprites.py)\n" + gfx_decls)

# 4c. The player's sheets (Brendan's files) and palette.
copy("player/overworld.png", "graphics/object_events/pics/people/brendan/walking.png")
copy("player/overworld.pal", "graphics/object_events/palettes/brendan.pal")
for sheet in ["running", "acro_bike", "mach_bike", "surfing", "field_move", "fishing", "watering", "decorating", "underwater"]:
    copy("player/sheets/%s.png" % sheet, "graphics/object_events/pics/people/brendan/%s.png" % sheet)
copy("player/sheets/underwater.pal", "graphics/object_events/palettes/player_underwater.pal")

# ---------------- 5. Point the maps at the new walkers ----------------
def set_obj_gfx(mapname, match, gfx):
    p = "data/maps/%s/map.json" % mapname
    d = json.load(open(p, encoding="utf-8"))
    n = 0
    for o in d["object_events"]:
        if match(o):
            o["graphics_id"] = "OBJ_EVENT_GFX_" + gfx; n += 1
    assert n, "%s: no object matched for %s" % (mapname, gfx)
    open(p, "w", encoding="utf-8").write(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
by_script = lambda *names: (lambda o: any(x in str(o.get("script", "")) for x in names))
set_obj_gfx("Route119_WeatherInstitute_2F", by_script("_Shelly"), "TRACEY")
set_obj_gfx("SeafloorCavern_Room3", by_script("_Shelly"), "TRACEY")
set_obj_gfx("AquaHideout_B2F", by_script("_Matt"), "TRACEY")
for mp in ["MtChimney", "MagmaHideout_4F", "MossdeepCity_SpaceCenter_2F"]:
    set_obj_gfx(mp, by_script("_Tabitha"), "TOMAS")
set_obj_gfx("Route104", by_script("_Darian"), "MYKO_FISHERMAN")
set_obj_gfx("Route104", by_script("_Cindy"), "LIZA")
set_obj_gfx("MauvilleCity", lambda o: o["graphics_id"] == "OBJ_EVENT_GFX_WALLY", "RIVAL_ENVY")
set_obj_gfx("VictoryRoad_1F", lambda o: o["graphics_id"] == "OBJ_EVENT_GFX_WALLY", "RIVAL_AMBITION")
for mp in ["EverGrandeCity_ChampionsRoom", "EverGrandeCity_HallOfFame"]:
    for f in ["map.json", "scripts.inc"]:
        p = "data/maps/%s/%s" % (mp, f)
        write(p, read(p).replace("OBJ_EVENT_GFX_SPECIES(SOLOSIS)", "OBJ_EVENT_GFX_BALL_OF_LIGHT"))
# The rival's look on each map (both the walking and the bike variable get the emotion's sheet).
RIVAL_MAPS = {"Route103": "ADVENTURE", "OldaleTown": "ADVENTURE", "Route104": "GLUTTONY", "RustboroCity": "GLUTTONY",
              "Route110": "SADNESS", "Route119": "ANGER", "LilycoveCity": "ISOLATION"}
for mp, emo in RIVAL_MAPS.items():
    p = "data/maps/%s/scripts.inc" % mp
    s = read(p)
    assert "call Common_EventScript_SetupRivalGfxId\n" in s, mp
    s = s.replace("call Common_EventScript_SetupRivalGfxId\n", "setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_RIVAL_%s\n" % emo)
    s = s.replace("call Common_EventScript_SetupRivalOnBikeGfxId\n", "setvar VAR_OBJ_GFX_ID_3, OBJ_EVENT_GFX_RIVAL_%s\n" % emo)
    write(p, s)

# ---------------- 6. Friends batch (v1.0.4, 2026-12-05): own battle picture + own walker each ----------------
# Camper JIMMY, Picnicker IRENE, the 4 WINSTRATES (JACOB, SAMI, HOA, MICHELLE), LINH, PAOLO, AUDREY, DESTINEE, HOLLY.
# Jacob also uses his on Route 132 (same person); Hoa's walker also covers her Mauville shop (hoa-shop.py) and the
# friends at Sky Pillar use theirs (sky-pillar.py), both of which run later and name these OBJ_EVENT_GFX ids.
FRIENDS = [  # (sprites-install folder, CONST, trainers using the picture, [(map, script)] using the walker)
    ("jimmy", "JIMMY", ["TRAINER_LARRY"], [("Route112", "Route112_EventScript_Larry")]),
    ("irene", "IRENE", ["TRAINER_CAROL"], [("Route112", "Route112_EventScript_Carol")]),
    ("jacob", "JACOB", ["TRAINER_VICTOR", "TRAINER_JONATHAN"],
     [("Route111", "Route111_EventScript_Victor"), ("Route111_WinstrateFamilysHouse", "Route111_WinstrateFamilysHouse_EventScript_Victor"),
      ("Route132", "Route132_EventScript_Jonathan")]),
    ("sami", "SAMI", ["TRAINER_VICTORIA"], [("Route111_WinstrateFamilysHouse", "Route111_WinstrateFamilysHouse_EventScript_Victoria")]),
    ("hoa", "HOA", ["TRAINER_VIVI"], [("Route111_WinstrateFamilysHouse", "Route111_WinstrateFamilysHouse_EventScript_Vivi")]),
    ("michelle-winstrate", "WINSTRATE_MICHELLE", ["TRAINER_VICKY"],
     [("Route111_WinstrateFamilysHouse", "Route111_WinstrateFamilysHouse_EventScript_Vicky")]),
    ("linh", "LINH", ["TRAINER_ROSE_%d" % i for i in range(1, 6)], [("Route118", "Route118_EventScript_Rose")]),
    ("paolo", "PAOLO", ["TRAINER_CHESTER"], [("Route118", "Route118_EventScript_Chester")]),
    ("audrey", "AUDREY", ["TRAINER_LYDIA_%d" % i for i in range(1, 6)], [("Route117", "Route117_EventScript_Lydia")]),
    ("destinee", "DESTINEE", ["TRAINER_JANICE"], [("Route116", "Route116_EventScript_Janice")]),
    ("holly", "HOLLY", ["TRAINER_VANESSA"], [("Route121", "Route121_EventScript_Vanessa")]),
]
decl, enum, table = "", "", ""
for cid, const, _, _ in FRIENDS:
    f = "custom_friend_" + const.lower()
    copy(cid + "/front.png", "graphics/trainers/front_pics/%s.png" % f)
    c = "Friend" + camel(const)
    decl += 'const u32 gTrainerFrontPic_%s[] = INCGFX_U32("graphics/trainers/front_pics/%s.png", ".4bpp.smol");\n' % (c, f)
    decl += 'const u16 gTrainerPalette_%s[] = INCGFX_U16("graphics/trainers/front_pics/%s.png", ".gbapal");\n' % (c, f)
    enum += "    TRAINER_PIC_FRIEND_%s,\n" % const
    table += "    [TRAINER_PIC_FRIEND_%s] =\n    {\n        .frontPic = TRAINER_FRONT_PIC(gTrainerFrontPic_%s, gTrainerPalette_%s),\n    },\n" % (const, c, c)
sub_once("include/constants/trainers.h", "    TRAINER_PIC_COUNT,\n", enum + "    TRAINER_PIC_COUNT,\n")
sub_once(TH, "\nconst struct TrainerPicInfo gTrainerPicInfo[TRAINER_PIC_COUNT] =\n{\n",
             "\n" + decl + "\nconst struct TrainerPicInfo gTrainerPicInfo[TRAINER_PIC_COUNT] =\n{\n" + table)
s = read(P)
for cid, const, tids, _ in FRIENDS:
    for tid in tids:
        s = set_pic(s, tid, "Friend " + const.replace("_", " ").title())
write(P, s)

next_tag[0] = 0x11D0                       # 0x11A0-0x11BA used above, 0x11C0 = portal (install-portal.py)
pal_defs, pal_entries, gfx_decls = "", "", ""
info, pics, ptrs = read(INFO), read(PICS), read(PTRS)
enum, ptr_add, ext = "", "", ""
for cid, const, _, _ in FRIENDS:
    c = camel(const)
    pic, tag = add_sheet(cid)
    pics += "\nstatic const struct SpriteFrameImage sPicTable_Custom%s[] = {\n%s};\n" % (c, frames(pic))
    b = tmpl.replace("gObjectEventGraphicsInfo_Roxanne", "gObjectEventGraphicsInfo_Custom" + c)
    b = re.sub(r"\.paletteTag = \w+,", ".paletteTag = %s," % tag, b)
    b = re.sub(r"\.images = \w+,", ".images = sPicTable_Custom%s," % c, b)
    info += "\n" + b + "\n"
    enum += "    OBJ_EVENT_GFX_%s,\n" % const
    ext += "extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Custom%s;\n" % c
    ptr_add += "    [OBJ_EVENT_GFX_%s] = &gObjectEventGraphicsInfo_Custom%s,\n" % (const, c)
write(INFO, info)
write(PICS, pics)
sub_once(EV, "    NUM_OBJ_EVENT_GFX,\n", enum + "    NUM_OBJ_EVENT_GFX,\n")
sub_once(EV, "// Used as a placeholder follower graphic\n", pal_defs + "// Used as a placeholder follower graphic\n")
ptrs = ext + ptrs
ptrs = re.sub(r"(\n    \[OBJ_EVENT_GFX_WALLACE\][^\n]*\n)", lambda m: m.group(1) + ptr_add, ptrs, count=1)
write(PTRS, ptrs)
sub_once(MOVE, "    {gObjectEventPal_RubySapphireMay,       OBJ_EVENT_PAL_TAG_RS_MAY},\n",
               "    {gObjectEventPal_RubySapphireMay,       OBJ_EVENT_PAL_TAG_RS_MAY},\n" + pal_entries)
write(GFX, read(GFX) + "\n// Friends batch (install-sprites.py, v1.0.4)\n" + gfx_decls)
for cid, const, _, objs in FRIENDS:
    for mp, script in objs:
        set_obj_gfx(mp, lambda o, sc=script: o.get("script") == sc, const)

print("Sprites installed: %d battle pictures replaced, %d new battle pictures, 3 back pictures, "
      "%d walkers re-skinned, %d new walkers, player sheets, %d friends (picture + walker)." % (len(FRONT) + 1, len(NEWPICS), len(INPLACE), len(NEW), len(FRIENDS)))
