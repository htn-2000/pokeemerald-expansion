import sys,struct
d=bytearray(open('/home/user/game/pokeemerald.gba','rb').read())
for k,v in (((0xBEEF,0x1234,0xCAFE),int(sys.argv[1])),((0xBEE5,0x4321,0xFACE),int(sys.argv[2]))):
    i=d.find(struct.pack('<3H',*k)); assert i>0; d[i+6:i+8]=struct.pack('<H',v)
open(sys.argv[3],'wb').write(d)
