import json, math, sys
A='/home/user/13-15-great-underbank/assets/'
w=json.load(open(A+'world.json')); rd=json.load(open(A+'roads.json'))['roads']
def EN(p):
    x,z=p; return (389833+0.814*x-0.581*z, 390415.5-0.581*x-0.814*z)
site=[b for b in w['bld'] if b['id'] in (662480,662481)]
cx=sum(EN(p)[0] for b in site for p in b['p'])/sum(len(b['p']) for b in site)
cy=sum(EN(p)[1] for b in site for p in b['p'])/sum(len(b['p']) for b in site)
W,H=1400,900; S=float(sys.argv[1]) if len(sys.argv)>1 else 2.2  # px per m
ox,oy=W*0.5,H*0.52
def P(p):
    e,n=EN(p); return (ox+(e-cx)*S, oy-(n-cy)*S)
def inview(pts): return any(-80<x<W+80 and -80<y<H+80 for x,y in pts)
out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="gmap">']
out.append(f'<rect width="{W}" height="{H}" class="mbg"/>')
for a in w['areas']:
    pts=[P(p) for p in a['p']]
    if not inview(pts): continue
    out.append('<polygon class="mgr" points="'+' '.join(f'{x:.0f},{y:.0f}' for x,y in pts)+'"/>')
for r in rd:
    pts=[P(p) for p in r['c']]
    if not inview(pts): continue
    k=r.get('k','');
    if k=='river' or 'River' in r.get('n',''):
        out.append('<polyline class="mrv" points="'+' '.join(f'{x:.0f},{y:.0f}' for x,y in pts)+'"/>'); continue
    wd=max(2.5,r.get('w',4)*S)
    if k in('footway','path','steps','pedestrian','cycleway'): cls='mft'; wd=max(2,r.get('w',2)*S*.8)
    else: cls='mrd'
    out.append(f'<polyline class="{cls}" style="stroke-width:{wd:.1f}" points="'+' '.join(f'{x:.0f},{y:.0f}' for x,y in pts)+'"/>')
sid=(662480,662481)
for b in w['bld']:
    pts=[P(p) for p in b['p']]
    if not inview(pts): continue
    cls='msite' if b['id'] in sid else 'mb'
    out.append(f'<polygon class="{cls}" points="'+' '.join(f'{x:.0f},{y:.0f}' for x,y in pts)+'"/>')
for k in ('markethall','church'):
    pts=[P(p) for p in w['special'][k]]
    out.append(f'<polygon class="mlm" points="'+' '.join(f'{x:.0f},{y:.0f}' for x,y in pts)+'"/>')
# label helper data
def cen(pts): return (sum(x for x,y in pts)/len(pts), sum(y for x,y in pts)/len(pts))
info={'site':cen([P(p) for b in site for p in b['p']]),'markethall':cen([P(p) for p in w['special']['markethall']]),'church':cen([P(p) for p in w['special']['church']])}
for b in w['bld']:
    if b.get('n') in ('Merseyway Shopping Centre','Stockport Interchange','The Plaza','Petersgate House'): info[b['n']]=cen([P(p) for p in b['p']])
ph=w['special']['ph']; 
roadsmid={}
for r in rd:
    n=r.get('n','')
    if n in ('Great Underbank','Little Underbank','St Petersgate','St. Petersgate','Market Place','Bridge Street','Mersey Square','Princes Street','Merseyway','Deanery Way','Lower Hillgate','Royal Oak Yard'):
        pts=[P(p) for p in r['c']]
        L=sum(math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1))
        roadsmid.setdefault(n,[]).append((L,pts))
for n,v in roadsmid.items():
    L,pts=max(v)
    info['road:'+n]=[ (round(x),round(y)) for x,y in pts]
json.dump(info,open('/tmp/gr/mapinfo.json','w'))
out.append('</svg>')
open('/tmp/gr/map_raw.svg','w').write('\n'.join(out))
print(len(out), {k:(v if not k.startswith('road') else v[:2]) for k,v in info.items()})
