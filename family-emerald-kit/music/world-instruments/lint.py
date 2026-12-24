import sys,importlib.util,os
lead={"ariz2":["low","high"],"cavern2":["lead","harm","bell"],"salman3":["oud","strings","ney"],"brian2":["fid","voice"],"gandhar2":["gtr","synth","brass"],"gsandy2":["gtrlead","fid","harm","whis"],"salman":["oud","strings","ney","lead"],"brian":["fid","voice"],"gandhar":["gtr","brass","synth"],"gsandy":["gtrlead","fid","harm","whis"],"natalyn":["lead","pluck","vox"],"max":["mel","mel2"],"raiie":["mel","mel2","mel3"],"mykotiff":["zither","fid","mel"],"meggie":["lead","flute","pno"],"magma":["pno","lead"],"aqua":["horn","lead","org"]}
for s in sys.argv[1:]:
    sp=importlib.util.spec_from_file_location(s,f'/home/user/work/{s}/compose.py'); M=importlib.util.module_from_spec(sp); sp.loader.exec_module(M); S=M.S
    for tr in lead[s]:
        for a,b,p,v in sorted(S.tr.get(tr,[])):
            sec,i,c=S.bars[int(a//S.B)]; 
            if b-a>=1 and p%12 not in c.pcs:
                d=min((p-q)%12 for q in c.pcs); d2=min((q-p)%12 for q in c.pcs)
                print(s,tr,sec,'bar',i+1,'beat',a%S.B+1,'len',b-a,'note','C C# D Eb E F F# G G# A Bb B'.split()[p%12],'over',c.name,'CLASH' if (b-a>=1.5 and d==1) else '')
