import re
from core import *
NAME={}
t=open(S+'pokemon.i').read()
for m in re.finditer(r'\[SPECIES_(\w+)\]\s*=\s*\{',t): pass
def key(n): return re.sub(r'[^A-Z0-9]+','_',n.upper().replace("'",'').replace('’','')).strip('_')
B=[ # (label, trainer id, seg, kind)
('Rival 2 (Rustboro)','BRENDAN_RUSTBORO_MUDKIP',2,'rival'),('Brian (Gym 2)','BRAWLY_1',2,'gym'),
('Rival 3 (Route 110)','BRENDAN_ROUTE_110_MUDKIP',3,'rival'),('Rival 4 (Mauville)','WALLY_MAUVILLE',3,'rival'),('Gandhar (Gym 3)','WATTSON_1',3,'gym'),
('Tomas (Mt. Chimney)','TABITHA_MT_CHIMNEY',4,'evil'),('Quoc (Mt. Chimney)','MAXIE_MT_CHIMNEY',4,'evil'),('Natalyn (Gym 4)','FLANNERY_1',4,'gym'),
('Max (Gym 5)','NORMAN_1',5,'gym'),
('Tracey (Weather Inst.)','SHELLY_WEATHER_INSTITUTE',6,'evil'),('Rival 5 (Route 119)','BRENDAN_ROUTE_119_MUDKIP',6,'rival'),('Raiie (Gym 6)','WINONA_1',6,'gym'),
('Rival 6 (Lilycove)','BRENDAN_LILYCOVE_MUDKIP',7,'rival'),('Tomas (Magma Hideout)','TABITHA_MAGMA_HIDEOUT',7,'evil'),('Quoc (Magma Hideout)','MAXIE_MAGMA_HIDEOUT',7,'evil'),('Tracey (Aqua Hideout)','MATT',7,'evil'),('Myko & Tiff (Gym 7)','TATE_AND_LIZA_1',7,'gym'),
('Quoc + Tomas (Space Center)','MAXIE_MOSSDEEP+TABITHA_MOSSDEEP',8,'evil'),('Tracey (Seafloor)','SHELLY_SEAFLOOR_CAVERN',8,'evil'),('Shana (Seafloor)','ARCHIE',8,'evil'),('Quoc (Sky Pillar)','QUOC_SKY_PILLAR',8,'evil'),('Meggie (Gym 8)','JUAN_1',8,'gym'),
('Rival 7 (Victory Road)','WALLY_VR_1',9,'rival'),('G. Sandy (E4)','SIDNEY',9,'e4'),('Ariz (E4)','PHOEBE',9,'e4'),('Tate (E4)','GLACIA',9,'e4'),('Kip (E4)','DRAKE',9,'e4'),('Champion Heston','WALLACE',9,'champ'),
]
B.insert(0,('Salman (Gym 1)','ROXANNE_1',1,'gym'))
tp=open(R+'src/data/trainers.party').read()
def team(tid):
    mons=[];pot=[]
    for one in tid.split('+'):
        b=re.search(r'=== TRAINER_%s ===\n(.*?)(?=\n=== |\Z)'%one,tp,re.S).group(1)
        it=re.search(r'Items: (.*)',b)
        if it: pot+= [x.strip() for x in it.group(1).split('/')]
        for blk in re.split(r'\n\s*\n',b)[1:]:
            ls=[l for l in blk.strip().split('\n') if l.strip()]
            if not ls: continue
            h=ls[0]; item=None
            if '@' in h: h,item=h.split('@'); item=key(item)
            h=re.sub(r'\(.*?\)','',h).strip(); sp=key(h)
            lvl=int(re.search(r'Level: (\d+)',blk).group(1))
            ab=re.search(r'Ability: (.*)',blk); ab=key(ab.group(1)) if ab else None
            mv=[key(l[1:]) for l in ls if l.startswith('-')]
            if sp not in SP:
                c=[k for k in SP if k.startswith(sp+'_') and 'MEGA' not in k and 'GMAX' not in k and 'TOTEM' not in k]
                if c: sp=c[0]
                else: print('!! species',sp)
            for m in mv:
                if m not in MV: print('!! move',m)
            mons.append(Mon(sp,lvl,mv,item,ab,boss=True))
    return mons,pot
if __name__=='__main__':
    for l,tid,seg,k in B:
        ms,pot=team(tid)
        print(l,pot,[(m.sp,m.lvl,m.item,m.abil,m.mega,m.types) for m in ms if m.mega or not m.moves or m.item not in BOOST and m.item and 'BERRY' not in m.item])
