# W44 item 3 checks: geometry framework for a non-vertically etched (tilted / tapered) channel hole.
# Source is abstract-only: NO dimensions, angles, biases or results of the paper are used.
# Everything below is symbolic or dimensionless. Ideal assumptions are stated per block.
# Run: venv_sympy\Scripts\python.exe -I i3_checks.py > i3_checks_out.txt
import sys
sys.stdout.reconfigure(encoding="utf-8")
import sympy as sp
from sympy.physics import units as u
from sympy.physics.units.systems.si import dimsys_SI

print("sympy", sp.__version__)

# ---------------------------------------------------------------- [0] units of the coaxial formulas
# E_i(r) = Q'/(2 pi eps_i r) ; dV_i = Q'/(2 pi eps_i) ln(r_out/r_in)
Qp = u.coulomb / u.meter
eps = u.farad / u.meter
r = u.meter
E_expr = Qp / (eps * r)
V_expr = Qp / eps
print("[0] units")
print("    Q'/(eps r)  ->", u.convert_to(E_expr, [u.volt, u.meter]))
print("    Q'/eps      ->", u.convert_to(V_expr, [u.volt]))
print("    rho*tan(theta) -> metre (tan dimensionless): skew has unit of length")

# ---------------------------------------------------------------- [1] tilted axis, horizontal WL slab
# Cylinder of radius rho about axis a = (sin th, 0, cos th). Surface point:
#   P = s*a + rho*(cos ph * e1 + sin ph * e2), e1 = (cos th, 0, -sin th), e2 = (0,1,0)
th, ph, s, rho, h, L = sp.symbols("theta phi s rho h L", real=True)
a = sp.Matrix([sp.sin(th), 0, sp.cos(th)])
e1 = sp.Matrix([sp.cos(th), 0, -sp.sin(th)])
e2 = sp.Matrix([0, 1, 0])
print("\n[1] orthonormal frame check:", sp.simplify(a.dot(a)), sp.simplify(e1.dot(e1)),
      sp.simplify(a.dot(e1)), sp.simplify(a.dot(e2)))
P = s * a + rho * (sp.cos(ph) * e1 + sp.sin(ph) * e2)
z = sp.simplify(P[2])
print("    z(s,phi) =", z)
s_edge = sp.solve(sp.Eq(z, h), s)[0]
print("    axial coordinate of the edge of a horizontal plane z=h: s =", sp.simplify(s_edge))
skew = sp.simplify(s_edge.subs(ph, 0) - s_edge.subs(ph, sp.pi))
print("    peak-to-peak axial skew of one gate edge around the circumference:", skew)
cover = sp.simplify(s_edge.subs(h, h + L) - s_edge)
print("    gate-covered axial length at fixed phi (slab thickness L):", cover)
# horizontal cross-section of the tilted cylinder: ellipse semi-axes
xh = sp.simplify(P[0].subs(s, s_edge)); yh = sp.simplify(P[1].subs(s, s_edge))
xc = sp.simplify(xh.subs(ph, 0) - xh.subs(ph, sp.pi)) / 2
yc = sp.simplify(yh.subs(ph, sp.pi / 2) - yh.subs(ph, -sp.pi / 2)) / 2
print("    horizontal-cut semi-axes:", sp.simplify(xc), ",", sp.simplify(yc))

# critical tilt where the skew equals a length L_c (gate length or spacer length): 2 rho tan th = L_c
Lc = sp.symbols("L_c", positive=True)
rp, thp = sp.symbols("rho_p theta_p", positive=True)
th_c = sp.solve(sp.Eq(2 * rp * sp.tan(thp), Lc), thp)
print("    critical angle for skew = L_c:", th_c)
print("    d(theta_c)/d(rho) =", sp.simplify(sp.diff(th_c[0], rp)), " (negative: larger radius -> smaller tolerable tilt)")

# GUM-style sensitivity of the skew (symbolic only; no input values exist)
urho, uth = sp.symbols("u_rho u_theta", positive=True)
D = 2 * rp * sp.tan(thp)
uD = sp.sqrt((sp.diff(D, rp) * urho) ** 2 + (sp.diff(D, thp) * uth) ** 2)
print("    u(skew) (independent inputs, linear) =", sp.simplify(uD))

# ---------------------------------------------------------------- [2] ideal 3-layer coax: field and C' vs radius
# radii in units of channel radius r0 = 1 ; layers T (tunnel), N (trap), B (block); t_i = x_i * r0
r0 = sp.symbols("r0", positive=True)
tT, tN, tB, eT, eN, eB, V = sp.symbols("t_T t_N t_B eps_T eps_N eps_B V", positive=True)
r1, r2, r3 = r0 + tT, r0 + tT + tN, r0 + tT + tN + tB
S = sp.log(r1 / r0) / eT + sp.log(r2 / r1) / eN + sp.log(r3 / r2) / eB   # sum ln(r_out/r_in)/eps_i
Qline = 2 * sp.pi * V / S                                                    # Q' for total V (same Q')
E0 = Qline / (2 * sp.pi * eT * r0)                                           # field at channel surface
Epl = V / (eT * (tT / eT + tN / eN + tB / eB))                               # planar estimate, same V
print("\n[2] check sum of layer drops equals V:",
      sp.simplify(sum(Qline / (2 * sp.pi * ei) * sp.log(ro / ri) for ei, ro, ri in
                      [(eT, r1, r0), (eN, r2, r1), (eB, r3, r2)]) - V))
