# Writes EVERY drafted trainer team into the game (2026-12-01):
#   leaders/E4/Champion, rival, Magma/Aqua bosses and grunts, gym trainers, friends, Winstrates,
#   Route 104 cameos, Jimmy & Irene, Victory Road puzzle trainers, post-game Steven,
#   Kip as your Space Center partner, and all remaining story trainers (route-trainers-draft.py).
# Every Pokemon gets: species, held item, ability, level, IVs 31 (no Nature line = neutral), and its moves.
# Trainer Name/Class/Pic lines are left alone (rename-cast.sh handles names).
# Run from the pokeemerald-expansion folder, LAST (after rename-cast.sh, update-teams-caps-reveal.py
# and the other scripts): python3 /path/to/emerald-setup/apply-teams.py
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import team_drafts

IVS = "IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe"

def mon_text(m):
    species, level, item, ability, moves = m
    lines = [species + (" @ " + item if item else "")]
    if ability:
        lines.append("Ability: " + ability)
    lines += ["Level: %d" % level, IVS]
    lines += ["- " + mv for mv in moves]
    return "\n".join(lines)

def replace_party(text, header, team, ai=None, label=""):
    pat = re.compile(r"^=== " + re.escape(header) + r" ===\n(.*?)(?=^=== |\Z)", re.M | re.S)
    m = pat.search(text)
    assert m, header + " not found"
    block = m.group(1)
    head, _, _ = block.partition("\n\n")
    if ai:
        head = re.sub(r"^AI: .*$", "AI: " + ai, head, flags=re.M) if re.search(r"^AI: ", head, re.M) else head + "\nAI: " + ai
    if re.search(r"^Double Battle: Yes", head, re.M):
        assert len(team) >= 2, header + " is a double battle but its team has 1 Pokemon"
    assert 1 <= len(team) <= 6, header + ": team size %d" % len(team)
    new = head + "\n\n" + "\n\n".join(mon_text(x) for x in team) + "\n\n"
    return text[:m.start(1)] + new + text[m.end(1):]

teams, ai = team_drafts.all_teams()
p = "src/data/trainers.party"
s = open(p, encoding="utf-8").read()
for tid, (label, team, src) in teams.items():
    s = replace_party(s, tid, team, ai.get(tid), label)
open(p, "w", encoding="utf-8").write(s)

p = "src/data/battle_partners.party"
s = open(p, encoding="utf-8").read()
s = replace_party(s, "PARTNER_STEVEN", team_drafts.partner_team())
open(p, "w", encoding="utf-8").write(s)

from collections import Counter
print("Wrote %d trainer teams + Kip's partner team:" % len(teams))
for src, n in sorted(Counter(v[2] for v in teams.values()).items()):
    print("  %-34s %d" % (src, n))
