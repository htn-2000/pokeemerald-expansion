#!/usr/bin/env python3
"""Evolution rebalance (Heston approved 2026-12-03, thread "Rebalance evolutions and badge-tiered stone shops").

Every evolution that needed a trade, friendship, time of day, held item, known move, place, party member,
gender lock or region now evolves by a plain level-up or by an evolution stone. Forks keep one branch on
level-up and put the other on a stone. Regional forms: Alolan = Sun Stone, Galarian = Shiny Stone,
Hisuian = Dusk Stone. Machamp evolves at Lv 32, the other trade evolutions at Lv 36.
Proposal doc: https://claude.ai/artifact/JSqXwamNEVJKm2HUTQwy1Q

Run from the pokeemerald-expansion folder (run-all.sh does this before balance-fixes.py):
    python3 /path/to/evo-rebalance.py
"""
import glob, os, re, sys

# (from, to): (kind, value, note)   kind: L=level, S=stone, K=keep as is (already level-based)
L,S,K='L','S','K'
D={
('RATTATA_ALOLA','RATICATE_ALOLA'):(L,20,'drop night-only'),
('PICHU','PIKACHU'):(L,12,'was friendship'),
('PIKACHU','RAICHU'):(S,'THUNDER','drop region check'),
('PIKACHU','RAICHU_ALOLA'):(S,'SUN','Alolan form, was Alola-only'),
('CLEFFA','CLEFAIRY'):(L,12,'was friendship'),
('IGGLYBUFF','JIGGLYPUFF'):(L,12,'was friendship'),
('GOLBAT','CROBAT'):(L,35,'was friendship'),
('MEOWTH_ALOLA','PERSIAN_ALOLA'):(L,28,'was friendship'),
('PRIMEAPE','ANNIHILAPE'):(L,42,'was Rage Fist x20'),
('POLIWHIRL','POLITOED'):(S,'SUN',"was trade + King's Rock (Water Stone still gives Poliwrath)"),
('KADABRA','ALAKAZAM'):(L,36,'was trade'),
('MACHOKE','MACHAMP'):(L,32,'was trade'),
('GRAVELER','GOLEM'):(L,36,'was trade'),
('GRAVELER_ALOLA','GOLEM_ALOLA'):(L,36,'was trade'),
('SLOWPOKE','SLOWKING'):(S,'WATER',"was trade + King's Rock (Lv 37 still gives Slowbro)"),
('SLOWPOKE_GALAR','SLOWBRO_GALAR'):(L,37,'was Galarica Cuff'),
('SLOWPOKE_GALAR','SLOWKING_GALAR'):(S,'SHINY','was Galarica Wreath'),
('MAGNETON','MAGNEZONE'):(S,'THUNDER','drop New Mauville level-up (stone already worked)'),
('FARFETCHD_GALAR','SIRFETCHD'):(L,30,'was 3 crits in one battle'),
('HAUNTER','GENGAR'):(L,36,'was trade'),
('ONIX','STEELIX'):(L,36,'was trade + Metal Coat'),
('EXEGGCUTE','EXEGGUTOR'):(S,'LEAF','drop region check'),
('EXEGGCUTE','EXEGGUTOR_ALOLA'):(S,'SUN','Alolan form, was Alola-only'),
('CUBONE','MAROWAK'):(L,28,'drop region check'),
('CUBONE','MAROWAK_ALOLA'):(S,'SUN','Alolan form, was Alola-only at night'),
('TYROGUE','HITMONCHAN'):(K,20,'level 20, stats pick the form'),
('TYROGUE','HITMONLEE'):(K,20,''),('TYROGUE','HITMONTOP'):(K,20,''),
('LICKITUNG','LICKILICKY'):(L,33,'was knows Rollout'),
('KOFFING','WEEZING'):(L,35,'drop region check'),
('KOFFING','WEEZING_GALAR'):(S,'SHINY','Galarian form, was Galar-only'),
('RHYDON','RHYPERIOR'):(L,55,'was trade + Protector'),
('HAPPINY','CHANSEY'):(L,25,'was Oval Stone by day'),
('CHANSEY','BLISSEY'):(L,55,'was friendship'),
('TANGELA','TANGROWTH'):(L,38,'was knows Ancient Power'),
('SEADRA','KINGDRA'):(L,45,'was trade + Dragon Scale'),
('MIME_JR','MR_MIME'):(L,32,'was knows Mimic'),
('MIME_JR','MR_MIME_GALAR'):(S,'SHINY','Galarian form, was Galar-only'),
('SCYTHER','SCIZOR'):(L,50,'was trade + Metal Coat'),
('SCYTHER','KLEAVOR'):(S,'DUSK','was Black Augurite'),
('ELECTABUZZ','ELECTIVIRE'):(L,50,'was trade + Electirizer'),
('MAGMAR','MAGMORTAR'):(L,50,'was trade + Magmarizer'),
('EEVEE','SYLVEON'):(S,'SHINY','was friendship + Fairy move'),
('EEVEE','ESPEON'):(S,'SUN','was friendship by day'),
('EEVEE','UMBREON'):(S,'MOON','was friendship at night'),
('EEVEE','LEAFEON'):(S,'LEAF','drop Petalburg Woods level-up (stone already worked)'),
('EEVEE','GLACEON'):(S,'ICE','drop Shoal Cave level-up (stone already worked)'),
('PORYGON','PORYGON2'):(L,30,'was trade + Up-Grade'),
('PORYGON2','PORYGON_Z'):(L,50,'was trade + Dubious Disc'),
('MUNCHLAX','SNORLAX'):(L,36,'was friendship'),
('QUILAVA','TYPHLOSION'):(L,36,'drop region check'),
('QUILAVA','TYPHLOSION_HISUI'):(S,'DUSK','Hisuian form, was Hisui-only'),
('TOGEPI','TOGETIC'):(L,20,'was friendship'),
('AZURILL','MARILL'):(L,5,'was friendship'),
('BONSLY','SUDOWOODO'):(L,17,'was knows Mimic'),
('AIPOM','AMBIPOM'):(L,32,'was knows Double Hit'),
('YANMA','YANMEGA'):(L,33,'was knows Ancient Power'),
('GIRAFARIG','FARIGIRAF'):(L,40,'was knows Twin Beam'),
('DUNSPARCE','DUDUNSPARCE_TWO_SEGMENT'):(L,32,'was knows Hyper Drill (1% chance of 3 segments kept)'),
('DUNSPARCE','DUDUNSPARCE_THREE_SEGMENT'):(L,32,''),
('GLIGAR','GLISCOR'):(S,'DUSK','was Razor Fang at night'),
('QWILFISH_HISUI','OVERQWIL'):(L,40,'was Barb Barrage x20'),
('SNEASEL','WEAVILE'):(S,'DUSK','was Razor Claw at night'),
('SNEASEL_HISUI','SNEASLER'):(S,'SUN','was Razor Claw by day'),
('URSARING','URSALUNA'):(S,'MOON','was Peat Block, full moon, Hisui-only'),
('PILOSWINE','MAMOSWINE'):(L,46,'was knows Ancient Power'),
('MANTYKE','MANTINE'):(L,30,'was Remoraid in party'),
('STANTLER','WYRDEER'):(L,36,'was Psyshield Bash x20'),
('LINOONE_GALAR','OBSTAGOON'):(L,35,'drop night-only'),
('WURMPLE','SILCOON'):(K,7,'level 7, random'),('WURMPLE','CASCOON'):(K,7,''),
('KIRLIA','GALLADE'):(S,'DAWN','drop male-only'),
('NINCADA','SHEDINJA'):(K,20,'bonus Shedinja at Lv 20 with a spare Poke Ball'),
('NOSEPASS','PROBOPASS'):(S,'THUNDER','drop New Mauville level-up (stone already worked)'),
('BUDEW','ROSELIA'):(L,15,'was friendship by day'),
('FEEBAS','MILOTIC'):(L,35,'was Beauty / trade + Prism Scale'),
('DUSCLOPS','DUSKNOIR'):(L,55,'was trade + Reaper Cloth'),
('CHINGLING','CHIMECHO'):(L,28,'was friendship at night'),
('SNORUNT','FROSLASS'):(S,'DAWN','drop female-only'),
('CLAMPERL','HUNTAIL'):(S,'DUSK','was trade + Deep Sea Tooth'),
('CLAMPERL','GOREBYSS'):(S,'SHINY','was trade + Deep Sea Scale'),
('COMBEE','VESPIQUEN'):(L,21,'drop female-only'),
('BUNEARY','LOPUNNY'):(L,30,'was friendship'),
('RIOLU','LUCARIO'):(L,32,'was friendship by day'),
('DEWOTT','SAMUROTT'):(L,36,'drop region check'),
('DEWOTT','SAMUROTT_HISUI'):(S,'DUSK','Hisuian form, was Hisui-only'),
('BOLDORE','GIGALITH'):(L,36,'was trade'),
('WOOBAT','SWOOBAT'):(L,28,'was friendship'),
('GURDURR','CONKELDURR'):(L,36,'was trade'),
('SWADLOON','LEAVANNY'):(L,30,'was friendship'),
('PETILIL','LILLIGANT'):(S,'SUN','drop region check'),
('PETILIL','LILLIGANT_HISUI'):(S,'DUSK','Hisuian form, was Hisui-only'),
('BASCULIN_WHITE_STRIPED','BASCULEGION_M'):(L,40,'was 294 recoil damage (gender picks the form)'),
('BASCULIN_WHITE_STRIPED','BASCULEGION_F'):(L,40,''),
('YAMASK_GALAR','RUNERIGUS'):(L,34,'was damaged under a stone arch'),
('KARRABLAST','ESCAVALIER'):(L,30,'was trade for Shelmet'),
('SHELMET','ACCELGOR'):(L,30,'was trade for Karrablast'),
('BISHARP','KINGAMBIT'):(L,64,"was beat 3 Bisharp holding Leader's Crest"),
('RUFFLET','BRAVIARY'):(L,54,'drop region check'),
('RUFFLET','BRAVIARY_HISUI'):(S,'DUSK','Hisuian form, was Hisui-only'),
('PANCHAM','PANGORO'):(L,32,'drop Dark type in party'),
('ESPURR','MEOWSTIC_M'):(K,25,'level 25, gender picks the form'),('ESPURR','MEOWSTIC_F'):(K,25,''),
('SPRITZEE','AROMATISSE'):(L,35,'was trade + Sachet'),
('SWIRLIX','SLURPUFF'):(L,35,'was trade + Whipped Dream'),
('TYRUNT','TYRANTRUM'):(L,39,'drop day-only'),
('AMAURA','AURORUS'):(L,39,'drop night-only'),
('GOOMY','SLIGGOO'):(L,40,'drop region check'),
('GOOMY','SLIGGOO_HISUI'):(S,'DUSK','Hisuian form, was Hisui-only'),
('SLIGGOO','GOODRA'):(L,50,'drop rain/fog'),
('SLIGGOO_HISUI','GOODRA_HISUI'):(L,50,'drop rain/fog'),
('PHANTUMP','TREVENANT'):(L,36,'was trade'),
('PUMPKABOO_AVERAGE','GOURGEIST_AVERAGE'):(L,36,'was trade (all 4 sizes)'),
('PUMPKABOO_SMALL','GOURGEIST_SMALL'):(L,36,''),('PUMPKABOO_LARGE','GOURGEIST_LARGE'):(L,36,''),('PUMPKABOO_SUPER','GOURGEIST_SUPER'):(L,36,''),
('BERGMITE','AVALUGG'):(L,37,'drop region check'),
('BERGMITE','AVALUGG_HISUI'):(S,'DUSK','Hisuian form, was Hisui-only'),
('DARTRIX','DECIDUEYE'):(L,34,'drop region check'),
('DARTRIX','DECIDUEYE_HISUI'):(S,'DUSK','Hisuian form, was Hisui-only'),
('YUNGOOS','GUMSHOOS'):(L,20,'drop day-only'),
('CHARJABUG','VIKAVOLT'):(S,'THUNDER','drop New Mauville level-up (stone already worked)'),
('CRABRAWLER','CRABOMINABLE'):(S,'ICE','drop Shoal Cave level-up (stone already worked)'),
('ROCKRUFF','LYCANROC_MIDDAY'):(L,25,'drop day-only'),
('ROCKRUFF','LYCANROC_MIDNIGHT'):(S,'MOON','was Lv 25 at night'),
('ROCKRUFF_OWN_TEMPO','LYCANROC_DUSK'):(L,25,'drop evening-only; normal Rockruff + Dusk Stone also gives Dusk form'),
('FOMANTIS','LURANTIS'):(L,34,'drop day-only'),
('SALANDIT','SALAZZLE'):(L,33,'drop female-only'),
('STEENEE','TSAREENA'):(L,29,'was knows Stomp'),
('TYPE_NULL','SILVALLY_NORMAL'):(L,50,'was friendship'),
('COSMOEM','SOLGALEO'):(L,53,'drop day-only'),
('COSMOEM','LUNALA'):(S,'MOON','was Lv 53 at night'),
('POIPOLE','NAGANADEL'):(L,50,'was knows Dragon Pulse'),
('APPLIN','FLAPPLE'):(S,'SUN','was Tart Apple'),
('APPLIN','APPLETUN'):(S,'LEAF','was Sweet Apple'),
('APPLIN','DIPPLIN'):(S,'WATER','was Syrupy Apple'),
('DIPPLIN','HYDRAPPLE'):(L,50,'was knows Dragon Cheer'),
('TOXEL','TOXTRICITY_AMPED'):(K,30,'level 30, nature picks the form'),('TOXEL','TOXTRICITY_LOW_KEY'):(K,30,''),
('CLOBBOPUS','GRAPPLOCT'):(L,35,'was knows Taunt'),
('SINISTEA_PHONY','POLTEAGEIST_PHONY'):(S,'DUSK','was Cracked Pot'),
('SINISTEA_ANTIQUE','POLTEAGEIST_ANTIQUE'):(S,'DUSK','was Chipped Pot'),
('SNOM','FROSMOTH'):(L,36,'was friendship at night'),
('DURALUDON','ARCHALUDON'):(L,80,'was Metal Alloy'),
('KUBFU','URSHIFU_SINGLE_STRIKE'):(S,'DUSK','was Scroll of Darkness'),
('KUBFU','URSHIFU_RAPID_STRIKE'):(S,'WATER','was Scroll of Waters'),
('LECHONK','OINKOLOGNE_M'):(K,18,'level 18, gender picks the form'),('LECHONK','OINKOLOGNE_F'):(K,18,''),
('PAWMO','PAWMOT'):(L,32,'was 1,000 steps'),
('TANDEMAUS','MAUSHOLD_FOUR'):(L,25,'was Lv 25 in battle only'),('TANDEMAUS','MAUSHOLD_THREE'):(L,25,''),
('CHARCADET','ARMAROUGE'):(S,'DAWN','was Auspicious Armor'),
('CHARCADET','CERULEDGE'):(S,'DUSK','was Malicious Armor'),
('BRAMBLIN','BRAMBLEGHAST'):(L,30,'was 1,000 steps'),
('RELLOR','RABSCA'):(L,30,'was 1,000 steps'),
('GREAVARD','HOUNDSTONE'):(L,30,'drop night-only'),
('GIMMIGHOUL_CHEST','GHOLDENGO'):(L,50,'was 999 Gimmighoul Coins'),
('GIMMIGHOUL_ROAMING','GHOLDENGO'):(L,50,''),
('POLTCHAGEIST_COUNTERFEIT','SINISTCHA_UNREMARKABLE'):(S,'LEAF','was Unremarkable Teacup'),
('POLTCHAGEIST_ARTISAN','SINISTCHA_MASTERPIECE'):(S,'LEAF','was Masterpiece Teacup'),
}
EXTRA={('ROCKRUFF','LYCANROC_DUSK'):(S,'DUSK','new: lets a normal Rockruff reach Dusk form')}
for f in ('PLANT','SANDY','TRASH'):
    D[('BURMY_'+f,'WORMADAM_'+f)]=(K,20,'level 20, gender picks the form'); D[('BURMY_'+f,'MOTHIM_'+f)]=(K,20,'')
