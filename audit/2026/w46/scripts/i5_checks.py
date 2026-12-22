"""Checks for item 5. SymPy 1.14.0. Inputs: numbers printed in the KITopen preprint, and vector-figure readings in i5_figread_out.json."""
import json, os, sympy as sp
from sympy.physics.units import convert_to, ohm, ampere, volt, second, joule, watt, micro, milli, henry
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "i5_figread_out.json")))
f6, f7, f8, f9 = (R[k] for k in ("fig6", "fig7", "fig8", "fig9"))
p = lambda *a: print(*a)
kB = sp.Float("8.617333262e-5")  # eV/K (exact SI-derived)
p("sympy", sp.__version__)

p("\n[C1] static RDS,on ratio")
p(" text 42/9.6 =", round(42/9.6, 3), "(source: approximately 4.5); 1/4.5 of 42 =", round(42/4.5, 2))
for k in ("SS", "HS"):
    d = f7[k]; p(f" Fig.7 {k}: {d['R_at_Tmax']:.2f} @ {d['Tmax']:.1f} K -> {d['R_at_Tmin']:.2f} @ {d['Tmin']:.1f} K, ratio {d['R_at_Tmax']/d['R_at_Tmin']:.2f}; min {d['Rmin']:.2f}; gaps {d['T_gaps_gt5K']}")

p("\n[C2] Fig.6 cross-check, 2.0-2.5 us window")
t = f6["ID_ticks_y"][:5]; per5 = (t[4] - t[0]) / 4
for k, lab in (("RT", "296 K"), ("CT", "85 K")):
    I = (t[4] - f6["ID_poly_y_window"][k]) / per5 * 5; V = f6["VDSon_window_V"][k]
    f6[k] = V / I * 1e3; p(f" {lab}: V={V:.4f} V, I={I:.3f} A, R={V/I*1e3:.2f} mohm")
p(f" ratio {f6['RT']/f6['CT']:.2f}")

p("\n[C3] which temperature: coldest plotted point and drift")
p(" coldest Fig.7 point SS/HS [K]:", round(f7["SS"]["Tmin"], 1), round(f7["HS"]["Tmin"], 1), "; coolant LN2 77 K; labels 85 K (Fig.6), 100 K (Fig.9)")
b = f7["HS"]["slope_90_115_mohm_per_K"]; p(f" HS slope 90-115 K = {b:.4f} mohm/K; HS mean at 98-102 K = {f7['HS']['R_binned']['100']:.2f} mohm")
for k in ("50_HS", "100_HS", "50_SS", "100_SS"):
    d = f9[k]; dr = d["drift_mohm_per_min"] * 32.7
    p(f" Fig.9 {k}: fitted drift over 32.7 min = {dr:.2f} mohm -> {dr/b:.0f} K equivalent (HS slope)")
for k in ("50_HS", "100_HS"):
    d = f9[k]; p(f" {k}: equivalent T at phase I {100+(d['R_I']-f7['HS']['R_binned']['100'])/b:.0f} K, end of III {100+(d['R_IIIend']-f7['HS']['R_binned']['100'])/b:.0f} K (linear, below 90.8 K extrapolated); R_IIIend {d['R_IIIend']:.2f} vs coldest Fig.7 HS mean(90-94 K) {f7['HS']['R_binned']['92']:.2f}")
print(" split at the coldest plotted HS point (90.8 K); line through the 98-102 K mean with the 90-115 K slope")
Tm = f7["HS"]["Tmin"]; Rm = f7["HS"]["R_binned"]["100"] + (Tm - 100) * b
print(f"  line value at {Tm:.1f} K = {Rm:.2f} mohm; lowest plotted HS value in Fig.7 = {f7['HS']['Rmin']:.2f} mohm")
for k in ("50_HS", "100_HS"):
    d = f9[k]; T0 = 100 + (d["R_I"] - f7["HS"]["R_binned"]["100"]) / b
    p(f"  {k}: in range {T0:.1f} -> {Tm:.1f} K = {T0-Tm:.1f} K; below range (EXTRAPOLATION_ONLY) {(Rm-d['R_IIIend'])/b:.1f} K; R_IIIend {d['R_IIIend']:.2f} mohm is below every plotted Fig.7 HS value: {d['R_IIIend'] < f7['HS']['Rmin']}")
