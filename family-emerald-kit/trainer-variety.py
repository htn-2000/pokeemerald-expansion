#!/usr/bin/env python3
"""Grunt variety and team size after Raiie (Heston, 2026-12-24).

  * Magma and Aqua grunts from the Weather Institute on get a themed team each (trainer-variety/grunts.txt).
  * Every trainer after Raiie has at least 4 Pokemon, every Victory Road trainer at least 5
    (trainer-variety/extras.txt adds one Pokemon to each team that was short).
  * Exception: Quoc and Tomas at the Space Center keep 3 each, because a 2-on-2 battle holds 3 per trainer.

Run from the pokeemerald-expansion folder, after sky-pillar.py. Safe to run again.
"""
import os, re
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trainer-variety")
PARTY = "src/data/trainers.party"
IVS = "IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe"

def lines(name):
    for l in open(os.path.join(D, name), encoding="utf-8"):
        l = l.strip()
        if l and not l.startswith("#"):
            yield l

def mon(species, ability, moves, item=""):
    moves = [m.strip() for m in moves.split("/")]
    assert len(moves) == len(set(moves)) == 4, (species, moves)
    return species, ability, moves, item

def load():
    """({trainer: [mon]} full teams, {trainer: mon} additions)"""
    teams, adds, cur = {}, {}, None
    for l in lines("grunts.txt"):
        f = [x.strip() for x in l.split("|")]
        if l.startswith("T "):
            cur = f[0][2:]
        elif cur.startswith("+"):
            assert "TRAINER_" + cur[1:] not in adds, cur
            adds["TRAINER_" + cur[1:]] = mon(*f)
        else:
            teams.setdefault("TRAINER_" + cur, []).append(mon(*f))
    for l in lines("extras.txt"):
        t, *m, _why = [x.strip() for x in l.split("|")]
        assert "TRAINER_" + t not in adds, t
        adds["TRAINER_" + t] = mon(*m)
    return teams, adds

def text(m, level):
    species, ability, moves, item = m
    return "\n".join([species + (" @ " + item if item else ""), "Ability: " + ability, "Level: %d" % level, IVS]
                     + ["- " + x for x in moves])

def levels(old, n):
    """The old team's levels, stretched to n Pokemon: extra ones sit at the lowest level, the ace stays last."""
    old = sorted(old)
    return [old[0]] * (n - len(old)) + old if n > len(old) else old[:n - 1] + old[-1:]

def main():
    teams, adds = load()
    s = open(PARTY, encoding="utf-8").read()
    changed = 0
    for tid in list(teams) + list(adds):
        m = re.search(r"(?ms)^=== " + tid + r" ===\n(.*?)(?=^=== |\Z)", s)
        assert m, tid
        head, *old = m.group(1).strip("\n").split("\n\n")
        lv = [int(re.search(r"^Level: (\d+)", x, re.M).group(1)) for x in old]
        if tid in teams:
            new = [text(x, l) for x, l in zip(teams[tid], levels(lv, len(teams[tid])))]
        else:
            extra = text(adds[tid], min(lv))
            if extra in old:
                continue
            new = old[:-1] + [extra] + old[-1:]
        assert len(new) <= 6, tid
        s = s[:m.start(1)] + head + "\n\n" + "\n\n".join(new) + "\n\n" + s[m.end(1):]
        changed += new != old
    # The two early Magma grunts' Numel opened with Amnesia too.
    for tid in ("TRAINER_GRUNT_MT_CHIMNEY_1", "TRAINER_GRUNT_JAGGED_PASS"):
        m = re.search(r"(?ms)^=== " + tid + r" ===\n(.*?)(?=^=== |\Z)", s)
        s = s[:m.start(1)] + m.group(1).replace("- Amnesia\n", "- Take Down\n") + s[m.end(1):]
    open(PARTY, "w", encoding="utf-8").write(s)
    print("trainer-variety: %d teams changed" % changed)

if __name__ == "__main__":
    main()
