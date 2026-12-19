# Item 5 (W45) consistency checks and labelled derivations.
# Source read: arXiv:2603.12042v1 (preprint; NOT the journal version of record).
# Inputs = equations and numbers printed in the arXiv v1 PDF only, plus explicitly labelled assumptions.
# Run: ..\..\venv_sympy\Scripts\python.exe -I i5_checks.py > i5_checks_out.txt
# Labels: [SR-CHECK] arithmetic/algebra check of source-printed relations;
#         [FIG] by-eye figure reading (approximate, not digitized);
#         [EI]  ENGINEERING_INFERENCE (this report's derivation, not a statement of the source);
#         [BG]  background coaxial electrostatics (not from the source).
# Units: sympy.physics.units (pint/uncertainties are not installed in this venv; GUM linear
#        propagation is done symbolically with sympy partial derivatives instead).
import sys, math, random, itertools
sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)
import sympy as sp
from sympy.physics import units as u

print("sympy", sp.__version__)
R = sp.Rational

# ------------------------------------------------------------------ [1] Eq. (4) -> Eq. (5): lever arm and dimensions
x, tox, eps, A = sp.symbols('x t_ox epsilon_ox A', positive=True)
Cox = eps / tox                                  # per-area oxide capacitance (Sec. II A)
rho = sp.Function('rho')
Vtr_int = -1 / Cox * sp.Integral(rho(x) * (tox - x) / tox, (x, 0, tox))
# single sheet of areal density sigma at x_n (0 < x_n < t_ox)
xn, sig, q = sp.symbols('x_n sigma q', positive=True)
V_sheet = sp.simplify(-1 / Cox * sig * (tox - xn) / tox)
print("[1a] SR-CHECK sheet sigma at x_n from Eq.(4):", V_sheet, " == -sigma/Cox*(1-x_n/t_ox):",
      sp.simplify(V_sheet - (-sig / Cox * (1 - xn / tox))) == 0)
# planar flat-band textbook form with distance from gate y = t_ox - x: -(1/eps)*sigma*y
print("[1b] SR-CHECK equals -(sigma/eps)*(t_ox-x_n):", sp.simplify(V_sheet + sig / eps * (tox - xn)) == 0)
# interface delta at x=0 (counted with full weight)
print("[1c] SR-CHECK interface sheet at x=0 ->", V_sheet.subs(xn, 0), "(source: -Q_it/C_ox)")
# dimension of Eq.(5) term q_T/C_ox when q_T is a point charge [C] and C_ox is per area [F/m^2]
qT = 1 * u.coulomb
Cox_u = 1 * u.farad / u.meter**2
term = u.convert_to(qT / Cox_u, [u.volt, u.meter])
print("[1d] EI  dimension of q_T,n/C_ox with q in C and C_ox in F/m^2:", term,
      "-> needs division by an area (e.g. W*L from Table I) to give volts")
term2 = u.convert_to(qT / (Cox_u * (1 * u.meter**2)), u.volt)
print("[1e] EI  q_T,n/(C_ox*A) ->", term2)

# ------------------------------------------------------------------ [2] Eqs. (8)-(10) detailed balance
kB, T, ET, EF, Ev, Cp, Nv, kc, ke = sp.symbols('k_B T E_T E_F E_v C_p N_v k_c k_e', positive=True)
f = 1 / (1 + sp.exp((ET - EF) / (kB * T)))       # Fermi-Dirac occupation of the defect level
ke_sol = sp.solve(sp.Eq(kc * f, ke * (1 - f)), ke)[0]
print("[2a] SR-CHECK Eq.(9) from Eq.(8):", sp.simplify(ke_sol - kc * sp.exp(-(ET - EF) / (kB * T))) == 0)
p = Nv * sp.exp(-(EF - Ev) / (kB * T))
ke10 = sp.simplify((Cp * p) * sp.exp(-(ET - EF) / (kB * T)))
print("[2b] SR-CHECK Eq.(10): k_e =", ke10, "; E_F cancels:", sp.diff(ke10, EF) == 0)

