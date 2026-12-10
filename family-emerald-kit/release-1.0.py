#!/usr/bin/env python3
"""Release settings for Pokemon Family Emerald (run LAST in run-all.sh, from the repo folder).

1. Battle style is locked to SET: no free switch after a KO. Forced in battle (old saves too),
   the new-game default is SET, and the Options menu shows SET only (left/right does nothing).
2. Game name: ROM header title "FAMILY EMER", title-screen "EMERALD VERSION" art replaced with
   "FAMILY / EMERALD" (release/title_family_emerald.png, made by release/make-title-logo.py).
3. Version: the Options header shows the version from ../VERSION on the right ("v1.0").
Safe to re-run.
"""
import os, re, shutil, sys

D = os.path.dirname(os.path.abspath(__file__))
VERSION = open(os.path.join(D, "VERSION")).read().strip()      # e.g. 1.0
SHORT = "v" + VERSION


def edit(path, pairs):
    src = open(path, encoding="utf-8").read()
    out = src
    for old, new in pairs:
        if new in out:
            continue                      # already applied
        if old not in out:
            sys.exit(f"release-1.0: could not find expected text in {path}:\n{old}")
        out = out.replace(old, new, 1)
    if out != src:
        open(path, "w", encoding="utf-8").write(out)
        print("  edited", path)


# 1. SET battle style ---------------------------------------------------------
edit("src/battle_main.c", [(
    "gBattleScripting.battleStyle = gSaveBlock2Ptr->optionsBattleStyle;",
    "gBattleScripting.battleStyle = OPTIONS_BATTLE_STYLE_SET; // Family Emerald: SET only",
)])
edit("src/new_game.c", [(
    "gSaveBlock2Ptr->optionsBattleStyle = OPTIONS_BATTLE_STYLE_SHIFT;",
    "gSaveBlock2Ptr->optionsBattleStyle = OPTIONS_BATTLE_STYLE_SET;",
)])
edit("src/option_menu.c", [
    ("gTasks[taskId].tBattleStyle = gSaveBlock2Ptr->optionsBattleStyle;",
     "gTasks[taskId].tBattleStyle = OPTIONS_BATTLE_STYLE_SET; // locked"),
    ("""static u8 BattleStyle_ProcessInput(u8 selection)
{
    if (JOY_NEW(DPAD_LEFT | DPAD_RIGHT))
    {
        selection ^= 1;
        sArrowPressed = TRUE;
    }

    return selection;
}""",
     """static u8 BattleStyle_ProcessInput(u8 selection)
{
    // Family Emerald: battle style is locked to SET
    return OPTIONS_BATTLE_STYLE_SET;
}"""),
    ("""    DrawOptionMenuChoice(gText_BattleStyleShift, 104, YPOS_BATTLESTYLE, styles[0]);
    DrawOptionMenuChoice(gText_BattleStyleSet,""",
     """    (void)gText_BattleStyleShift; // SHIFT is not offered in Family Emerald
    DrawOptionMenuChoice(gText_BattleStyleSet,"""),
])

# 3. Version in the Options header -------------------------------------------
opt = open("src/option_menu.c", encoding="utf-8").read()
opt = re.sub(r'static const u8 gText_FamilyVersion\[\] *= _\("[^"]*"\);\n', "", opt)
opt = opt.replace('static const u8 gText_Option[]',
                  f'static const u8 gText_FamilyVersion[] = _("FAMILY EMERALD {SHORT}");\nstatic const u8 gText_Option[]', 1)
open("src/option_menu.c", "w", encoding="utf-8").write(opt)
edit("src/option_menu.c", [(
    "AddTextPrinterParameterized(WIN_HEADER, FONT_NORMAL, gText_Option, 8, 1, TEXT_SKIP_DRAW, NULL);\n",
    "AddTextPrinterParameterized(WIN_HEADER, FONT_NORMAL, gText_Option, 8, 1, TEXT_SKIP_DRAW, NULL);\n"
    "    AddTextPrinterParameterized(WIN_HEADER, FONT_NORMAL, gText_FamilyVersion, GetStringRightAlignXOffset(FONT_NORMAL, gText_FamilyVersion, 200), 1, TEXT_SKIP_DRAW, NULL);\n",
)])

# 2. Game name ----------------------------------------------------------------
mk = open("Makefile", encoding="utf-8").read()
mk2 = re.sub(r"^TITLE(\s+)\?= .*$", r"TITLE\1?= FAMILY EMER", mk, count=1, flags=re.M)
if mk2 != mk:
    open("Makefile", "w", encoding="utf-8").write(mk2)
    print("  edited Makefile (ROM header title)")
shutil.copyfile(os.path.join(D, "release", "title_family_emerald.png"),
                "graphics/title_screen/emerald_version.png")
print("  title-screen logo -> FAMILY EMERALD")
print(f"release-1.0: Pokemon Family Emerald {SHORT} settings applied")
