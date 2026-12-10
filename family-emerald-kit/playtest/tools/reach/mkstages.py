# Builds emerald-setup/split-stages.json: {TRAINER_ID: [split, stage]} for splits 4-9 (v1.0.8 cap stretch).
# stage = 0/1/2 (early/middle/late in the split), "gym" (inside the gym), "leader", or "keep" (not moved).
# Run from the built pokeemerald-expansion folder (needs audit.json from audit.py for trainer -> map).
import sys, json, re, os
D = '/mnt/project-files/emerald-setup/'
sys.path.insert(0, D)
import team_drafts as td
td._stretch = lambda out: None; td._optional_rule = lambda out: None
out, _ = td.all_teams()
SEG = td.load('route-trainers-draft.py')['SEG']
MAP = {r['id']: r['map'] for r in json.load(open(D + 'playtest/tools/reach/audit.json'))}
def rt(m): 
    k = re.match(r'Route(\d+)', m or ''); return int(k.group(1)) if k else None
def stage(seg, m):
    m = m or ''; r = rt(m)
    th = re.search(r'TrickHousePuzzle(\d)', m)
    if seg == 6:
        if 'WeatherInstitute' in m or r == 120: return 2
        if r in (119, 123): return 1
        return 0
    if seg == 7:
        if r and r >= 124: return 2
        if 'Mossdeep' in m: return 2
        if 'Hideout' in m or 'Summit' in m or th: return 1
        if r in (120, 121, 123) or 'MtPyre' in m or 'Safari' in m: return 0
        return 1
    if seg == 8:
        if 'SpaceCenter' in m: return 0
        if 'SkyPillar' in m or th: return 2
        return 1
    return 1
GYMSEG = {'Lavaridge Gym': 4, 'Petalburg Gym': 5, 'Fortree Gym': 6, 'Mossdeep Gym': 7, 'Sootopolis Gym': 8}
LEAD = {'TRAINER_FLANNERY_1': 4, 'TRAINER_NORMAN_1': 5, 'TRAINER_WINONA_1': 6, 'TRAINER_TATE_AND_LIZA_1': 7, 'TRAINER_JUAN_1': 8,
        'TRAINER_SIDNEY': 9, 'TRAINER_PHOEBE': 9, 'TRAINER_GLACIA': 9, 'TRAINER_DRAKE': 9, 'TRAINER_WALLACE': 9}
FIX = {'TRAINER_SHELLY_WEATHER_INSTITUTE': [6, 2], 'TRAINER_TABITHA_MAGMA_HIDEOUT': [7, 1], 'TRAINER_MAXIE_MAGMA_HIDEOUT': [7, 1],
       'TRAINER_MATT': [7, 1], 'TRAINER_MAXIE_MOSSDEEP': [8, 0], 'TRAINER_TABITHA_MOSSDEEP': [8, 0],
       'TRAINER_SHELLY_SEAFLOOR_CAVERN': [8, 1], 'TRAINER_ARCHIE': [8, 1], 'TRAINER_WALLY_VR_1': [9, 'keep'],
       'TRAINER_WALLY_VR_2': [9, 'keep'], 'TRAINER_CELIA': [5, 1], 'TRAINER_CHESTER': [6, 0], 'TRAINER_ROSE_1': [6, 0],
       'TRAINER_VANESSA': [7, 0], 'TRAINER_ATSUSHI': [7, 0], 'TRAINER_TASHA': [7, 0], 'TRAINER_WENDY': [7, 0], 'TRAINER_RUBEN': [7, 2], 'TRAINER_WAYNE': [7, 2], 'TRAINER_JONATHAN': [7, 2]}
OLD = [0, 19, 27, 34, 41, 46, 53, 66, 72]   # lowest top level of each split before the stretch
res = {}; nomap = []
for tid, (label, team, src) in out.items():
    top = max(m[1] for m in team)
    if tid in FIX: res[tid] = FIX[tid]; continue
    if tid in LEAD: res[tid] = [LEAD[tid], 'leader']; continue
    if src == 'gym-trainers-draft.json':
        if label in GYMSEG: res[tid] = [GYMSEG[label], 'gym']
        continue
    if src == 'route-trainers-draft.py': seg = SEG[tid]
    elif 'ROUTE_119' in tid: seg = 6
    elif 'LILYCOVE' in tid: seg = 7
    else: seg = max(i for i, s in enumerate(OLD) if s <= top) + 1
    if seg < 5: continue
    m = MAP.get(tid)
    if m is None and src == 'grunts-draft.json': m = label
    if m is None and 'ROUTE_119' in tid: m = 'Route120'
    if m is None and 'LILYCOVE' in tid: m = 'Summit'
    if m is None and src == 'victory-road-sets-draft.py': m = 'VictoryRoad'
    if m is None: nomap.append((tid, seg, top))
    m = (m or '').replace(' ', '').replace('.', '')
    res[tid] = [seg, stage(seg, m)]
json.dump(res, open(D + 'split-stages.json', 'w'), indent=1)
import collections
print(sorted(collections.Counter((v[0], str(v[1])) for v in res.values()).items()))
print('no map:', nomap)
