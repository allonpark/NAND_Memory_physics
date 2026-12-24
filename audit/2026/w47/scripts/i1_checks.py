# Checks for item 1 (arXiv 2611.27479 v1). SymPy 1.14.0. Reads i1_figread_out.json (pixel readings of Figs. 4-5).
import json, math, sys, os
import sympy as sp
from sympy.physics import units as u
fr = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "i1_figread_out.json")))
print("sympy", sp.__version__)
K, M = 1024, 1024**2
def H(t): print("\n## "+t)

H("C1 capacity and density (table: 1K=1024, 1M=1024^2)")
w_tier = 512*256; w = w_tier*4*48
print("weights per tier-tile", w_tier, "| 4 tiles x 48 tiers =", w, "=", sp.Rational(w, M), "M (table 24M)")
print("binary M / 5 mm2 =", 24/5, "M/mm2 (4.8M) | decimal", w/5/1e6, "x10^6 /mm2")
print("devices 1024 x 512 x 4 x 48 =", 1024*512*4*48/M, "M; per weight", 1024*512/w_tier)
print("on NAND area 0.25 mm2:", 24/0.25, "M/mm2; area ratio 5/0.25 =", 5/0.25)

H("C2 throughput with units")
ns, mm = u.nanosecond, u.millimeter
ops = 2*w_tier*4
T = u.convert_to(ops/(360*ns), u.second)*u.second
print("2 ops x MACs x 4 tiles / 360 ns =", sp.N(T/1e12, 5), "TOPS (table 2.92); /5 mm2 =", sp.N(T/1e12/5, 4), "(0.58)")
print("one tile only:", sp.N(T/1e12/4, 4), "TOPS")
print("energy per op 1/4.2 TOPS/W =", 1/4.2, "pJ; per MAC (2 ops) =", 2/4.2, "pJ")
print("TOPS/(TOPS/W) = 2.92/4.2 =", 2.92/4.2, "W")
print("one pass over 48 tiers at 360 ns:", 48*0.36, "us (word-line switching time not included)")

H("C3 comparison table: weights / eff. macro area")
for n, a, b, t in (("PCM Nature'23", 8.5*K, 132.5, "66K"), ("PCM NatElec'23", 4*K, 40.7, "28K"), ("RRAM", 64, 16.5, "3.9K"), ("NOR", 76*K, 190, "410K"), ("SRAM", 128, .932, "137K")):
    print(f"{n}: {a/b:.4g}K (table {t}); this work / table value = {4.8*K/float(t[:-1]):.1f}x")
print("area that would give 28K for 4M:", 4*K/28, "mm2")
for n, a, b, t in (("PCM1", 69.6, 132.5, .53), ("PCM2", 63.1, 40.7, 1.55), ("RRAM", .228, 16.5, .014), ("NOR", 16.6, 190, .087), ("SRAM", 1.58, .932, 1.69)):
    print(f"  TOPS/mm2 {n}: {a/b:.4g} (table {t})")

H("C4 input bit weights drawn in Fig. 3: duration x scale-factor")
d, s = (4, 4, 2, 1, 1, 1, 1), (16, 8, 8, 8, 4, 2, 1)
print([a*b for a, b in zip(d, s)], "sum", sum(a*b for a, b in zip(d, s)), "| integration", sum(d), "t instead of 127 t")

H("C5 WideResNet mapping")
L = [("Conv0",27,16,1,[48]),("Conv1",144,128,1,[47]),("Conv2",1152,128,2,range(37,40)),("Conv3",1152,128,2,range(37,40)),("Conv4",1152,128,2,range(40,43)),
 ("Conv5",1152,256,2,range(34,37)),("Conv6",2304,256,2,range(19,24)),("Conv7",2304,256,2,range(24,29)),("Conv8",2304,256,2,range(29,34)),("Conv9",2304,512,1,range(37,47)),
 ("Conv10",4608,512,1,range(1,19)),("Conv11",4608,512,1,range(19,37)),("Conv12",4608,512,2,range(1,19)),("Sc1",16,128,1,[37]),("Sc2",128,256,1,[47]),("Sc3",256,512,2,[43,44]),("FC",512,100,2,[40])]
