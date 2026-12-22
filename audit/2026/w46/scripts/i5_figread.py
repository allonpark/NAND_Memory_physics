"""Read the vector polylines of Figs. 6, 7, 8, 9 of the KITopen preprint (system Python + PyMuPDF).
Usage: python -I -X utf8 i5_figread.py <pdf> <out.json>   Writes summary numbers only (no curve data)."""
import json, math, statistics as st, sys
import pymupdf

doc = pymupdf.open(sys.argv[1])
P = {n: doc[n - 1].get_drawings() for n in (5, 6, 7)}

def poly(page, idx):
    pts = []
    for it in P[page][idx]["items"]:
        if it[0] == "l":
            if not pts: pts.append((it[1].x, it[1].y))
            pts.append((it[2].x, it[2].y))
    return pts

def grid(page, lo, hi, vertical):
    """gridline coordinates among drawings lo..hi"""
    out = []
    for g in P[page][lo:hi]:
        c, r = g.get("color"), g["rect"]
        if c and abs(c[0] - .69) < .01 and len(g["items"]) == 1:
            if vertical and r.width < .01 and r.height > 20: out.append(r.x0)
            if not vertical and r.height < .01 and r.width > 20: out.append(r.y0)
    return sorted(out)

def cal(pos, vals):
    n = len(pos); assert n == len(vals), (n, len(vals), pos)
    mx, mv = sum(pos) / n, sum(vals) / n
    b = sum((p - mx) * (v - mv) for p, v in zip(pos, vals)) / sum((p - mx) ** 2 for p in pos)
    a = mv - b * mx
    res = max(abs(a + b * p - v) for p, v in zip(pos, vals))
    return (lambda p: a + b * p), res

mean = lambda s, a, b: st.fmean(y for x, y in s if a <= x < b)
def interp(s, x):
    for (x0, y0), (x1, y1) in zip(s, s[1:]):
        if x0 <= x <= x1 and x1 > x0: return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
def slope(s):
    xs, ys = zip(*s); mx, my = st.fmean(xs), st.fmean(ys)
    sxx = sum((x - mx) ** 2 for x in xs); b = sum((x - mx) * (y - my) for x, y in s) / sxx
    rs = [y - my - b * (x - mx) for x, y in s]
    return b, my - b * mx, st.pstdev(rs)
R = {}

# ---------- Fig. 6 (V_DS,on in the 500 ns window 2.0-2.5 us; I_D) ----------
gx = grid(5, 85, 117, True); gy = grid(5, 85, 117, False)[::-1]
fx, e1 = cal(gx, [-1, 0, 1, 2, 3, 4, 5][:len(gx)]); fy, e2 = cal(gy, [-.2, 0, .2, .4, .6, .8])
S = lambda i, f: [(fx(x), f(y)) for x, y in poly(5, i)]
# I_D axis: right-hand axis; printed ticks 0,5,10,15,20 A aligned with 0,25,50,75,100 V? derive from tick marks
ticks = sorted({round(g["rect"].y0, 3) for g in P[5][124:141] if g["rect"].width < 4 and g["rect"].height < .01 and g["rect"].x0 > 500})
R["fig6"] = {"grid_residual": [e1, e2], "ID_ticks_y": ticks}
v = {k: S(i, fy) for k, i in (("RT", 118), ("CT", 119))}
R["fig6"]["VDSon_window_V"] = {k: mean(s, 2.0, 2.5) for k, s in v.items()}
idt = [g["rect"].y0 for g in P[5][126:134]]
R["fig6"]["ID_poly_y_window"] = {k: st.fmean(y for x, y in poly(5, i) if 2.0 <= fx(x) < 2.5) for k, i in (("RT", 124), ("CT", 125))}

# ---------- Fig. 7 ----------
gx = grid(6, 0, 36, True); gy = grid(6, 0, 36, False)[::-1]
R["fig7"] = {"n_vgrid": len(gx), "n_hgrid": len(gy)}
fx, e1 = cal(gx, [75 + 25 * i for i in range(len(gx))]); fy, e2 = cal(gy, [10 + 5 * i for i in range(8)])
f7 = {k: [(fx(x), fy(y)) for x, y in poly(6, i)] for k, i in (("SS", 36), ("HS", 37))}
R["fig7"]["grid_residual"] = [e1, e2]
for k, s in f7.items():
    lo = min(s); hi = max(s)
    R["fig7"][k] = {"n": len(s), "Tmin": lo[0], "R_at_Tmin": lo[1], "Tmax": hi[0], "R_at_Tmax": hi[1],
        "Rmin": min(y for _, y in s), "R_binned": {T: (st.fmean(q) if (q := [y for x, y in s if abs(x - T) <= 2]) else None) for T in (92, 95, 100, 105, 110, 125, 150, 200, 250, 293)},
        "slope_90_115_mohm_per_K": slope([(x, y) for x, y in s if 90 <= x <= 115])[0]}

