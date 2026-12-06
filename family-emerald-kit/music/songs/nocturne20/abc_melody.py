"""Parse the simple one-voice ABC lead sheet (L:1/16) into [(start16, len16, midi)] per bar."""
import re
SEMI = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def parse(path):
    body = [l for l in open(path) if not l.startswith('%') and not re.match(r'^[A-Z]:', l)]
    text = ' '.join(body)
    text = re.sub(r'"[^"]*"', '', text)
    bars = [b for b in text.split('|') if b.strip()]
    out = []; t = 0
    for bi, bar in enumerate(bars):
        acc = {}
        for m in re.finditer(r"(\^\^|\^|__|_|=)?([A-Ga-gz])([',]*)(\d*)", bar):
            a, L, o, d = m.groups(); d = int(d) if d else 1
            if L == 'z': t += d; continue
            octv = 4 if L.isupper() else 5
            octv += o.count("'") - o.count(",")
            key = (L.upper(), octv)
            if a: acc[key] = {'^':1,'^^':2,'_':-1,'__':-2,'=':0}[a]
            n = 12*(octv+1) + SEMI[L.upper()] + acc.get(key, 0)
            out.append((t, d, n, bi)); t += d
    return out, len(bars)
if __name__ == '__main__':
    import sys
    NAMES = 'C C# D D# E F F# G G# A A# B'.split()
    notes, nb = parse(sys.argv[1])
    for b in range(nb):
        print(b+1, ' '.join(f"{NAMES[n%12]}{n//12-1}:{d}" for s, d, n, bi in notes if bi == b))
