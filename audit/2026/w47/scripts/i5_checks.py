"""Checks for item 5. SymPy 1.14.0. Inputs: numbers printed in the paper (text, Table 1) and pixel readings in i5_figread_out.json."""
import json, os, math, sympy as sp, mpmath as mp
from sympy.physics.units import convert_to, volt, farad, coulomb, centimeter, nanometer, second, ampere, micro, pico, meter, milli
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "i5_figread_out.json")))
p = print; q = sp.Float("1.602176634e-19"); e0 = sp.Float("8.8541878188e-14")  # C ; F/cm (CODATA 2022)
p("sympy", sp.__version__)
ORD = ["DP", "1/8/1", "2/6/2", "3/4/3", "4/2/4", "RP"]
MW = dict(zip(ORD, (5.0, 5.7, 7.3, 9.3, 9.1, 8.7))); NT = dict(zip(ORD, (1.35, 1.64, 2.03, 2.26, 2.21, 2.11)))

p("\n[C1] area, breakdown current density, stress time")
A = sp.pi * (sp.Rational(1, 100) * centimeter) ** 2; Acm = float(sp.N(A / centimeter**2))
p(" A =", Acm, "cm2 ; J at 1e-3 A =", round(1e-3 / Acm, 2), "A/cm2 ; compliance 0.042 A =", round(.042 / Acm, 0), "A/cm2")
p(" 1e4 cycles x 10 ms per polarity =", sp.Rational(10**4 * 10, 1000), "s")

p("\n[C2] Eq.(1): Nt = Cox*MW/(q*A); implied Cox/A vs Fig.8 accumulation C")
Cs, dV, As, qs = sp.symbols("C dV A q", positive=True); Nt = Cs * dV / (qs * As)
u = Nt.subs({Cs: farad, dV: volt, As: centimeter**2, qs: coulomb}); p(" unit check:", sp.simplify(convert_to(u, [centimeter, coulomb, volt]).subs(farad, coulomb / volt)))
for k in ORD:
    c = NT[k] * 1e13 * float(q) / MW[k]; cf = R.get("8C_" + k); g = R["9a_" + k][-1][1]
    p(f" {k:6s} MW {MW[k]} V Nt(text) {NT[k]} Nt(Fig.9a) {g:.2f} e13 | implied Cox/A {c*1e6:.3f} uF/cm2 = {c*Acm*1e12:.1f} pF | Fig.8 C {cf} pF" + (f" -> Nt {cf*1e-12*MW[k]/float(q)/Acm/1e13:.2f} e13" if cf else ""))
p(" 1/8/1 with Fig.9a Nt: implied C", round(R["9a_1/8/1"][-1][1] * 1e13 * float(q) / 5.7 * Acm * 1e12, 1), "pF")
p(" eps0*A/C [nm of vacuum]:", {k: round(float(e0) * Acm / (R['8C_' + k] * 1e-12) * 1e7, 3) for k in ("DP", "2/6/2", "3/4/3", "RP")})
def kHf(C, kAl, t=(12., 10.)): return t[1] / (float(e0) * Acm / (C * 1e-12) * 1e7 - t[0] / kAl)
for kA in (8., 9.): p(f" effective k(HfO2) if k(Al2O3)={kA}, 12/10 nm:", {k: round(kHf(R['8C_' + k], kA), 1) for k in ("DP", "2/6/2", "3/4/3", "RP")})

