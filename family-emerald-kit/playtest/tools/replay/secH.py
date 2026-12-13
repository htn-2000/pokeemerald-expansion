import g
G=g.G('F3.ss'); G.nosee()
print('== sootopolis crisis')
for f in ('FLAG_HIDE_SOOTOPOLIS_CITY_MAXIE','FLAG_HIDE_SOOTOPOLIS_CITY_ARCHIE'): G.flag(f,False)
def both(tag):
    for lid,n in ((16,'quoc'),(17,'shana')):
        G.warp('MAP_SOOTOPOLIS_CITY',30,36)
        o=[o for o in G.objs() if o[0]==lid]
        print(n,o)
        if not o: continue
        f=G.goto_adj('MAP_SOOTOPOLIS_CITY',o[0][2],o[0][3],'DLRU'); G.shot('soot_'+tag+n); print(n,G.talk(f))
G.var('VAR_SOOTOPOLIS_CITY_STATE',3); both('crisis')
G.var('VAR_SOOTOPOLIS_CITY_STATE',5); both('after')
G.save('G1')
print('== post-game')
G.flag('FLAG_SYS_GAME_CLEAR'); G.flag('FLAG_HIDE_VICTORY_ROAD_EXIT_WALLY',False)
G.trainer('MAP_VICTORY_ROAD_1F',31,9,'steven')
print('== birch dex')
G.flag('FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_BIRCH',False)
G.var('VAR_DEX_UPGRADE_JOHTO_STARTER_STATE',1)
G.hook(1,*g.const('MAP_GROUP(MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB)','MAP_NUM(MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB)'),6,6); G.k('',300)
print(G.mash(4000,'B')); G.shot('dex')
G.save('G2')
