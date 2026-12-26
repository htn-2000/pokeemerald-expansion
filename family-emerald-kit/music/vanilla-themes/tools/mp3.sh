cd /home/user/work; mkdir -p mp3
for n in "$@"; do ( L=$(python3 -c "import json;p=json.load(open('vanilla-themes/build/$n.json'));print(int(p['end_beat']*60/p['tempo_bpm']*1.0+14))")
ffmpeg -y -loglevel error -ss 7.7 -i pv/${n}_FULL.wav -t $L -af "volume=6dB,alimiter=limit=0.95,afade=t=out:st=$((L-5)):d=5" -b:a 160k mp3/$n.mp3 ) & done; wait; ls -la mp3
