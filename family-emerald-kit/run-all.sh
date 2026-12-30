#!/usr/bin/env bash
# Applies EVERY drafted change, in the right order, for the rough-draft playtest build (2026-12-01).
# Use on a clean copy of your pokeemerald-expansion folder (a fresh branch is best: git checkout -b rough-draft).
# Run from that folder:  bash /path/to/emerald-setup/run-all.sh   then:  make -j$(nproc)
set -euo pipefail
D="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
step() { echo "== $1"; }
step apply-settings.sh;          bash "$D/apply-settings.sh"
step rename-cast.sh;             bash "$D/rename-cast.sh"
step rewrite-family.py;          python3 "$D/rewrite-family.py"
step update-teams-caps-reveal.py; python3 "$D/update-teams-caps-reveal.py"
for f in salman-lines brian-lines gandhar-lines natalyn-lines max-lines raiie-lines myko-tiff-lines \
         meggie-lines ariz-lines gsandy-lines brothers-lines champion-lines champion-room \
         rival-lines rival-house wally-cleanup jody-tutorial route104-tommy-text route-trainer-lines evil-team-lines grunt-lines world-npc-lines emotion-quotes story-seams \
         granite-cave-salman sootopolis-birch-ariz legendary-portals wild-encounters \
         victory-road-lines victory-road-guide infinite-candy apply-teams install-sprites install-portal missing-species evo-rebalance pc-guide balance-fixes; do
  step "$f.py"; python3 "$D/$f.py"
done
step music/install-music.py;   python3 "$D/music/install-music.py"
step town-grass.py;            python3 "$D/town-grass.py"
step oldale-old-rod.py;        python3 "$D/oldale-old-rod.py"
step story-expansion.py;       python3 "$D/story-expansion.py"   # last: needs MUS_NOCTURNE20 and every line script before it
step sky-pillar.py;            python3 "$D/sky-pillar.py"        # TEAM MAGMA's last stand at Sky Pillar (after story-expansion)
step trainer-variety.py;       python3 "$D/trainer-variety.py"   # themed grunts, 4+ Pokemon after Raiie, 5+ in Victory Road (v1.1.2)
step hoa-shop.py;              python3 "$D/hoa-shop.py"          # HOA's black-market shop in Mauville
step stat-buffs.py;            python3 "$D/stat-buffs.py"       # base stat / ability buffs (v1.0.4)
step move-changes.py;          python3 "$D/move-changes.py"     # signature moves + accuracy/power sweep (v1.0.10)
step late-game-moves.py;       python3 "$D/late-game-moves.py"   # Lv 68 / Lv 90 moves + accuracy buffs (v1.1.2)
step bibarel-exploud-castform.py; python3 "$D/bibarel-exploud-castform.py"   # Anger Boombox, Adaptability, Castform (v1.1.2)
step gift-ivs-metloc.py;       python3 "$D/gift-ivs-metloc.py"   # perfect IVs + own met location for every gift (v1.0.3)
step casino-claim.py;          python3 "$D/casino-claim.py"      # Mauville Game Corner prize Pokemon claim (v1.0.3)
step brian-kubfu.py;           python3 "$D/brian-kubfu.py"       # BRIAN's gift Kubfu outside the Magma Hideout (v1.1.2)
step catching.py;              python3 "$D/catching.py"          # catch rates, False Swipe at level 1, 1,000 Safari steps (v1.1.2)
step portal-safe.py;           python3 "$D/portal-safe.py"       # portal Pokemon can't knock themselves out (v1.1.2)
step game-speed.py;          python3 "$D/game-speed.py"        # faster walking, running, biking, surfing and text (v1.1.4)
step install-opening.py;     python3 "$D/install-opening.py"   # the opening scene instead of Emerald's intro (v1.1.7)
step okidogi-scorched-slab.py; python3 "$D/okidogi-scorched-slab.py"   # Okidogi trio, pseudo-legendaries in Scorched Slab (v1.1.8)
step playtest-fixes.py;      python3 "$D/playtest-fixes.py"   # black screen, contest freezes, missed Running Shoes, Cole (v1.1.10)
step rattata-raticate.py;    python3 "$D/rattata-raticate.py"   # both Rattata forms evolve at 18, stronger Raticates, Hyper Fang at 16
step obedience-off.py;       python3 "$D/obedience-off.py"    # Pokemon always obey, whatever their level (v1.1.11)
step level-cap-candy.py;     python3 "$D/level-cap-candy.py"  # Level Cap Candy: straight to the level cap (v1.1.12)
step kip-mega-falinks.py;    python3 "$D/kip-mega-falinks.py"  # Elite Four KIP: Mega Falinks, Stealth Rock Metagross (v1.1.13)
step kip-partner-mega-falinks.py; python3 "$D/kip-partner-mega-falinks.py"  # partner KIP: Mega Falinks (v1.1.14)
step release-1.0.py;          python3 "$D/release-1.0.py"     # Family Emerald name, SET-only battle style, version tag
echo "All changes applied. Now build with: make -j\$(nproc)"
