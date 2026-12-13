#!/bin/bash
# full cycle: clean copy -> run-all -> test patch -> build -> base save -> every-NPC crawl (4 workers) -> retry wanderers
P=$(cd "$(dirname "$0")" && pwd); R=/home/user/htn-2000/pokeemerald-expansion; T=/mnt/project-files/emerald-setup/playtest/tools/replay
cd $R && git checkout -q -f f878591d && git clean -fdq -e build -e tools -e '*.gba' -e '*.elf' && bash /mnt/project-files/emerald-setup/run-all.sh > $P/runall.log 2>&1 || { echo RUNALL FAILED; tail -5 $P/runall.log; exit 1; }
git add -A >/dev/null 2>&1; git -c user.name=t -c user.email=t@t commit -qm "run-all applied"
git apply $T/testrom.patch && cp $T/test_hooks.inc data/scripts/ && make -j4 > $P/make.log 2>&1 || { echo BUILD FAILED; grep -n " error" $P/make.log | head; exit 1; }
cp pokeemerald.gba $P/test.gba; cp pokeemerald.elf $P/test.elf; cd $P && python3 mkbase.py || exit 1
mkdir -p prev && mv crawl_?.jsonl prev/ 2>/dev/null; rm -f shots/cr_*
for w in 0 1 2 3; do python3 crawl.py $w 4 > crawl_$w.log 2>&1 & done; wait
python3 retry.py 2>&1 | grep -v "^  @" > retry.log
python3 - <<'PY'
import json,glob,collections
def load(d):
    r={}
    for f in glob.glob(d+'crawl_?.jsonl'):
        for l in open(f):
            x=json.loads(l); r[(x['map'],x['lid'])]=x
    return r
a=load('prev/'); b=load('')
print(len(b),collections.Counter(x['res'] for x in b.values()))
for k in sorted(b):
    if b[k]['res'] in ('timeout','entry-timeout') and a.get(k,{}).get('res') not in ('timeout','entry-timeout'): print('NEW HANG',k,b[k]['script'],(b[k]['text'] or [''])[-1][:80])
print('text changed vs previous run:',sum(1 for k in b if k in a and a[k]['text']!=b[k]['text']))
PY
grep "None" retry.log