# linear uncertainty propagation dT = dR/b, assumed rel. u(b)=20 %, u(dR)=0.05 mohm
dR, B_, u1, u2 = sp.symbols("dR b u1 u2", positive=True); g = dR / B_
uc = sp.sqrt((g.diff(dR) * u1) ** 2 + (g.diff(B_) * u2) ** 2)
for k in ("50_HS", "100_HS"):
    x = {dR: -f9[k]["drift_mohm_per_min"] * 32.7, B_: b, u1: .05, u2: .2 * b}
    p(f"  dT({k}) = {float(g.subs(x)):.1f} +- {float(uc.subs(x)):.1f} K (k=1, assumed u)")

p("\n[C4] sheet-resistance model R = L/(W q n mu): Delta n/n0 = R0/R1 - 1 if mu, L, W, contacts unchanged")
L, W, q, n0, n1, mu = sp.symbols("L W q n0 n1 mu", positive=True)
r0, r1 = L/(W*q*n0*mu), L/(W*q*n1*mu)
p(" symbolic (n0-n1)/n0 - (1 - R0/R1) =", sp.simplify((n0-n1)/n0 - (1 - r0/r1)))
def norm(R0, R1): return (R1-R0)/R0, 1 - R0/R1
for v in ("50", "100", "150", "200"):
    for m in ("SS", "HS"):
        d = f8[f"{v}_{m}"]; a, c = norm(d["R_I"], d["R_IIend"])
        p(f" RT {v} V {m}: R_I {d['R_I']:.1f}, R_II {d['R_IIend']:.1f}, dR {d['dR_II']:.1f} mohm, dR/R {a*100:.0f} %, n loss {c*100:.0f} %; last-5-min rise {d['II_last5min_rise']:.2f}; end III above I {d['unrecovered']:.1f} mohm ({d['unrecovered_frac']*100:.0f} %)")
for v in ("50", "100"):
    d = f9[f"{v}_SS"]; s = (d["step_on_detrended"] - d["step_off_detrended"]) / 2; d["step"] = s; a, c = norm(d["R_I"], d["R_I"] + s)
    rt = f8[f"{v}_SS"]
    p(f" CT {v} V SS: step {s:.2f} mohm, dR/R {a*100:.1f} %, n loss {c*100:.1f} %; suppression absolute x{rt['dR_II']/s:.0f}, normalized x{(rt['dR_II']/rt['R_I'])/a:.0f}")
p(f" static-R factor contained in absolute suppression (100 V SS): {f8['100_SS']['R_I']/f9['100_SS']['R_I']:.2f}")

p("\n[C5] bias-synchronous steps in Fig.9 (common-slope lines, white-noise SE; correlated drift not included)")
for k in ("50_SS", "100_SS", "50_HS", "100_HS"):
    d = f9[k]; p(f" {k}: on {d['step_on_detrended']:+.2f} +- {d['step_on_se_white']:.2f}, off {d['step_off_detrended']:+.2f} +- {d['step_off_se_white']:.2f} mohm; point scatter {d['sd_successive']:.3f}; mean {d['mean_all']:.2f}; half range {d['range_pm']:.2f}")
p(f" SS-HS mean offset in Fig.9: 50 V {f9['50_SS']['mean_all']-f9['50_HS']['mean_all']:+.2f}, 100 V {f9['100_SS']['mean_all']-f9['100_HS']['mean_all']:+.2f} mohm; = {(f9['50_SS']['mean_all']-f9['50_HS']['mean_all'])/b:.0f} and {(f9['100_SS']['mean_all']-f9['100_HS']['mean_all'])/b:.0f} K of HS slope")

p("\n[C6] hard-switching increment")
for T in ("92", "150", "200", "250", "293"):
    h, s = f7["HS"]["R_binned"][T], f7["SS"]["R_binned"][T]; p(f" Fig.7 {T} K: HS-SS = {h-s:.2f} mohm = {(h-s)/s*100:.0f} % of SS")
for v in ("50", "100", "150", "200"):
    h, s = f8[f"{v}_HS"], f8[f"{v}_SS"]; p(f" Fig.8 {v} V: HS-SS phase I {h['R_I']-s['R_I']:+.1f}, end II {h['R_IIend']-s['R_IIend']:+.1f}; difference of dR_II {h['dR_II']-s['dR_II']:+.1f} mohm")

