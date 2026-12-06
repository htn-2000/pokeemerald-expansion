#!/usr/bin/env python3
"""Run from ~/decomps/pokeemerald-expansion AFTER rename-cast.sh and rewrite-family.py.
1. New level caps: 19/27/35/39/49/54/69/75, then 95 for the Elite Four + Champion.
2. New teams: Natalyn (Psychic), Mike & Tiff (Fairy, with Gyarados + Maushold),
   G. Sandy (Ghost), Ariz (Ice), Tate (Ground), Kip (Steel). Moves are left out on
   purpose: the game then gives each Pokemon its latest level-up moves.
3. Parent reveal: Shana recognises you at the Slateport museum, Quoc at Mt. Chimney."""
import re, sys

def mon(species, level, item=None, ivs=None):
    s = species + (" @ " + item if item else "") + "\nLevel: %d\n" % level
    if ivs:
        s += "IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe\n" % ((ivs,) * 6)
    return s

TEAMS = {
 "TRAINER_FLANNERY_1": [mon("Medicham", 34, ivs=24), mon("Kirlia", 34, ivs=24),
                        mon("Grumpig", 35, ivs=24), mon("Espathra", 36, "White Herb", 24)],
 "TRAINER_TATE_AND_LIZA_1": [mon("Grimmsnarl", 64, ivs=30), mon("Sylveon", 64, ivs=30),
                        mon("Togekiss", 65, ivs=30), mon("Hatterene", 65, ivs=30),
                        mon("Gyarados", 66, "Sitrus Berry", 30), mon("Maushold", 66, "Silk Scarf", 30)],
 "TRAINER_SIDNEY":   [mon("Mimikyu", 90, ivs=31), mon("Gengar", 90, ivs=31), mon("Ceruledge", 91, ivs=31),
                      mon("Gholdengo", 91, ivs=31), mon("Dragapult", 92, "Sitrus Berry", 31)],
 "TRAINER_PHOEBE":   [mon("Weavile", 90, ivs=31), mon("Ninetales-Alola", 90, ivs=31), mon("Cetitan", 91, ivs=31),
                      mon("Mamoswine", 91, ivs=31), mon("Baxcalibur", 92, "Sitrus Berry", 31)],
 "TRAINER_GLACIA":   [mon("Hippowdon", 90, ivs=31), mon("Clodsire", 90, ivs=31), mon("Excadrill", 91, ivs=31),
                      mon("Krookodile", 91, ivs=31), mon("Garchomp", 92, "Sitrus Berry", 31)],
 "TRAINER_DRAKE":    [mon("Skarmory", 90, ivs=31), mon("Magnezone", 90, ivs=31), mon("Scizor", 91, ivs=31),
                      mon("Kingambit", 91, ivs=31), mon("Metagross", 92, "Sitrus Berry", 31)],
}

CAPS = [19, 27, 35, 39, 49, 54, 69, 75, 95]