tot = sum(a*b for _, a, b, _, _ in L); used = {(t, k) for *_, t, r in L for k in r}
print("layers", len(L), "weights", tot, "=", round(tot/1e6, 3), "x10^6 (CIFAR-100 head); CIFAR-10 head", round((tot-512*90)/1e6, 3))
for n, a, b, t, r in L:
    need = math.ceil(a/512)*math.ceil(b/256)
    flag = "" if need == len(list(r)) else "  <- differs"
    print(f"  {n}: 4-quadrant need {need} tiers (area {a*b/w_tier:.2f}), listed {len(list(r))}{flag}")
print("tile-tiers used:", len(used), "of", 4*48, "| tile 1:", sum(t == 1 for t, _ in used), "tile 2:", sum(t == 2 for t, _ in used), "| fill", round(tot/(len(used)*w_tier), 3), "| of 24M:", round(tot/w, 3))

H("C6 accuracy gaps")
for n, a, b, c in (("CIFAR-10", 96.39, 96.02, 95.96), ("CIFAR-100", 79.8, 77.5, 76.57)):
    se = lambda p: 100*math.sqrt(p/100*(1-p/100)/10000)
    print(f"{n}: gap {a-c:.2f} (Conv0 in SW {a-b:.2f}); binomial SE for 10,000 test images (assumed) sw {se(a):.2f}, hw {se(c):.2f}; unpaired SE of gap {math.hypot(se(a), se(c)):.2f}; ratio {(a-c)/math.hypot(se(a), se(c)):.1f}")

H("C7 Fig. 4 bottom: 48 tiers (pixel reading)")
t = [round(x) for x, _ in fr["fig4_tier_sigma"]]; y = [v for _, v in fr["fig4_tier_sigma"]]
assert t == list(range(1, 49))
lab = {1: 2.84, 10: 2.33, 20: 2.51, 30: 2.51, 40: 2.51, 48: 2.69}
print("reading minus printed label:", {k: round(y[k-1]-v, 3) for k, v in lab.items()})
n = 48; m = sum(y)/n; sd = math.sqrt(sum((v-m)**2 for v in y)/(n-1))
tm = sum(t)/n; sxx = sum((a-tm)**2 for a in t); sl = sum((a-tm)*(v-m) for a, v in zip(t, y))/sxx
res = [v-m-sl*(a-tm) for a, v in zip(t, y)]; se = math.sqrt(sum(r*r for r in res)/(n-2)/sxx)
r1 = sum((y[i]-m)*(y[i+1]-m) for i in range(n-1))/sum((v-m)**2 for v in y)
print(f"mean {m:.3f} %, sd {sd:.3f} (rel {sd/m:.3f}), min {min(y)} (tier {t[y.index(min(y))]}), max {max(y)} (tier {t[y.index(max(y))]})")
print(f"slope {sl:.5f} +/- {se:.5f} %/tier (iid SE); over 47 tiers {47*sl:.3f} +/- {47*se:.3f} %; lag-1 autocorrelation {r1:.2f} (iid SE {1/math.sqrt(n):.2f})")
print(f"sampling-only rel. spread for N normal samples: N=256 {1/math.sqrt(512):.3f}; N that would give the observed spread {1/(2*(sd/m)**2):.0f}")
print("ratio of printed lines w3/w4: Fig.4", round(3.79/1.39, 2), "Fig.5", round(4.06/1.48, 2), "| quantiser step ratios: 7/3 =", round(7/3, 2), ", 15/7 =", round(15/7, 2), ", 2")
eb = lambda s_, a, b: 3+math.log(a/s_)/math.log(a/b)
print("log-interpolated weight bits: Fig.4 mean", round(eb(m, 3.79, 1.39), 2), "worst", round(eb(max(y), 3.79, 1.39), 2), "best", round(eb(min(y), 3.79, 1.39), 2))

H("C8 Fig. 5 top: time implied by the TOPS/mm2 axis, t = 2*131072*4/(5 mm2 * x)")
tt = lambda x: ops/5e12/x*1e9
sq, fl, op = (fr["TOPS_mm2_"+k] for k in ("squares", "filled", "open"))
wsq, wfl = (fr["TOPS_W_"+k] for k in ("squares", "filled"))
lsq = [1164, None, 856, None, 548, 471, 394, 317]; lfl = [478, 419, 360, 282, 243]
for nme, P, W, LB in (("square", sq, wsq, lsq), ("filled circle", fl, wfl, lfl)):
    for (x, sg), (xw, sw), l in zip(P, W, LB):
        dt = tt(x)*0.0007/x
        print(f"  {nme}: label {l} ns, axis {x:.4f} -> {tt(x):.0f} +/- {dt:.0f} ns; sigma {sg:.2f} %; {xw:.2f} TOPS/W; power {5*x/xw:.3f} W; w-bits {eb(sg, 4.06, 1.48):.2f}; sigma/x8w3 {sg/4.06:.2f}")
