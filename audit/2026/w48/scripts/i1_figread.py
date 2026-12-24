"""Fig. 10(a),(b) marker centroids from the raster embedded in the PDF (page 15). arg1 = pdf path. Run: python -I"""
import sys, pymupdf, numpy as np
d = pymupdf.open(sys.argv[1]); p = d[14]
pix = pymupdf.Pixmap(d, p.get_images(full=True)[0][0])
a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n).astype(int)
s = 2200/1500
red = (a[..., 0] > 200) & (a[..., 1] < 90) & (a[..., 2] < 90)
xpos = [15 + 30*i for i in range(10)]
def tick(y0, col):               # centre row of black major tick just inside left axis
    seg = a[y0-14:y0+15, col-3:col+4].mean(axis=(1, 2)); w = np.clip(160-seg, 0, None)
    return y0-14 + (w*np.arange(len(seg))).sum()/w.sum()
def panel(name, ticks, off, half):
    (v1, y1), (v2, y2) = ticks
    Y1, Y2 = tick(int(round((y1+off)*s)), int(185*s)), tick(int(round((y2+off)*s)), int(185*s))
    out = []
    for x in xpos:
        cx = (194 + (1328-194)*x/280)*s
        col = red[int(min(Y1, Y2)-half):int(max(Y1, Y2)+10), int(cx-20):int(cx+21)]
        rows = col.sum(axis=1); r = np.where(rows > 0.6*rows.max())[0].mean() + int(min(Y1, Y2)-half)
        out.append(v1 + (r-Y1)*(v2-v1)/(Y2-Y1))
    out = np.array(out); m = out.mean()
    print(name, "values (a.u.) at 15..285 um from anode:", np.round(out, 1))
    print("  mean %.1f  max/min %.2f" % (m, out.max()/out.min()), " ratio to mean:", np.round(out/m, 2))
    return out, m
A, mA = panel("Fig10a w1", [(200, 127), (0, 500.5)], 0, 45)
print("  anode-half mean / cathode-half mean = %.2f ; anode-end area / mean = %.2f" % (A[:5].mean()/A[5:].mean(), A[0]/mA))
B, mB = panel("Fig10b n2", [(120, 65.5), (0, 456)], 1050/1.4667, 130)
base = B[:7].mean()
print("  far-field mean of 7 areas (15-195 um) = %.1f; peak/base %.2f; 255 um /base %.2f; 285 um /base %.2f" % (base, B[7]/base, B[8]/base, B[9]/base))
print("  median of 10 = %.1f; 255/median %.2f; 285/median %.2f" % (np.median(B), B[8]/np.median(B), B[9]/np.median(B)))
print("  excess at 225 um = %.0f ; deficit at 255+285 um = %.0f ; ratio %.2f" % (B[7]-base, 2*base-B[8]-B[9], (B[7]-base)/(2*base-B[8]-B[9])))
