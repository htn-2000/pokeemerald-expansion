"""Trainer battles: "Eyes Met" (D minor, 158). Hook: two taps on the home note, a run to the fifth and a tumble back, on trumpet and wide synth.
Shape: a duel. Challenge; trading blows a bar at a time; a stare-down with only a ticking clock; then the heroic tune in F major, held back until now, and the challenge again with everyone."""
from vlib import *
A="Dm Bb C Dm Dm Bb Gm A"
S=Song([("in","Dm A"),("A",A),("A2",A),("T","Gm C F Bb Gm Dm A A"),("S","Dm Dm Eb Eb Dm Dm Eb A"),("H","F C Dm Bb F C Bb A"),("F",A)],
 dict(lead=(56,74,8,1),saw=(39,60,-16,1),vln=(41,82,18,1),chip=(80,44,-26,1),horn=(60,80,-10,1),gtr=(30,66,24,1),bass=(33,100,0,1),pad=(48,46,0,1),kit=(0,122,0,2),hats=(127,62,8,1)))
k="D5 .5|D5 .5|F5 .5|A5 1|G5 .5|F5 .5|E5 .5|"
h=k+"F5 1.5|D5 .5|Bb4 1|D5 1|E5 .5|E5 .5|G5 .5|C6 1|Bb5 .5|A5 .5|G5 .5|A5 1.5|F5 .5|D5 2|"+k+"F5 1.5|G5 .5|Bb5 1|A5 1|G5 .5|G5 .5|Bb5 .5|D6 1|C6 .5|Bb5 .5|G5 .5|A5 1.5|G5 .5|E5 1|C#5 1"
S.put("lead","in",120,"D5 .5|D5 .5|F5 .5|A5 1.5|R 1|C#5 .5|C#5 .5|E5 .5|A5 1.5|R 1"); S.put("vln","in",116,"F5 .5|F5 .5|A5 .5|D6 1.5|R 1|E5 .5|E5 .5|G5 .5|C#6 1.5|R 1")
S.put("saw","A",112,h); S.put("chip","A",100,h,-1); S.put("lead","A2",118,h); S.harm("lead","vln","A2",108); S.put("saw","A2",104,h)
S.put("horn","A2",108,"D4 4|F4 4|G4 4|F4 4|A4 4|D4 4|Bb3 4|C#4 4".replace("A4 4","A3 4"))
S.put("lead","T",118,"G5 .5|Bb5 .5|G5 .5|D5 1.5|R 1|R 4|A5 .5|C6 .5|A5 .5|F5 1.5|R 1|R 4|G5 .5|Bb5 .5|D6 .5|Bb5 .5|R 2|R 4|E5 .5|A5 .5|E5 .5|C#5 .5|E5 .5|A5 .5|G5 .5|E5 .5|C#5 1|E5 1|A5 2")
S.put("vln","T",116,"R 4|E6 .5|C6 .5|G5 .5|E5 1.5|R 1|R 4|D6 .5|Bb5 .5|F5 .5|D5 1.5|R 1|R 2|D6 .5|Bb5 .5|G5 .5|D5 .5|A5 .5|D6 .5|A5 .5|F5 .5|D5 .5|F5 .5|A5 .5|D6 .5|C#6 4|C#5 1|E5 1|C#6 2")
S.put("horn","S",108,"R 4|A3 .5|A3 .5|D4 3|R 4|Bb3 .5|Bb3 .5|Eb4 3|R 4|A3 .5|A3 .5|D4 .5|F4 2.5|Eb4 4|E4 2|C#4 2")
H1="A5 2|C6 1.5|A5 .5|G5 2.5|E5 .5|C5 1|F5 2|A5 1.5|F5 .5|D5 3|F5 1|A5 2|C6 1.5|F6 .5|E6 2|C6 1|G5 1|D6 2|Bb5 1|F5 1|E5 1|G5 1|A5 1|C#6 1"
S.put("vln","H",122,H1); S.put("horn","H",116,H1,-2); S.put("saw","H",104,H1,-1); S.tr["horn"]=[(a,b,p+12 if p<47 else p,x) for a,b,p,x in S.tr["horn"]]
S.put("lead","F",124,h); S.harm("lead","horn","F",112,8); S.put("vln","F",120,h,1); S.tr["vln"]=[(a,b,p-12 if p>88 else p,x) for a,b,p,x in S.tr["vln"]]; S.put("saw","F",112,h); S.put("chip","F",104,h,-1)
for t,s,i,c in S.each():
    b=c.bass(31); g=40+(c.b-4)%12; last=i%8==7
    if s=="S":
        S.add("bass",t,3.6,b,92); S.drum("kit",t,"64:0*66 1*52 2*66 3*52" + ("|61:0*100" if i%2==0 else "") + ("|38:2*88 2.5*96 3*104 3.5*114" if last else "")); i>=4 and S.add("pad",t,3.95,c.tone(1,55),62+6*i); i>=4 and S.arp("chip",t,c,62,(0,1,2,1)*4,.25,60+5*(i-4),8,.2); continue
    if s=="in":
        for o,d in((0,.4),(.5,.4),(1,.4),(1.5,1.5)): S.add("bass",t+o,d,b,118); S.add("gtr",t+o,d,g,112); S.add("kit",t+o,.25,36,116)
        S.drum("kit",t,"57:0*110|38:1.5*110 3*96 3.25*96 3.5*104 3.75*112"); continue
    S.line("bass",t,[(o,.45 if o%1 else .45,b+(12 if o in(1.5,3.5) else 0)) for o in(0,.5,1,1.5,2,2.5,3,3.5)],114)
    if s in("A2","H","F"): S.line("gtr",t,((0,1.4,g),(1.5,.9,g),(2.5,1.4,g)),110)
    elif s=="A": S.line("gtr",t,((0,.3,g),(.5,.3,g),(1.5,.3,g),(2.5,.3,g),(3,.3,g)),104)
    if s!="T": S.add("pad",t,3.95,c.tone(1,55),86)
    if s in("H",): S.arp("chip",t,c,65,(0,1,2,3,2,1,2,3)*2,.25,84,10,.2)
    S.drum("kit",t,("36:0*118 1.5*96 2.5*104|38:1*110 3*114" if s!="H" else "36:0*118 1*104 2*112 3*104|38:1*112 3*114") + ("|38:3.25*84 3.5*98 3.75*110" if last else "") + ("|57:0*110" if i in(0,4) and s!="T" else "")); S.hat(t,16 if s!="T" else 8,.25 if s!="T" else .5,90,44,2)
S.finish("vs_trainer","Eyes Met",158,2)
