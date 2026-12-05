import g
G=g.G('C1.ss'); G.nosee()
def mart(tag):
    print('== mart',tag)
    G.warp('MAP_PETALBURG_CITY_MART',2,3); G.face('LEFT'); G.k('A',3); G.k('',90); G.k('A',3); G.k('',90); G.k('A',3); G.k('',90)
    G.shot('mart_'+tag+'0')
    for i in range(7): G.k('DOWN',3); G.k('',12)
    G.shot('mart_'+tag+'1')
    for i in range(70): G.k('DOWN',3); G.k('',10)
    G.shot('mart_'+tag+'2')
    print(G.mash(1500,'B'))
mart('pre')
print('== max')
G.var('VAR_PETALBURG_GYM_STATE',6)
G.hook(7)
f=G.goto_adj('MAP_PETALBURG_CITY_GYM',4,2,'D'); G.shot('max0')
r=G.talk(f,key='A'); print(r)
if r=='battle':
    for _ in range(60):
        G.k('',10)
        if any('challenged' in t for t in G.log[-3:]): break
    G.k('',25); G.shot('max1')
    print(G.battle()); 
print(G.mash(6000,'A')); print(G.pos()); G.shot('max2')
G.save('D0')
mart('post')
G.save('D1')
