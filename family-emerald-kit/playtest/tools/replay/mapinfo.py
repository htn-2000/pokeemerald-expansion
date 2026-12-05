import json,sys
R='/home/user/htn-2000/pokeemerald-expansion/data/maps/'
for m in sys.argv[1:]:
    d=json.load(open(R+m+'/map.json')); print('==',m,d['id'])
    for i,o in enumerate(d['object_events']):
        print(' o%d'%(i+1),o.get('local_id',''),o['graphics_id'][14:],o['x'],o['y'],o['script'],o['flag'],o['trainer_type'][13:],o['trainer_sight_or_berry_tree_id'])
    for c in d.get('coord_events',[]):
        print(' c',c['x'],c['y'],c.get('var'),c.get('var_value'),c.get('script'))
