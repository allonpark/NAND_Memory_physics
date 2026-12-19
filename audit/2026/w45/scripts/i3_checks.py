"""Item 3 checks (W45): fluorine surface treatment of the interfacial layer in planar HZO Si-FeFETs.

Run with the project venv (SymPy 1.14.0):  python -I i3_checks.py
Inputs are only (a) numbers printed in the source text/figure annotations and
(b) approximate pixel readings of rendered figures produced by i3_figread.py
(listed explicitly below as FIG_READ, not digitized data). Units carried with
sympy.physics.units. Background coaxial derivations are labelled as such and do
not come from the source.
"""
import sys
import math
import sympy as sp
from sympy.physics import units as u

sys.stdout.reconfigure(encoding="utf-8")
print("sympy", sp.__version__)


def q(expr, unit):
    """numeric value of expr expressed in unit (unit given as a sympy units expression)"""
    val = u.convert_to(expr / unit, [u.meter, u.kilogram, u.second, u.ampere])
    return sp.N(val, 6)


uA = u.ampere / 10**6
uS = u.siemens / 10**6
pJ = u.joule / 10**12
us = u.second / 10**6


def hdr(s):
    print("\n" + "=" * 8 + " " + s)


# ---------------------------------------------------------------- C1
hdr("C1 nominal average field quoted by the source (planar V/t, authors' 'nominal')")
V = sp.Rational(65, 10) * u.volt
t_stack = (10 + sp.Rational(15, 10)) * u.nanometer
E = V / t_stack
print("6.5 V / (10 nm + 1.5 nm) =", q(E, 10**6 * u.volt / u.centimeter), "MV/cm  (source: ~5.65 MV/cm)")

# ---------------------------------------------------------------- C2
hdr("C2 0 V leakage ratio (Fig. 5c averages, 10 devices each)")
I_ref = 34 * uA
I_fst = sp.Rational(8, 10) * uA
print("34 uA / 0.8 uA =", sp.N(I_ref / I_fst), "(source: ~x40)")
# by-eye envelope of Fig. 5c points (min..max), FIG_READ, not a GUM interval
ref_lo, ref_hi, fst_lo, fst_hi = 2.0e-5, 4.7e-5, 0.6e-6, 1.0e-6
print("envelope ratio (by-eye Fig. 5c extremes): %.0f .. %.0f" % (ref_lo / fst_hi, ref_hi / fst_lo))

# ---------------------------------------------------------------- C3
hdr("C3 constant-current Vt criterion vs 0 V current (LVT branch)")
W, L = 40 * u.micrometer, 10 * u.micrometer
I_crit = sp.Rational(1, 10**7) * u.ampere * (W / L)
print("I_crit = 1e-7 A x W/L =", q(I_crit, uA), "uA (Fig. 6c dashed line labelled 4x10^-7 A)")
print("FST average I(VG=0) / I_crit =", sp.N(I_fst / I_crit))
print("=> if Id rises monotonically with VG at the same VD (0.1 V), Id(0 V) > I_crit means LVT < 0 V")
FIG5A_FST_LVT = -0.054   # V, FIG_READ: crossing of 4e-7 A on the FST LVT branch (Fig. 5a, 600 dpi)
FIG5A_FST_I0 = 6.1e-7    # A, FIG_READ: FST LVT branch at VG = 0 (dashed marker line overlaps; arrow drawn near 5e-7)
print("Fig. 5a reading: FST LVT ~ %+.2f V, Id(0 V) ~ %.1e A" % (FIG5A_FST_LVT, FIG5A_FST_I0))

# ---------------------------------------------------------------- C4
hdr("C4 read energy E = V_D * I_PSC * t_read and the implied read conductance")
VD = sp.Rational(1, 10) * u.volt
tr = 10 * us
for name, I in (("REF", 40 * uA), ("FST", 1 * uA)):
    print(name, "E =", q(VD * I * tr, pJ), "pJ ; G = I/VD =", q(I / VD, uS), "uS")
