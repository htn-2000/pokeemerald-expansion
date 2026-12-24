import json
from mk2 import plan
def ext(n,**k): p=json.load(open(f'{n}/plan.json')); p.update(k); json.dump(p,open(f'{n}/plan.json','w'),indent=1)
plan('natalyn','Second Sight (original theme for Natalyn, Gym 4)',150,16,[('drums',0,120,0,1),('lead',39,84,6,1),('chop',54,64,-8,1),('saw',39,44,14,2),('piano',1,86,-16,2),('bass',38,108,0,1),('glock',9,110,10,1),('arp',80,44,24,1),('chip',81,44,-8,1),('hats',127,62,0,1)])
plan('max','Before the Road Split (original theme for Max, Gym 5)',72,4,[('mel',1,122,6,1),('acc',1,84,-14,1),('cello',42,96,-12,1),('vln',41,78,14,1),('pad',48,56,20,2),('choir',52,64,-6,1),('bass',87,76,0,1),('timp',47,127,0,1),('kit',0,96,0,1),('chip',80,34,24,1)])
plan('raiie','Where the Kites Go (original theme for Raiie, Gym 6)',160,6,[('vln',41,106,10,1),('flute',73,70,-6,1),('horn',60,72,-14,1),('cello',42,92,-20,1),('harp',46,118,20,1),('pad',48,50,16,2),('bass',87,84,0,1),('timp',47,110,0,1),('kit',0,96,0,1),('glock',9,60,24,1)])
ext('raiie',beats_per_bar=3,tempo_map=[[6.05,160],[102,172],[144,150],[147,126],[150,160],[195,140],[198,132],[234,116]])
plan('mykotiff','Two Voices, One Stage (original theme for Myko and Tiff, Gym 7)',120,8,[('tranh',107,127,-12,1),('fid',40,60,12,1),('tpt',56,76,6,1),('pad',48,60,20,1),('choir',52,62,-6,1),('cello',42,84,-18,1),('bass',87,86,0,1),('taiko',116,124,0,1),('kit',0,112,0,1),('wood',115,64,22,1)])
ext('mykotiff',tempo_map=[[8.05,120],[104,104],[119,108],[120,124],[152,126],[184,112]])
plan('meggie','Rain on Glass (original theme for Meggie, Gym 8)',134,8,[('drums',0,118,0,1),('piano',1,112,6,1),('pno',1,78,-16,1),('lead',39,82,6,1),('bass',38,108,0,1),('pluck',12,84,18,1),('choir',52,64,-10,1),('perc',0,80,22,1),('chip',81,44,-8,1),('arp',80,42,24,1)])