p("\n[C3] is the window saturated at +-10 V? (Fig.8e readings, V)")
F8 = {"DP": (1.76, 3.11), "1/8/1": (2.32, 3.59), "2/6/2": (4.61, 5.80), "3/4/3": (3.2, 5.19), "4/2/4": (3.82, 5.89), "RP": (4.23, 6.14)}
for k in ORD: p(f"  {k:6s} +-6 {F8[k][0]:.1f}  +-8 {F8[k][1]:.1f}  +-10 {MW[k]} ; slope 6->8 {(F8[k][1]-F8[k][0])/2:.2f}, 8->10 {(MW[k]-F8[k][1])/2:.2f} V per V")
def welch(m1, s1, m2, s2, n=3):
    a, b = s1**2/n, s2**2/n; se = math.sqrt(a+b); nu = (a+b)**2/(a*a/(n-1)+b*b/(n-1)); t = (m1-m2)/se
    P = float(mp.betainc(nu/2, .5, 0, nu/(nu+t*t), regularized=True))
    tc = float(mp.findroot(lambda x: mp.betainc(nu/2, .5, 0, nu/(nu+x*x), regularized=True) - .05, 2.8))
    return m1-m2, se, nu, P, tc*se
SD = {"DP": .60, "3/4/3": .48, "RP": .54, "4/2/4": .57}   # half error bars at +-10 V, Fig.8e
for a, b in (("3/4/3", "RP"), ("3/4/3", "4/2/4"), ("3/4/3", "DP")):
    d, se, nu, P, h = welch(MW[a], SD[a], MW[b], SD[b]); p(f"  Welch {a} - {b}: {d:.1f} V, se {se:.2f}, nu {nu:.1f}, p {P:.3g}, 95% CI +-{h:.1f} V (n=3 each, SD read from figure)")

p("\n[C4] charge-centroid factor for Eq.(1): dVFB = Q * (distance centroid->gate / eps), planar")
tT, tC, tB, kA, kH, x = sp.symbols("t_T t_C t_B k_A k_H x", positive=True)
tot = (tT + tB)/kA + tC/kH; cen = tB/kA + tC/(2*kH); fac = sp.simplify(tot/cen); p(" N_true/N_Eq1 (centroid at mid-CTL) =", fac)
ks = {8.: kHf(R["8C_3/4/3"], 8.), 9.: kHf(R["8C_3/4/3"], 9.)}
for a, h in ks.items():
    s = {tT: 2, tC: 10, tB: 10, kA: a, kH: h}
    p(f"  k_A {a}, k_H {h:.2f}: mid {float(fac.subs(s)):.2f}; tunnel-side edge {float((tot/(tB/kA+tC/kH)).subs(s)):.2f}; blocking-side edge {float((tot/(tB/kA)).subs(s)):.2f}")

p("\n[C5] breakdown vs +-10 V operation")
for k in ("DP", "2/6/2", "3/4/3", "RP"):
    L = [v for v in R["10b_rank_" + k] if v is not None]; n = len(L); y = [math.log(-math.log(1-(i+.5)/15)) for i, v in enumerate(R["10b_rank_" + k]) if v is not None]
    S = sorted(L); below = sum(v < math.log(10) for v in L)
    fit = lambda X, Y: (sum((a-sum(X)/len(X))*(b-sum(Y)/len(Y)) for a, b in zip(X, Y)) / sum((a-sum(X)/len(X))**2 for a in X))
    b1 = fit(L, y); b2 = fit(S, y); eta = math.exp(sum(S)/n - sum(y)/n/b2)
    p(f"  {k:6s} markers {n}, |VBD| {math.exp(S[0]):.1f}-{math.exp(S[-1]):.1f} V, below 10 V: {below}/{n}; in rank order (tolerance 0.003 in ln|V|): {all(L[i+1] >= L[i] - .003 for i in range(n-1))}; slope as plotted {b1:.1f}, after sorting {b2:.1f}; 10 V / weakest = {10/math.exp(S[0]):.2f}")
