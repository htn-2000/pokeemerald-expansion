import g
G=g.G('D1.ss'); G.nosee()
G.mega=True
G.trainer('MAP_ROUTE118',56,7,'paolo')
G.mega=False
G.trainer('MAP_ROUTE118',7,12,'linh')
print('== salman 118')
G.hook(7)
G.warp('MAP_ROUTE118',43,11); G.shot('s118a'); G.step('RIGHT'); G.k('',200); G.shot('s118b'); print(G.mash(6000,'B'))
G.save('E1')
print('== salman 120')
f=G.goto_adj('MAP_ROUTE120',13,15,'DRLU'); G.shot('s120a')
r=G.talk(f,key='A'); print(r)
if r=='battle': print(G.battle())
print(G.mash(4000,'A')); G.shot('s120b')
G.save('E2')
G.trainer('MAP_ROUTE121',63,5,'holly')
G.trainer('MAP_ROUTE123',70,12,'brooklynn')
G.save('E3')