pw = [5*x/xw for (x, _), (xw, _) in zip(sq+fl, wsq+wfl)]
print(f"  implied power range {min(pw):.2f}-{max(pw):.2f} W while time changes {tt(sq[0][0])/tt(fl[-1][0]):.1f}x")
print("  discard vs retain (quadrature difference, %):", [(round(a[0], 3), a[1], b[1], round(math.sqrt(a[1]**2-b[1]**2), 2)) for a, b in zip(op, fl)])
print("  Fig.4 mean normalised:", round(m/3.79, 3), "-> Fig.5 equivalent sigma", round(m/3.79*4.06, 2), "% (squares: 1164 ns gives", sq[0][1], ")")

H("C9 squares: sigma^2 = A + B/t^p (least squares, pixel readings)")
assert len(sq) == len(wsq) == 8 and len(fl) == len(wfl) == 5
def fit(p):
    X = [(tt(x)/1000)**-p for x, _ in sq]; Y = [s_**2 for _, s_ in sq]; n = len(X)
    mx, my = sum(X)/n, sum(Y)/n; b = sum((a-mx)*(c-my) for a, c in zip(X, Y))/sum((a-mx)**2 for a in X); a0 = my-b*mx
    rms = math.sqrt(sum((math.sqrt(max(a0+b*x_, 0))-s_)**2 for x_, (_, s_) in zip(X, sq))/n)
    return a0, b, rms
for p in (1, 1.5, 2):
    a0, b, rms = fit(p); print(f"  p={p}: A={a0:.3f}, B={b:.3f}; floor sqrt(A) = {math.sqrt(a0) if a0 > 0 else float('nan'):.2f} %; rms misfit {rms:.3f} %; floor / x8w4 (1.48) = {math.sqrt(max(a0,0))/1.48:.2f}")

H("C10 conductance error if ALL of sigma were independent weight error (upper bound, quantiser convention unknown)")
for nme, st in (("+/-3 levels, step 1/3", 1/3), ("two's complement, step 1/4", 1/4), ("sign + 3-bit magnitude, step 1/7", 1/7)):
    print(f"  {nme}: rms {100*m/3.79*st/math.sqrt(12):.1f} % of full scale")
print("  16 equally spaced levels: spacing", round(100/15, 2), "% , half spacing", round(100/30, 2), "%")

H("C11 coaxial relations (symbolic, not from source)")
r, rt, rg, ri, ro, Q, eps, Vwl, Vt, B, Rp = sp.symbols("r r_t r_g r_i r_o Qp epsilon V_WL V_t B R_p", positive=True)
E = Q/(2*sp.pi*eps*r)
print("  dV_i =", sp.simplify(sp.integrate(E, (r, ri, ro))-Q/(2*sp.pi*eps)*sp.log(ro/ri)), "(residual vs Q'/(2 pi eps) ln(ro/ri))")
dVt = sp.integrate(E, (r, rt, rg)); print("  |dVt| for trapped line charge at r_t, one dielectric out to the gate:", sp.simplify(dVt))
thin = sp.series(sp.log(1+sp.Symbol('x')), sp.Symbol('x'), 0, 3); print("  ln(1+x), x=t/r_t:", thin)
Gc = B*(Vwl-Vt); Gs = 1/(1/Gc+Rp); s_ = Rp/(1/Gc+Rp)
print("  residual dlnG_s/dVt + (1-s)/(V_WL-V_t):", sp.simplify(sp.diff(sp.log(Gs), Vt)+(1-s_)/(Vwl-Vt)))
print("  residual dlnG_s/dlnR_p + s:", sp.simplify(Rp*sp.diff(sp.log(Gs), Rp)+s_))

H("C12 pass-bias duty of an unselected tier (inference, tiers used evenly and continuously)")
print("  47/48 =", round(47/48, 4), "; MVMs in 1 s at 360 ns:", f"{1/360e-9:.3g}")
