#!/bin/bash
# final.sh song... : arrange, build, record a loop and a half-minute of the repeat, make mp3
cd /home/user/game; declare -A N; i=${SLOT:-60}
for s in "$@"; do python3 /mnt/project-files/emerald-setup/music/midi_tool.py arrange ../work/$s/plan.json ../work/$s/out.mid | tail -2; cp ../work/$s/out.mid sound/songs/midi/mus_prev_$i.mid; N[$s]=$i; i=$((i+1)); done
make -j4 >/tmp/b4.log 2>&1 || tail -5 /tmp/b4.log
for s in "$@"; do ( num=$(grep -oP "MUS_PREV_${N[$s]}\s+\K\d+" include/constants/songs.h)
 L=$(python3 -c "import json;p=json.load(open('../work/$s/plan.json'));T=[[0,p['tempo_bpm']]]+p.get('tempo_map',[])+[[p['end_beat'],0]];print(int(sum((b[0]-a[0])*60/a[1] for a,b in zip(T,T[1:]))+20))")
 ../work/rec.sh $num $((L+8)) $s
 ffmpeg -y -loglevel error -ss 7.7 -i ../work/pv/$s.wav -af "volume=${GAIN:-6}dB,alimiter=limit=0.95,afade=t=out:st=$((L-6)):d=6" -t $L -b:a 160k ../work/pv/$s.mp3 ) & done; wait
