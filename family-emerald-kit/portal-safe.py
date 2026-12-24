#!/usr/bin/env python3
"""Portal Pokemon can't knock themselves out (2026-12-24, v1.1.2 and v2.0.1).

During a portal battle, recoil, crash damage and Struggle leave the wild Pokemon at 1 HP, and it
never knows a move that makes its user faint (Jirachi's Healing Wish, Ting-Lu's Memento); its next
latest level-up move takes that slot. Damage from you, poison and burns still counts as normal.

Run from the pokeemerald-expansion folder, after legendary-portals.py:  python3 /path/to/portal-safe.py
"""
import os, sys

if not os.path.exists("data/scripts/legendary_portals.inc"):
    sys.exit("Run this from your pokeemerald-expansion folder, after legendary-portals.py.")
def read(p): return open(p, encoding="utf-8").read()
if "FLAG_PORTAL_BATTLE" in read("include/constants/flags.h"):
    sys.exit("portal-safe.py was already applied.")

edits = {}
def swap(path, old, new, count=1):
    t = edits.get(path) or read(path)
    if t.count(old) != count:
        sys.exit(f"{path}: expected {count} of {old!r}, found {t.count(old)}")
    edits[path] = t.replace(old, new)

swap("include/constants/flags.h", "#define FLAG_TEMP_10 ",
     "#define FLAG_PORTAL_BATTLE FLAG_TEMP_F // Set while you fight a portal Pokemon\n#define FLAG_TEMP_10 ")

swap("data/scripts/legendary_portals.inc", "Battle::\n\tdowildbattle\n",
     "Battle::\n\tsetflag FLAG_PORTAL_BATTLE\n\tspecial RemovePortalSelfKOMoves\n\tdowildbattle\n\tclearflag FLAG_PORTAL_BATTLE\n")
swap("data/specials.inc", "\tdef_special FamilyCasinoRoll\n",
     "\tdef_special FamilyCasinoRoll\n\tdef_special RemovePortalSelfKOMoves\n")

p = "src/script_pokemon_util.c"
edits[p] = read(p).rstrip("\n") + """

static bool32 IsSelfKOMove(enum Move move)
{
    if (IsExplosionMove(move))
        return TRUE;
    switch (GetMoveEffect(move))
    {
    case EFFECT_HEALING_WISH:
    case EFFECT_LUNAR_DANCE:
    case EFFECT_MEMENTO:
    case EFFECT_FINAL_GAMBIT:
        return TRUE;
    default:
        return FALSE;
    }
}

// Rebuilds the portal Pokemon's moves from its level-up list, without moves that make the user faint.
void RemovePortalSelfKOMoves(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][0];
    const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(GetMonData(mon, MON_DATA_SPECIES));
    u32 level = GetMonData(mon, MON_DATA_LEVEL);
    enum Move moves[MAX_MON_MOVES] = {MOVE_NONE};
    u32 i, j, count = 0;

    for (i = 0; learnset[i].move != LEVEL_UP_MOVE_END && learnset[i].level <= level; i++)
    {
        if (learnset[i].level == 0 || IsSelfKOMove(learnset[i].move))
            continue;
        for (j = 0; j < count && moves[j] != learnset[i].move; j++)
            ;
        if (j < count)
            continue;
        if (count == MAX_MON_MOVES)
        {
            for (j = 0; j < MAX_MON_MOVES - 1; j++)
                moves[j] = moves[j + 1];
            count--;
        }
        moves[count++] = learnset[i].move;
    }
    for (i = 0; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(mon, moves[i], i);
}
"""

swap("include/script_pokemon_util.h", "void CreateScriptedWildMon(", "void RemovePortalSelfKOMoves(void);\nvoid CreateScriptedWildMon(")
swap("include/battle_util.h", "bool32 AreAllMovesUnusable(", "bool32 SetSelfDamageAmount(enum BattlerId battler, s32 value);\nbool32 AreAllMovesUnusable(")
swap("src/battle_util.c", "bool32 AreAllMovesUnusable(", """// Recoil, crash and Struggle damage. A portal Pokemon always keeps 1 HP; FALSE means it has none to lose.
bool32 SetSelfDamageAmount(enum BattlerId battler, s32 value)
{
    if (FlagGet(FLAG_PORTAL_BATTLE) && !IsOnPlayerSide(battler) && !(gBattleTypeFlags & BATTLE_TYPE_TRAINER))
    {
        if (gBattleMons[battler].hp <= 1)
            return FALSE;
        value = min(value, gBattleMons[battler].hp - 1);
    }
    SetPassiveDamageAmount(battler, value);
    return TRUE;
}

bool32 AreAllMovesUnusable(""")

M = "src/battle_move_resolution.c"
swap(M, """            SetPassiveDamageAmount(cv->battlerAtk, recoil);
            gSpecialStatuses[cv->battlerAtk].mindBlownRecoil = TRUE;
""", """            gSpecialStatuses[cv->battlerAtk].mindBlownRecoil = TRUE;
            if (!SetSelfDamageAmount(cv->battlerAtk, recoil))
                break;
""")
swap(M, """            SetPassiveDamageAmount(cv->battlerAtk, recoil);
            BattleScriptCall(BattleScript_RecoilIfMiss);
""", """            if (!SetSelfDamageAmount(cv->battlerAtk, recoil))
                break;
            BattleScriptCall(BattleScript_RecoilIfMiss);
""")
swap(M, """                SetPassiveDamageAmount(cv->battlerAtk, recoil);
            }
            else
            {
                SetPassiveDamageAmount(cv->battlerAtk, gBattleScripting.savedDmg * max(1, GetMoveRecoil(cv->move)) / 100);
            }
""", """                if (!SetSelfDamageAmount(cv->battlerAtk, recoil))
                    break;
            }
            else if (!SetSelfDamageAmount(cv->battlerAtk, gBattleScripting.savedDmg * max(1, GetMoveRecoil(cv->move)) / 100))
            {
                break;
            }
""")
swap("src/battle_set_effect.c", """    SetPassiveDamageAmount(se->effectBattler, recoil);
    TryUpdateEvolutionTracker(IF_RECOIL_DAMAGE_GE""", """    if (!SetSelfDamageAmount(se->effectBattler, recoil))
    {
        gBattlescriptCurrInstr = se->script;
        return;
    }
    TryUpdateEvolutionTracker(IF_RECOIL_DAMAGE_GE""")
for path, t in edits.items():
    open(path, "w", encoding="utf-8").write(t)
print("Portal Pokemon can't knock themselves out any more.")
