# re-try NPCs that crawl.py logged as no-text (they wander); prints result per NPC
import g,json,glob
G=g.G('base.ss',quiet=True); G.nosee()
D={'D':(0,1),'U':(0,-1),'L':(-1,0),'R':(1,0)}
todo=[]
for f in glob.glob('crawl_?.jsonl'):
    for l in open(f):
        r=json.loads(l)
        if r['res']=='no-text': todo.append((r['map'],r['lid']))
for name,lid in sorted(todo):
    d=json.load(open(g.REPO+'/data/maps/%s/map.json'%name)); o=d['object_events'][lid-1]; mid=d['id']; got=None
    gr,nu=g.const('MAP_GROUP(%s)'%mid,'MAP_NUM(%s)'%mid)
    for att in range(8):
        G.cmd('load %s/base.ss'%g.PT); G.k('',2); G.nosee()
        if o['flag'].startswith('FLAG_') and not o['flag'].startswith('FLAG_TEMP'): G.flag(o['flag'],False)
        G.hook(1,gr,nu,o['x'],o['y']+(att%3)-1); G.k('',150); G.settle(600,'B')
        live=[b for b in G.objs() if b[0]==lid]
        if not live: got='absent'; break
        lx,ly=live[0][2],live[0][3]
        for k,(dx,dy) in D.items():
            if G.coll(lx+dx,ly+dy)!=0: continue
            G.hook(1,gr,nu,lx+dx,ly+dy); G.k('',150); G.settle(600,'B')
            l2=[b for b in G.objs() if b[0]==lid]
            if not l2: continue
            ddx,ddy=l2[0][2]-(lx+dx),l2[0][3]-(ly+dy)
            if abs(ddx)+abs(ddy)!=1: continue
            f2='RIGHT' if ddx==1 else 'LEFT' if ddx==-1 else 'DOWN' if ddy==1 else 'UP'
            G.log=[]; r=G.talk(f2)
            if G.log or r!='control': got=(r,(G.log or [''])[0][:70]); break
        if got: break
    print(name,lid,o['script'][-22:],got)