D[('MILCERY','ALCREMIE_STRAWBERRY_VANILLA_CREAM')]=(L,30,'was spin while holding a Sweet (one form only)')


# Conditions that still matter after the change (they pick which form you get, not whether you evolve).
KEEP_GENDER = {"BASCULIN_WHITE_STRIPED"}

def split_entries(t):
    """Top-level {...} entries of an EVOLUTION(...) body, as (start, end) spans."""
    out, d, s = [], 0, None
    for i, c in enumerate(t):
        if c == "{":
            if d == 0: s = i
            d += 1
        elif c == "}":
            d -= 1
            if d == 0: out.append((s, i + 1))
    return out

def new_entry(sp, old, to, kind, val):
    if kind == S:
        return "{EVO_ITEM, ITEM_%s_STONE, SPECIES_%s}" % (val, to)
    conds = re.findall(r"\{(IF_\w+(?:, *[\w]+)*)\}", old)
    keep = [c for c in conds if c.startswith("IF_PID") or (c.startswith("IF_GENDER") and sp in KEEP_GENDER)]
    cs = ", CONDITIONS(%s)" % ", ".join("{%s}" % c for c in keep) if keep else ""
    return "{EVO_LEVEL, %d, SPECIES_%s%s}" % (val, to, cs)

if not os.path.exists("src/data/pokemon/species_info"):
    sys.exit("Run this from the root of your pokeemerald-expansion folder.")
