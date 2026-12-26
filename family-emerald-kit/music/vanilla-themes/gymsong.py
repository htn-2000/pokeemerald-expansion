"""One gym song, eight colors (Heston, 2026-12-26: "start from the gym song itself for everything, then weave in some of the key instruments. Don't make it sound totally like the gym leader's theme").
The song is "Before the Leader" (gym.py): same tune, same F sharp minor, same chords that never land. Reworked harder: guitars, driving bass, bigger drums.
gym_map = what plays while you walk the gym (134). gym_fight = the gym's trainers (164): opens straight into the call, and the tune is played like a battle song.
Each leader adds one or two instruments that (1) run a pattern under the first round, (2) take the solo in the middle, (3) answer the horns, (4) join the tune in the last round. No leader's tune, scale or groove is quoted."""
from vlib import *
A="Bm D E C#7 Bm D G#dim C#7"; C="D E D E Bm C#sus C#7 C#7"; SO="Bm C#7 D C#7"
h="F#5 .5|F#5 .5|F#5 .5|B5 1|A5 .5|F#5 1|A5 .5|A5 .5|A5 .5|F#5 1|E5 .5|D5 1|G#5 .5|G#5 .5|G#5 .5|B5 1|A5 .5|G#5 1|F5 3|R 1|"
h+="F#5 .5|F#5 .5|F#5 .5|B5 1|C#6 .5|D6 1|A5 .5|A5 .5|A5 .5|D6 1|C#6 .5|A5 1|B5 1.5|G#5 .5|D5 1|G#5 1|F5 1.5|G#5 .5|C#6 2"
cm="F#4 3|A4 1|G#4 3|B4 1|A4 3|D5 1|B4 2|E5 2|D5 3|B4 1|C#5 4|C#5 2|B4 2|G#4 4"
an="R 4|R 2|G#5 .5|G#5 .5|B5 1|R 4|R 2|G#5 .5|B5 .5|E6 1|R 4|R 2|F#5 .5|F#5 .5|G#5 1|F5 .5|F5 .5|F5 .5|G#5 2.5|F5 .5|F5 .5|F5 .5|C#6 2.5"
# name, gym title, fight title, color 1 (program, volume, pan), its pattern (steps of a half beat, chord tones) and lowest note, octave for the tune, solo; color 2 (program, volume, pan)
L={
1:("salman",(104,116,-14),(0,None,2,1,None,2,3,2),50,-1,"F#4 .5|D4 .5|F#4 .5|B4 1|A4 .5|G#4 .5|F#4 .5|F4 .5|G#4 .5|B4 .5|C#5 .5|D5 .5|C#5 .5|B4 .5|G#4 .5|A4 .5|A4 .25|B4 .25|A4 .5|F#4 .5|D5 1|C#5 .5|B4 .5|C#5 .5|B4 .25|C#5 .25|B4 .5|G#4 .5|F4 .5|G#4 .5|C#5 1",(112,127,-20)),
2:("brian",(40,78,-14),(0,0,None,0,2,None,0,2),54,-1,"B3 .5|B3 .25|B3 .25|D4 .5|F#4 .5|B4 2|C#5 .5|C#5 .25|C#5 .25|B4 .5|G#4 .5|F4 2|D4 .5|D4 .25|D4 .25|F#4 .5|A4 .5|D5 2|C#5 .5|C#5 .25|C#5 .25|B4 .5|C#5 .5|F5 1|G#5 1",(116,124,0)),
3:("gandhar",(29,54,-14),(0,None,0,2,None,1,None,2),45,-1,"F#4 .25|A4 .25|B4 .5|D5 .5|B4 .25|A4 .25|F#5 1|D5 1|F5 .25|G#5 .25|F5 .25|C#5 .25|F5 .25|G#5 .25|F5 .25|C#5 .25|B4 .5|G#4 .5|C#5 1|A5 .5|F#5 .5|D5 .5|A5 .5|F#5 .25|E5 .25|D5 .5|A4 1|G#4 .25|B4 .25|C#5 .25|F5 .25|G#5 .5|B5 .5|C#6 2",(112,108,-20)),
4:("natalyn",(39,80,-14),(None,0,None,2,None,1,2,None),62,0,"B4 .75|D5 .75|F#5 .5|B5 2|C#5 .75|F5 .75|G#5 .5|C#6 2|D5 .75|F#5 .75|A5 .5|D6 2|C#6 .75|B5 .75|G#5 .5|F5 1|C#6 1",(54,64,14)),
5:("max",(1,112,-14),(0,2,1,3,2,4,1,3),50,0,"F#5 1.5|D5 .5|B4 1|D5 1|F5 1.5|C#5 .5|G#4 2|A5 1.5|F#5 .5|D5 1|F#5 1|G#5 1|B5 1|C#6 2",(47,124,0)),
6:("raiie",(73,56,-14),(2,None,3,None,4,3,None,2),66,0,"B4 .5|D5 .5|F#5 .5|B5 1.5|A5 .5|F#5 .5|G#5 1.5|F5 .5|C#5 2|D5 .5|F#5 .5|A5 .5|D6 1.5|C#6 .5|A5 .5|B5 1|G#5 1|C#6 2",(46,80,20)),
7:("myko_tiff",(107,122,-14),(0,1,2,None,3,2,1,None),62,0,"B4 .5|D5 .5|F#5 .5|D5 .5|R 2|C#5 .5|F5 .5|G#5 .5|F5 .5|R 2|D5 .5|F#5 .5|A5 .5|F#5 .5|R 2|C#5 .25|F5 .25|G#5 .25|B5 .25|C#6 1|R 2",(40,58,14)),
8:("meggie",(12,96,-14),(0,None,2,4,None,0,2,None),63,0,None,(52,74,14))}
V7="R 2|F#5 1.5|D5 .5|R 2|G#5 1.5|F5 .5|R 2|A5 1.5|F#5 .5|R 2|C#6 2"
def perc(S,n,t,s,i,c,fight):
    """the second color"""
    hot=s in("H","H2","C2") or fight; k=1 if hot else .85
    if n==1: [S.add("c2",t+o,.25,q,int(v*k)) for o,q,v in((0,60,112),(.75,62,92),(1.25,64,56),(1.5,62,100),(2,60,108),(2.75,62,92),(3.25,64,60),(3.5,62,104))]
    if n==2: S.hit("c2",t,56,[(0,122),(.75,int(90*k)),(1.5,int(104*k)),(2,116),(3,int(96*k)),(3.5,int(108*k))]+([(3.75,112)] if i%4==3 else []),.4)
    if n==3: [S.add("c2",t+o,.25,q,int(v*k)) for o,q,v in((0,56,92),(.5,63,84),(1,56,84),(1.25,61,64),(1.5,61,96),(2,56,92),(2.5,63,88),(2.75,61,64),(3,56,84),(3.5,61,104))]
    if n==4 and s!="C": [S.add("c2",t+o,d,c.tone(x,62),int(98*k)) for o,d,x in(((.5,.25,2),(1.25,.25,1),(2,.5,2),(3.25,.25,3)) if i%2==0 else ((.5,.5,3),(1.5,.25,2),(2.25,.25,1),(3,.75,2)))]
    if n==5: S.hit("c2",t,c.bass(41),[(0,116),(.5,int(88*k)),(2,int(106*k)),(2.5,int(84*k))]+([(3.5,96)] if fight else []),.4)
    if n==6: S.arp("c2",t,c,54,(0,1,2,3,4,3,2,1),.5,int(88*k),12,.6)
    if n==7 and s in("C","C2"): S.add("c2",t,3.8,c.tone(2,67),96)
    if n==8: S.add("c2",t,3.9,c.tone(1,60),int(96*k)) if s in("C","C2","H2") else [S.add("c2",t+o,.25,c.tone(x,60),int(96*k)) for o,x in((.5,1),(1.25,2),(2.5,1),(3.25,3))]
