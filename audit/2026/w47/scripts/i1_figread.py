# Pixel reading of Fig. 4 (bottom) and Fig. 5 (top) from the images embedded in the v1 PDF.
# usage: python i1_figread.py <dir with n4.png n5a.png n5b.png> <out.json>
import sys, json, numpy as np
from PIL import Image
o, out = sys.argv[1:3]
def load(n): return np.asarray(Image.open(f"{o}/{n}.png").convert("RGB")).astype(int)
def blobs(m, amin):
    m = m.copy(); r = []
    for y0, x0 in zip(*np.nonzero(m)):
        if not m[y0, x0]: continue
        st = [(y0, x0)]; m[y0, x0] = False; p = []
        while st:
            y, x = st.pop(); p.append((y, x))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    a, b = y+dy, x+dx
                    if 0 <= a < m.shape[0] and 0 <= b < m.shape[1] and m[a, b]:
                        m[a, b] = False; st.append((a, b))
        if len(p) >= amin:
            p = np.array(p); r.append(((p[:,1].min()+p[:,1].max())/2, (p[:,0].min()+p[:,0].max())/2, len(p)))
    return r
def erode(m, k):
    for _ in range(k):
        q = m.copy(); q[1:]&=m[:-1]; q[:-1]&=m[1:]; q[:,1:]&=m[:,:-1]; q[:,:-1]&=m[:,1:]; m = q
    return m
res = {}
# Fig. 4 bottom: grid x=10 at 596.5, x=40 at 2030.5; y=4 at 1150+132.5, y=0 at 1150+500
a = load("n4")[1150:]
navy = (a[:,:,2] > 70) & (a[:,:,0] < 60) & (a[:,:,1] < 60) & (a[:,:,2]-a[:,:,0] > 40)
b = blobs(erode(navy, 5), 20)
t = sorted([(10+(x-596.5)/(2030.5-596.5)*30, (500-y)/(500-132.5)*4) for x, y, n in b])
res["fig4_tier_sigma"] = [[round(float(x), 2), round(float(y), 3)] for x, y in t]
for n, x0, x1, v0, v1, y1, y0, lo, hi in (("n5a", 81, 939, .2, .8, 153, 700, 1, 4), ("n5b", 47, 791, 1, 5, 145, 699, 1, 4)):
    a = load(n)
    fx = lambda x: v0+(x-x0)/(x1-x0)*(v1-v0); fy = lambda y: lo+(y0-y)/(y0-y1)*(hi-lo)
    R, G, B = a[:,:,0], a[:,:,1], a[:,:,2]
    pink = (R > 220) & (G < 90) & (B > 110); nv = (R < 60) & (G < 60) & (B > 80)
    k = "TOPS_mm2" if n == "n5a" else "TOPS_W"
    res[k+"_squares"] = sorted([round(float(fx(x)), 4), round(float(fy(y)), 3)] for x, y, c in blobs(erode(pink, 3), 20))
    # filled circles: 3 px erosion, fragments cut by the pink line merged; if a square hides part of the
    # disc, the centre is taken from the two edges that stay visible (right, top) minus the full radius
    e = blobs(erode(nv, 3), 20)
    m3 = erode(nv, 3)
    frag = []
    for x, y, c in e:
        for f in frag:
            if abs(f[0]-x) < 26 and abs(f[1]-y) < 26: f[2].append((x, y)); break
        else: frag.append([x, y, [(x, y)]])
    pts = []
    for x, y, q in frag:
        xs, ys = int(np.mean([a_ for a_, _ in q])), int(np.mean([b_ for _, b_ in q]))
        w = m3[max(0, ys-20):ys+21, max(0, xs-20):xs+21]; yy, xx = np.nonzero(w)
        L, Rr, Tt, Bb = xx.min()+max(0, xs-20), xx.max()+max(0, xs-20), yy.min()+max(0, ys-20), yy.max()+max(0, ys-20)
        pts.append([L, Rr, Tt, Bb])
    D = max(max(b_-a_, d_-c_) for a_, b_, c_, d_ in pts)
    ctr = []
    for L, Rr, Tt, Bb in pts:
        full = (Rr-L >= D-2) and (Bb-Tt >= D-2)
        cx, cy = ((L+Rr)/2, (Tt+Bb)/2) if full else (Rr-D/2, Tt+D/2) if n == "n5b" else (L+D/2, Tt+D/2)
        ctr.append([round(float(fx(cx)), 4), round(float(fy(cy)), 3)])
    res[k+"_filled"] = sorted(ctr)
    if n == "n5a":
        ring = [(x, y, c) for x, y, c in blobs((R < 120) & (G < 120) & (B > 80) & (B-R > 40), 20) if c < 200 and c > 40]
        res[k+"_open"] = sorted([round(float(fx(x)), 4), round(float(fy(y)), 3)] for x, y, c in ring)
json.dump(res, open(out, "w"), indent=1)
for k, v in res.items(): print(k, len(v), v)
