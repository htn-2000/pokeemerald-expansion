#!/usr/bin/env python3
"""Read the notes of a Mutopia \\parallelMusic piano score (English note names, \\relative) WITHOUT running LilyPond.
Bars are separated by '|' and cycle through the voices. Handles chords, ties, rests/skips, duration multipliers,
\\tuplet n/m {...}; skips grace notes, markup and layout commands; inside << {a} {b} >> only {a} is read."""
import re
from fractions import Fraction as F
LET = 'cdefgab'; SEMI = [0, 2, 4, 5, 7, 9, 11]
def strip(src):
    src = re.sub(r"\\scaleDurations\s*#'\((\d+)\s*\.\s*(\d+)\)\s*\{", r'\\tuplet \2/\1 {', src)
    src = re.sub(r'%\{.*?%\}', ' ', src, flags=re.S)
    src = re.sub(r'%[^\n]*', ' ', src)
    src = re.sub(r'"[^"]*"', ' ', src)
    src = re.sub(r'\\markup\s*(\\\w+\s*)*', ' ', src)
    src = re.sub(r'\\(acciaccatura|appoggiatura|grace)\s*\{[^}]*\}', ' ', src)
    src = re.sub(r'\\(acciaccatura|appoggiatura|grace)\s*\S+', ' ', src)
    src = re.sub(r'\\clef\s+\w+', ' ', src)
    src = re.sub(r'\\tempo\s+\w+', ' ', src)
    src = re.sub(r'\\(once\s*\\)?override\s+\S+\s*=?\s*#?\S*', ' ', src)
    src = re.sub(r'>\s+(\d)', r'>\1', src)
    src = re.sub(r'#\S+', ' ', src)
    src = re.sub(r'<<\s*(\{.*?\})\s*(\{.*?\})\s*>>', r'\1', src, flags=re.S)
    src = re.sub(r'<<\s*[^{}<]*?\s*\{([^}]*)\}\s*>>', r'\1', src, flags=re.S)
    src = re.sub(r"([a-g](?:isis|eses|is|es|ff|f|ss|s|x)?[',]*[\d.*/]*)\s*\\rest", r'q\1', src)
    src = re.sub(r'\\(?!tuplet)[a-zA-Z]+', ' ', src)
    src = re.sub(r'[()\[\]^_\-!?]', ' ', src)
    return src
def parse_voice(text, start, lang='english'):
    """text: one voice's music in \\relative mode starting from pitch number `start` (MIDI). Returns notes."""
    toks = re.findall(r"\\tuplet\s*\d+/\d+\s*\{|\}|<[^>]*>[\d.*/]*|q?[a-gsr](?:isis|eses|ses|is|es|ff|f|ss|s|x)?[',]*[\d.*/]*~?|~|R[\d.*/]*", text)
    prev = (start, 0, start // 12); t = F(0); dur = F(1, 4); scale = [F(1)]; out = []; tie_open = {}
    def pitch(tok, ref):
        if lang == 'english':
            m = re.match(r"([a-g])((?:ff|f|ss|s|x)?)([',]*)", tok)
            L, acc, octs = m.groups()
            alt = {'': 0, 'f': -1, 'ff': -2, 's': 1, 'ss': 2, 'x': 2}[acc]
        else:
            m = re.match(r"([a-g])((?:isis|eses|ses|is|es|s)?)([',]*)", tok)
            L, acc, octs = m.groups()
            alt = {'': 0, 'is': 1, 'isis': 2, 'es': -1, 's': -1, 'eses': -2, 'ses': -2}[acc]
        ref_oct, ref_l = ref[2], ref[1]
        li = LET.index(L)
        best = None
        for o in (ref_oct - 1, ref_oct, ref_oct + 1):
            steps = (o * 7 + li) - (ref_oct * 7 + ref_l)
            if abs(steps) <= 3: best = o; break
        o = best + octs.count("'") - octs.count(',')
        return 12 * o + SEMI[li] + alt, li, o
    def dur_of(s):
        nonlocal dur
        m = re.match(r'(\d+)?(\.*)((?:\*\d+(?:/\d+)?)*)', s)
        if m.group(1):
            d = F(1, int(m.group(1))) * 4
            add = d
            for _ in m.group(2): add /= 2; d += add
            for mult in re.findall(r'\*(\d+)(?:/(\d+))?', m.group(3)):
                d *= F(int(mult[0]), int(mult[1]) if mult[1] else 1)
            dur = d
        return dur
    i = 0
    while i < len(toks):
        tok = toks[i]; i += 1
        if tok.startswith('\\tuplet'):
            n, mm = map(int, re.findall(r'(\d+)/(\d+)', tok)[0]); scale.append(scale[-1] * F(mm, n)); continue
        if tok == '}':
            if len(scale) > 1: scale.pop()
            continue
        if tok == '~': continue
        tie = tok.endswith('~'); tok = tok.rstrip('~')
        if tok[0] == '<':
            inner, rest = tok[1:tok.index('>')], tok[tok.index('>') + 1:]
            d = dur_of(rest) * scale[-1]
            ref = prev; first = None; ps = []
            for nt in inner.split():
                if not re.match(r'[a-g]', nt): continue
                p = pitch(nt, ref); ref = p; ps.append(p[0])
                if first is None: first = p
            prev = first or prev
            for p in ps: out.append([t, t + d, p, tie])
            t += d; continue
        if tok[0] == 'q':
            m = re.match(r"q([a-g](?:isis|eses|ses|is|es|ff|f|ss|s|x)?[',]*)([\d.*/]*)", tok)
            prev = pitch(m.group(1), prev); t += dur_of(m.group(2)) * scale[-1]; continue
        m = re.match(r"([a-gsrR](?:isis|eses|ses|is|es|ff|f|ss|s|x)?[',]*)([\d.*/]*)", tok)
        head, rest = m.groups()
        if head in ('r', 's') or head[0] == 'R':
            t += dur_of(rest) * scale[-1]; continue
        p = pitch(head, prev); prev = p
        d = dur_of(rest) * scale[-1]
        out.append([t, t + d, p[0], tie]); t += d
    # merge ties
    res = []; open_ = {}
    for s, e, p, tie in out:
        if p in open_ and open_[p][1] == s:
            open_[p][1] = e
        else:
            if p in open_: res.append(open_.pop(p))
            open_[p] = [s, e, p]
        if not tie: res.append(open_.pop(p))
    res += list(open_.values())
    return [(float(s), float(e), p) for s, e, p in sorted(res)], float(t)
def parallel_blocks(src):
    """yield (voices list, {voice: chunk text})"""
    for m in re.finditer(r"\\parallelMusic\s*#'\(([^)]*)\)\s*\{", src):
        names = m.group(1).split(); i = m.end(); depth = 1
        while depth:
            depth += {'{': 1, '}': -1}.get(src[i], 0); i += 1
        body = strip(src[m.end():i - 1])
        bars = [b for b in body.split('|')]
        if not bars[-1].strip(): bars = bars[:-1]
        chunks = {n: [] for n in names}
        for k, b in enumerate(bars): chunks[names[k % len(names)]].append(b)
        yield names, chunks
