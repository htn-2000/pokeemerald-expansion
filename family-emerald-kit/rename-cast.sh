#!/usr/bin/env bash
# Renames gym leaders, Elite Four, Champion and team leaders in all in-game text.
# Run from ~/decomps/pokeemerald-expansion. Only changes names people SEE;
# code labels like TRAINER_ROXANNE_1 stay the same, so nothing breaks.
set -e
FILES=$(grep -rlE '\b(ROXANNE|BRAWLY|WATTSON|FLANNERY|NORMAN|WINONA|TATE|LIZA|JUAN|SIDNEY|PHOEBE|GLACIA|DRAKE|WALLACE|MAXIE|ARCHIE)\b' \
  data/maps data/text data/scripts src/data/trainers.party src/data/text 2>/dev/null)
FILES="$FILES src/strings.c"
sed -i -E \
  -e 's/\bTATE&LIZA\b/MYKO\&TIFF/g' \
  -e 's/\bTATE\b/MYKO/g' \
  -e 's/\bLIZA\b/TIFF/g' \
  -e 's/\bROXANNE\b/SALMAN/g' \
  -e 's/\bBRAWLY\b/BRIAN/g' \
  -e 's/\bWATTSON\b/GANDHAR/g' \
  -e 's/\bFLANNERY\b/NATALYN/g' \
  -e 's/\bNORMAN\b/MAX/g' \
  -e 's/\bWINONA\b/RAIIE/g' \
  -e 's/\bJUAN\b/MEGGIE/g' \
  -e 's/\bSIDNEY\b/G. SANDY/g' \
  -e 's/\bPHOEBE\b/ARIZ/g' \
  -e 's/\bGLACIA\b/TATE/g' \
  -e 's/\bDRAKE\b/KIP/g' \
  -e 's/\bWALLACE\b/HESTON/g' \
  -e 's/\bMAXIE\b/QUOC/g' \
  -e 's/\bARCHIE\b/SHANA/g' \
  $FILES
# Admins and the Winstrates: rename only the trainer-list Name lines (each name is used once there).
sed -i -E \
  -e 's/^Name: TABITHA$/Name: TOMAS/' \
  -e 's/^Name: SHELLY$/Name: TRACEY/' \
  -e 's/^Name: MATT$/Name: TRACEY/' \
  -e 's/^Name: VICTOR$/Name: JACOB/' \
  -e 's/^Name: JANICE$/Name: DESTINEE/' \
  -e 's/^Name: LYDIA$/Name: AUDREY/' \
  -e 's/^Name: CHESTER$/Name: PAOLO/' \
  -e 's/^Name: ROSE$/Name: LINH/' \
  -e 's/^Name: VANESSA$/Name: HOLLY/' \
  -e 's/^Name: ISABEL$/Name: MICHELLE/' \
  -e 's/^Name: WENDY$/Name: BROOKLYNN/' \
  -e 's/^Name: RUBEN$/Name: TRISTAN/' \
  -e 's/^Name: WAYNE$/Name: WYNN/' \
  -e 's/^Name: JONATHAN$/Name: JACOB/' \
  -e 's/^Name: DALTON$/Name: BRETT/' \
  -e 's/^Name: SOPHIE$/Name: EVELYN/' \
  -e 's/^Name: CELIA$/Name: THAO/' \
  -e 's/^Name: VICTORIA$/Name: SAMI/' \
  -e 's/^Name: VIVI$/Name: HOA/' \
  -e 's/^Name: VICKY$/Name: MICHELLE/' \
  -e 's/^Name: DARIAN$/Name: MYKO/' \
  -e 's/^Name: CINDY$/Name: TIFF/' \
  -e 's/^Name: BILLY$/Name: TOMMY/' \
  -e 's/^Name: LARRY$/Name: JIMMY/' \
  -e 's/^Name: CAROL$/Name: IRENE/' \
  src/data/trainers.party
echo "Renamed text in $(echo "$FILES" | wc -l) files."