MUSEUM = "data/maps/SlateportCity_OceanicMuseum_2F/scripts.inc"
FALLS = "data/maps/MeteorFalls_1F_1R/scripts.inc"
CHIMNEY = "data/maps/MtChimney/scripts.inc"
NEW = {
 (MUSEUM, "SlateportCity_OceanicMuseum_2F_Text_ArchieWarning"):
  "We are TEAM AQUA,\\nand we love the sea!\\pAnd I am TEAM AQUA's leader,\\nSHANA!\\p"
  "What makes you interfere with us?\\p…Wait.\\n{PLAYER}? Is that really you?\\p"
  "… … … … … …\\n… … … … … …\\pSo… Now you know what my long\\nwork trips are really about.\\p"
  "POKéMON, people… All life depends on\\nthe sea.\\pSo, TEAM AQUA is dedicated to\\n"
  "the expansion of the sea.\\pI'm doing this for your future too,\\n{PLAYER}.\\p"
  "You're still too young to understand\\nour noble objective.\\p"
  "But, I warn you, don't interfere\\nwith our plans again.\\pNot even you, sweetheart.\\p"
  "And don't you forget it!$",
 (FALLS, "MeteorFalls_1F_1R_Text_ArchieSeenYouBefore"):
  "SHANA: {PLAYER}…\\nI told you to stay out of this.\\p"
  "You always were a stubborn kid.\\nJust like your father.\\p"
  "TEAM MAGMA is a dangerous group of\\ntotal fanatics.\\p"
  "They engage in destruction, claiming\\nto expand the land mass.\\p"
  "They are the rivals to us,\\nthe sea-loving TEAM AQUA!$",
 (CHIMNEY, "MtChimney_Text_MaxieIntro"):
  "QUOC: Hm?\\nWho are…\\p… … … … … …\\n… … … … … …\\p{PLAYER}?!\\p"
  "So SHANA was telling the truth.\\nOur own child, meddling in our affairs.\\p"
  "Yes. This is where my work trips\\ntake me. I lead TEAM MAGMA.\\p"
  "Now you listen.\\nLong ago, living things used the\\lland to live and grow.\\p"
  "That is why land is all important!\\nIt is the cradle of all!\\p"
  "That is why TEAM MAGMA is dedicated\\nto the expansion of the land mass.\\p"
  "It is for further advancement of\\nhumankind and POKéMON!\\p"
  "And for that, we need the power of\\nwhat sleeps within this mountain…\\p"
  "Oh! There was no need for you to\\nlearn that much.\\p"
  "But, no matter!\\nEven my own child will learn the\\l"
  "consequences of meddling with us!$",
 (CHIMNEY, "MtChimney_Text_ArchieGoStopTeamMagma"):
  "SHANA: Grr, {PLAYER}!\\nI should've guessed you'd show up!\\p"
  "See for yourself what your father's\\nTEAM MAGMA is up to!\\p"
  "They're trying to inject the stolen\\nMETEORITE's power into the volcano!\\p"
  "Doing something like that will cause\\nthe volcano's eruption!$",
 (CHIMNEY, "MtChimney_Text_ArchieIHaveMyHandsFull"):
  "SHANA: Grrr…\\pI want to stop your father,\\nbut I can't!\\p"
  "Not when I have my hands full battling\\nthree opponents at once!$",
 (CHIMNEY, "MtChimney_Text_ArchieThankYou"):
  "SHANA: {PLAYER}!\\nThank you!\\p"
  "With your help, we thwarted TEAM\\nMAGMA's destructive plan!\\p"
  "But… {PLAYER}…\\nWhose side are you on, really?\\p"
  "Ah, it doesn't matter.\\pWe will remain vigilant and keep up\\nour pursuit of TEAM MAGMA.\\p"
  "{PLAYER}, we shall meet again!$",
}

def to_lines(text):
    parts = re.split(r'(?<=\\[nlp])', text)
    return ''.join('\t.string "%s"\n' % p for p in parts if p)

# 1. caps
p = "src/caps.c"; s = open(p).read()
flags = ["FLAG_BADGE0%d_GET" % i for i in range(1, 9)] + ["FLAG_IS_CHAMPION"]
for f, c in zip(flags, CAPS):
    s, n = re.subn(r"\{%s, \d+\}" % f, "{%s, %d}" % (f, c), s)
    if n != 1: sys.exit("caps: could not find " + f)
open(p, "w").write(s)

# 2. teams
p = "src/data/trainers.party"; s = open(p).read()
for tid, mons in TEAMS.items():
    m = re.search(r"^=== %s ===\n(?:[^\n]+\n)*?\n" % tid, s, re.M)   # header up to first blank line
    if not m: sys.exit("teams: could not find " + tid)
    end = s.find("\n=== ", m.end())
    s = s[:m.end()] + "\n".join(mons) + "\n" + s[end:]
s = re.sub(r"(=== TRAINER_ARCHIE[^\n]*===\n(?:[^\n]+\n)*?)Gender: Male", r"\1Gender: Female", s)
open(p, "w").write(s)

# 3. reveal dialogue
files = {}
for (path, label), text in NEW.items():
    src = files.get(path) or open(path, encoding="utf-8").read()
    m = re.search(r'^%s::?\n((?:[ \t]*\.string[^\n]*\n)+)' % re.escape(label), src, re.M)
    if not m: sys.exit("Could not find %s in %s" % (label, path))
    files[path] = src[:m.start(1)] + to_lines(text) + src[m.end(1):]
for path, src in files.items():
    open(path, "w", encoding="utf-8").write(src)
print("Caps set, %d teams rebuilt, %d reveal lines rewritten." % (len(TEAMS), len(NEW)))
