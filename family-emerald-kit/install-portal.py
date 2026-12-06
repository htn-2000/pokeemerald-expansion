# Installs the legendary portal sprite (Heston approved 2026-12-01): a 32x32 swirl that spins in place (4 frames),
# replacing the Spiritomb stand-in that legendary-portals.py puts on Scorched Slab, Cave of Origin 1F, Sky Pillar 1F
# and Victory Road B1F. Safe to run on a branch where install-sprites.py has (or hasn't) already run.
# Run from the pokeemerald-expansion folder:  python3 /path/to/emerald-setup/install-portal.py
import os, re, shutil, sys

D = os.path.dirname(os.path.abspath(__file__))
SPR = os.path.join(D, "sprites-install", "portal")
EV = "include/constants/event_objects.h"
PTRS = "src/data/object_events/object_event_graphics_info_pointers.h"
INFO = "src/data/object_events/object_event_graphics_info.h"
PICS = "src/data/object_events/object_event_pic_tables.h"
GFX = "src/data/object_events/object_event_graphics.h"
MOVE = "src/event_object_movement.c"
TAG = "OBJ_EVENT_PAL_TAG_CUSTOM_PORTAL"

def read(p): return open(p, encoding="utf-8").read()
def write(p, s): open(p, "w", encoding="utf-8").write(s)
def sub_once(p, old, new):
    s = read(p)
    assert s.count(old) == 1, "%s: expected one match of %r" % (p, old[:80])
    write(p, s.replace(old, new))

if "OBJ_EVENT_GFX_PORTAL," in read(EV):
    print("The portal sprite is already installed - nothing to do."); sys.exit(0)

os.makedirs("graphics/object_events/palettes/custom", exist_ok=True)
shutil.copyfile(os.path.join(SPR, "overworld.png"), "graphics/object_events/pics/misc/custom_portal.png")
shutil.copyfile(os.path.join(SPR, "overworld.pal"), "graphics/object_events/palettes/custom/portal.pal")

sub_once(EV, "    NUM_OBJ_EVENT_GFX,\n", "    OBJ_EVENT_GFX_PORTAL,\n    NUM_OBJ_EVENT_GFX,\n")
sub_once(EV, "// Used as a placeholder follower graphic\n",
         "#define %-42s 0x11C0\n// Used as a placeholder follower graphic\n" % TAG)

write(GFX, read(GFX) + "\n// Legendary portal (install-portal.py)\n"
      'const u32 gObjectEventPic_CustomPortal[] = INCGFX_U32("graphics/object_events/pics/misc/custom_portal.png", ".4bpp", "-mwidth 4 -mheight 4");\n'
      'const u16 gObjectEventPal_CustomPortal[] = INCGFX_U16("graphics/object_events/palettes/custom/portal.pal", ".gbapal");\n')
write(PICS, read(PICS) + "\nstatic const struct SpriteFrameImage sPicTable_CustomPortal[] = {\n"
      + "".join("    overworld_frame(gObjectEventPic_CustomPortal, 4, 4, %d),\n" % i for i in range(4)) + "};\n")

info = read(INFO)
doll = re.search(r"const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_BigSnorlaxDoll = \{.*?\n\};", info, re.S).group(0)
b = doll.replace("gObjectEventGraphicsInfo_BigSnorlaxDoll", "gObjectEventGraphicsInfo_CustomPortal")
b = re.sub(r"\.paletteTag = \w+,", ".paletteTag = %s," % TAG, b)
b = re.sub(r"\.shadowSize = \w+,", ".shadowSize = SHADOW_SIZE_M,", b)
b = b.replace(".anims = sAnimTable_Inanimate,", ".anims = sAnimTable_CustomPortal,").replace(
    ".images = sPicTable_BigSnorlaxDoll,", ".images = sPicTable_CustomPortal,")
write(INFO, info + """
static const union AnimCmd sAnim_CustomPortalSpin[] =
{
    ANIMCMD_FRAME(0, 10),
    ANIMCMD_FRAME(1, 10),
    ANIMCMD_FRAME(2, 10),
    ANIMCMD_FRAME(3, 10),
    ANIMCMD_JUMP(0),
};

static const union AnimCmd *const sAnimTable_CustomPortal[] = {
    [ANIM_STAY_STILL] = sAnim_CustomPortalSpin,
};

""" + b + "\n")

ptrs = "extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_CustomPortal;\n" + read(PTRS)
ptrs, n = re.subn(r"(\n    \[OBJ_EVENT_GFX_WALLACE\][^\n]*\n)",
                  lambda m: m.group(1) + "    [OBJ_EVENT_GFX_PORTAL] = &gObjectEventGraphicsInfo_CustomPortal,\n", ptrs, count=1)
assert n == 1, PTRS
write(PTRS, ptrs)
sub_once(MOVE, "    {gObjectEventPal_RubySapphireMay,       OBJ_EVENT_PAL_TAG_RS_MAY},\n",
         "    {gObjectEventPal_RubySapphireMay,       OBJ_EVENT_PAL_TAG_RS_MAY},\n"
         "    {gObjectEventPal_CustomPortal, %s},\n" % TAG)

for mp in ["ScorchedSlab", "CaveOfOrigin_1F", "SkyPillar_1F", "VictoryRoad_B1F"]:
    p = "data/maps/%s/map.json" % mp
    t = read(p)
    assert "OBJ_EVENT_GFX_SPECIES(SPIRITOMB)" in t, p + ": no portal found (run legendary-portals.py first)"
    write(p, t.replace("OBJ_EVENT_GFX_SPECIES(SPIRITOMB)", "OBJ_EVENT_GFX_PORTAL"))
print("Portal sprite installed on all 4 portal spots.")
