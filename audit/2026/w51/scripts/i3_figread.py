# Reads Fig. 1 (raster) of the arXiv comment by colour. Usage: python -I i3_figread.py <pdf>
# Heights are relative to each curve's own pre-edge level; reading error about 1-2 px.
import sys, io, json, fitz, numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
d = fitz.open(sys.argv[1])
xref = d[0].get_images()[0][0]
im = np.array(Image.open(io.BytesIO(d.extract_image(xref)['image'])).convert('RGB')).astype(int)
H, W, _ = im.shape
print('image', W, H)
dark = (im.sum(2) < 200)
cols = np.where(dark.sum(0) > 0.8*dark.sum(0).max())[0]
rows = np.where(dark.sum(1) > 0.8*dark.sum(1).max())[0]
L, R, T, B = cols.min(), cols.max(), rows.min(), rows.max()
print('frame', L, R, T, B)
# x ticks: dark pixels just inside the lower axis
prof = dark[B-7:B-3, L+3:R-3].sum(0)
t = np.where(prof >= 3)[0] + L + 3
groups = np.split(t, np.where(np.diff(t) > 3)[0]+1)
tc = [g.mean() for g in groups if len(g)]
print('tick centres px', tc)
json_t = [x for x in tc]
def cal(ticks):
    p = np.polyfit(ticks, [395, 400, 405, 410], 1); return p
gray = (abs(im[:,:,0]-im[:,:,1]) < 12) & (abs(im[:,:,1]-im[:,:,2]) < 12) & (im.sum(2) < 600)
dash = np.where(gray[int(H*0.45):int(H*0.9), L+4:R-4].sum(0) > 60)[0] + L + 4
print('dashed line columns', dash)
np.save(sys.argv[2], im) if len(sys.argv) > 2 else None
if len(tc) == 4:
    p = cal(tc); eV = lambda x: p[0]*x+p[1]; px = lambda e: (e-p[1])/p[0]
    print('eV per px', p[0])
    print('dashed eV', sorted(set(np.round(eV(dash), 2))))
    ref = {'Sc': (102,194,165), 'Sc2O3': (252,141,98), 'AlN': (141,160,203)}
    out = {}
    for n, c in ref.items():
        m = (abs(im-np.array(c)).sum(2) < 60)
        m[:, :int(px(396.9))] = False           # removes the coloured labels' left part? labels lie below curves
        xs, ys = [], []
        prev = None
        for x in range(int(px(397.2)), R-2):
            y = np.where(m[:, x])[0]
            if len(y) == 0: continue
            g = np.split(y, np.where(np.diff(y) > 2)[0]+1)
            c0 = [k.mean() for k in g]
            yy = c0[0] if prev is None else min(c0, key=lambda v: abs(v-prev))   # follow the curve, not the label
            prev = yy; xs.append(eV(x)); ys.append(yy)
        xs, ys = np.array(xs), np.array(ys)
        base = np.median(ys[xs < 397.9]); h = base-ys
        out[n] = [xs.round(3).tolist(), h.round(2).tolist()]
        pk = [(round(xs[i],2), round(h[i],1)) for i in range(4, len(h)-4) if h[i] == h[max(0,i-12):i+13].max() and h[i] > 8]
        print(n, 'range', xs.min().round(1), xs.max().round(1), 'local maxima (eV, px)', pk)
        print('   height at 403.1, 407.5:', np.interp([403.1, 407.5], xs, h).round(1))
    json.dump(out, open('i3_figread_out.json', 'w'))