# ------------------------------------------------------------------ [3] Eq. (29) generator, Eq. (28), Eqs. (31)-(34)
names = ['n1', 'n2', 'c1', 'c2']
r = {}
def k(a, b):
    key = (a, b)
    if key not in r:
        kind = 'T' if a[0] == b[0] else ('c' if a[0] == 'n' else 'e')
        r[key] = sp.Symbol(f'k{kind}_{a}{b}', positive=True)
    return r[key]
Am = sp.zeros(4, 4)
for i, a in enumerate(names):
    for j, b in enumerate(names):
        if i != j:
            Am[i, j] = k(a, b)
    Am[i, i] = -sum(Am[i, j] for j in range(4) if j != i)
# Eq.(29) printed form: matrix M then transpose; M's row i = inflow into state i.
M_printed = sp.Matrix([
    [-(k('n1','c1') + k('n1','c2') + k('n1','n2')), k('n2','n1'), k('c1','n1'), k('c2','n1')],
    [k('n1','n2'), -(k('n2','c1') + k('n2','c2') + k('n2','n1')), k('c1','n2'), k('c2','n2')],
    [k('n1','c1'), k('n2','c1'), -(k('c1','n1') + k('c1','n2') + k('c1','c2')), k('c2','c1')],
    [k('n1','c2'), k('n2','c2'), k('c1','c2'), -(k('c2','n1') + k('c2','n2') + k('c2','c1'))]])
A_printed = M_printed.T
print("[3a] SR-CHECK Eq.(29)^T equals generator built from rates:", sp.simplify(A_printed - Am) == sp.zeros(4, 4))
print("[3b] SR-CHECK row sums of A are zero:", [sp.simplify(sum(A_printed[i, :])) for i in range(4)])
P = sp.Matrix([[sp.Symbol('P_' + n) for n in names]])
rhs = P * A_printed
eq28_n1 = -P[0]*(k('n1','c1')+k('n1','c2')+k('n1','n2')) + P[1]*k('n2','n1') + P[2]*k('c1','n1') + P[3]*k('c2','n1')
print("[3c] SR-CHECK Eq.(28) first line equals (P*A)_n1:", sp.simplify(rhs[0] - eq28_n1) == 0)
# reduced 3x3 system (Eq. 33) by eliminating P_n1 = 1 - P_n2 - P_c1 - P_c2
sub = {P[0]: 1 - P[1] - P[2] - P[3]}
red = [sp.expand(rhs[j].subs(sub)) for j in (1, 2, 3)]
Pp = sp.Matrix([[P[1], P[2], P[3]]])
Ared = sp.Matrix(3, 3, lambda i, j: sp.diff(red[j], Pp[i]))   # A' such that 0 = P' A' + f
fvec = sp.Matrix([[red[j].subs({P[1]: 0, P[2]: 0, P[3]: 0}) for j in range(3)]])
print("[3d] SR-CHECK f =", list(fvec), "(source: k_T^{n1->n2}, k_c^{n1->c1}, k_c^{n1->c2})")
# printed A' (before transpose), row = equation
Ap_printed_rows = sp.Matrix([
    [-(k('n2','c1')+k('n2','c2')) - k('n2','n1') - k('n1','n2'), k('c1','n2') - k('n1','n2'), k('c2','n2') - k('n1','n2')],
    [k('n2','c1') - k('n1','c1'), -(k('c1','n1')+k('c1','n2')) - k('c1','c2') - k('n1','c1'), k('c2','c1') - k('n1','c1')],
    [k('n2','c2') - k('n1','c2'), k('c1','c2') - k('n1','c2'), -(k('c2','n1')+k('c2','n2')) - k('c2','c1') - k('n1','c2')]])
print("[3e] SR-CHECK printed A'^T equals derived reduced matrix:", sp.simplify(Ap_printed_rows.T - Ared) == sp.zeros(3, 3))
# numeric: Eq.(34) solution vs normalized left null vector of A
random.seed(20261208)
vals = {s: sp.Rational(random.randint(1, 1000), 37) for s in r.values()}
An = A_printed.subs(vals)
ns = (An.T).nullspace()
print("[3f] SR-CHECK dim ker(A^T) =", len(ns), "(source: 1); rank(A) =", An.rank(), "(source: 3)")
pi_null = ns[0] / sum(ns[0])
Pp_sol = -(fvec.subs(vals)) * Ared.subs(vals).inv()
pi_34 = [1 - sum(Pp_sol), *Pp_sol]
print("[3g] SR-CHECK Eq.(34) steady state equals normalized null vector:",
      all(sp.simplify(pi_34[i] - pi_null[i]) == 0 for i in range(4)))