Gmax = {"REF": 78, "FST": 35}   # uS, Fig. 9c table (LTP/LTD extraction), read VG 1.5 V, VD 0.1 V
Gmin = {"REF": sp.Rational(98, 100), "FST": sp.Rational(38, 100)}
for k in Gmax:
    print(k, "Gmax*VD =", sp.N(Gmax[k] * sp.Rational(1, 10)), "uA ; Gmax/Gmin =", sp.N(Gmax[k] / Gmin[k], 4))
print("REF/FST read-current ratio: Fig.5e pulse LVT = 40 ; Fig.9c Gmax =", sp.N(sp.Rational(78, 35), 3))
FIG5A_I15 = {"REF": 1.02e-4, "FST": 1.49e-5}   # A, FIG_READ: DC LVT branch at VG = 1.5 V (Fig. 5a)
print("Fig. 5a DC LVT branch at 1.5 V (FIG_READ): REF %.1e A, FST %.1e A, ratio %.1f"
      % (FIG5A_I15["REF"], FIG5A_I15["FST"], FIG5A_I15["REF"] / FIG5A_I15["FST"]))
print("FST LVT-type currents at nominally VG 1.5 V / VD 0.1 V: DC %.1f uA, pulse read 1 uA, LTP Gmax 3.5 uA"
      % (FIG5A_I15["FST"] * 1e6))

# ---------------------------------------------------------------- C5
hdr("C5 update energy and synaptic table arithmetic")
print("201/141 =", sp.N(sp.Rational(201, 141), 4), "(source: ~x1.43)")
print("asymmetry |aP - aD|: REF", abs(sp.Rational(16, 100) - sp.Rational(-125, 100)),
      " FST", abs(sp.Rational(36, 100) - sp.Rational(-42, 100)), "(Fig. 9c: 1.41, 0.78)")

# ---------------------------------------------------------------- C6
hdr("C6 MW arithmetic")
print("Fig. 5d averages 1.67 - 1.12 =", sp.Rational(167, 100) - sp.Rational(112, 100), "V (text: ~0.5 V)")
print("Fig. 6c labels 0.2 + 0.3 =", sp.Rational(5, 10), "V total LVT shift (text: +0.2 then +0.3 V)")
# FIG_READ Fig. 6c (800 dpi): constant-current crossings at 4e-7 A from marker centroids
f6 = {"REF": (-0.49, 0.72), "FST-30 s": (-0.207, 1.467), "FST-60 s": (0.158, 2.37)}
lab = {"REF": 1.2, "FST-30 s": 1.4, "FST-60 s": 1.9}
for k, (lvt, hvt) in f6.items():
    print(f"Fig.6c {k:8s}: LVT {lvt:+.2f} V, HVT {hvt:+.2f} V, MW {hvt - lvt:.2f} V (label ~{lab[k]} V)")
print("LVT shifts from crossings: %.2f V and %.2f V (labels 0.2, 0.3)"
      % (f6["FST-30 s"][0] - f6["REF"][0], f6["FST-60 s"][0] - f6["FST-30 s"][0]))
print("dotted guide lines (FIG_READ): -0.48, -0.18, +0.18 V -> shifts 0.30, 0.36 V")
print("HVT shifts from crossings: %.2f V and %.2f V"
      % (f6["FST-30 s"][1] - f6["REF"][1], f6["FST-60 s"][1] - f6["FST-30 s"][1]))
print("Fig. 7b labels: REF MW 1.2 -> 0.7 V (%.0f%%), FST 1.8 -> 1.45 V (%.0f%%) after 1e8 cycles"
      % (100 * (0.7 - 1.2) / 1.2, 100 * (1.45 - 1.8) / 1.8))

# ---------------------------------------------------------------- C7
hdr("C7 Fig. 8 pulse-scheme labels: number of steps implied by start/stop/step")
for k, (a, b, s) in {"REF LTP": (1.2, 2.0, 0.020), "REF LTD": (-3.6, -1.0, 0.020),
                     "FST LTP": (2.8, 4.4, 0.032), "FST LTD": (-5.0, -2.2, 0.056)}.items():
    n = (sp.Rational(str(b)) - sp.Rational(str(a))) / sp.Rational(str(s))
    print(f"{k}: |{b} - ({a})| / {s} = {abs(n)} steps -> {abs(n) + 1} pulses (Fig. 9c: 50 states; Fig. 8 axis 50+50 pulses)")

