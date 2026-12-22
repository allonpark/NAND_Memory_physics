"""Item 2: approximate pixel reading of Figs. 2a and 3 (embedded images, native resolution).
Usage: python -I i2_figread.py <dir with extracted embedded images>.  NOT digitized source data."""
import sys, numpy as np
from PIL import Image
D = sys.argv[1]
def load(f): return np.asarray(Image.open(f"{D}/{f}").convert("RGB")).astype(int)
def frame(a, x0, x1, y0, y1):
    """dark-pixel fraction to locate the frame lines"""
    dark = (a.sum(2) < 200)
    print(" dark columns:", [i for i in range(a.shape[1]) if dark[y0:y1, i].mean() > .8])
    print(" dark rows   :", [i for i in range(a.shape[0]) if dark[i, x0:x1].mean() > .8])
def curve(mask, X, xs, rows):
    out = {}
    for v in xs:
        c = int(round(X(v))); ys = [y for y in range(*rows) if mask[y, c]]
        if ys: out[v] = (min(ys), max(ys))
    return out
# --- Fig 2a
a = load("im_p4_99.jpeg"); print("Fig2a frame"); frame(a[:640], 200, 660, 130, 540)
x0, x2, yt, yb = 182.5, 678.5, 114.5, 556.5     # V=0, V=2, 1e-3, 1e-18
X = lambda v: x0 + (x2 - x0) * v / 2; Y = lambda y: -3 - 15 * (y - yt) / (yb - yt)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
orange = (r > 190) & (g > 90) & (g < 170) & (b < 100)
print("Fig2a section (2), orange branch: V, log10 I")
pts = []
for v in np.arange(0.84, 1.421, 0.02):
    c = int(round(X(v))); ys = [y for y in range(250, 380) if orange[y, c]]
    if ys:
        # lowest contiguous run (label text sits above the line)
        run = [ys[-1]]
        for y in ys[-2::-1]:
            if run[-1] - y <= 1: run.append(y)
            else: break
        L = Y(np.mean(run)); pts.append((v, L)); print(f"  {v:.2f} {L:.2f} (run {len(run)} px)")
# drop label-text hits: isolated points > 0.5 decade off the neighbours
pts = [q for i, q in enumerate(pts) if abs(q[1] - np.median([k[1] for k in pts[max(0, i-3):i+4]])) < 0.5]
print("  kept:", [round(q[0], 2) for q in pts])
# --- Fig 3
a = load("im_p5_125.png"); print("Fig3 frame"); frame(a, 120, 600, 90, 460)
x0, x5, yt, yb = 131., 612., 72.5, 472.5
X = lambda v: x0 + (x5 - x0) * v / 5; Y = lambda y: -3 - 15 * (y - yt) / (yb - yt)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
blue = (b > 180) & (r < 120) & (g < 120); red = (r > 180) & (g < 90) & (b < 90); blk = (r < 90) & (g < 90) & (b < 90)
def upper(mask, v, rows):
    c = int(round(X(v))); ys = [y for y in range(*rows) if mask[y, c]]
    if not ys: return None
    run = [ys[0]]
    for y in ys[1:]:
        if y - run[-1] <= 1: run.append(y)
        else: break
    return Y(np.mean(run))
def avgpower(p):
    p = sorted(p); V = np.array([q[0] for q in p]); I = 10 ** np.array([q[1] for q in p])
    vv = np.linspace(V[0], V[-1], 2001); ii = 10 ** np.interp(vv, V, np.log10(I))
    return np.trapezoid(vv * ii, vv) / (vv[-1] - vv[0]), V[0], V[-1]
for name, m, lo in (("TRAM(blue)", blue, .55), ("biristor(red)", red, 1.33)):
    p = [(round(v, 3), upper(m, v, (76, 330))) for v in np.arange(lo, lo + .4001, .02)]
    p = [q for q in p if q[1] is not None]
    print(name, " ".join(f"{v:.2f}:{L:.2f}" for v, L in p)); P, lo_, hi_ = avgpower(p)
    print(f"  arithmetic mean of V*I over {lo_:.2f}-{hi_:.2f} V = {P*1e12:.3g} pW")
p = [(0.80, np.log10(4.5e-12))] + [q for q in pts if q[0] <= 1.201]
P, lo_, hi_ = avgpower(p); print(f"ours (Fig 2a) mean V*I over {lo_:.2f}-{hi_:.2f} V = {P*1e12:.3g} pW")
i12 = [q[1] for q in pts if abs(q[0]-1.2) < .005]; i142 = pts[-1]
if i12: print(f"end-point slope 0.80-1.20 V: {400/(i12[0]-np.log10(4.5e-12)):.0f} mV/dec")
print(f"end-point slope 0.80-{i142[0]:.2f} V: {1e3*(i142[0]-.8)/(i142[1]-np.log10(4.5e-12)):.0f} mV/dec")

