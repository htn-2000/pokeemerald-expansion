"""Trick House: "You Didn't See Me" (A minor, 126). Hook: four sneaking steps, a stop, and a squeak.
Emotion: a grown-up playing hide and seek with you. Shape: tiptoe; he pops up somewhere wrong (E flat); a proud little waltz-off where he thinks he has won; caught; tiptoe again."""
from vlib import *
A="Am Am Dm E7 Am Am F7 E7"
S=Song([("A",A),("A2",A),("B","Eb Bb7 Eb Eb Ab Eb/G F7 E7"),("A3","Am Am Dm E7 Dm Am E7 Am")],
 dict(bsn=(71,66,-14,1),fl=(73,48,16,1),xyl=(13,90,22,1),pz=(45,108,-22,1),pz2=(45,88,20,2),bass=(35,118,0,1),kit=(0,72,0,1)))
a="A3 .5|R .5|C4 .5|R .5|E4 .5|R .5|D#4 .5|R .5|E4 .5|C4 .5|A3 .5|R 2.5|D4 .5|R .5|F4 .5|R .5|A4 .5|R .5|G#4 .5|R .5|B4 .5|G#4 .5|E4 .5|R 2.5|A3 .5|R .5|C4 .5|R .5|E4 .5|R .5|A4 .5|R .5|G4 .5|E4 .5|C4 .5|R 2.5|F4 .5|R .5|A4 .5|R .5|Eb5 .5|R .5|C5 .5|R .5|B4 1|G#4 .5|E4 .5|R 2"
S.put("bsn","A",110,a); S.put("bsn","A2",108,a); S.put("bsn","A3",112,a[:a.index("|A3 .5|R .5|C4 .5|R .5|E4 .5|R .5|A4")]+"|F4 .5|R .5|D4 .5|R .5|A4 .5|R .5|F4 .5|R .5|E4 .5|C4 .5|A3 .5|R 2.5|G#4 .5|R .5|B4 .5|R .5|E4 1|R 1|A4 .5|R .5|A3 .5|R 2.5")
sq="R 4|R 2|E6 .5|D#6 .5|E6 .5|R .5|R 4|R 2|G#5 .5|B5 .5|E6 .5|R .5|R 4|R 2|A5 .5|C6 .5|E6 .5|R .5|R 4|R 2|D6 .5|B5 .5|G#5 .5|R .5"
S.put("xyl","A2",96,sq); S.put("fl","A3",100,sq[:sq.index("|R 4|R 2|A5")]+"|R 4|R 2|C6 .5|B5 .5|A5 .5|R .5|R 4|R 2|A5 .5|R .5|A6 .5|R .5")
S.put("fl","B",108,"G5 1|Bb5 .5|G5 .5|Eb5 1|G5 1|F5 1|Ab5 .5|F5 .5|D5 1|F5 1|Eb5 1|G5 .5|Bb5 .5|Eb6 1|D6 .5|C6 .5|Bb5 2|R 2|C6 1|Eb6 .5|C6 .5|Ab5 1|C6 1|Bb5 1|G5 .5|Eb5 .5|Bb5 1|G5 1|A5 .5|R .5|C6 .5|R .5|Eb6 1|R 1|E6 .5|R 3.5")
for t,s,i,c in S.each():
    b=c.bass(33); stop=s=="B" and i==7
    if stop: S.drum("kit",t,"57:0*70|64:2*84 3*96"); continue
    if s=="B": S.oom(t,c,80,34,55,"pz2")
    else:
        for o,k in((0,0),(2,2)): S.add("bass",t+o,.4,b if k==0 else (c.tone(2,b) ),98)
        if s!="A" or i>3: [S.add("pz2",t+o,.3,c.tone(k,57),70) for o in(1.5,3) for k in(1,2)]
        S.add("pz",t+1,.3,c.tone(1,48),72); S.add("pz",t+3,.3,c.tone(0,48),66)
    S.drum("kit",t,"36:0*70 2*60|40:1*46 3*46" if s=="B" else "64:1*60 3*66"+("|36:0*70" if s!="A" else ""))
S.finish("trick_house","You Didn't See Me",126)
