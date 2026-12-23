# Pokemon Family Emerald 2.0 - changelog

Version 1.1.0 (branch `full-build`, tag `v1.1.0`) is the final version of the Heston-only game and never changes.
Version 2.0 lives on branch `brothers-playable`. It is edited straight in the source: the scripts in
`family-emerald-kit/` build 1.1.0 only, so don't run them on this branch.

## v2.0.0 (Tate and Kip playable)

### Pick a brother
- Birch asks which of the three brothers you are: HESTON, TATE or KIP. It replaces the boy or girl question.
- Tate and Kip have their own walking, running, bike, surf, dive and fishing sprites, battle back sprites,
  trainer card picture and map icon. Leaving the name empty uses the brother's name.
- Tate picks a Gen 4 starter (Turtwig, Chimchar or Piplup) and Kip a Gen 5 one (Snivy, Tepig or Oshawott).
- A 1.1 save still loads, and plays as Heston.

### Tate's and Kip's routes
- The other brother is your rival: Route 103, Route 104 or Rustboro, Route 110, Route 119. He also shows you
  around Slateport, gives you the Go-Goggles, and stands next to you in the Magma Hideout and the Space Center.
- Heston is your second rival: Mauville and Lilycove. He walks you around Mauville and meets you after Mt. Chimney.
- Before Victory Road, Quoc and Shana fight you together in a double battle while they make up.
- Elite Four: NERY the caretaker sits in your empty room with five Dragons and an annoying RAIKOU (Calm Mind, Substitute, Leftovers). The other room is your brother's.
- The Champion is Heston. The ending, the dinner, phone calls and townspeople know who you are.

### Heston's route
- Plays as in 1.1. Only Birch's opening words differ.

### Where things are
- `src/brothers.c`: who stands in for whom on each route (trainers, songs, sprites, lines).
- `src/data/brothers_trainers.party`: the brothers' teams.
- `data/brothers/*.txt`: every changed line. After an edit run `python3 tools/brothers/build_lines.py`.
