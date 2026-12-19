# W45 item 4 checks: 4H-SiC MOSFET near-interface displacement-defect TCAD + DNN (abstract only).
# The abstract contains NO numerical result. No geometry, doping, bias, trap value or DNN error
# from the paper is used anywhere below. All numeric inputs are dimensionless or illustrative
# grids, explicitly NOT paper values and NOT product values.
# Run: venv_sympy python, sympy 1.14.0. Units via sympy.physics.units (pint/uncertainties not
# installed in this venv; no source number exists to propagate, see [7]).
import sys, json, os
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp
from sympy.physics import units as u

print("sympy", sp.__version__)

# ---------------------------------------------------------------- [0] abstract wording trace
here = os.path.dirname(os.path.abspath(__file__))
cr = os.path.join(here, "..", "quarantine", "W45-S4", "crossref.json")
m = json.load(open(cr, encoding="utf-8"))["message"]
ab = m["abstract"]
print("\n[0] Crossref record: title ok =", m["title"][0].startswith("Prediction of Deep Neural Network for TCAD"),
      "| published-online", m["published-online"]["date-parts"][0],
      "| vol", m["volume"], "issue", m["issue"], "page", m["page"],
      "| authors", [a["given"] + " " + a["family"] for a in m["author"]],
      "| license", m["license"][0]["URL"])
phrases = [
    "acceptor-like traps with varied energy levels, concentration, depth, lateral position, and distribution width",
    "largest at the channel entrance and the edge of the junction field-effect transistor (JFET) region",
    "center depth mattered little while the trap region reached the interface",
    "a small gap between the trap region and the interface strongly reduced the degradation",
    "Shallow-level traps reduced Ion without shifting Vth, whereas only deep-level traps caused an actual Vth shift",
    "trap parameters simultaneously took values not used in training",
    "outperformed grid interpolation and other regression models",
    "at the simulated lateral positions",
]
for ph in phrases:
    assert ph in ab, ph
    print("    phrase present:", ph[:70], "...")
digits = [c for c in ab.replace("4H-SiC", "").replace("(Vth)", "") if c.isdigit()]
print("    digits in abstract outside '4H-SiC':", "".join(digits) or "(none)", "-> no numerical result reported")

# ---------------------------------------------------------------- [1] ideal coaxial layer (VNAND default)
Qp, eps, r, rin, rout, t = sp.symbols("Qp epsilon r r_in r_out t", positive=True)
E = Qp/(2*sp.pi*eps*r)
dV = sp.integrate(E, (r, rin, rout))
assert sp.simplify(dV - Qp/(2*sp.pi*eps)*sp.log(rout/rin)) == 0
print("\n[1] E(r) =", E, "; DeltaV =", sp.simplify(dV))
sig = sp.symbols("sigma", positive=True)
lim = sp.limit((Qp/(2*sp.pi*eps)*sp.log((rin + t)/rin)).subs(Qp, sig*2*sp.pi*rin), rin, sp.oo)
assert sp.simplify(lim - sig*t/eps) == 0
print("    planar limit (Q' = 2 pi r_in sigma, r_in -> oo):", lim)
x = sp.symbols("x", positive=True)
gin = x/sp.log(1 + x)
print("    E(r_in)/(V/t) =", gin, "series", sp.series(gin, x, 0, 3))
print("    unit E:", u.convert_to((1*u.coulomb/u.meter)/((1*u.farad/u.meter)*(1*u.meter)), u.volt/u.meter),
      "(times 1/(2 pi)); unit DeltaV:", u.convert_to((1*u.coulomb/u.meter)/(1*u.farad/u.meter), u.volt))

# ---------------------------------------------------------------- [2] charge-centroid weight: coaxial vs planar
# Thin sheet of charge per unit length Q'_t at radius r_t in a single dielectric between an inner channel
# (r_ch) and an outer gate (r_g). Flat band = zero field at the channel surface. Then all field lines of Q'_t
# go outward and DeltaV_fb = -Q'_t/(2 pi eps) ln(r_g/r_t). Weight relative to the same charge at r_ch:
#   w_coax = ln(r_g/r_t)/ln(r_g/r_ch);  planar: w_pl = 1 - s,  s = d/t (d = distance from channel interface).
s = sp.symbols("s", nonnegative=True)
w_coax = sp.log((1 + x)/(1 + x*s))/sp.log(1 + x)
print("\n[2] w_coax(s, x) =", w_coax)
assert sp.simplify(w_coax.subs(s, 0) - 1) == 0 and sp.simplify(w_coax.subs(s, 1)) == 0
print("    planar limit x->0:", sp.simplify(sp.limit(w_coax, x, 0)))
assert sp.simplify(sp.limit(w_coax, x, 0) - (1 - s)) == 0
print("    first-order in s:", sp.series(w_coax, s, 0, 2).removeO().simplify())
for X in (sp.Rational(1, 2), 1, 2):
    row = []
    for S in (sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4)):
        wc = float(w_coax.subs({x: X, s: S}))
        wp = float(1 - S)
        assert wc < wp
        row.append(f"s={S}: coax {wc:.4f} vs planar {wp:.4f}")
    slope_exact = -sp.diff(w_coax, s).subs({s: 0, x: X})
    assert sp.simplify(slope_exact - X/sp.log(1 + X)) == 0
    slope = sp.N(slope_exact, 4)
    print(f"    x=t/r_ch={X}:", "; ".join(row), f"| initial slope -dw/ds at s=0 = {slope}")