# Eq.(35): row sums of exp(tA) equal 1 (probability conservation), numeric at t = 0.01
import mpmath
mpmath.mp.dps = 30
E = mpmath.expm(mpmath.matrix([[float(An[i, j]) / 100 for j in range(4)] for i in range(4)]))
print("[3h] SR-CHECK row sums of exp(tA) at t=0.01 (mpmath.expm):",
      [mpmath.nstr(sum(E[i, j] for j in range(4)), 15) for i in range(4)])

# ------------------------------------------------------------------ [4] pathway counting (Sec. IV, VII B, VII C)
def counts(nn, nc):
    return nn * nc, nn * nc, math.comb(nn, 2), math.comb(nc, 2)
print("[4a] SR-CHECK Fig.5 site (4 neutral, 3 charged): NMP capture, NMP emission, thermal(neutral), thermal(charged) =",
      counts(4, 3), "(source: 12, 12, 6, 3)")
print("[4b] SR-CHECK Fig.8 site (4 neutral, 2 charged): NMP pathways =", 4 * 2, "(source: 8); thermal pairs =",
      math.comb(4, 2), math.comb(2, 2))
print("[4c] EI  thermal counts 6 and 3 are unordered pairs; as directed rates they are", 2 * 6, "and", 2 * 3)
print("[4d] SR-CHECK states per site in the Fig.5 case: 4+3 =", 7, "; generator size 7x7")

# ------------------------------------------------------------------ [5] Eqs. (37)-(38): mean first-passage time
a, b, c = sp.symbols('a b c', positive=True)  # a: 1->1*, b: 1*->1, c: 1*->0 (absorbing)
T1, T1s = sp.symbols('T1 T1s')
sol = sp.solve([sp.Eq(T1, 1 / a + T1s), sp.Eq(T1s, 1 / (b + c) + b / (b + c) * T1)], [T1, T1s])
mfpt = sp.simplify(sol[T1])
eq37 = 1 / a + (1 / c) * (1 + (1 / a) / (1 / b))
print("[5a] SR-CHECK Eq.(37) first line equals MFPT of 1 <-> 1* -> 0:", sp.simplify(mfpt - eq37) == 0)
nu, Eb, E1, E1s = sp.symbols('nu E_b E_1 E_1s', positive=True)
ka = nu * sp.exp(-(Eb - E1) / (kB * T)); kb = nu * sp.exp(-(Eb - E1s) / (kB * T))
print("[5b] EI  tau_th(1->1*)/tau_th(1*->1) with equal attempt frequency nu =",
      sp.simplify((1 / ka) / (1 / kb)), "(source second line: exp((E(1*)-E(1))/kBT))")
print("[5c] SR-CHECK Eq.(38): tau_e(1->0*)/tau_e(0*->1) = k_c/k_e from Eq.(9) =",
      sp.simplify(kc / ke_sol), "(source: exp((E_T-E_F)/kBT))")

# ------------------------------------------------------------------ [6] two-state limit (algebra only; Appendix not in v1)
kc1, ke1 = sp.symbols('k_c1 k_e1', positive=True)
A2 = sp.Matrix([[-kc1, kc1], [ke1, -ke1]])
pi2 = (A2.T).nullspace()[0]; pi2 = sp.simplify(pi2 / sum(pi2))
print("[6] EI  two-state steady state (P_neutral, P_charged) =", list(pi2))