# ---------------------------------------------------------------- C8
hdr("C8 retention (Fig. 7d, 25 C): pixel readings and log-time extrapolation")
ten_y = (10 * 365.25 * 24 * 3600)
print("10 years = %.4e s, log10 = %.3f ; extrapolation beyond 1e5 s = %.0fx (%.2f decades)"
      % (ten_y, math.log10(ten_y), ten_y / 1e5, math.log10(ten_y / 1e5)))
# Review round 1 (2026-12-20): re-read on the embedded page-10 image at its native ~300 dpi with
# i3_figread_native.py, referenced to the major tick labelled 0 (axis scale), NOT to the grey dashed
# line. In the FST panel the dashed line sits +0.050 V above tick 0 (REF panel +0.030 V, Fig. 7b
# +0.019 V). The earlier (r0) FST readings were referenced to the dashed line and are superseded.
# x pixel -> log10 t: decade ticks every 81.22 px from 10^0 at col 1227 (native image)
xs = [1225, 1280, 1305, 1361, 1388, 1441, 1465, 1524, 1549, 1605, 1629]   # FST ring apex columns
lt = [(x - 1227) / 81.22 for x in xs]
print("marker log10 t (nominal 1, 5, 10, 50, ... 1e5 s):", ", ".join("%.2f" % v for v in lt))
FIG7D = {  # V relative to tick 0, FIG_READ (i3_figread_native.py; ring centre at apex column)
    "FST LVT": [0.111, 0.082, 0.067, 0.067, 0.037, 0.015, 0.015, 0.007, 0.007, -0.037, -0.074],
    "FST HVT": [1.707, 1.707, 1.692, 1.692, 1.729, 1.751, 1.766, 1.811, 1.833, 1.848, 1.863],
    "REF LVT": [-0.498, -0.498, -0.498, -0.498, -0.498, -0.535, -0.535, -0.579, -0.601, -0.624, -0.646],
    "REF HVT": [0.704, 0.748, 0.748, 0.770, 0.800, 0.830, 0.867, 0.881, 0.896, 0.919, 0.933],
}
LINE10Y = {"FST LVT": -0.163, "FST HVT": 2.041, "REF LVT": -0.780, "REF HVT": 1.106}  # drawn line at the 10 y position
DASH_OFFSET_FST = 0.050   # V, dashed line above tick 0 (FST panel)
U_READ = 0.02             # V, standard reading uncertainty assigned to one marker centre (half-pixel edges + tick centre;
                          # 1 px = 0.015 V); rectangular-type judgement, not a statistical estimate
X, Y = sp.symbols("X Y")
fits = {}
for k, ys in FIG7D.items():
    n = len(ys)
    mx, my = sum(lt) / n, sum(ys) / n
    b = sum((a - mx) * (c - my) for a, c in zip(lt, ys)) / sum((a - mx) ** 2 for a in lt)
    a0 = my - b * mx
    fits[k] = (a0, b)
    print(f"{k}: fit V = {a0:+.3f} {b:+.4f}*log10(t)  -> V(1e5 s) {a0 + 5 * b:+.3f}, V(10 y) {a0 + b * math.log10(ten_y):+.3f}"
          f"  (drawn line at 10 y: {LINE10Y[k]:+.3f})")
a0, b = fits["FST LVT"]
print("FST LVT fitted zero crossing (tick-0 reference) at t = 10^%.2f s" % (-a0 / b))
# linearized propagation of an independent U_READ on every reading into the crossing log10 t* = -a0/b
ysym = sp.symbols("y0:%d" % len(lt))
n = len(lt)
mx = sum(lt) / n
Sxx = sum((x - mx) ** 2 for x in lt)
bs = sum((x - mx) * yy for x, yy in zip(lt, ysym)) / Sxx
as_ = sum(ysym) / n - bs * mx
tstar = -as_ / bs
subs = dict(zip(ysym, FIG7D["FST LVT"]))
grad = [sp.diff(tstar, yy).subs(subs) for yy in ysym]
u_t = math.sqrt(sum(float(g) ** 2 for g in grad)) * U_READ
u_b = math.sqrt(1 / Sxx) * U_READ
print("  slope %.4f +/- %.4f V/decade (1 sigma, reading only); log10 t* = %.2f +/- %.2f (1 sigma, reading only)"
      % (b, u_b, -a0 / b, u_t))
