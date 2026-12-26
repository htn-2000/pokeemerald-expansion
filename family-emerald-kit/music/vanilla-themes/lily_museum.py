"""Lilycove Museum: "The Quiet Room" (D major, 66), piano almost alone. Hook: a phrase that leans on the note above and lets it go.
Emotion: quiet company; standing next to something somebody made. Real space between phrases. A cello sits down beside the piano for the second half and leaves again."""
from vlib import *
S=Song([("in","Dmaj7 Gmaj7"),("A","D A/C# Bm F#m G D/F# Em A"),("B","Bm F#m G D Em Bm G A"),("A2","D A/C# Bm F#m G D/F# A D"),("out","Gmaj7")],
 dict(pno=(1,118,8,2),lh=(1,96,-10,4),cello=(42,78,-16,1),pad=(48,44,0,1)))
a="F#5 1.5|E5 .5|A4 2|E5 1.5|D5 .5|A4 2|D5 1|F#5 1|B5 1.5|A5 .5|A5 3|R 1|"
S.put("pno","A",104,a+"B5 1.5|A5 .5|D5 2|A5 1.5|G5 .5|F#5 1|D5 1|E5 1|G5 1|B4 1|D5 1|C#5 3|R 1")
S.put("pno","B",110,"D5 1|F#5 1|B5 2|A5 1|C#6 1|A5 1|F#5 1|G5 1.5|A5 .5|B5 1|D6 1|A5 3|R 1|B5 1.5|G5 .5|E5 2|D6 1.5|B5 .5|F#5 2|G5 1|B5 1|D6 1|E6 1|C#6 3|R 1")
S.put("cello","B",92,"B3 4|A3 4|G3 2|B3 2|F#3 3|R 1|G3 4|F#3 4|D3 2|G3 2|A3 4")
S.put("pno","A2",96,a+"B5 1.5|A5 .5|D5 2|A5 1.5|G5 .5|F#5 2|E5 1.5|F#5 .5|C#5 2|D5 3|R 1"); S.put("cello","A2",84,"R 16|G3 4|F#3 4|A3 2|G3 2|F#3 4")
for t,s,i,c in S.each():
    v={"in":72,"A":74,"B":86,"A2":70,"out":64}[s]; b=c.bass(38)
    S.arp("lh",t,c,50,(None,1,2,3,None,4,3,2) if s=="B" else (None,1,2,3,2,None,1,None),.5,v-6,0,1.9); S.add("lh",t,3.95,b,v)
    if s=="B": S.add("pad",t,3.9,c.tone(1,57),62)
    if s in("in","out"): S.add("pno",t+2,1.8,c.tone(3,66),v)
S.finish("lily_museum","The Quiet Room",66,2)