print("    => same fractional distance from the channel gives a SMALLER weight in the coaxial case (log concavity);")
print("       grid x and s are illustrative, not product geometry.")

# ---------------------------------------------------------------- [3] planar 1-D: sheet charge inside the depletion layer
# p-type body, depletion approximation, threshold defined at fixed surface potential psi_th.
# Extra negative sheet charge Qs (>0 magnitude, filled acceptor-like traps) at depth a < W.
q, NA, es, Cox, psi, Qs, a, W = sp.symbols("q N_A epsilon_s C_ox psi_th Q_s a W", positive=True)
W0 = sp.sqrt(2*es*psi/(q*NA))
# psi_s = q NA W^2/(2 es) + Qs a/es  (field from all charge deeper than x, integrated over x)
W1 = sp.sqrt(2*es*(psi - Qs*a/es)/(q*NA))
dVth = (q*NA*(W1 - W0) + Qs)/Cox
first = sp.series(dVth, Qs, 0, 2).removeO()
first = sp.simplify(first)
print("\n[3] exact DeltaVth =", dVth)
print("    first order in Qs:", first)
assert sp.simplify(first - Qs*(1 - a/W0)/Cox) == 0
print("    => DeltaVth ~ (Qs/Cox)(1 - a/W0): electrostatic weight falls only LINEARLY with depth a over the")
print("       depletion width W0, so a gap a << W0 changes the weight by ~a/W0 (weak). A 'strong' reduction from")
print("       a small gap therefore needs another factor (occupancy, see [4]). Sign: filled acceptors are negative,")
print("       DeltaVth > 0 for an n-channel device.")
# units of the result
print("    unit Qs/Cox:", u.convert_to((1*u.coulomb/u.meter**2)/(1*u.farad/u.meter**2), u.volt))

# ---------------------------------------------------------------- [4] occupancy vs depth (band bending)
# Acceptor-like level at fixed depth DeltaE below the LOCAL conduction band edge. Near the interface the band
# edge rises into the semiconductor by about q*Es*a (linear near the surface, Es = surface field).
# f = 1/(1+exp((Et-EF)/kT)); Et-EF = (Ec(0)-EF) + q Es a - DeltaE.
kT, Es, dE, Ecf = sp.symbols("kT E_s DeltaE Delta_cF", positive=True)
f = 1/(1 + sp.exp((Ecf + q*Es*a - dE)/kT))
ratio_empty = sp.simplify(f.subs(a, a)/f.subs(a, 0))
# empty-side (nondegenerate) limit: f ~ exp(-(Et-EF)/kT)
f_nd = sp.exp(-(Ecf + q*Es*a - dE)/kT)
print("\n[4] occupancy ratio f(a)/f(0), empty-side limit:", sp.simplify(f_nd/f_nd.subs(a, 0)))
lam = kT/(q*Es)
print("    decay length lambda = kT/(q Es)")
kB = u.boltzmann_constant
e = u.elementary_charge
VT = u.convert_to(kB*300*u.kelvin/e, u.volt)
print("    kT/q at 300 K =", sp.N(VT, 6))
for Es_val in (sp.Rational(3, 10), 1, 3):   # MV/cm, illustrative grid only
    L = u.convert_to(kB*300*u.kelvin/(e*Es_val*10**6*u.volt/u.centimeter), u.nanometer)
    print(f"    Es = {Es_val} MV/cm (illustrative) -> lambda = {sp.N(L, 4)}")
print("    => occupancy of a level near E_F changes by e-fold per lambda (sub-nm to ~1 nm for this grid),")
print("       far shorter than a depletion width, consistent in direction with 'small gap strongly reduces'.")
# filled side: f ~ 1 until Et-EF crosses 0, i.e. depth a* = (DeltaE - Delta_cF)/(q Es)
astar = sp.solve(sp.Eq(Ecf + q*Es*a - dE, 0), a)[0]
print("    filled-side crossover depth a* =", astar, "(deep levels stay filled over a*; a gap < a* matters little)")