# a common shift of all readings (reference choice) moves the crossing by -shift/b decades
for sh in (-0.02, +0.02):
    print("  common reference shift %+.2f V -> log10 t* = %.2f" % (sh, -(a0 + sh) / b))
print("  if the dashed line were taken as 0 V instead (all readings %.3f V lower): crossing at 10^%.2f s;"
      " this reference is NOT used, the dashed line is an annotation drawn off the tick scale"
      % (DASH_OFFSET_FST, -(a0 - DASH_OFFSET_FST) / b))
# crossing in the readings themselves (no fit): last non-negative and first negative marker
idx = next(i for i, v in enumerate(FIG7D["FST LVT"]) if v < 0)
print("  readings: last >= 0 at 10^%.2f s (%+.3f V), first < 0 at 10^%.2f s (%+.3f V)"
      % (lt[idx - 1], FIG7D["FST LVT"][idx - 1], lt[idx], FIG7D["FST LVT"][idx]))
print("  markers at 10^3.7-10^4 s (+0.007 V) are within U_READ of 0 V; first marker clearly < 0 (> 1.5 U_READ): 10^%.2f s"
      % lt[-1])
for grp in ("FST", "REF"):
    h, l = FIG7D[grp + " HVT"], FIG7D[grp + " LVT"]
    print(f"{grp} MW: 1 s {h[0] - l[0]:.2f} V, 1e5 s {h[-1] - l[-1]:.2f} V, drawn 10 y {LINE10Y[grp + ' HVT'] - LINE10Y[grp + ' LVT']:.2f} V")
    print(f"{grp} drift over 1 s -> 1e5 s: HVT {h[-1] - h[0]:+.2f} V, LVT {l[-1] - l[0]:+.2f} V")
FIG7B_FST_LVT = [-0.006, 0.032, 0.013, 0.032, 0.071, 0.065, 0.091, 0.149, 0.259]  # V vs tick 0, cycles 10^0..10^8
print("Fig. 7b FST LVT (FIG_READ, tick 0; dashed line there +0.019 V): cycle 1 %+.3f V, 1e4 %+.3f V, 1e8 %+.3f V"
      % (FIG7B_FST_LVT[0], FIG7B_FST_LVT[4], FIG7B_FST_LVT[-1]))
# Fig. 7c: overlapping markers; only the cluster's outer edges are measured (marker height ~0.21 V)
for name, top, bot in (("pristine", 0.272, -0.095), ("after 1e7 cycles", 0.278, 0.031)):
    print("Fig. 7c FST LVT %s: outer edges %+.3f .. %+.3f V -> marker centres roughly %+.2f .. %+.2f V (+/-0.03 V, overlap)"
          % (name, top, bot, bot + 0.105, top - 0.105))

# ---------------------------------------------------------------- C9
hdr("C9 BACKGROUND (not from source): coaxial electrostatics")
r, r0, r1, r2, Qp, eps, epsI, epsF = sp.symbols("r r0 r1 r2 Qp epsilon epsilon_IL epsilon_FE", positive=True)
E_r = Qp / (2 * sp.pi * eps * r)
dV = sp.integrate(E_r, (r, r0, r1))
print("Gauss: E(r) =", E_r, "; integral r0..r1 =", sp.simplify(dV))
# fixed sheet sigma at the channel interface r0; layers IL (r0..r1), FE (r1..r2); linear dielectrics, no volume charge
sig, a_, b_ = sp.symbols("sigma a b", positive=True)   # a = t_IL/r0, b = t_FE/r0
dV_coax = sig * r0 * (sp.log(r1 / r0) / epsI + sp.log(r2 / r1) / epsF)
dV_plan = sig * ((r1 - r0) / epsI + (r2 - r1) / epsF)
ratio = sp.simplify((dV_coax / dV_plan).subs({r1: r0 * (1 + a_), r2: r0 * (1 + a_ + b_)}))
print("|dV_FB| coax/planar (same areal sigma at r0) =", ratio)
g1 = sp.log(1 + a_) / a_
g2 = sp.log((1 + a_ + b_) / (1 + a_)) / b_
wm = (g1 * a_ / epsI + g2 * b_ / epsF) / (a_ / epsI + b_ / epsF)
chk = [float((ratio - wm).subs({a_: a, b_: bb, epsI: 1, epsF: k})) for a in (0.05, 0.5) for bb in (0.2, 1) for k in (1, 7)]
print("ratio - weighted mean (numeric spot checks):", ["%.1e" % c for c in chk])
print("ratio is a weighted mean of g_IL = ln(1+a)/a and g_FE = ln((1+a+b)/(1+a))/b, each < 1")
for a in (sp.Rational(1, 20), sp.Rational(1, 5), sp.Rational(1, 2)):
    for bb in (sp.Rational(1, 5), sp.Rational(1, 2), 1):
        print(f"  a={float(a):.2f} b={float(bb):.2f}: g_IL={float(g1.subs({a_: a})):.3f}"
              f"  g_FE={float(g2.subs({a_: a, b_: bb})):.3f}")
