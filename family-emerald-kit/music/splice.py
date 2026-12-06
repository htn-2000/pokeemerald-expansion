"""splice.py src.mid out.mid a:b [c:d ...]  - keep source beat ranges a..b, c..d back to back (notes cut at edges). Tempo = first segment's starting tempo."""
import sys, mido
src=mido.MidiFile(sys.argv[1]); tpb=src.ticks_per_beat
segs=[tuple(float(x) for x in s.split(':')) for s in sys.argv[3:]]
out=mido.MidiFile(ticks_per_beat=tpb,type=1)
for tr in src.tracks:
    ev=[];t=0;on={}
    notes=[];meta=[]
    for m in tr:
        t+=m.time
        if m.type=='note_on' and m.velocity>0: on.setdefault((m.channel,m.note),[]).append((t,m.velocity))
        elif m.type in('note_off','note_on'):
            k=(m.channel,m.note)
            if on.get(k): s,v=on[k].pop(0); notes.append((s,t,m.channel,m.note,v))
        elif m.is_meta and m.type in('track_name',): meta.append((0,m))
        elif not m.is_meta and m.type in('program_change','control_change'): meta.append((0,m))
    newev=[(0,m.copy(time=0)) for _,m in meta]
    off=0
    for a,b in segs:
        A,B=a*tpb,b*tpb
        for s,e,ch,n,v in notes:
            if s>=A and s<B:
                e=min(e,B)
                newev.append((int(s-A+off),mido.Message('note_on',channel=ch,note=n,velocity=v)))
                newev.append((int(e-A+off),mido.Message('note_off',channel=ch,note=n,velocity=0)))
        off+=B-A
    newev.sort(key=lambda x:(x[0],x[1].type=='note_on'))
    nt=mido.MidiTrack();last=0
    for tt,m in newev: nt.append(m.copy(time=tt-last)); last=tt
    out.tracks.append(nt)
out.save(sys.argv[2]); print('total beats',off/tpb)
