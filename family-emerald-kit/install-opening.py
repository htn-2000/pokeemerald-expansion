#!/usr/bin/env python3
"""Puts the opening scene in the game in place of Emerald's intro (v1.1.7). Safe to run twice. Run from the repo root."""
import os, shutil
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'opening-scene', 'game')
os.makedirs('graphics/intro_movie', exist_ok=True)
shutil.copy(K + '/movie.bin', 'graphics/intro_movie/movie.bin')
shutil.copy(K + '/intro_movie.c', 'src/intro_movie.c')
shutil.copy(K + '/intro_movie.h', 'include/intro_movie.h')
p = 'src/expansion_intro.c'; s = open(p).read()
old = "                CreateTask(Task_Scene1_Load, 0);\n                SetMainCallback2(MainCB2_Intro);\n"
if 'CB2_InitIntroMovie' not in s:
    assert old in s, 'expansion_intro.c looks different'
    s = s.replace(old, "                SetMainCallback2(CB2_InitIntroMovie);\n")
    s = s.replace('#include "intro_frlg.h"\n', '#include "intro_frlg.h"\n#include "intro_movie.h"\n')
    open(p, 'w', newline='\n').write(s)
print('opening scene installed')