# ------------------------------------------------------------------ [7] source numbers: temperatures, fields, concentrations
kB_eV = sp.Rational(8617333262, 10**14)  # Boltzmann constant in eV/K (exact SI-derived value, CODATA)
Tk = sp.Rational(39815, 100)
kT = kB_eV * Tk
print("[7a] SR-CHECK T = 398.15 K =", Tk - sp.Rational(27315, 100), "degC; kT =", sp.N(kT * 1000, 6), "meV")
print("[7b] FIG  E_stress/E_relax = 4.7/1.08 =", sp.N(R(47, 10) / R(108, 100), 4))
for NT in (R(14, 100) * 10**18, R(21, 100) * 10**18, R(8, 10) * 10**18):
    print("[7c] SR-CHECK N_T =", sp.N(NT, 3), "cm^-3 within 1e16..1e18:", 10**16 <= NT <= 10**18)
print("[7d] SR-CHECK ratio of N_T values used: Fig.12/Fig.7b =", sp.N(R(21, 14), 4), "; text VII D/Fig.12 =",
      sp.N(R(80, 21), 4))
# thermal barriers 0.87 and 0.99 eV (Sec. VII B) -- Arrhenius ratio at 398.15 K assuming equal nu (EI)
r1 = sp.exp((R(99, 100) - R(87, 100)) / kT)
print("[7e] EI  k_T(0.87 eV)/k_T(0.99 eV) at 398.15 K, equal nu:", sp.N(r1, 4))
kT300 = kB_eV * 300
r2 = sp.exp(R(87, 100) * (1 / kT300 - 1 / kT))
print("[7f] EI/EXTRAPOLATION_ONLY slow-down of a 0.87 eV thermal step from 398.15 K to 300 K (TST, same nu):", sp.N(r2, 4))
print("[7g] FIG  Fig.7b two-state: sim |dVth| peak ~1e-7 V vs exp ~5e-4..6e-3 V -> gap >=",
      sp.N(sp.log(R(5, 10000) / R(1, 10**7), 10), 3), "decades (by-eye)")

# ------------------------------------------------------------------ [8] order of magnitude: uniform N_T fully charged, planar
q_e = 1.602176634e-19 * u.coulomb
eps0 = 8.8541878188e-12 * u.farad / u.meter
NT_SI = 8e17 / u.centimeter**3
t1 = 1 * u.nanometer
er = sp.Symbol('epsilon_r', positive=True)
dV = q_e * NT_SI * t1**2 / (2 * er * eps0)
dV_nm2 = u.convert_to(dV, u.volt)
print("[8a] EI  planar, uniform N_T=8e17 cm^-3, all +1, per t_ox^2 [nm^2]:", sp.N(dV_nm2.subs(er, 3.9), 5),
      "(epsilon_r = 3.9 ASSUMED, not from source)")
# GUM linear propagation for epsilon_r = 3.9 +/- 0.1 (rectangular half-width 0.1 -> u = 0.1/sqrt(3)); assumption only
f_expr = sp.N(dV_nm2 / u.volt)
sens = sp.diff(f_expr, er).subs(er, 3.9)
u_er = 0.1 / math.sqrt(3)
val = f_expr.subs(er, 3.9)
print("[8b] EI  value per nm^2 = %.4e V, u_c = %.2e V (only epsilon_r uncertainty, rectangular +/-0.1, k=1)" %
      (float(val), abs(float(sens)) * u_er))
for tnm in (1, 2, 3, 5):
    print("[8c] EI  t_ox = %d nm (illustrative, source t_ox UNKNOWN): dV_full = %.3e V" % (tnm, float(val) * tnm**2))
print("[8b'] EI relative standard uncertainty from epsilon_r only: %.2f %%" % (100 * abs(float(sens)) * u_er / float(val)))
print("[8e] EI  LEVEL-1 proportionality dV ~ N_T: 8e17 / 1e16 =", sp.N(R(8 * 10**17, 10**16), 3),
      "(dV smaller by this factor if N_T were 1e16 cm^-3)")
print("[8d] EI  the full-occupancy bound scales as N_T*t_ox^2 and is an upper bound for a uniform profile; the source's"
      " fraction of charged defects is not tabulated")

