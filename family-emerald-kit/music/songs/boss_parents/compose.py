"""Quoc and Shana together (2.0, the double battle before Victory Road). The two themes are explained in parents_lib.py.
Story: they start side by side but not together, and make up while they fight. So: they quarrel, each in his or her own key and own
tempo, cutting in sooner and sooner until both talk at once and it stops dead. Then each one backs the other's tune. A quiet
apology, where the tunes turn out to fit. Three against four: her threes and his fours grind past each other and lock on the downbeat.
Peak: both tunes at once, then in C major at half speed, and the second time round they swap tunes. Ends in friendly teasing."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]
from parents_lib import *
S = Song(4, dict(drums=(0,118,0,2), violins=(41,110,12,1), trumpet=(56,108,-8,1), solo=(40,112,-4,1), bass=(38,90,0,1), celli=(42,100,-14,1), piano=(1,108,8,2), lead=(39,92,4,1), guitar=(30,82,0,1), hats=(127,84,-12,1)))   # most important first
def bass(t, chs, step, k, style="drive"):
    for i, n in enumerate(chs):
        c = C(n); lo = c.bass(28); x = t + i*step
        for h in range(int(step/2)):
            for o, d, q in ((0,.45,0),(.5,.2,0),(.75,.2,0),(1,.45,12 if style == "drive" else 0),(1.5,.45,0)): S.add("bass", x+2*h+o, d, lo+q, (114 if o == 0 else 94)*k)
        if k > .95:
            for h in range(int(step/2)): S.add("guitar", x+2*h, 1.4, c.bass(40), 102*k);
def boots(t, chs, step, k):                                           # his hammered piano
    for i, n in enumerate(chs):
        u = C(n).up(58, 2)
        for h in range(int(step/2)):
            for o, d, v in ((0,.5,1),(.5,.25,.8),(.75,.25,.85),(1,.5,.95),(1.5,.5,.85)):
                for p in u: S.add("piano", t+i*step+2*h+o, d*.8, p, 106*k*v)
def water(tr, t, chs, step, v, lo=67, o=0):                           # her running sixteenths
    for i, n in enumerate(chs):
        u = C(n).up(lo, 4)
        for h in range(int(step/2)):
            for j, q in enumerate((3,2,1,2,0,1,2,1)): S.add(tr, t+i*step+2*h+j*.25, .23, u[q], v if j % 4 == 0 else v*.74)
def drums(t, n, k=1, style="march", hat=.5, fill=()):
    P = dict(march="k 0 .75 1.5 2 2.75|s 1 3", run="k 0 .5 1.5 2 2.5|s 1 3", wide="k 0 .5 2.5|s 2|T 3.5", big="k 0 .75 2 2.75|s 1 3|x 1 3")
    for i in range(n):
        S.hits(t+4*i, P[style] + ("|t 3.25 3.5|T 3.75" if i in fill else ""), k); S.hats(t+4*i, hat, int(4/hat), 98*k, 54*k, int(1/hat))
# ---- the quarrel: his 138 in C minor, her 112 in G minor
GM = ["Gm","Cm","F","Bb","Eb","Adim","D7","Gm"]
def his(name, a, n, k):
    t = S.sec(name, n, 138); m_ = mel(A, a, n)
    S.line("trumpet", t, m_, 120*k); S.line("celli", t, m_, 110*k, -1)
    ch = [c for b in ACH[a:a+n] for c in b]; bass(t, ch, 2, k, "stomp"); boots(t, ch, 2, k); drums(t, n, k); S.hits(t, "c 0|x 0")
def hers(name, b, n, k, g):
    t = S.sec(name, n, 112); ns = src(1, b, n)
    S.notes("violins", t, ns, 120*k); S.notes("solo", t, [(x, d, p - 12) for x, d, p in ns], 104*k); water("piano", t, GM[g:g+2*n], 2, 88*k, 62)
    S.notes("celli", t, src(4, b if b < 17 else 17+g//2, n), 104*k); bass(t, GM[g:g+2*n], 2, .92*k); drums(t, n, k, "run"); S.hits(t, "c 0", .8)
his("quoc4", 0, 4, .92); hers("shana4", 1, 4, .92, 0)
his("quoc2", 12, 2, .97); hers("shana2", 27, 2, .97, 4)
his("quoc1", 13, 1, 1.03); hers("shana1", 28, 1, 1.03, 6)
t = S.sec("both", 2, 126)                                             # talking over each other, still in two keys
S.line("trumpet", t, mel(A, 0, 2), 124); S.line("celli", t, mel(A, 0, 2), 112, -1); S.notes("violins", t, src(1, 1, 2), 122); S.notes("solo", t, src(1, 1, 2, -12), 110)
boots(t, ["Cm"]*4, 2, 1); bass(t, ["Cm","Gm","Cm","Gm"], 2, 1, "stomp"); drums(t, 2, 1.03, hat=.25); S.hits(t, "c 0|x 0")
t = S.sec("silence", 1)
S.hits(t, "c 0|b 0|x 0"); S.add("bass", t, .9, m("G1"), 118); S.add("solo", t+2, 1.9, m("G4"), 66)
# ---- back to back: each one backs the other
t = S.sec("cover him", 8, 126)
S.line("trumpet", t, mel(A, 0, 8), 118); S.line("celli", t, mel(A, 0, 8), 108, -1); ch = [c for b in ACH[:8] for c in b]
water("violins", t, ch, 2, 116, 67); bass(t, ch, 2, 1, "stomp"); drums(t, 8, .97, "march", .5, (3, 7)); boots(t, ch[:8], 2, .76); boots(t+16, ch[8:], 2, .92); S.hits(t, "c 0"); S.hits(t+16, "c 0", .8)
t = S.sec("cover her", 8)
for r in (0, 1):
    q = t + 16*r; ns = SHANA if r == 0 else src(1, 25, 4, -7)
    S.notes("violins", q, ns, 118 + 4*r); S.notes("lead", q, [(x, d, p - 12) for x, d, p in ns] if r == 0 else ns, 92); S.notes("celli", q, src(4, 5+4*r, 4, 5), 104)
    bass(q, MIN, 2, 1); boots(q, MIN, 2, .84); drums(q, 4, 1, "run", .5, (3,)); S.hits(q, "c 0", .9)
# ---- the apology
t = S.sec("apology", 12, 88)
for r in range(3):
    q = t + 16*r
    for i, n in enumerate(MIN):
        c = C(n); u = c.up(55, 3)
        for j, p in enumerate(u if r else u[:2]): S.add("piano", q+2*i+j*(.5 if r else 0), 1.9 - j*(.5 if r else 0), p, 68 + 4*r)
        if r: S.add("bass", q+2*i, 1.8, c.bass(28)+12, 60 + 8*r)
S.notes("solo", t, [(x, d, p - 12) for x, d, p in SHANA], 98); S.notes("celli", t+16, slow(QUOC, .5), 116)
S.notes("solo", t+32, SHANA, lambda x: 96 + x*.8); S.notes("celli", t+32, slow(QUOC, .5), lambda x: 108 + x*.8)
S.hits(t+44, "r 0", .7)
# ---- three against four
t = S.sec("lock", 6, 126)
for i in range(4):                                                    # her: every three beats; him: every four
    p = (67, 68, 71, 72)[i]; v = 96 + 5*i
    for x, d, s_ in ((0,.75,0),(.75,.25,1 if p % 12 in (7,11) else 2),(1,1,0),(2,1,-2 if p % 12 not in (0,8) else -1)): S.add("violins", t+3*i+x, d*.95, p+s_, v)
    S.hits(t+3*i, "s 0|t 1", v/118)
for i in range(3):
    for x, d in ((0,1),(1,1),(2,1),(3,1)): 
        p = m("G4") if x < 3 else (m("Ab4"), m("Ab4"), m("B4"))[i]; S.add("trumpet", t+4*i+x, d*.9, p, 98 + 6*i); S.add("celli", t+4*i+x, d*.9, p-12, 96 + 6*i)
    S.hits(t+4*i, "k 0 2|x 0", .9)
for i in range(8):                                                    # twice as close
    p = (74, 75, 74, 77, 77, 79, 80, 83)[i]
    S.add("violins", t+12+1.5*i, 1, p, 108 + 2*i); S.add("violins", t+13+1.5*i, .45, p - (2 if p not in (75, 80, 83) else 1), 96 + 2*i); S.hits(t+12+1.5*i, "s 0", .94 + .02*i)
for i in range(6):
    p = m(("G4","G4","Ab4","G4","B4","D5")[i]); S.add("trumpet", t+12+2*i, 1.6, p, 108 + 3*i); S.add("celli", t+12+2*i, 1.6, p-12, 104 + 3*i); S.hits(t+12+2*i, "k 0 .5|x 0")
    for o in (0, 1):
        for q in C("G7").up(59, 2): S.add("piano", t+12+2*i+o, .8, q, 96 + 3*i)
for i in range(24): S.add("bass", t+i, .45, m("G1"), 88 + i); S.add("bass", t+i+.5, .4, m("G1"), 78 + i)
S.hats(t, .25, 96, 90, 46, 4); S.hits(t+20, "r 0")
# ---- together, C minor
t = S.sec("together", 8, 126)
for r in (0, 1):
    q = t + 16*r; qn = slow(QUOC, .5)
    S.notes("violins", q, SHANA, 118 + 4*r); S.notes("trumpet", q, qn, 122); S.notes("lead", q, qn, 104); S.notes("celli", q, qn, 112, -1)
    if r: S.notes("solo", q, src(1, 25, 4, -7), 98)
    bass(q, MIN, 2, 1.02); boots(q, MIN, 2, .92); drums(q, 4, 1.03, "big", .25, (3,)); S.hits(q, "c 0")
# ---- the family: C major, both tunes at half speed; then they swap
t = S.sec("family", 8, 126)
hs, qs = slow(maj(SHANA)), maj(QUOC)
hs = [(x, d, p - 1 if x == 2 else p) for x, d, p in hs]                # her F would rub against his E at this speed
S.notes("violins", t, hs, 124); S.notes("trumpet", t, qs, 126); S.notes("lead", t, qs, 110); S.notes("celli", t, qs, 118, -1)
water("solo", t+16, MAJ[4:], 4, 84, 72)
bass(t, MAJ, 4, 1.02, "stomp"); drums(t, 8, 1.04, "wide", .5, (3, 7)); S.hits(t, "c 0|b 0"); S.hits(t+16, "c 0")
for i, n in enumerate(MAJ):
    for x in (0, 2): 
        for p in C(n).up(60, 2): S.add("piano", t+4*i+x, 1.9, p, 106)
t = S.sec("swap", 8)
S.notes("violins", t, qs, 126, 1); S.notes("lead", t, qs, 112, 1); S.notes("celli", t, qs, 116); S.notes("trumpet", t, [(x, d, p - 12) for x, d, p in hs], 126)
bass(t, MAJ, 4, 1.05); boots(t, MAJ, 4, 1.0); drums(t, 8, 1.06, "big", .25, (3, 7)); S.hits(t, "c 0|b 0"); S.hits(t+16, "c 0")
# ---- teasing: she starts, he finishes; one shared note, and here we go again
t = S.sec("teasing", 5, 112)
S.notes("solo", t, maj(src(1, 1, 1, -7)), 104); S.line("celli", t+4, "C4 1|C4 1|C4 1|D4 1", 108); S.notes("solo", t+8, src(1, 2, 1, -7), 98); S.line("celli", t+12, "C4 1|C4 1|Ab3 1|G3 1", 104)
for i, n in enumerate(["C","F","Cm","Cm","Bb","Eb","Fm","G7"]):
    for p in C(n).up(55, 2): S.add("piano", t+2*i, 1.8, p, 78)
    S.add("bass", t+2*i, 1.6, C(n).bass(28)+12, 74)
S.hits(t, "c 0|b 0", .7); S.hits(t+8, "k 0 2", .5); S.hits(t+12, "k 0 1 2 3", .6)
for j, x in enumerate("G2 B2 D3 F3 G3 B3 D4 F4 G4 B4 D5 F5 G5 F5 D5 B4".split()): S.add("piano", t+16+j*.25, .4, m(x), 86 + 2*j)
S.add("bass", t+16, 3.6, m("G1"), 96); S.add("celli", t+16, 3.8, m("G3"), 96); S.hits(t+16, "r 0|T 3 3.25|t 3.5 3.75")
S.save(H, "boss_parents", "Quoc and Shana: Rachmaninoff and Handel together", 126, group="custom_brothers")