p("  drawn fit lines, end points (eye): DP (2.092,-1.84)-(2.371,1.50):", round((1.50+1.84)/(2.371-2.092), 1), "; 2/6/2 (2.434,-3.9)-(2.595,1.4):", round(5.3/.161, 1))
p("  Fig.10a |BDV| DP(black)", R["10a_DP"][0][-1], " 1/8/1(green)", R["10a_1/8/1"][0][-1], "; text DP -8.4, 1/8/1 -7.6")
p("  exp of text ln limits:", [round(math.exp(v), 1) for v in (2.09, 2.37, 2.43, 2.60, 2.55, 2.63, 2.74, 2.81)])
p("  asymptotic rel. SD of a Weibull slope, n=15:", round(math.sqrt(6)/math.pi/math.sqrt(15), 3), "-> 44 +-", round(44*math.sqrt(6)/math.pi/math.sqrt(15), 1))
p("  RP J at +10,+15 V (Fig.10a):", [f"{10**R['10a_RP'][1][v]:.1e}" for v in ("10", "15")], "A/cm2 (text about 3e-6); 1/8/1 at +12,+15 V:", [f"{10**R['10a_1/8/1'][1][v]:.1e}" for v in ("12", "15")])

p("\n[C6] endurance (text values), window P-E")
E = {"DP": (2.1, -1.6, .6, -.1), "1/8/1": (2.4, -1.8, .6, -.4), "3/4/3": (3.7, -3.1, 3.3, -2.1), "4/2/4": (3.5, -3.0, 3.0, -2.4), "RP": (3.5, -3.3, 2.4, -2.8)}
for k, (a, b, c, d) in E.items(): p(f"  {k:6s} {a-b:.1f} -> {c-d:.1f} V, kept {100*(c-d)/(a-b):.0f} %, lost {(a-b)-(c-d):.1f} V")
p("  Fig.11a readings at 1e3 cycles: 3/4/3 3.8+2.8 = 6.6 V -> 5.4 V in the last decade (1.2 of 1.4 V total loss); RP 3.0+3.28 = 6.3 -> 5.2; DP 1.9+0.5 = 2.4 -> 0.7")

p("\n[C7] retention: text '10-year' values vs the drawn lines")
yr = sp.Float(10 * 365.25 * 86400); p("  10 y =", yr, "s ; log10(10y/1e4 s) =", round(float(sp.log(yr/10**4, 10)), 2), "decades")
T = {"1/8/1": (.97, -.90), "3/4/3": (3.37, -2.6), "4/2/4": (2.58, -1.54)}
for k in ORD:
    (_, a4, a10, sa, *_), (_, b4, b10, sb, *_) = R["11b_fit_" + k]; s = f"  {k:6s} 1e4 s {a4:+.2f}/{b4:+.2f} (window {a4-b4:.2f}); 10 y {a10:+.2f}/{b10:+.2f} (window {a10-b10:.2f}, {100*(a10-b10)/(a4-b4):.0f} % of 1e4 s); slopes {sa:+.3f}/{sb:+.3f} V/dec"
    if k in T: s += f" | text {T[k][0]:+.2f}/{T[k][1]:+.2f} (window {T[k][0]-T[k][1]:.2f}), reached on the line at 10^{4+(T[k][0]-a4)/sa:.1f} / 10^{4+(T[k][1]-b4)/sb:.1f} s"
    p(s)

