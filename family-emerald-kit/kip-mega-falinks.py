#!/usr/bin/env python3
"""Elite Four KIP: Mega Falinks instead of Mega Metagross. Run from the pokeemerald-expansion folder.

- Falinks holds the Falinksite and is his Lv 96 Pokemon, sent out from the last slot
- Metagross stays without its Mega: it leads and sets up Stealth Rock
- Melmetal gets Thunder Wave for Acid Armor, Scizor a Metal Coat for its Silver Powder

His Space Center partner team keeps Mega Metagross. Safe to run again; must run after apply-teams.py.
"""
import re
from pathlib import Path

PARTY = Path("src/data/trainers.party")
IVS = "IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe"
TEAM = [
    ("Metagross @ Shuca Berry", "Clear Body", 95, ["Stealth Rock", "Meteor Mash", "Earthquake", "Bullet Punch"]),
    ("Melmetal @ Sitrus Berry", "Iron Fist", 94, ["Double Iron Bash", "Thunder Punch", "Ice Punch", "Thunder Wave"]),
    ("Magnezone @ Magnet", "Sturdy", 94, ["Thunderbolt", "Flash Cannon", "Volt Switch", "Thunder Wave"]),
    ("Scizor @ Metal Coat", "Technician", 95, ["Bullet Punch", "X-Scissor", "Close Combat", "Swords Dance"]),
    ("Kingambit @ Black Glasses", "Supreme Overlord", 95, ["Kowtow Cleave", "Iron Head", "Sucker Punch", "Swords Dance"]),
    ("Falinks @ Falinksite", "Defiant", 96, ["No Retreat", "Close Combat", "Iron Head", "Rock Slide"]),
]


def mon(name, ability, level, moves):
    return "\n".join([name, "Ability: " + ability, "Level: %d" % level, IVS] + ["- " + m for m in moves]) + "\n"


text = PARTY.read_text()
text, n = re.subn(r"(=== TRAINER_DRAKE ===\n(?:[^\n]+\n)+\n).*?(?=^=== )",
                  lambda m: m[1] + "\n".join(mon(*t) for t in TEAM) + "\n", text, count=1, flags=re.S | re.M)
assert n == 1, "TRAINER_DRAKE not found"
PARTY.write_text(text)
print("Kip's Mega Falinks team: done")