lim = sp.limit((E0 / Epl).subs({tT: sp.Symbol('k1') * sp.Symbol('t'), tN: sp.Symbol('k2') * sp.Symbol('t'),
                                tB: sp.Symbol('k3') * sp.Symbol('t')}), r0, sp.oo)
print("    lim_{r0->oo} E0/E_planar =", sp.simplify(lim))
# first-order expansion in 1/r0
eps_ = sp.symbols("epsilon", positive=True)  # 1/r0
g = sp.simplify((E0 / Epl).subs(r0, 1 / eps_))
g1 = sp.series(g, eps_, 0, 2).removeO()
c1 = sp.simplify(sp.diff(g1, eps_))
print("    E0/E_planar = 1 + c1/r0 + O(1/r0^2), c1 =", sp.factor(c1))
# logarithmic sensitivity of g = E0/E_pl to r0 at fixed thicknesses (E_pl does not depend on r0)
Sg1 = sp.series(-eps_ * sp.diff(sp.log(g1), eps_), eps_, 0, 2).removeO()
print("    d ln(E0/E_pl) / d ln r0 to first order:", sp.factor(sp.simplify(Sg1)), " (= -c1/r0, c1>0: magnitude falls as 1/r0)")
# exact sign check on a generic dimensionless grid (r0 and t in the same arbitrary length unit; NOT product values)
import itertools
f = sp.lambdify((r0, tT, tN, tB, eT, eN, eB), r0 * sp.diff(sp.log(E0), r0), "mpmath")
vals = [f(rr, 1, 1, 1, a1, a2, a3) for rr in (0.5, 1, 2, 5, 20, 100)
        for a1, a2, a3 in itertools.product((1, 2), (1, 2), (1, 2, 4))]
print("    r0*dlnE0/dr0 over grid: max =", sp.N(max(vals), 6), " min =", sp.N(min(vals), 6), " (all < 0 => E0 falls with r0)")
f2 = sp.lambdify((r0, tT, tN, tB, eT, eN, eB), -r0 * sp.diff(sp.log(g), r0).subs(eps_, 1/r0) if False else r0 * sp.diff(sp.log(E0/Epl), r0), "mpmath")
seq = [f2(rr, 1, 1, 1, 1, 2, 2) for rr in (1, 2, 5, 20, 100)]
print("    |r0*dln(E0/E_pl)/dr0| at r0 = 1,2,5,20,100 (t=1, eps 1:2:2):", [sp.N(abs(v), 4) for v in seq], "(monotone decreasing)")
# per-unit-length capacitance and its radius derivative
Cp = 2 * sp.pi / S
dCp = sp.simplify(sp.diff(Cp, r0))
print("    C' = 2 pi / S ; lim_{r0->oo} dC'/dr0 =",
      sp.simplify(sp.limit(dCp.subs({tT: sp.Symbol('t1'), tN: sp.Symbol('t2'), tB: sp.Symbol('t3')}), r0, sp.oo)))
print("    lim_{r0->oo} C'/(2 pi r0) =", sp.simplify(sp.limit(Cp / (2 * sp.pi * r0), r0, sp.oo)),
      " (planar sheet capacitance per area)")

# ---------------------------------------------------------------- [3] taper (vertical axis): radius change across one cell
Lg, al = sp.symbols("L_g alpha", positive=True)   # gate length, sidewall angle from vertical
dr = Lg * sp.tan(al)
rel_field_spread = sp.Abs(c1) / r0**2 * dr       # |d(E0/E_pl)| ~ c1 * dr / r0^2 (first order)
print("\n[3] taper: radius change across one gate dr = L_g tan(alpha)")
g_first = 1 + c1 / r0
print("    first-order spread of E0/E_pl across one cell = |d g/d r0| * dr =", sp.simplify(sp.Abs(sp.diff(g_first, r0)) * dr),
      " -> scales as r0^-2")
dlnC = sp.simplify(r0 * sp.diff(sp.log(Cp), r0))
dlnC_lim = sp.limit(dlnC.subs({tT: sp.Symbol('t1'), tN: sp.Symbol('t2'), tB: sp.Symbol('t3')}), r0, sp.oo)
print("    lim_{r0->oo} d ln C'/d ln r0 =", dlnC_lim,
      " => relative C' change across the cell ~ dr/r0 = L_g tan(alpha)/r0 (falls with r0)")
print("    absolute C' change across the cell (planar limit) = (lim dC'/dr0) * dr = 2*pi*C_sheet*L_g*tan(alpha): independent of r0")
print("    note: in [2] the symbol 'epsilon' denotes 1/r0, not a permittivity")

# ---------------------------------------------------------------- [4] summary of r-dependence of candidate penalty metrics
print("\n[4] radius scaling (leading order, fixed thicknesses, fixed angle):")
print("    tilt skew  2 rho tan(theta)                     ~ rho^+1  (grows with radius)")
print("    taper: within-cell spread of E0/E_pl          ~ rho^-2")
print("    taper: within-cell relative C' change          ~ rho^-1")
print("    taper: within-cell absolute C' change          ~ rho^0")