p("\n[C8] coaxial vs planar, same layers 2/10/10 nm on channel radius r0; rho = r0/22 nm (dimensionless sweep, not a product)")
r, r0, Q, eps = sp.symbols("r r0 Q epsilon", positive=True); a, b = sp.symbols("a b", positive=True)
Ei = Q/(2*sp.pi*eps*r); dVi = sp.integrate(Ei, (r, a, b)); p(" dV_i =", sp.simplify(sp.logcombine(dVi - Q/(2*sp.pi*eps)*sp.log(b/a), force=True)) == 0, "(matches Q'/(2 pi eps) ln(b/a))")
def coax(rho, kA_, kH_):
    R0 = 22*rho; R1, R2, R3 = R0+2, R0+12, R0+22; ln = math.log
    S = ln(R1/R0)/kA_ + ln(R2/R1)/kH_ + ln(R3/R2)/kA_; pl = 12/kA_ + 10/kH_
    ET = (1/(kA_*R0*S))/(1/(kA_*pl)); EB = (1/(kA_*R2*S))/(1/(kA_*pl))
    # volume charge n uniform: window = n * int_{R1}^{R2} r' [ln(R2/r')/kH + ln(R3/R2)/kA] dr'  (planar: int [ (R2-r')/kH + 10/kA ])
    I = lambda lo, hi: mp.quad(lambda z: z*(ln(R2/z)/kH_ + ln(R3/R2)/kA_), [lo, hi]); Ip = lambda lo, hi: mp.quad(lambda z: (R2-z)/kH_ + 10/kA_, [lo, hi])
    W = float(I(R1, R2)/Ip(R1, R2)); area = lambda lo, hi: (hi**2-lo**2)/(R2**2-R1**2)
    sh = [float(I(l, h)/I(R1, R2)) for l, h in ((R1, R1+3), (R1+3, R1+7), (R1+7, R2))]
    lev = lambda z: z*(ln(R2/z)/kH_ + ln(R3/R2)/kA_)/((R2-z)/kH_ + 10/kA_)
    return ET, EB, W, area(R1, R1+3), area(R1+7, R2), sh, lev(R1+5)
for kA_, kH_ in ks.items():
    I0 = lambda lo, hi: (hi-lo)*10/kA_ + ((10-lo)**2-(10-hi)**2)/2/kH_
    p(f" k_A {kA_}, k_H {kH_:.2f} (fitted to 121 pF); planar MW shares RP3/DP4/RP3: {[round(I0(l,h)/I0(0,10),3) for l,h in ((0,3),(3,7),(7,10))]}; planar E(Al2O3) at 10 V, no trapped charge, no band bending: {10/(kA_*(12/kA_+10/kH_))*10:.2f} MV/cm")
    for rho in (.5, 1, 2, 4, 100):
        ET, EB, W, ai, ao, sh, lv = coax(rho, kA_, kH_); p(f"  rho {rho}: E_T(r0) x{ET:.2f}, E_B(inner) x{EB:.2f}, E_T/E_B {ET/EB:.2f}; MW per uniform volume charge x{W:.2f}; per sheet at mid-CTL x{lv:.2f}; volume share inner/outer RP {ai:.2f}/{ao:.2f}; MW shares {[round(z,2) for z in sh]}")
R0s = sp.symbols("R0", positive=True); lim = sp.limit(R0s*sp.log((R0s+b)/(R0s+a)), R0s, sp.oo); p(" planar limit r0*ln((r0+b)/(r0+a)) ->", lim)

p("\n[C9] small arithmetic")
p("  AFM reductions Ra, Rq:", round(100*(1-.137/.203), 1), round(100*(1-.183/.354), 1), "%")
for t in (28, 31, 30.4): p(f"  Bragg d({t} deg) = {1.5406/(2*math.sin(math.radians(t/2))):.3f} A", end=";")
p(); p("  Table 1 cycles x single-mode GPC [nm]:", {k: round((c1*.74+c2*1.05)/10, 2) for k, (c1, c2) in {"DP": (0, 95), "1/8/1": (28, 76), "2/6/2": (54, 57), "3/4/3": (82, 38), "4/2/4": (108, 19), "RP": (135, 0)}.items()})
p("  Nt per CTL volume, 2.26e13/1e-6 cm =", 2.26e13/1e-6, "cm-3 (uniform, Eq.(1) charge)")
p("  TEM: arrow 166 px vs 10 nm bar", R["7bar_a"], R["7bar_b"], "px ->", round(1660/R["7bar_a"], 1), round(1660/R["7bar_b"], 1), "nm (labels 10.86, 10.99; ellipsometry 9.96, 9.99); arrow ends read by eye")
p("  Plasma-on time per nm: DP 200 W x 2 s / 0.105 nm; RP 2600 W x 15 s / 0.074 nm; source-energy ratio per nm =", round((2600*15/.074)/(200*2/.105), 0), "(source power, not dose at the wafer)")