p("\n[C7] time constants at RT (Fig.8)")
import math
xs, ys = [], []
for v in ("50", "100", "150", "200"):
    for m in ("SS", "HS"):
        d = f8[f"{v}_{m}"]; tf = d["tail_fit"]
        p(f" {v} V {m}: t63 rise {d['t_rise_0.632']:.2f} min, t50 fall {d['t_fall_0.5']:.2f} min, prompt drop fraction {(d['R_IIend']-d['R_III_first'])/d['dR_II']*100:.0f} %, tail tau {tf['tau_min']:.1f} [{tf['tau_range_rms+10pct'][0]}, {tf['tau_range_rms+10pct'][1]}] min, tail amplitude {tf['B']:.1f} mohm ({tf['B']/d['dR_II']*100:.0f} %)")
    xs.append(math.log(float(v))); ys.append(math.log(f8[f"{v}_SS"]["t_rise_0.632"]))
mx, my = sum(xs)/4, sum(ys)/4; p(f" log-log slope of t63 rise (SS) vs V: {sum((a-mx)*(c-my) for a,c in zip(xs,ys))/sum((a-mx)**2 for a in xs):.2f} (descriptive, 4 points); ratio 50 V/200 V rise {f8['50_SS']['t_rise_0.632']/f8['200_SS']['t_rise_0.632']:.1f}, fall t50 {f8['50_SS']['t_fall_0.5']/f8['200_SS']['t_fall_0.5']:.0f}, tail {f8['50_SS']['tail_fit']['tau_min']/f8['200_SS']['tail_fit']['tau_min']:.1f}")

p("\n[C8] thermal emission tau_e = exp(Ea/kT)/(gamma sigma T^2)")
Ea, T1, T2, k, gs = sp.symbols("E_a T1 T2 k gs", positive=True)
tau = lambda T: sp.exp(Ea/(k*T))/(gs*T**2); rat = sp.simplify(tau(T2)/tau(T1)); p(" tau(T2)/tau(T1) =", rat)
for E in (.05, .1, .2, .3, .5):
    p(f" Ea={E} eV: 296->100 K x{float(rat.subs({Ea:E,k:kB,T1:296,T2:100})):.2e}; 100->85 K x{float(rat.subs({Ea:E,k:kB,T1:100,T2:85})):.2e}; 100->77 K x{float(rat.subs({Ea:E,k:kB,T1:100,T2:77})):.2e}")
p(" T^2 factor alone 296->100 K:", round((296/100)**2, 2))
Emin = kB*sp.log(sp.Float(15)/sp.Float(6.4))/(sp.Rational(1,100)-sp.Rational(1,296)); p(f" Ea that moves a 6.4 min RT tail to 15 min at 100 K without T^2 factor: {float(Emin)*1e3:.0f} meV")

p("\n[C9] pulse energy and duty")
for r in (42, 9.6):
    Epulse = convert_to((10*ampere)**2*sp.Rational(str(r))*milli*ohm*5*micro*second, joule); 
    e = 100*r*1e-3*5e-6; p(f" I^2 R t at {r} mohm: {e*1e6:.1f} uJ per pulse, average over 7 s {e/7*1e6:.2f} uW; unit check {sp.simplify(Epulse/joule).evalf(3)} J")
p(f" t_fw/t_idle = {1e-6/7:.1e}; phase II bias duty in HS vs phase I exposure ratio = {7/1e-6:.0e}; samples in 15 min at 7 s = {15*60/7:.0f}")

p("\n[C10] coaxial background (not from the source)")
Q, eps, r, ri, ro, rc, rt, rg = sp.symbols("Q eps r r_i r_o r_c r_t r_g", positive=True)
p(" integral E dr - Q/(2 pi eps) ln(ro/ri) =", sp.simplify(sp.expand_log(sp.integrate(Q/(2*sp.pi*eps*r), (r, ri, ro)) - Q/(2*sp.pi*eps)*sp.log(ro/ri), force=True)))
w = sp.log(rg/rt)/sp.log(rg/rc)
for x in (1, 2, 5): p(f" r_c/t={x}, sheet mid-dielectric: lever arm {float(w.subs({rc:x, rt:x+sp.Rational(1,2), rg:x+1})):.3f} vs planar 0.500")