done, files = set(), sorted(glob.glob("src/data/pokemon/species_info/gen_*_families.h"))
for f in files:
    s = open(f).read()
    if "evo-rebalance applied" in s:
        sys.exit("Already applied (%s)." % f)
    out, pos = [], 0
    for m in re.finditer(r"\[SPECIES_(\w+)\]\s*=\s*\{", s):
        sp = m.group(1)
        end = s.find("\n    },", m.end())
        i = s.find(".evolutions = EVOLUTION(", m.end(), end)
        if i < 0: continue
        j = i + len(".evolutions = EVOLUTION("); d, k = 1, j
        while d:
            d += {"(": 1, ")": -1}.get(s[k], 0); k += 1
        body = s[j:k - 1]; nb, p, last = [], 0, None
        for a, b in split_entries(body):
            e = body[a:b]
            if e.startswith("{EVO_NONE") or e.startswith("{EVO_SPLIT"): continue
            to = re.search(r"SPECIES_(\w+)", e).group(1)
            rule = D.get((sp, to))
            if not rule or rule[0] == K: continue
            ne = new_entry(sp, e, to, rule[0], rule[1])
            if ne == last and re.fullmatch(r"\s*,\s*", body[p:a]):
                p = b  # the old trade + held-item pair became the same entry twice: keep one
                continue
            nb.append(body[p:a]); nb.append(ne); p = b; last = ne
            done.add((sp, to))
        nb.append(body[p:])
        body = "".join(nb)
        for (a2, to), (kind, val, note) in EXTRA.items():
            if a2 == sp:
                body = body.rstrip() + ",\n                                {EVO_ITEM, ITEM_%s_STONE, SPECIES_%s}" % (val, to)
                done.add((a2, to))
        out.append(s[pos:j]); out.append(body); pos = k - 1
    out.append(s[pos:])
    s = "".join(out)
    s = "// evo-rebalance applied\n" + s
    open(f, "w").write(s)
missing = [k for k, v in list(D.items()) + list(EXTRA.items()) if v[0] != K and k not in done]
if missing:
    sys.exit("Evolutions not found (tell Claude): %s" % missing)
print("Evolution rebalance applied: %d evolutions changed." % len(done))