def color(S,n,s,v,octv=None):
    """color 1 plays the tune"""
    S.put("c1",s,v+(8 if n==7 else 0),h,L[n][4] if octv is None else octv)
def solo(S,n,v):
    if L[n][5]: S.put("c1","S",v,L[n][5])
    else: [S.add("c1",t+j*.25,.25,c.tone((0,2,4,3,1)[(i*16+j)%5],66),v if (i*16+j)%5 in(0,3) else v-26) for t,s,i,c in S.each("S") for j in range(16) if (i*16+j)%5!=2]
    if n==7: S.put("c2","S",v,V7); 
def build(n,fight):
    nm,(p1,v1,x1),pat,lo,oc,_,(p2,v2,x2)=L[n]
    parts=dict(mute=(59,84,12,1),tpt=(56,66,-8,1),horn=(60,58,-16,1),c1=(p1,v1,x1,1),c2=(p2,v2,x2,1),gt=(30,64,20,1),chip=(80,42,24,1),bass=(33,110,0,1),kit=(0,112,0,2),hats=(127,56,8,1))
    if not fight:
        S=Song([("in","C#sus C#sus"),("A","Bm Bm D D E E C#sus C#7"),("H",A),("S",SO),("H2",A),("C",C)],parts)
        S.put("mute","H",112,h); S.put("mute","H2",114,h); S.harm("mute","tpt","H2",84); color(S,n,"H2",106); solo(S,n,108); S.put("horn","C",114,cm); S.put("c1","C",108,an,oc)
    else:
        S=Song([("in","C#7 C#7"),("H",A),("C",C),("S",SO),("H2",A),("C2",C)],parts)
        S.put("mute","in",118,"F#5 .5|F#5 .5|F#5 .5|C#6 1.5|R 1|F5 .5|F5 .5|F5 .5|C#6 1.5|R 1"); S.harm("mute","tpt","in",108)
        S.put("tpt","H",116,h); S.put("mute","H",96,h); S.put("horn","C",116,cm); S.put("c1","C",110,an,oc); solo(S,n,116)
        S.put("mute","H2",116,h); S.harm("mute","tpt","H2",84); color(S,n,"H2",114); S.put("horn","H2",100,"D4 4|F#4 4|G#4 4|F4 4|F#4 4|A4 4|B4 4|G#4 4")
        S.put("tpt","C2",118,cm,1); S.put("horn","C2",112,cm); S.put("c1","C2",116,an,oc)
    for t,s,i,c in S.each():
        b=c.bass(33); g=40+(c.b-4)%12; last=i==S.n[s]-1
        if s=="in":
            if fight: S.hit("bass",t,b,[(0,118),(.5,114),(1,114),(1.5,120)],.45); S.add("gt",t+1.5,2,g,112); S.hit("gt",t,g,[(0,108),(.5,108),(1,108)],.35); S.drum("kit",t,"57:0*108|36:0*116 .5*112 1*112 1.5*118|38:3*100 3.25*96 3.5*108 3.75*114"); n in(1,2,3,5) and perc(S,n,t,s,i,c,1)
            else: S.line("bass",t,((0,.4,b),(.5,.2,b),(1.5,.4,b),(2,.4,b),(2.5,.2,b),(3.5,.4,b+12 if b<43 else b)),106); S.drum("kit",t,"36:0*108 .5*76 2*100 2.5*72"); n in(1,2,3,5) and perc(S,n,t,s,i,c,0)
            continue
        if s=="S":                                                                   # the leader's instrument alone with the drums
            S.add("bass",t,.6,b,104); S.add("bass",t+2,.6,b,96); S.drum("kit",t,"64:0*66 1*52 2*66 3*52|36:0*100"+(" 2*92" if fight else "")+("|38:2*84 2.5*92 3*102 3.25*102 3.5*110 3.75*116" if last else "|39:3*76")); n!=7 and perc(S,n,t,s,i,c,fight)
            if fight: S.add("gt",t,1.6,g,92)
            continue
        if s in("A",) or fight and s=="H": S.arp("c1",t,c,lo,pat,.5,84+(16 if n in(3,6) else 0)+(3*i if s=="A" else 6),10,.45)
        elif s=="H": i%4==3 and S.arp("c1",t+2,c,lo+(12 if lo<56 else 0),(0,1,2,3),.5,96,8,.45) 
        if s=="A": 
            S.line("bass",t,((0,.4,b),(.5,.2,b),(1.5,.4,b),(2,.4,b),(2.5,.2,b),(3.5,.4,b+12 if b<43 else b)),108); S.drum("kit",t,"36:0*108 .5*76 2*100 2.5*72|39:3*74"+(" 1*70" if i>3 else "")+("|38:3*84 3.5*96 3.75*104" if last else "")); i>3 and S.hat(t,8,.5,56,36); i>3 and S.add("gt",t,.4,g,84); perc(S,n,t,s,i,c,0); continue
        if fight:
            [S.add("bass",t+j*.5,.42,b+(12 if j in(3,7) else 0),114-(0 if j%2==0 else 10)) for j in range(8)]
            S.line("gt",t,((0,.3,g),(.5,.3,g),(1.5,.45,g),(2.5,.3,g),(3,.3,g)) if s=="H" else ((0,1.4,g),(1.5,.9,g),(2.5,1.4,g)),108)
            S.drum("kit",t,("36:0*118 1.5*96 2.5*106|38:1*110 3*114" if s!="C2" else "36:0*118 1*104 2*114 3*104|38:1*112 3*116")+("|38:3.25*88 3.5*100 3.75*110" if last else "")+("|57:0*106" if i in(0,4) else "")); S.hat(t,16,.25,86,44)
        else:
            S.line("bass",t,((0,.4,b),(.5,.3,b),(1.5,.4,b),(2,.4,b),(2.5,.3,b),(3.5,.4,b+12 if b<43 else b)),112)
            S.line("gt",t,((0,.35,g),(.5,.25,g),(1.5,.4,g),(2.5,.35,g)) if s!="C" else ((0,1.4,g),(1.5,2.2,g)),94 if s=="H" else 102)
            S.drum("kit",t,"36:0*114 1.5*84 2.5*98|38:1*98 3*104"+("|38:3.5*88 3.75*98" if i%4==3 else "")+("|57:0*88" if i==0 else "")); S.hat(t,8,.5,72,48)
        S.arp("chip",t,c,66,(0,1,2,1)*2 if not fight else (0,1,2,3,2,1,2,3)*2,.5 if not fight else .25,70 if not fight else 78,10,.3 if not fight else .2)
        perc(S,n,t,s,i,c,fight)
    T=dict(salman="Oud",brian="War Drum",gandhar="Engine",natalyn="Neon",max="Piano",raiie="Kite",myko_tiff="Zither",meggie="Glass")[nm]
    if fight: S.finish(f"gymfight{n}_{nm}",f"No Easy Rounds ({T})",164,2,vg="custom_gym")
    else: S.finish(f"gym{n}_{nm}",f"Before the Leader ({T})",134,2,vg="custom_gym")
if __name__=="__main__":
    for n in map(int,sys.argv[1:] or "12345678"): build(n,0); build(n,1)