p2 = [(0.76, np.log10(4.5e-12)-0.04/0.151)] + p
q2 = [q for q in p2 if q[0] <= 1.161]
P, lo_, hi_ = avgpower(q2); print(f"ours, window starting at V_LD2: {lo_:.2f}-{hi_:.2f} V = {P*1e12:.3g} pW")
i09 = [q[1] for q in pts if abs(q[0]-0.9) < .005][0]
print(f"local slope 0.80-0.90 V: {100/(i09-np.log10(4.5e-12)):.0f} mV/dec")
# --- Fig 6 lower panels: horizontal levels
a = load("im_p8_144.png"); print("Fig6 frame"); frame(a[300:540], 115, 290, 25, 205); frame(a[300:540], 880, 1395, 25, 205)
sub = a[300:540]; dk = (sub.sum(2) < 200)
rows = [i for i in range(sub.shape[0]) if dk[i, 880:1395].mean() > .8]; yt, yb = min(rows), max(rows)
Y = lambda y: -3 - 15 * (y - yt) / (yb - yt)
grey = (abs(sub[..., 0]-sub[..., 1]) < 15) & (abs(sub[..., 1]-sub[..., 2]) < 15) & (sub[..., 0] > 90) & (sub[..., 0] < 170)
redm = (sub[..., 0] > 180) & (sub[..., 1] < 90) & (sub[..., 2] < 90)
def lev(m, c): 
    ys = [y for y in range(yt+3, yb-3) if m[y, c]]
    return (Y(np.mean(ys)), len(ys)) if ys else None
print("Fig6b read-0 plateau (col 990..1015):", [lev(grey, c) for c in (985, 1000, 1015)])
print("Fig6b hold after read-0 (cols 1100,1200,1350):", [lev(grey, c) for c in (1100, 1200, 1350)])
rowsL = [i for i in range(sub.shape[0]) if dk[i, 115:290].mean() > .8]; ytL, ybL = min(rowsL), max(rowsL)
YL = lambda y: -3 - 15 * (y - ytL) / (ybL - ytL)
# hold line = longest horizontal red run; read-1 trace = grey pixels below the legend text (row > ytL+42 unless rising edge)
best = max(range(ytL+3, ybL-3), key=lambda y: redm[y, 452:520].sum())
print(f"Fig6a hold line row {best}: log10 I = {YL(best):.2f}")
print("Fig6a read-1 trace, t(ns): log10 I (grey, lowest run)")
X6 = lambda c: (c - 466.5) / ((638 - 466.5) / 30)     # t=0 tick to t=30 frame edge
for c in range(526, 586, 4):
    ys = [y for y in range(ytL+3, ybL-3) if grey[y, c]]
    if not ys: continue
    run = [ys[-1]]
    for y in ys[-2::-1]:
        if run[-1] - y <= 2: run.append(y)
        else: break
    print(f"  {X6(c):.1f}: {YL(np.mean(run)):.2f} ({len(run)} px)")
# --- Fig 4b / 5b / 2d band edges: E_C of both states
a = load("im_p6_134.png"); sub = a
y_of = lambda y0, y1, y: None
print("Fig4b E_C columns (native px), dark and grey rows between y=90 and 260:")
for c in (640+int(x/2) for x in (650, 670, 690, 710)):
    d = [y for y in range(140, 215) if a[y, c].sum() < 200]; g = [y for y in range(140, 188) if abs(a[y, c, 0]-190) < 25 and abs(a[y, c, 0]-a[y, c, 2]) < 10]
    e = lambda L: (224 - np.mean(L)) / 89.25          # 0 eV tick at row 224, +1 eV at row 134.75
    print(f"  E_C grey(0) {e(g):.2f} eV, dark(1) {e(d):.2f} eV, shift {e(g)-e(d):.2f} eV")
    print("  col", c, "dark", d, "grey", g)
# --- Fig 2a HRS (blue) at 0.8 V
a = load("im_p4_99.jpeg"); bl = (a[..., 2] > 170) & (a[..., 0] < 110) & (a[..., 1] < 110)
c = int(round(182.5 + 496*0.8/2)); ys = [y for y in range(440, 520) if bl[y, c]]
print("Fig2a HRS at 0.80 V: log10 I =", round(-3 - 15*(np.mean(ys)-114.5)/442, 2), ys)
