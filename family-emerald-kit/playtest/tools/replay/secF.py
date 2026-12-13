import g
G=g.G('E3.ss'); G.nosee()
print('== mossdeep gym')
G.hook(7)
G.warp('MAP_MOSSDEEP_CITY_GYM',23,8); G.shot('moss0')
r=G.talk('UP',key='A'); print(r)
if r=='battle':
    for _ in range(60):
        G.k('',10)
        if any('challenged' in t for t in G.log[-3:]): break
    G.k('',25); G.shot('moss1'); print(G.battle())
print(G.mash(4000,'A'))
G.save('F1')
print('== route 128 birch')
for f in ('FLAG_HIDE_ROUTE_128_ARCHIE','FLAG_HIDE_ROUTE_128_MAXIE','FLAG_HIDE_ROUTE_128_STEVEN'): G.flag(f,False)
G.var('VAR_ROUTE128_STATE',1)
G.hook(1,*g.const('MAP_GROUP(MAP_ROUTE128)','MAP_NUM(MAP_ROUTE128)'),38,22); G.k('',400); G.shot('r128a')
for i in range(8):
    r=G.mash(1500,'B'); 
    if i==3: G.shot('r128b')
    if r=='control': break
print(r,G.pos())
G.save('F2')