# ---------------------------------------------------------------- [5] shallow vs deep classification at threshold
# At threshold (psi_s = 2 phi_B, nondegenerate) the surface electron density equals N_A, so
#   (Ec - EF)_surface,th = kT ln(Nc/NA)  =>  u_th = ln(Nc/NA) in kT units.
Nc, T, kb = sp.symbols("N_c T k_B", positive=True)
ni2 = sp.symbols("n_i2", positive=True)
# n_s = (ni^2/NA) exp(2 phi_B/kT), phi_B = kT ln(NA/ni) -> n_s = NA
phiB = kT*sp.log(NA/sp.sqrt(ni2))
ns = (ni2/NA)*sp.exp(2*phiB/kT)
assert sp.simplify(ns - NA) == 0
print("\n[5] at psi_s = 2 phi_B: n_s =", sp.simplify(ns), "-> (Ec-EF)_th = kT ln(Nc/NA)")
uth = sp.symbols("u_th", positive=True)
eps_ = sp.symbols("e_t")  # DeltaE/kT
f_th = 1/(1 + sp.exp(uth - eps_))
print("    f_th(DeltaE) = 1/(1+exp(u_th - DeltaE/kT)); f_th = 1/2 at DeltaE = kT u_th")
# 10-90 % width
lo = sp.solve(sp.Eq(f_th, sp.Rational(1, 10)), eps_)[0]
hi = sp.solve(sp.Eq(f_th, sp.Rational(9, 10)), eps_)[0]
print("    10->90 % occupancy width in DeltaE:", sp.simplify(hi - lo), "kT =", sp.N(hi - lo, 4), "kT")
assert sp.simplify(hi - lo - 2*sp.log(9)) == 0
dfd = sp.simplify(sp.diff(f_th, eps_))
print("    df/d(DeltaE/kT) =", dfd, "; max = 1/4 at f = 1/2")
# review round 1 (m7): incomplete ionization. With bulk majority density p0 < NA and threshold
# defined by n_s = p0, the boundary is kT ln(Nc/p0); the shift relative to complete ionization:
p0 = sp.symbols("p_0", positive=True)
shift = sp.expand_log(kT*sp.log(Nc/p0) - kT*sp.log(Nc/NA), force=True)
print("    incomplete ionization (n_s = p0 at threshold): DeltaE*(p0) - DeltaE*(NA) =", sp.simplify(shift),
      "= kT ln(NA/p0) > 0 for p0 < NA (ionization fraction not in source; no number)")
assert sp.simplify(shift - kT*sp.log(NA/p0)) == 0
for ratio in (10, 100, 1000):    # Nc/NA, illustrative only
    uv = sp.log(ratio)
    dEstar = sp.N(uv*VT, 4)
    print(f"    Nc/NA = {ratio} (illustrative): u_th = {sp.N(uv, 4)} kT -> boundary DeltaE* = {dEstar} (eV per q) at 300 K")
# temperature drift of the boundary: DeltaE*(T) = kB T ln(Nc0 (T/T0)^(3/2)/NA)
Nc0, T0 = sp.symbols("N_c0 T_0", positive=True)
dEst = kb*T*sp.log(Nc0*(T/T0)**sp.Rational(3, 2)/NA)
d_dT = sp.simplify(sp.diff(dEst, T))
print("    d DeltaE*/dT =", d_dT)
assert sp.simplify(d_dT - (kb*sp.log(Nc0*(T/T0)**sp.Rational(3, 2)/NA) + sp.Rational(3, 2)*kb)) == 0
print("    => positive when Nc > NA: the shallow/deep boundary moves deeper with T, so a level that shifts Vth")
print("       at room temperature can stop shifting it at elevated T (nondegenerate, complete-ionization model;")
print("       incomplete ionization of p-body acceptors and Nc(T) details are NOT included).")

# ---------------------------------------------------------------- [6] coaxial channel: semiconductor-side surface field
# D continuity at the channel/dielectric interface: eps_s Es = eps_ox E_ox(r_ch). For a coaxial dielectric at
# the same voltage, E_ox(r_ch) = (V/t) * x/ln(1+x)  -> Es enhanced by the same factor, lambda reduced by it.
eox = sp.symbols("epsilon_ox", positive=True)
V = sp.symbols("V", positive=True)
Es_coax = eox/es*(V/t)*x/sp.log(1 + x)
Es_pl = eox/es*(V/t)
lam_ratio = sp.simplify((kT/(q*Es_coax))/(kT/(q*Es_pl)))
print("\n[6] lambda_coax/lambda_planar (same V, same t) =", lam_ratio)
for X in (sp.Rational(1, 2), 1, 2):
    print(f"    x={X}: {sp.N(lam_ratio.subs(x, X), 4)} (illustrative)")
print("    (ideal dielectric, no trapped charge in it, uniform along the axis; EXTRAPOLATION_ONLY for VNAND)")

# ---------------------------------------------------------------- [7] uncertainty statement
print("\n[7] The abstract reports no number, so there is no source value to round-trip or propagate.")
print("    All numeric outputs above are functions of stated illustrative grids; they carry no measurement")
print("    uncertainty and must not be quoted as device values.")
print("\nALL CHECKS PASSED")
