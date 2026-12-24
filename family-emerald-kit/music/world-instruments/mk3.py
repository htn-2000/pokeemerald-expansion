import json
from mk2 import plan
def ext(n,**k): p=json.load(open(f'{n}/plan.json')); p.update(k); json.dump(p,open(f'{n}/plan.json','w'),indent=1)
V=', version 3'
if __name__=="__main__": plan('ariz3','What the Ice Kept (original theme for Ariz, Elite Four)'+V,84,8,[('low',42,120,-14,1),('high',40,94,14,1),('taiko',116,127,0,1),('harp',46,112,-26,2),('pad',48,60,22,1),('choir',52,70,-8,1),('bass',87,74,0,1),('chip',80,38,26,1),('ney',77,50,8,1),('kit',0,84,18,1)])
if __name__=="__main__": plan('cavern3','Pressure Line (original theme for Seafloor Cavern)'+V,118,0,[('drums',0,116,0,1),('bass',38,106,0,1),('lead',39,72,8,1),('harm',39,42,-12,1),('line',48,62,-18,1),('choir',52,54,16,1),('bell',14,64,10,1),('chip',81,50,-6,1),('arp',80,44,24,1),('hats',127,68,0,1)])
if __name__=="__main__": plan('salman4','Falcon over Dhahran (original theme for Salman, Gym 1)'+V,96,0,[('drums',0,122,0,1),('hand',0,120,-20,1),('bass',38,104,0,1),('oud',104,118,-12,2),('strings',41,56,10,1),('ney',77,48,8,1),('lead',39,80,6,1),('pad',48,34,20,2),('leadc',81,44,-6,1),('arp',80,44,24,1)])
tm=[[16,120],[112,122]]+[[112+2*k,round(122+34*k/24,1)] for k in range(1,25)]+[[224,150],[228,132]]
if __name__=="__main__": ext('salman4',tempo_map=tm)
if __name__=="__main__": plan('brian3','Steppe Discipline (original theme for Brian, Gym 2)'+V,108,8,[('taiko',116,127,0,1),('drums',0,112,0,1),('riff',63,70,-8,1),('fid',40,72,10,1),('voice',52,104,0,1),('shout',53,56,0,1),('drone',87,84,0,1),('fidc',81,48,-10,1),('twang',80,52,22,1),('hats',127,68,0,1)])
if __name__=="__main__": plan('gandhar3','Open Throttle (original theme for Gandhar, Gym 3)'+V,130,8,[('drums',0,120,0,1),('perc',0,108,-18,1),('bass',38,112,0,1),('gtr',29,48,8,1),('brass',61,86,-6,1),('synth',39,82,6,1),('chug',63,56,-14,1),('stab',1,70,20,2),('chip',81,46,-8,1),('hats',127,64,0,1)])
if __name__=="__main__": plan('gsandy3','Porch Light (original theme for G. Sandy, Elite Four)'+V,104,8,[('drums',0,110,0,1),('gallop',116,118,0,1),('fid',40,80,10,1),('tpt',56,70,-8,1),('gtr',24,104,-16,2),('harm',22,68,8,1),('whis',78,30,4,1),('choir',52,74,18,1),('bass',87,84,0,1),('bell',14,60,24,1)])
if __name__=="__main__": ext('gsandy3',tempo_map=[[8.05,104],[72,100],[88,96],[136,98],[148,92],[150,84],[152,90],[184,86],[196,80]])
