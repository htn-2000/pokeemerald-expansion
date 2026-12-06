#!/usr/bin/env bash
# make-preview.sh SONG_CONST SECONDS OUT.wav  -- run from a BUILT pokeemerald-expansion folder (cloud/Linux only).
# Builds a throwaway ROM that plays SONG_CONST from power-on, records it headlessly with mGBA, then puts the
# source back and rebuilds the touched files. Needs: apt install libmgba-dev; gcc record.c -o record -lmgba
set -euo pipefail
SONG=$1; SECS=$2; OUT=$3; HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
[ -x "$HERE/record" ] || gcc "$HERE/record.c" -o "$HERE/record" -lmgba
cp src/intro.c /tmp/intro.c.bak; cp src/title_screen.c /tmp/title_screen.c.bak; cp src/sound.c /tmp/sound.c.bak
restore() { cp /tmp/intro.c.bak src/intro.c; cp /tmp/title_screen.c.bak src/title_screen.c; cp /tmp/sound.c.bak src/sound.c; }
trap restore EXIT
sed -i "s/m4aSongNumStart(MUS_INTRO);/m4aSongNumStart($SONG);/; s/m4aSongNumStart(MUS_INTRO_BATTLE);//" src/intro.c
sed -i "s/m4aSongNumStart(MUS_TITLE);//" src/title_screen.c
grep -rl "FadeOutBGM\|m4aMPlayAllStop\|FadeOutMapMusic" src/intro.c >/dev/null && \
  sed -i 's/\bFadeOutBGM([^)]*);//g; s/\bm4aMPlayAllStop();//g' src/intro.c
# mute the intro's sound effects and Pokemon cries so only the song is recorded
python3 - <<'PY'
import re
p = "src/sound.c"; s = open(p).read()
for fn in ["PlayCryInternal", "PlaySE", "PlaySE12WithPanning", "PlaySE1WithPanning", "PlaySE2WithPanning"]:
    s = re.sub(r"(\nvoid %s\([^)]*\)\n\{\n)" % fn, r"\1    return;\n", s, count=1)
open(p, "w").write(s)
PY
make -j"$(nproc)" >/dev/null
cp pokeemerald.gba /tmp/preview.gba
restore; trap - EXIT
touch src/intro.c src/title_screen.c src/sound.c; make -j"$(nproc)" >/dev/null
"$HERE/record" /tmp/preview.gba "$SECS" "$OUT"
echo "wrote $OUT"
