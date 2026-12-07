# W44 report-level (head/synthesis) checks. Not published. Run: venv_sympy python -I synth_checks.py
# Only re-checks numbers/relations that the head/tail quote from the items, plus the window classification.
# No new physical number is produced here. pint/uncertainties are not installed in this venv;
# units are handled with sympy.physics.units. No uncertainty propagation: the synthesis adds no measured input.
import datetime as dt
import sympy as sp
from sympy.physics import units as u

print("sympy", sp.__version__)

# [1] window classification (ISO 2026-W44, Mon..Sun, Asia/Seoul), online dates from the verification record
y, w, _ = dt.date(2026, 10, 26).isocalendar()
assert (y, w) == (2026, 44) and dt.date(2026, 10, 26).weekday() == 0
lo, hi = dt.date(2026, 10, 26), dt.date(2026, 11, 1)
assert dt.date(2026, 11, 1).isocalendar()[1] == 44 and dt.date(2026, 11, 2).isocalendar()[1] == 45
online = {1: dt.date(2026, 10, 26), 2: dt.date(2026, 10, 28), 3: dt.date(2026, 10, 31),
          4: dt.date(2026, 10, 30), 5: dt.date(2026, 7, 7)}
cls = {k: ("new_this_week" if lo <= d <= hi else "archive_gap") for k, d in online.items()}
print("[1] window", lo, "..", hi, "->", cls)
assert list(cls.values()).count("new_this_week") == 4 and cls[5] == "archive_gap"
access = {1: "abstract_only", 2: "abstract_only", 3: "abstract_only", 4: "full_text", 5: "full_text"}
print("[1] full_text", sum(v == "full_text" for v in access.values()), "/ 5 (goal >= 3 not met)")
print("[1] write dates: search/verify 2026-11-20 is", (dt.date(2026, 11, 20) - hi).days,
      "days after window end; synthesis written 2026-12-03 is", (dt.date(2026, 12, 3) - hi).days, "days after")

# [2] single-layer coaxial field vs planar V/t (common thread of items 2, 3, 5), symbolic
Qp, eps, r, rin, t, V = sp.symbols("Qp epsilon r r_in t V", positive=True)
E = Qp / (2 * sp.pi * eps * r)
dV = sp.integrate(E, (r, rin, rin + t))
Qsol = sp.solve(sp.Eq(dV, V), Qp)[0]
Ein = sp.simplify(E.subs({Qp: Qsol, r: rin}) / (V / t))
Eout = sp.simplify(E.subs({Qp: Qsol, r: rin + t}) / (V / t))
x = sp.symbols("x", positive=True)
gin = sp.simplify(Ein.subs(t, x * rin)); gout = sp.simplify(Eout.subs(t, x * rin))
print("[2] E(r_in)/(V/t) =", gin, "; E(r_out)/(V/t) =", gout)
# sign proof: f1 = x - ln(1+x) > 0 and f2 = ln(1+x) - x/(1+x) > 0 for x > 0 (f(0)=0, f' > 0)
f1 = x - sp.log(1 + x); f2 = sp.log(1 + x) - x / (1 + x)
assert f1.subs(x, 0) == 0 and f2.subs(x, 0) == 0
assert sp.simplify(sp.diff(f1, x) - x / (1 + x)) == 0 and sp.simplify(sp.diff(f2, x) - x / (1 + x) ** 2) == 0
print("[2] x - ln(1+x) > 0 and ln(1+x) - x/(1+x) > 0 for x > 0  =>  E(r_in) > V/t > E(r_out)")
print("[2] planar limit x->0:", sp.limit(gin, x, 0), sp.limit(gout, x, 0))
# units: Q'/(eps r) -> V/m ; Q'/eps -> V
q_unit = u.coulomb / u.meter; e_unit = u.farad / u.meter
print("[2] units E:", u.convert_to(q_unit / (e_unit * u.meter), u.volt / u.meter),
      "; dV:", u.convert_to(q_unit / e_unit, u.volt))
# conditions under which this holds: same Q' through every layer, no volume charge in the layer,
# axially infinite/uniform, circular, equipotential electrodes (stated in HTML, not checkable here)

