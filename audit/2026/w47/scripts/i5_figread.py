"""Pixel readings of Figs. 8, 9a, 10a, 10b, 11a, 11b (publisher images from the Europe PMC open-access package). Usage: python -I i5_figread.py <png_dir>"""
import sys, os, json, numpy as np
from PIL import Image
D = sys.argv[1]; out = {}
load = lambda n: np.asarray(Image.open(os.path.join(D, n + ".png")).convert("RGB")).astype(int)
COL = {"DP": (0,0,0), "RP": (255,0,0), "1/8/1": (0,128,0), "2/6/2": (0,0,255), "3/4/3": (255,0,255), "4/2/4": (0,0,128)}
def mask(a, k, tol=70): return np.abs(a - np.array(COL[k])).sum(2) < tol
def frame(a, x0, x1, frac=.6):
    """long dark horizontal / vertical runs = axes frame"""
    d = (a[:, x0:x1].sum(2) < 200)
    r = np.where(d.mean(1) > frac)[0]; c = np.where(d.mean(0) > frac)[0] + x0
    return r, c
def grp(v):
    g = np.split(v, np.where(np.diff(v) > 2)[0] + 1); return [float(x.mean()) for x in g]
for n in ("g010", "g011"):
    a = load(n); w = a.shape[1]
    for s, (x0, x1) in {"a": (0, w // 2), "b": (w // 2, w)}.items():
        r, c = frame(a, x0, x1); print(n, s, "h-lines", grp(r), "v-lines", grp(c))

def comps(m, minpx=25):
    """4-connected components (numpy only)"""
    m = m.copy(); L = []
    for y0, x0 in zip(*np.where(m)):
        if not m[y0, x0]: continue
        st = [(y0, x0)]; m[y0, x0] = False; P = []
        while st:
            y, x = st.pop(); P.append((y, x))
            for yy, xx in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
                if 0 <= yy < m.shape[0] and 0 <= xx < m.shape[1] and m[yy, xx]: m[yy, xx] = False; st.append((yy, xx))
        if len(P) >= minpx:
            P = np.array(P); L.append((P[:,1].mean(), P[:,0].mean(), len(P), np.ptp(P[:,1])+1, np.ptp(P[:,0])+1))
    return L
lin = lambda p, p0, p1, v0, v1: v0 + (p - p0) * (v1 - v0) / (p1 - p0)
# ---- Fig. 10b: Weibull markers
a = load("g010"); print("Fig10b markers: ln|V|, ln(-ln(1-F)), px, w, h")
for k in ("DP", "RP", "2/6/2", "3/4/3"):
    m = mask(a, k, 110); m[:80] = False; m[557:] = False; m[:, :912] = False; m[:, 1560:] = False
    m[80:210, 1245:] = False   # legend
    out["10b_" + k] = [(round(float(lin(x, 906, 1564, 2, 3)), 3), round(float(lin(y, 76, 561, 4, -4)), 2), n, int(w), int(h)) for x, y, n, w, h in sorted(comps(m), key=lambda t: -t[1])]
    print(k, len(out["10b_" + k])); [print("   ", t) for t in out["10b_" + k]]
# ---- Fig. 10a: |BDV| from the topmost row of each trace, and the current at chosen voltages
print("Fig10a: V at J=0.06 A/cm2 (just below frame top)")
for k in COL:
    m = mask(a, k, 110); row = m[86:92, 124:470].any(0); xs = np.where(row)[0] + 124
    g = [round(float(lin(q, 475.5, 742.5, 0, 15)), 2) for q in grp(xs)] if len(xs) else []
    J = {}
    for v in (-10, 5, 10, 12, 15):
        c = int(round(475.5 + 17.8 * v)); ys = np.where(m[80:558, c-1:c+2].any(1))[0] + 80
        if v > 1: ys = ys[ys > 225]
        J[v] = round(float(lin(ys.mean(), 76, 562, -1, -11)), 2) if len(ys) else None
    print("  ", k, g, "log10J", J); out["10a_" + k] = (g, J)
# ---- Fig. 11b: colour rows at chosen times
b = load("g011"); print("Fig11b VFB shift [V] at t")
X = lambda lt: 890 + lt * 670.5 / 9
for k in COL:
    m = mask(b, k, 110); m[:62] = False; m[552:] = False
    if True: m[250:375, 915:1150] = False
    r = {}
    for lab, lt in (("1e4", 4), ("1e5", 5), ("1e6", 6), ("1e7", 7), ("1e8", 8), ("10y", np.log10(3.15576e8))):
        for sgn in (1, -1):
            pts = []
            for c in range(int(X(lt)) - 16, int(X(lt)) + 17):
                rng = range(62, 300) if sgn > 0 else range(330, 540)
                ys = [y for y in rng if m[y, c]]
                if ys and ys[-1] - ys[0] < 14: pts.append((c, np.mean(ys)))
            if len(pts) > 6:
                p = np.polyfit([q[0] for q in pts], [q[1] for q in pts], 1); y = np.polyval(p, X(lt)); r[f"{lab}{'+' if sgn>0 else '-'}"] = round(float(lin(y, 59, 555, 4, -4)), 2)
    print("  ", k, r); out["11b_" + k] = r

# ---- refinements -------------------------------------------------------
def strict(a, k):
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    return {"DP": a.max(2) < 70, "4/2/4": (B > 95) & (B < 175) & (R < 60) & (G < 60)}.get(k, mask(a, k, 110))
# Fig. 10b by plotting position: Hazen F=(i-0.5)/15 fixes the row, read the marker centre in that row
print("Fig10b by rank (row fixed by F=(i-0.5)/15)")
for k in ("DP", "RP", "2/6/2", "3/4/3"):
    m = strict(a, k); m[:, :912] = False; m[:, 1560:] = False; m[80:210, 1245:] = False
    L = []
    for i in range(1, 16):
        yv = np.log(-np.log(1 - (i - .5) / 15)); py = int(round(76 + (4 - yv) * 485 / 8)); best = None
        for dy in range(-3, 4):
            xs = np.where(m[py + dy])[0]
            if not len(xs): continue
            for q in np.split(xs, np.where(np.diff(xs) > 2)[0] + 1):
                if len(q) >= 8 and (best is None or abs(dy) < best[0]): best = (abs(dy), q.mean(), len(q))
        L.append(None if best is None else round(float(lin(best[1], 906, 1564, 2, 3)), 3))
    out["10b_rank_" + k] = L; print("  ", k, L)
# Fig. 11b: straight line through all dash pixels right of 1e4 s
print("Fig11b straight-line fit of the dashes, value at 1e4 s, 10 y, slope V/dec")
for k in COL:
    m = strict(b, k); m[:62] = False; m[552:] = False; r = []
    for sgn, (r0, r1) in {"+": (62, 290), "-": (340, 535)}.items():
        ys, xs = np.where(m[r0:r1, 1200:1535]); ys = ys + r0; xs = xs + 1200
        v0, v9 = {"DP": ((1.24, .58), (-1.42, -.77)), "RP": ((2.85, 1.85), (-2.58, -2.08))}.get(k, ((0, 0), (0, 0)))[sgn == "-"]   # seed (eye) to reject text/arrow pixels
        if v0: ye = 59 + (4 - (v0 + (xs - X(4)) / (X(9) - X(4)) * (v9 - v0))) * 62; q = np.abs(ys - ye) < 6; xs, ys = xs[q], ys[q]
        for _ in range(6):
            p = np.polyfit(xs, ys, 1); e = np.abs(ys - np.polyval(p, xs)); q = e < max(4, 2 * np.median(e)); xs, ys = xs[q], ys[q]
        v = lambda lt: float(lin(np.polyval(p, X(lt)), 59, 555, 4, -4))
        r.append((sgn, round(v(4), 2), round(v(np.log10(3.15576e8)), 2), round(v(5) - v(4), 3), len(xs), round(float(np.abs(ys - np.polyval(p, xs)).max()), 1)))
    out["11b_fit_" + k] = r; print("  ", k, r)
# Fig. 11b measured markers: 1 s region and 1e4 s from marker column extents (median row)
print("Fig11b markers at 1e4 s (column window +-6 px, median row)")
for k in COL:
    m = strict(b, k); r = []
    for r0, r1 in ((62, 330), (340, 535)):
        c = int(round(X(4))); ys, xs = np.where(m[r0:r1, c-6:c+7]); ys = ys + r0
        if k == "DP": ys = ys[(xs != 6) & (xs != 5) & (xs != 7)]
        r.append(round(float(lin(np.median(ys), 59, 555, 4, -4)), 2) if len(ys) else None)
    out["11b_1e4_" + k] = r; print("  ", k, r)
# Fig. 9a markers
n9 = load("g009"); print("Fig9a", [grp(q) for q in frame(n9, 0, 800)])
r9, c9 = [grp(q) for q in frame(n9, 0, 800)]
for k in COL:
    m = strict(n9, k); m[:int(r9[0]) + 4] = False; m[375:] = False; m[:, :int(c9[0]) + 45] = False; m[:, int(c9[-1]) - 3:] = False
    L = [(round(float(lin(x, 177, 709, 0, 10)), 2), round(float(lin(y, r9[0], r9[-1], 3, 0)), 3)) for x, y, n, w, h in comps(m, 60) if w < 22]
    out["9a_" + k] = L; print("  ", k, L)
# Fig. 8 accumulation capacitance at -10 V
g8 = load("g008"); print("Fig8 accumulation C at VG=-10 V [pF]")
for k, (x0, y0, yc, ct) in {"DP": (115, 64, 525, 160), "RP": (905, 64, 521, 140), "2/6/2": (123, 705, 1166, 160), "3/4/3": (905, 696, 1154, 140)}.items():
    m = mask(g8, "1/8/1", 90); ys = [np.where(m[y0+5:y0+200, c])[0][0] + y0 + 6 for c in range(x0 + 5, x0 + 11) if m[y0+5:y0+200, c].any()]
    out["8C_" + k] = round(float((yc - np.mean(ys)) * ct / (yc - y0)), 1); print("  ", k, out["8C_" + k])
# Fig. 8e markers: rows of each colour near each voltage column (marker is wider than line)
print("Fig8e MW")
m8 = {}
for k in COL:
    m = strict(g8, k); r = []
    for v in (4, 6, 8, 10):
        c = int(round(572 + (v - 2) * 66.6)); sub = m[1390:1850, c-9:c+10]; prof = sub.sum(1)
        ys = np.where(prof >= 7)[0] + 1390
        r.append([round(float(lin(q, 1853, 1407, 0, 10)), 2) for q in grp(ys)] if len(ys) else [])
    out["8e_" + k] = r; print("  ", k, r)
# ---- Fig. 7 scale-bar check: bar length and distance between the dash-dot lines (eye-read line points)
t7 = load("g007"); dk = t7.sum(2) < 120
for lab, (x0, x1) in {"a": (560, 760), "b": (1365, 1560)}.items():
    rows = dk[628:642, x0:x1]; r = rows[rows.sum(1).argmax()]; bar = int(np.where(r)[0].max() - np.where(r)[0].min() + 1)
    print("Fig7", lab, "10 nm bar px", bar); out["7bar_" + lab] = bar
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "i5_figread_out.json"), "w"), indent=1)
