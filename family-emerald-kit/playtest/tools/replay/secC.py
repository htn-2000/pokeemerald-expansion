import g
G=g.G('B2.ss'); G.nosee()
G.hook(7)
print('== winstrate house')
for (x,y,n) in ((4,5,'jacob'),(7,4,'sami'),(7,5,'hoa'),(4,4,'michelle')):
    f=G.goto_adj('MAP_ROUTE111_WINSTRATE_FAMILYS_HOUSE',x,y,'DLRU'); print(n,G.talk(f))
G.shot('house')
print('== meteor falls')
G.warp('MAP_METEOR_FALLS_1F_1R',14,19); G.shot('mf0'); G.step('UP'); G.k('',120); G.shot('mf1'); print(G.mash(8000,'B')); G.shot('mf2')
print('== mt chimney')
G.warp('MAP_MT_CHIMNEY',12,13); G.shot('chim0')
G.trainer('MAP_MT_CHIMNEY',12,11,'tomas','DLRU')
G.save('C1')