# [3] item 5 numbers quoted in the synthesis (R_Deep arithmetic, Table 3 changes)
R1, R2 = sp.Rational(82, 100), sp.Rational(85, 100)
fixed_total = (1 - R2) / (1 - R1) - 1
fixed_ndtl = ((1 - R2) / R2) / ((1 - R1) / R1) - 1
print("[3] STL change, fixed total:", sp.N(fixed_total * 100, 4), "% ; fixed n_DTL:", sp.N(fixed_ndtl * 100, 4), "%")
tau = [sp.Rational("3575.4"), sp.Rational("3716.1"), sp.Rational("4856.7")]
dv = [sp.Rational("0.27"), sp.Rational("0.20"), sp.Rational("0.18")]
print("[3] tau 0.82->0.85:", sp.N((tau[2] / tau[0] - 1) * 100, 4), "% ; dVth:", sp.N((dv[2] / dv[0] - 1) * 100, 4), "%")
print("[3] tau range in hours:", sp.N(tau[0] / 3600, 3), "to", sp.N(tau[2] / 3600, 3))

# [4] item 1 conditional mapping values quoted (L = -ln(1-p))
for p in (sp.Rational(463, 1000), sp.Rational(373, 1000)):
    print("[4] p =", p, "L =", sp.N(-sp.log(1 - p), 4))

# [5] item 4 timing arithmetic quoted (T, t_delay, 1/BW in periods)
f0 = 10 * 10**9; s = 5
T = sp.Rational(1, f0); td = T / (2 * s)
print("[5] T =", sp.N(T * 10**12), "ps ; t_delay =", sp.N(td * 10**12), "ps ; 1/BW (1 GHz) =",
      sp.Rational(1, 10**9) / T, "T ; 1/BW (0.1 GHz) =", sp.Rational(1, 10**8) / T, "T")

# [6] item 5 arm B statement: emission cut-off depth E_c = kT ln(nu0 t) (symbolic only; nu0 UNKNOWN in source)
k, Tk, nu0, tt = sp.symbols("k_B T nu_0 t", positive=True)
Ec = k * Tk * sp.log(nu0 * tt)
print("[6] dE_c/d ln t =", sp.simplify(sp.diff(Ec, tt) * tt), "; dE_c/dT =", sp.diff(Ec, Tk),
      "(both > 0 when nu0*t > 1): longer or hotter interval empties deeper traps")
print("[6] units: k_B*T ->", u.convert_to(u.boltzmann_constant * u.kelvin, u.electronvolt).n(4), "per K (energy)")

# --- added 2026-12-07 (phase 2: propagation of revised items) ---
# [7] item 4 Fig. 9 by-eye readings quoted in the synthesis (approximate; arithmetic only)
abs_1g = (sp.Rational("1.8e-4"), sp.Rational("2.2e-4"))
abs_01g = (sp.Rational("6.5e-3"), sp.Rational("1e-2"))
r_lo = abs_01g[0] / abs_1g[1]; r_hi = abs_01g[1] / abs_1g[0]
print("[7] abs plateau ratio 0.1 GHz / 1 GHz from readings:", sp.N(r_lo, 3), "to", sp.N(r_hi, 3),
      "; period ratio:", sp.N(sp.Rational("1.665e-5") / sp.Rational("1.365e-5"), 3),
      "; Eq.12 fixed-constant prediction:", sp.N(sp.log(1000) / sp.log(100), 3))
# [8] item 5 Fig. 9 pixel readings (600 dpi, item 5 values, approximate) -> R_Deep (arithmetic only)
def rdeep(stl, dtl):
    return dtl / (stl + dtl)
stl0, stl1, stl2 = sp.Rational("4.576e18"), sp.Rational("3.087e18"), sp.Rational("3.716e18")
dtl1, dtl2 = sp.Rational("2.193e19"), sp.Rational("2.393e19")
stl_os, dtl_os = sp.Rational("4.624e18"), sp.Rational("2.221e19")
print("[8] R_Deep reprogram (STL 3.716e18, DTL 2.393e19):", sp.N(rdeep(stl2, dtl2), 3),
      "; one-shot (4.624e18, 2.221e19):", sp.N(rdeep(stl_os, dtl_os), 3),
      "; if STL refilled to 4.576e18:", sp.N(rdeep(stl0, dtl2), 3),
      "; STL interval change:", sp.N((stl1 / stl0 - 1) * 100, 3), "%")
# [9] last-update date relative to window end
print("[9] last update 2026-12-08 is", (dt.date(2026, 12, 8) - dt.date(2026, 11, 1)).days, "days after window end")
# [10] item 5 case B (electrode at 20 nm, 20-33 nm as eps_TOX): charge-free coaxial field ~ 1/r
E20 = sp.Rational("1.4731"); planar = sp.Rational("1.103")
print("[10] E(28)/E(20) = 20/28 =", sp.N(sp.Rational(20, 28), 4), "; E(28) =", sp.N(E20 * sp.Rational(20, 28), 4),
      "MV/cm ; E(20)/planar =", sp.N(E20 / planar, 4), "; E(28)/planar =", sp.N(E20 * sp.Rational(20, 28) / planar, 4))
print("done")
