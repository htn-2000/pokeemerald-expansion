import g
G=g.G(quiet=True)
G.k('',600)
for i in range(120):
    G.k('A',60,10)
    if G.control(): break
    if i%8==7 and i<40: G.k('START',4); G.k('',10)
assert G.control()
G.script('Test_Setup'); G.k('',60); G.settle(600,'B')
sb2=G.r32(g.sym('gSaveBlock2Ptr')); G.w(sb2+0x14,[2,0x06])
G.nosee(); G.save('base'); print('base ok',G.pos())
