import json,glob,collections
rs=[json.loads(l) for f in sorted(glob.glob('grass_?.jsonl')) for l in open(f)]
print(len(rs),collections.Counter(r['res'][:20] for r in rs))
crit={0:1e9,1:10.8,2:13.8,3:16.3,4:18.5,5:20.5,6:22.5,7:24.3,8:26.1,9:27.9,10:29.6,11:31.3}
byrate=collections.defaultdict(lambda:[0,0])
for r in rs:
    if r['res']!='ok': print('  ',r['map'],r['res'],r.get('grass_tiles'),list(r['table'])[:4]); continue
    fl=[]
    if not r.get('on_map',True): fl.append('left map')
    if r['chi2']>crit[r['df']]: fl.append('chi2 %s df %d'%(r['chi2'],r['df']))
    if r['off_table'] or r['lv_bad'] or r['missing']: fl.append(('off',r['off_table'],r['lv_bad'][:3],{k:(r['table'][k],r['sample'][k]) for k in r['missing']}))
    if r['real_off']: fl.append(('real',r['real_off']))
    if len(r['real'])<10: fl.append(('real n',len(r['real']),r['real_steps'],r['walk_fails']))
    if any(x['end']!='control' for x in r['real']): fl.append('battle end')
    byrate[r['rate']][0]+=r['real_steps']-4*len(r['real']); byrate[r['rate']][1]+=len(r['real'])
    if fl: print(r['map'],r['grass_tiles'],fl)
print({k:(v, round(v[1]/max(1,v[0]),3), round(k/180,3)) for k,v in sorted(byrate.items())})
print(sum(r.get('n',0) for r in rs), sum(len(r.get('real',[])) for r in rs))
print([(r['map'],r['grass_tiles'],r['rate']) for r in rs if 'Town' in r['map'] or 'City' in r['map']])
print('max species', max(len(r['table']) for r in rs), 'chi2>p.01-ish', sum(1 for r in rs if r['res']=='ok' and r['chi2']>crit[r['df']]*0.8))
