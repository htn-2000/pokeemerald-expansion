"""stems.py song[:name]... : make solo-stem MIDIs in preview slots, build, record 1 loop each, report A-weighted loudness."""
import sys,json,subprocess,copy,os
W='/home/user/work'; G='/home/user/game'; KIT='/mnt/project-files/emerald-setup/music'
slot=0; jobs=[]
for song in sys.argv[1:]:
    p=json.load(open(f'{W}/{song}/plan.json')); beats=p['end_beat']; secs=beats*60/p['tempo_bpm']
    for i,t in enumerate([None]+p['tracks']):
        q=copy.deepcopy(p); 
        if t: q['tracks']=[t]
        f=f'{W}/{song}/_s.json'; json.dump(q,open(f,'w'))
        subprocess.run(['python3',f'{KIT}/midi_tool.py','arrange',f,f'{G}/sound/songs/midi/mus_prev_{slot:02d}.mid'],check=True,stdout=subprocess.DEVNULL)
        jobs.append((slot,song,t['name'] if t else 'FULL',secs)); slot+=1
json.dump(jobs,open(f'{W}/jobs.json','w'))
