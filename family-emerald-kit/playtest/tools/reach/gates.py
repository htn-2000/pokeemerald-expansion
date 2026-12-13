W.EXTRA['MauvilleCity'].update({(1,y):3 for y in range(7,11)}); W.EXTRA['MauvilleCity'].update({(x,2):3 for x in range(13,20)})
W.EXTRA['Route120'].update({(12,15):6,(12,16):6,(13,15):6,(13,16):6})   # Kecleon on the bridge (Devon Scope after Raiie)
for _n,_t in (('MagmaHideout_1F',6),('AquaHideout_1F',6),('MossdeepCity_SpaceCenter_1F',7),('MossdeepCity_SpaceCenter_2F',7)):
    _m=W.MAPS[_n]; W.EXTRA[_n].update({(x,y):_t for x in range(_m.w) for y in range(_m.h)})
W.EXTRA['RustboroCity'].update({(37,y):1 for y in range(8,13)})