# ---------- Fig. 8 ----------
gx = grid(6, 45, 78, True); gy = grid(6, 45, 78, False)[::-1]
fx, e1 = cal(gx, [5 * i for i in range(len(gx))]); fy, e2 = cal(gy, [40 + 5 * i for i in range(9)])
R["fig8"] = {"grid_residual": [e1, e2]}
m8 = {"50_HS": 78, "50_SS": 79, "100_HS": 80, "100_SS": 81, "150_HS": 82, "150_SS": 83, "200_HS": 84, "200_SS": 85}
def phases(s, sm=1):
    I = mean(s, 1.5, 2.8); II = mean(s, 16.5, 17.7); IIIs = mean(s, 17.95, 18.4); III = mean(s, 31.5, 33)
    d = {"R_I": I, "R_IIend": II, "R_III_first": IIIs, "R_IIIend": III, "dR_II": II - I, "unrecovered": III - I,
         "unrecovered_frac": (III - I) / (II - I), "II_last5min_rise": II - mean(s, 11.5, 12.7)}
    t0 = 2.9
    for f in (.5, .632, .9):
        tgt = I + f * (II - I); ys = [(x, y) for x, y in s if x >= t0]
        d[f"t_rise_{f}"] = next(x for x, y in ys if y >= tgt) - t0
    ys = [(x, y) for x, y in s if x >= 17.8]
    for f in (.5, .632):
        tgt = II - f * (II - I); h = [x for x, y in ys if y <= tgt]
        d[f"t_fall_{f}"] = (h[0] - 17.8) if h else None
    return d
for k, i in m8.items():
    s = [(fx(x), fy(y)) for x, y in poly(6, i)]
    R["fig8"][k] = {"n": len(s), "t_end": max(s)[0], **phases(s)}
def tail(s):
    """least squares R = A + B exp(-(t-18.5)/tau) over 18.5-32.7 min, tau scanned 0.5-60 min"""
    q = [(x - 18.5, y) for x, y in s if x >= 18.5]; best = None; n = len(q); my = st.fmean(y for _, y in q); prof = []
    for i in range(5, 601):
        tau = i / 10; e = [math.exp(-x / tau) for x, _ in q]; me = st.fmean(e)
        B = sum((u - me) * (y - my) for u, (_, y) in zip(e, q)) / sum((u - me) ** 2 for u in e); A = my - B * me
        rms = math.sqrt(st.fmean((y - A - B * u) ** 2 for u, (_, y) in zip(e, q))); prof.append((tau, rms))
        if best is None or rms < best["rms"]: best = {"tau_min": tau, "A": A, "B": B, "rms": rms}
    ok = [t for t, r in prof if r <= 1.1 * best["rms"]]; best["tau_range_rms+10pct"] = [min(ok), max(ok)]
    return best
for k, i in m8.items(): R["fig8"][k]["tail_fit"] = tail([(fx(x), fy(y)) for x, y in poly(6, i)])
s200 = [(fx(x), 0) for x, y in poly(6, 123)]
R["fig8"]["bias_edges_min"] = sorted({round(x, 2) for x, _ in s200})

# ---------- Fig. 9 ----------
gx = grid(7, 0, 32, True); gy = grid(7, 0, 32, False)[::-1]
fx, e1 = cal(gx, [5 * i for i in range(len(gx))]); fy, e2 = cal(gy, [9 + .5 * i for i in range(9)])
R["fig9"] = {"grid_residual": [e1, e2]}
for k, i in {"50_HS": 32, "50_SS": 33, "100_HS": 34, "100_SS": 35}.items():
    s = [(fx(x), fy(y)) for x, y in poly(7, i)]
    b, a, sd = slope(s)
    # bias-synchronous steps: local means just before/after each edge
    R["fig9"][k] = {"n": len(s), "min": min(y for _, y in s), "max": max(y for _, y in s), "mean_all": st.fmean(y for _, y in s),
        "R_I": mean(s, .3, 2.8), "R_IIstart": mean(s, 3.2, 5.7), "R_IIend": mean(s, 15.2, 17.6), "R_IIIstart": mean(s, 18.2, 20.7), "R_IIIend": mean(s, 30.2, 33),
        "drift_mohm_per_min": b, "resid_sd": sd, "sd_successive": st.pstdev([q[1] - p[1] for p, q in zip(s, s[1:])]) / math.sqrt(2)}
    d = R["fig9"][k]; d["step_on"] = d["R_IIstart"] - d["R_I"]; d["step_off"] = d["R_IIIstart"] - d["R_IIend"]
for k, i in {"50_HS": 32, "50_SS": 33, "100_HS": 34, "100_SS": 35}.items():
    s = [(fx(x), fy(y)) for x, y in poly(7, i)]; d = R["fig9"][k]
    # step at each edge from two parallel straight lines (common slope) fitted in +-2.7 min windows, edge itself excluded
    for nm, t0 in (("on", 2.85), ("off", 17.8)):
        a = [(x - t0, y) for x, y in s if -2.7 < x - t0 < -.15]; b = [(x - t0, y) for x, y in s if .5 < x - t0 < 3.2]
        slp = d["drift_mohm_per_min"]
        ra = [y - slp * x for x, y in a]; rb = [y - slp * x for x, y in b]
        d[f"step_{nm}_detrended"] = st.fmean(rb) - st.fmean(ra)
        d[f"step_{nm}_se_white"] = math.sqrt(st.variance(ra) / len(ra) + st.variance(rb) / len(rb))
    d["around_off_edge"] = [[round(x, 2), round(y, 2)] for x, y in s if 17.3 < x < 19.6][::2] if k == "100_SS" else None
    d["range_pm"] = (d["max"] - d["min"]) / 2
fx, _ = cal(grid(6, 0, 36, True), [75 + 25 * i for i in range(10)])
for k, i in (("SS", 36), ("HS", 37)):
    xs = sorted(fx(x) for x, y in poly(6, i)); R["fig7"][k]["T_gaps_gt5K"] = [[round(a, 1), round(b, 1)] for a, b in zip(xs, xs[1:]) if b - a > 5]
json.dump(R, open(sys.argv[2], "w"), indent=1)
print(json.dumps(R, indent=1))
