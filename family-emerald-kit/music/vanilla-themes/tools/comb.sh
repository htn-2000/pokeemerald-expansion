one(){ python3 -c "import json;p=json.load(open('vanilla-themes/build/$1.json'));print(round(p['end_beat']*60/p['tempo_bpm']+1.5,2))"; }
out=$1; shift; I=""; F=""; C=""; N=0; T=0
for n in "$@"; do L=$(one $n); I="$I -ss 7.75 -t $L -i pv/${n}_FULL.wav"; F="$F[$N:a]afade=t=out:st=$(python3 -c "print(round($L-1.5,2))"):d=1.5,apad=pad_dur=0.8[a$N];"; C="$C[a$N]"; echo "$(python3 -c "print('%d:%02d'%divmod(int($T),60))") $n"; T=$(python3 -c "print($T+$L+.8)"); N=$((N+1)); done
ffmpeg -y -loglevel error $I -filter_complex "$F${C}concat=n=$N:v=0:a=1,volume=6dB,alimiter=limit=0.95[o]" -map "[o]" -b:a 160k comb/$out.mp3
echo "== $out $T $(ffprobe -v error -show_entries format=duration -of csv=p=0 comb/$out.mp3)"