# IL voltage fraction (linear dielectrics, polarization ignored)
x_ = sp.symbols("x", positive=True)
print("ln(1+x) > x/(1+x) for x>0 (so g_IL > 1/(1+a) > g_FE):",
      sp.simplify(sp.diff(sp.log(1 + x_) - x_ / (1 + x_), x_)), "> 0 and equals 0 at x=0")
kap = sp.symbols("kappa", positive=True)  # eps_FE/eps_IL
f_coax = g1 * a_ / (g1 * a_ + g2 * b_ / kap)
f_plan = a_ / (a_ + b_ / kap)
ok = all(float((f_coax - f_plan).subs({a_: a, b_: bb, kap: k})) > 0
         for a in (0.02, 0.1, 0.5) for bb in (0.1, 0.5, 2) for k in (1, 5, 20))
print("IL voltage fraction coax > planar on grid a,b,kappa:", ok)

# ---------------------------------------------------------------- C10
hdr("C10 ENGINEERING_INFERENCE scale: planar sheet charge for a rigid 0.5 V shift (sheet at Si/IL, linear stack)")
eps0 = 8.8541878128e-12 * u.farad / u.meter
qe = 1.602176634e-19 * u.coulomb
EOT = 1 * u.nanometer
dVF = sp.Rational(1, 2) * u.volt
n_s = dVF * sp.Float("3.9") * eps0 / (qe * EOT)
print("sigma/q = dV*3.9*eps0/(q*EOT) =", q(n_s, 1 / u.centimeter**2), "cm^-2 per (0.5 V, EOT 1 nm); scales as dV/EOT")
print("(EOT of the stack is not given in the source; this is a scaling relation, not a source value)")

# ---------------------------------------------------------------- C11
hdr("C11 ENGINEERING_INFERENCE: average gate current implied by the update energy E = (1/N) sum V_G,i I_G,i t_write,i")
tw = 1 * us   # pulse width shown in Fig. 8 (1 us)
area = W * (10 * u.micrometer)   # channel area W x L = 400 um^2 (gate overlap area not given: assumption)
for k, (E_upd, vmin, vmax) in {"REF": (141, 1.0, 3.6), "FST": (201, 2.2, 5.0)}.items():
    Eq_ = E_upd * pJ
    I_hi = Eq_ / (sp.Float(vmin) * u.volt * tw)
    I_lo = Eq_ / (sp.Float(vmax) * u.volt * tw)
    J_lo = u.convert_to(I_lo / area, u.ampere / u.centimeter**2)
    print(f"{k}: E {E_upd} pJ, |V_G| {vmin}..{vmax} V -> mean I_G {q(I_lo, uA)} .. {q(I_hi, uA)} uA ;"
          f" lower-bound J over W*L = {sp.N(J_lo / (u.ampere / u.centimeter**2), 3)} A/cm^2")
print("(order-of-magnitude bound; tens of uA over a 400 um^2 gate implies >~10 A/cm^2, i.e. displacement"
      " (capacitive + switching) current rather than DC leakage is likely included in the measured I_G)")
