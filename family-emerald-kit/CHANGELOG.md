# Pokemon Family Emerald - changelog

Versions follow MAJOR.MINOR.PATCH (written as v1.0, v1.0.1, v1.1 ...).
- PATCH (v1.0.1): bug fixes and small text or balance tweaks. Old saves keep working.
- MINOR (v1.1): new content or bigger balance passes.
- MAJOR (v2.0): changes that can break old saves.

The current version lives in `VERSION`. To release: add a section here, bump `VERSION`,
rebuild the scripts zip, and run `push-updated-build.sh` (it tags the commit `v<VERSION>` and
names the ROM `pokemon-family-emerald-v<VERSION>.gba`).

## v1.0 - 2026-12-05 (first release for friends)

Base: pokeemerald-expansion (Heston's fork, master f878591d), built with `make release`.

### Name and release
- Game renamed to **Pokemon Family Emerald**: new "FAMILY / EMERALD" title-screen logo,
  ROM header title `FAMILY EMER` (game code stays BPEE so emulators pick the right save type).
- Options menu header shows `FAMILY EMERALD v1.0`, so friends can tell which build they have.
- Battle style is locked to **SET** (no free switch after a KO). Applies to old saves too;
  the Options menu shows SET only.

### Story
- A family story: Champion Heston as the final challenge, Quoc (Team Magma) and Shana
  (Team Aqua) as the player's parents, brothers Tate and Kip in the Elite Four, grandmother
  G. Sandy, the "???" rival with seven emotion fights, and friends as gym leaders and trainers.
- Rewritten dialogue for leaders, Elite Four, Champion, rival, evil teams, grunts, world NPCs,
  plus story scenes (Granite Cave, Sootopolis, Mossdeep, Champion's Room, dinner ending).

### Battles and balance
- Custom teams for every story trainer (gyms, rival, evil-team bosses and grunts, route
  trainers, Victory Road puzzle teams, Elite Four, Champion). Maxed IVs, neutral natures.
- Hard level caps 18/26/34/38/48/53/68/74/94, no EVs, no Terastallizing.
- Mega Evolution from Gym 5 on (Mega Ring after Max, stones sold in Poke Marts).
- Optional trainers are tougher than mandatory ones and give a prize item.
- Infinite Rare Candy (stops at the level cap) is part of the design.

### Final sweep fixes (before release)
- Space Center partner is named KIP (was STEVEN); Mr. Stone's calls name SALMAN, who is "him"
  in phone calls and the Rustboro Gym.
- The Rayquaza phone call is a ??? whisper instead of MAY/BRENDAN.
- Champion HESTON is no longer named before the League (Meggie's call, two Sootopolis townspeople).
- Lilycove Fan Club gossip uses the new cast names.
- Verdanturf, Petalburg and Seafloor Cavern music raised to match the rest of the game.
- A Seafloor Cavern grunt's Crawdaunt no longer knows Guillotine (no OHKO moves).

### World
- New wild encounter tables (mixed generations, 2% Paradox slot after Gym 2), town grass,
  Oldale Old Rod, legendary portals, fishing that never fails.
- Quality of life: reusable TMs, move relearner and tutors, followers, HGSS Pokedex, battle type
  icons, Gen 5 map popups, Poke Rider, IVs on the summary screen, faster battle text,
  Bottle Caps in stone shops, double prize money.
- Custom sprites for the whole cast and custom music (classical pieces for key fights and towns).
