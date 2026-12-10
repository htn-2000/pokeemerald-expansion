#!/bin/sh
# Turns on Heston's chosen features in pokeemerald-expansion. Run from the project folder.
set -e
c=include/config
# Hard level caps tied to gym badges, Rare Candy can't pass the cap, extra EXP below the cap
sed -i 's/^#define B_EXP_CAP_TYPE  *EXP_CAP_NONE/#define B_EXP_CAP_TYPE                  EXP_CAP_HARD/' $c/caps.h
sed -i 's/^#define B_LEVEL_CAP_TYPE  *LEVEL_CAP_NONE/#define B_LEVEL_CAP_TYPE                LEVEL_CAP_FLAG_LIST/' $c/caps.h
sed -i 's/^#define B_RARE_CANDY_CAP  *FALSE/#define B_RARE_CANDY_CAP                TRUE/' $c/caps.h
sed -i 's/^#define B_LEVEL_CAP_EXP_UP  *FALSE/#define B_LEVEL_CAP_EXP_UP              TRUE/' $c/caps.h
# No EVs
sed -i 's/^#define B_EV_CAP_TYPE  *EV_CAP_NONE/#define B_EV_CAP_TYPE                   EV_CAP_NO_GAIN/' $c/caps.h
# HGSS-style Pokedex
sed -i 's/^#define POKEDEX_PLUS_HGSS  *FALSE/#define POKEDEX_PLUS_HGSS                   TRUE/' $c/pokedex_plus_hgss.h
# Type icons in battle, always shown
sed -i 's/^#define B_SHOW_TYPES  *SHOW_TYPES_NEVER/#define B_SHOW_TYPES        SHOW_TYPES_ALWAYS/' $c/battle.h
# Following Pokemon
sed -i 's/^#define OW_FOLLOWERS_ENABLED  *FALSE/#define OW_FOLLOWERS_ENABLED           TRUE/' $c/overworld.h
# Gen 5 (B2W2) map name popups
sed -i 's/^#define OW_POPUP_GENERATION  *GEN_3/#define OW_POPUP_GENERATION        GEN_5/' $c/overworld.h
# Move relearner for level-up, egg, TM and tutor moves
sed -i 's/^#define P_ENABLE_MOVE_RELEARNERS  *FALSE/#define P_ENABLE_MOVE_RELEARNERS         TRUE/' $c/summary_screen.h
git diff --stat
sed -i 's/^#define OW_FLAG_POKE_RIDER  *0 /#define OW_FLAG_POKE_RIDER          FLAG_BADGE06_GET /' include/config/overworld.h