# ------------------------------------------------------------------ [9] coaxial background (not from the source)
Qp, r_, rin, rout, rch, rg, rt, ei = sp.symbols("Q' r r_in r_out r_ch r_g r_t epsilon_i", positive=True)
E_r = Qp / (2 * sp.pi * ei * r_)
dVc = sp.integrate(E_r, (r_, rin, rout))
print("[9a] BG  integral of E_i(r) from r_in to r_out equals Q'/(2 pi eps_i) ln(r_out/r_in):",
      sp.simplify(sp.expand_log(dVc, force=True) - Qp / (2 * sp.pi * ei) * (sp.log(rout) - sp.log(rin))) == 0)
# lever arm of a charge sheet at r_t between channel r_ch and gate r_g (single dielectric), normalized by
# channel capacitance per length C' = 2 pi eps / ln(r_g/r_ch): w_coax = ln(r_g/r_t)/ln(r_g/r_ch); planar w = (r_g-r_t)/(r_g-r_ch)
tt, uu = sp.symbols('t u', positive=True)
w_coax = sp.log((rch + tt) / (rch + uu * tt)) / sp.log((rch + tt) / rch)
w_plan = 1 - uu
print("[9b] BG  planar weight (1 - x/t_ox) vs coaxial ln(r_g/r_t)/ln(r_g/r_ch), r_t = r_ch + u t:")
for rc in (R(1, 2), 1, 2, 5, 20):
    row = []
    for uv in (R(1, 4), R(1, 2), R(3, 4)):
        row.append("u=%s: coax %.3f / planar %.3f" % (uv, float(w_coax.subs({rch: rc, tt: 1, uu: uv})), float(w_plan.subs(uu, uv))))
    print("      r_ch/t =", rc, "|", "; ".join(row))
print("[9c] BG  limit r_ch/t -> oo of w_coax at u:", sp.limit(w_coax.subs(tt, 1), rch, sp.oo))
print("done")

# ---------------------------------------------------------------- review round 1 (M2): radius-class comparison
# BACKGROUND (not from source), ideal coaxial electrostatics, linear dielectrics, axially uniform.
print("\n======== R1-M2 radius-class split: field confound and stack/sheet-position dependence (background)")
_x = sp.symbols("x", positive=True)
_g = sp.log(1 + _x) / _x
print("single layer, equal V: channel-surface field coax/planar = 1/g(x) = x/ln(1+x):",
      ", ".join("x=%s: %.3f" % (v, float(1 / _g.subs(_x, v))) for v in (sp.Rational(1, 2), 1, 2)))
# two radius classes with the same single-layer oxide t at equal gate voltage: E(r_ch) = V/(r_ch ln(1+t/r_ch))
_t = 1
for a1, a2 in ((1, 2), (2, 4)):
    e1 = 1 / (a1 * math.log(1 + _t / a1)); e2 = 1 / (a2 * math.log(1 + _t / a2))
    print("  r_ch/t = %s vs %s at equal V: surface-field ratio small/large radius = %.3f "
          "(injection J, fluence and recovery kinetics differ unless E is matched)" % (a1, a2, e1 / e2))
# multilayer stack: sheet sigma at radius r_s inside the tunnel oxide (fraction s of its thickness from the channel);
# dV_FB = sigma*r_s*[ln(r_T/r_s)/eps_T + ln(r_N/r_T)/eps_N + ln(r_B/r_N)/eps_B]  (all layers outside r_s)
_rch, _tT, _tN, _tB, _eT, _eN, _eB, _s, _sig = sp.symbols("r_ch t_T t_N t_B eps_T eps_N eps_B s sigma", positive=True)
_rs = _rch + _s * _tT
_rT, _rN, _rB = _rch + _tT, _rch + _tT + _tN, _rch + _tT + _tN + _tB
dV_coax = _sig * _rs * (sp.log(_rT / _rs) / _eT + sp.log(_rN / _rT) / _eN + sp.log(_rB / _rN) / _eB)
dV_plan = _sig * ((1 - _s) * _tT / _eT + _tN / _eN + _tB / _eB)
lim = sp.limit(dV_coax.subs(_rch, 1 / _x), _x, 0)
print("  multilayer dV_FB(sheet in tunnel oxide) =", dV_coax)
print("  planar limit r_ch -> oo:", sp.simplify(lim - dV_plan) == 0)
# dimensionless illustrative stack (NOT product values): thicknesses in units of t_T, textbook eps_r 3.9/7.5/3.9
ill = {_tT: 1, _tN: 1, _tB: 1, _eT: sp.Rational(39, 10), _eN: sp.Rational(75, 10), _eB: sp.Rational(39, 10), _sig: 1}
f = sp.lambdify((_rch, _s), dV_coax.subs(ill), "math")
fp = sp.lambdify((_s,), dV_plan.subs(ill), "math")
print("  illustrative stack t_T:t_N:t_B = 1:1:1, eps_r 3.9/7.5/3.9 (dimensionless example only):")
for a1, a2 in ((1, 2), (2, 4)):
    rr = [f(a1, sv) / f(a2, sv) for sv in (0.0, 0.5, 1.0)]
    single = [float((_g.subs(_x, 1 / sp.Integer(a1))) / (_g.subs(_x, 1 / sp.Integer(a2))))]
    print("    r_ch/t_T = %s vs %s: dV_FB ratio small/large radius at s = 0, 0.5, 1: %.3f, %.3f, %.3f "
          "(single-layer g-ratio with x = t_T/r_ch: %.3f)" % (a1, a2, rr[0], rr[1], rr[2], single[0]))
    print("      coax/planar at r_ch/t_T = %s: s = 0 %.3f, s = 1 %.3f" % (a1, f(a1, 0.0) / fp(0.0), f(a1, 1.0) / fp(1.0)))
