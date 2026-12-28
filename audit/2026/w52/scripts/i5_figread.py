"""Item 5: read vector figures 5 and 6 of the source PDF.  Usage: python -I i5_figread.py PDF OUT.json"""
import sys, json, bisect
import pymupdf
sys.stdout.reconfigure(encoding="utf-8")
d = pymupdf.open(sys.argv[1]); out = {}
def col(c): return tuple(round(x, 2) for x in (c or ()))
def ctr(g): r = g['rect']; return ((r.x0+r.x1)/2, (r.y0+r.y1)/2)
def nodes(g):
    P = []
    for it in g['items']:
        if not P: P.append((it[1].x, it[1].y))
        P.append((it[-1].x, it[-1].y))
    return P
def linfit(a, b):
    n = len(a); ma = sum(a)/n; mb = sum(b)/n
    s = sum((x-ma)*(y-mb) for x, y in zip(a, b))/sum((x-ma)**2 for x in a)
    return s, mb-s*ma, max(abs(s*x+mb-s*ma-y) for x, y in zip(a, b))
def ticks(p, fr):
    X = sorted({round(ctr(g)[0], 3) for g in p.get_drawings() if g['type'] == 'fs' and col(g['fill']) == (0, 0, 0) and g['rect'].width < .1 and abs(g['rect'].y0-fr.y1) < 1 and fr.x0-1 < g['rect'].x0 < fr.x1+1})
    Y = sorted({round(ctr(g)[1], 3) for g in p.get_drawings() if g['type'] == 'fs' and col(g['fill']) == (0, 0, 0) and g['rect'].height < .1 and abs(g['rect'].x1-fr.x0) < 1 and fr.y0-1 < g['rect'].y0 < fr.y1+1})
    return X, Y
# ---------------- Fig 5
p = d[14]
C = {(0.56,0.72,0.91): 800, (0.36,0.6,0.87): 900, (0.16,0.47,0.84): 1000, (0.12,0.36,0.66): 1100, (0.08,0.25,0.46): 1200}
fr = sorted([g['rect'] for g in p.get_drawings() if g['type'] == 'f' and 170 < g['rect'].width < 185], key=lambda r: (round(r.y0/20), r.x0))
lab = {'wet_convex': ([0,2.5,5,7.5,10,12.5], [1.0,.9,.8,.7,.6]), 'wet_concave': ([0,.5,1,1.5,2], [1.0,.8,.6,.4]),
       'dry_convex': ([0,2,4,6,8], [1.0,.9,.8,.7,.6]), 'dry_concave': ([0,.5,1,1.5], [1.0,.8,.6,.4])}
for r, (nm, (lx, ly)) in zip(fr, lab.items()):
    X, Y = ticks(p, r); assert len(X) == len(lx) and len(Y) == len(ly), (nm, X, Y)
    sx, ix, ex = linfit(X, lx); sy, iy, ey = linfit(Y, ly)
    print(f"Fig5 {nm}: axis fit residual x {ex:.4f}, y {ey:.5f}; 1 pt = {abs(sx):.4f} 1/um, {abs(sy):.4f}")
    f = lambda q: (sx*q[0]+ix, sy*q[1]+iy)
    for g in p.get_drawings():
        c = ctr(g); k = col(g['color'])
        if k not in C or not (r.x0-8 < c[0] < r.x1+8 and r.y0-8 < c[1] < r.y1+8): continue
        key = f"{nm}_{C[k]}"
        if g['type'] == 'fs' and col(g['fill']) == (1, 1, 1): out.setdefault(key+"_meas", []).append(f(c))
        elif g['type'] == 's' and g['items'][0][0] == 'l': out[key+("_1D" if g['dashes'] not in ('[] 0', None) else "_2D")] = [f(q) for q in nodes(g)]
n = sum(len(v) for k, v in out.items() if k.endswith('meas')); print("Fig5 measured points:", n)
# ---------------- Fig 6
p = d[15]
fr = sorted([g['rect'] for g in p.get_drawings() if g['type'] == 'f' and 160 < g['rect'].width < 180 and 120 < g['rect'].height < 140], key=lambda r: r.x0)[:2]
for r, nm in zip(fr, ('L920', 'L1000')):
    X, Y = ticks(p, r)
    sx, ix, ex = linfit(X, [0,.2,.4,.6,.8,1.0]); sy, iy, ey = linfit(Y, [.4,.3,.2,.1,0,-.1,-.2,-.3])
    print(f"Fig6 {nm}: axis residual {ex:.4f} {ey:.4f} um; 1 pt = {abs(sx)*1e3:.1f} nm, {abs(sy)*1e3:.1f} nm")
    f = lambda q: (sx*q[0]+ix, sy*q[1]+iy)
    seg = []; pts = []
    for g in p.get_drawings():
        c = ctr(g)
        if not (r.x0-3 < c[0] < r.x1+3 and r.y0-3 < c[1] < r.y1+3): continue
        if g['type'] == 's' and col(g['color']) == (0.92, 0.41, 0.2): seg += [f(q) for q in nodes(g)]
        elif g['items'][0][0] == 'c' and g['rect'].width < 6: pts.append(f(c))
    out[nm+'_pts'] = sorted(pts); out[nm+'_curve'] = sorted(seg)
    print(nm, "circles", len(pts), "curve nodes", len(seg))
json.dump(out, open(sys.argv[2], 'w'))
