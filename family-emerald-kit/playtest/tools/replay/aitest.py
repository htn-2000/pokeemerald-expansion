import g,collections,sys
N=int(sys.argv[1]); res=collections.Counter()
ids={}
for i in range(N):
    G=g.G('base.ss',quiet=True)
    G.nosee(True); G.warp('MAP_ROUTE118',7,9) if False else None
    G.k('',1+7*i)
    G.hook(7)
    f=G.goto_adj('MAP_ROUTE118',7,7,'DRLU'); G.k('',3*i)
    r=G.talk(f,key='A')
    for _ in range(200):
        if any('What will' in t for t in G.log[-2:]): break
        G.k('A',2); G.k('',8)
    G.k('',20); G.k('A',3); G.k('',25); G.k('A',3); G.k('',40)
    mv=G.r16(g.sym('gChosenMoveByBattler')+2)
    res[ids.get(mv,mv)]+=1
    G.p.kill()
print(r, res, G.log[-4:])