print("  => the predicted radius-class ratio depends on the whole stack and on the sheet position s; with s unknown"
      " it is an interval (endpoints s = 0 and s = 1), not the single-layer g(x) ratio")

# ---------------------------------------------------------------- review round 1 (m6): basis of C_ox in Eq. (5)
print("\n======== R1-m6 Eq. (5)-type planar estimate vs exact coaxial point-charge lever arm (background)")
# point charge q at r_t = r_ch + u*t in a single coaxial layer of length L: exact dV = q ln(r_g/r_t)/(2 pi eps L)
# planar formula dV = q (1-u)/(C_ox,area * A); the ratio exact/planar depends on which area A is used
_u, _xx = sp.symbols("u x", positive=True)       # x = t/r_ch
_rg, _rt = 1 + _xx, 1 + _xx * _u                  # radii in units of r_ch
exact = sp.log(_rg / _rt)                          # times q/(2 pi eps L)
bases = {
    "exact coaxial capacitance (C_ox*A = 2 pi eps L/ln(r_g/r_ch))": (1 - _u) * sp.log(_rg),
    "channel-side area (A = 2 pi r_ch L, C_ox = eps/t)": (1 - _u) * _xx,
    "gate-side area (A = 2 pi r_g L, C_ox = eps/t)": (1 - _u) * _xx / _rg,
}
for name, plan in bases.items():
    r = exact / plan
    print("  %-62s exact/planar at x=1, u=1/2: %.3f ; x=1/2, u=1/2: %.3f"
          % (name, float(r.subs({_xx: 1, _u: sp.Rational(1, 2)})), float(r.subs({_xx: sp.Rational(1, 2), _u: sp.Rational(1, 2)}))))
print("  => Eq. (5) applied to a cylinder overestimates the mid-oxide contribution only if C_ox*A is the exact coaxial"
      " capacitance or is taken on the channel-side area; on the gate-side area it underestimates")
# (m1) normalization on the same areal density sigma: dV(sheet at r_t)/dV(sheet at r_ch) = (1 + x u) * w_coax
_wq = sp.log((1 + _xx) / (1 + _xx * _u)) / sp.log(1 + _xx)
_v = {_xx: 1, _u: sp.Rational(1, 2)}
print("  (m1) same-Q' weight w = %.3f < 1-u = 0.5; same-sigma weight (1+xu)w = %.3f > 0.5; absolute same-sigma coax/planar"
      " dV = (1+xu)ln((1+x)/(1+xu))/(x(1-u)) = %.3f < 1  (x = 1, u = 1/2)"
      % (float(_wq.subs(_v)), float(((1 + _xx * _u) * _wq).subs(_v)),
         float(((1 + _xx * _u) * sp.log((1 + _xx) / (1 + _xx * _u)) / (_xx * (1 - _u))).subs(_v))))
