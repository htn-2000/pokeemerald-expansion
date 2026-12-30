#!/usr/bin/env python3
"""KIP as your Space Center partner: Mega Falinks instead of Mega Metagross. Run from the pokeemerald-expansion folder.

Falinks (Lv 73, Falinksite) is sent out second. Metagross stays, Lv 72, with a Metal Coat and no Mega.
Safe to run again; must run after apply-teams.py.
"""
import re
from pathlib import Path

PARTY = Path("src/data/battle_partners.party")
IVS = "IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe"
TEAM = [
    ("Melmetal @ Sitrus Berry", "Iron Fist", 72, ["Double Iron Bash", "Thunder Punch", "Ice Punch", "Acid Armor"]),
    ("Falinks @ Falinksite", "Defiant", 73, ["No Retreat", "Close Combat", "Iron Head", "Rock Slide"]),
    ("Metagross @ Metal Coat", "Clear Body", 72, ["Meteor Mash", "Zen Headbutt", "Ice Punch", "Bullet Punch"]),
]


def mon(name, ability, level, moves):
    return "\n".join([name, "Ability: " + ability, "Level: %d" % level, IVS] + ["- " + m for m in moves]) + "\n"


text = PARTY.read_text()
text, n = re.subn(r"(=== PARTNER_STEVEN ===\n(?:[^\n]+\n)+\n).*?(?=^=== |\Z)",
                  lambda m: m[1] + "\n".join(mon(*t) for t in TEAM) + "\n", text, count=1, flags=re.S | re.M)
assert n == 1, "PARTNER_STEVEN not found"
PARTY.write_text(text)
print("Partner Kip's Mega Falinks team: done")
