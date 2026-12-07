# W44 item 2 checks: labelled ENGINEERING_INFERENCE derivations for a coaxial ferroelectric + charge-trap gate stack.
# No number from the source paper is used (abstract only; the only number there is ">50%", not checkable).
# Stack (generic hybrid FeNAND reference order, NOT the paper's stack, which is UNKNOWN):
#   channel surface r0 | IL (eps_I) r0..r1 | FE (eps_F, radial P) r1..r2 | GBL (eps_B) r2..r3 | gate
# Electrodes ideal (metal-like channel surface at flat band), axially infinite, circular.
# Run: venv_sympy\Scripts\python.exe -I i2_checks.py > i2_checks_out.txt
import sys
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp
from sympy.physics import units as u
from sympy.physics.units.systems.si import dimsys_SI

print("sympy", sp.__version__)
r, r0, r1, r2, r3 = sp.symbols('r r0 r1 r2 r3', positive=True)
eI, eF, eB = sp.symbols('epsI epsF epsB', positive=True)
P0 = sp.symbols('P0', real=True)            # radial polarization, + = outward (toward gate)
Qch, Qt1, Qt2 = sp.symbols("Qch Qt1 Qt2", real=True)  # line charges [C/m] on channel, at r1, at r2
VG = sp.symbols('V_G', real=True)

# [1] Constant-|P| radial shell: volume bound charge and neutrality
rho_b = -sp.diff(r*P0, r)/r
print("[1] rho_b(r) for P = P0 r_hat :", sp.simplify(rho_b))
Qvol = sp.integrate(rho_b*2*sp.pi*r, (r, r1, r2))
Qsurf = 2*sp.pi*r2*P0 - 2*sp.pi*r1*P0
print("[1] bound line charge: volume", sp.simplify(Qvol), "+ surfaces", sp.simplify(Qsurf), "= total", sp.simplify(Qvol+Qsurf))
print("[1] alternative P = P0*r1/r (divergence-free):", sp.simplify(-sp.diff(r*P0*r1/r, r)/r))

# [2] Gate voltage of the stack (V_G - V_ch = -int E dr), D = Q_enc/(2 pi r), E_F = (D - P)/eps_F
def VG_expr(Pfun):
    D1 = Qch/(2*sp.pi*r); D2 = (Qch+Qt1)/(2*sp.pi*r); D3 = (Qch+Qt1+Qt2)/(2*sp.pi*r)
    return -(sp.integrate(D1/eI, (r, r0, r1)) + sp.integrate((D2-Pfun)/eF, (r, r1, r2)) + sp.integrate(D3/eB, (r, r2, r3)))
Vc = sp.simplify(VG_expr(P0))      # constant |P|
Vd = sp.simplify(VG_expr(P0*r1/r)) # divergence-free P
print("[2] V_G (constant |P|)        =", Vc)
print("[2] V_G (P = P0 r1/r)         =", Vd)
# flat band: Qch = 0
VFB_c = Vc.subs(Qch, 0); VFB_d = Vd.subs(Qch, 0)
print("[2] polarization term, const |P| :", sp.simplify(VFB_c.subs({Qt1: 0, Qt2: 0})), " (= P0 tF/epsF, curvature-free)")
print("[2] polarization term, P~1/r     :", sp.simplify(VFB_d.subs({Qt1: 0, Qt2: 0})))

# planar limit check: r_i = R + offsets, R -> oo, line charge = 2 pi R sigma
Rb, tI, tF, tB, s1, s2, sch = sp.symbols('R t_I t_F t_B sigma1 sigma2 sigmach', positive=True)
subsP = {r0: Rb, r1: Rb+tI, r2: Rb+tI+tF, r3: Rb+tI+tF+tB, Qch: 2*sp.pi*Rb*sch, Qt1: 2*sp.pi*(Rb+tI)*s1, Qt2: 2*sp.pi*(Rb+tI+tF)*s2}
lim_c = sp.limit(Vc.subs(subsP), Rb, sp.oo)
planar = -(sch*tI/eI + ((sch+s1)-P0)*tF/eF + (sch+s1+s2)*tB/eB)
print("[2] planar limit (const |P|) - planar formula =", sp.simplify(lim_c - planar))
lim_d = sp.limit(Vd.subs(subsP), Rb, sp.oo)
print("[2] planar limit (P~1/r)     - planar formula =", sp.simplify(lim_d - planar))

# [3] Sign table: compensating trapped charge vs polarization state (flat-band Vth shift = V_FB)
#   state LVT: P inward (P0<0) ; bound surface charge at r1 = P.n = -P0*(...)  n=-r_hat at r1, n=+r_hat at r2
Pm = sp.symbols('Pm', positive=True)
for state, Pval in (("P inward (toward channel)", -Pm), ("P outward (toward gate)", Pm)):
    sig_b_r1 = -Pval      # P.n with n = -r_hat at inner surface
    sig_b_r2 = Pval       # n = +r_hat at outer surface
    comp1 = -sig_b_r1     # compensating free charge areal density at r1
    comp2 = -sig_b_r2
    dVP = sp.simplify(VFB_c.subs({Qt1: 0, Qt2: 0, P0: Pval}))
    dV1 = sp.simplify(VFB_c.subs({P0: 0, Qt2: 0, Qt1: 2*sp.pi*r1*comp1}))
    dV2 = sp.simplify(VFB_c.subs({P0: 0, Qt1: 0, Qt2: 2*sp.pi*r2*comp2}))
    dV1 = sp.expand_log(dV1, force=True); dV2 = sp.expand_log(dV2, force=True)
    print(f"[3] {state}: dV_P = {dVP}; comp. charge at r1 sign {sp.sign(comp1.subs(Pm,1))} -> dV = {dV1}; at r2 sign {sp.sign(comp2.subs(Pm,1))} -> dV = {dV2}")
print("[3] reading: channel-side (r1) compensation has the opposite Vth sign to dV_P (counteracts MW);"
      " gate-side (r2) compensation has the same sign (adds to MW).")

# [4] Vth leverage of trapped charge per unit area at r1 and r2, coax / planar
x, a, b, e1, e2 = sp.symbols('x a b e1 e2', positive=True)
# nondimensional: r1 = 1 (unit), tF = x, tB = b*x ; e1 = epsF/epsB
L1c = sp.log(1+x)/eF + sp.log((1+x+b*x)/(1+x))/eB
L1p = x/eF + b*x/eB
L2c = (1+x)*sp.log((1+x+b*x)/(1+x))/eB
L2p = b*x/eB
rat1 = sp.simplify(L1c/L1p); rat2 = sp.simplify(L2c/L2p)
print("[4] leverage ratio at r1 (coax/planar):", rat1)
rat1e = sp.expand_log((L1c/L1p).subs({eF: e1*eB}), force=True)
rat2e = sp.expand_log(L2c/L2p, force=True)
print("[4] r1 ratio series in x (e1 = epsF/epsB):", sp.factor(sp.series(rat1e, x, 0, 2).removeO()))
print("[4] leverage ratio at r2 (coax/planar):", rat2, " series:", sp.factor(sp.series(rat2e, x, 0, 2).removeO()))
c1 = sp.series(rat1e, x, 0, 2).removeO().coeff(x, 1); c2 = sp.series(rat2e, x, 0, 2).removeO().coeff(x, 1)
print("[4] first-order (rat2 - rat1)/x =", sp.factor(c2 - c1), " -> positive iff 1 + b*(2*e1 - 1) > 0 (not universal)")
print("[4] counter-example check e1=1/8, b=4, x=1/20:", sp.N((rat2e - rat1e).subs({e1: sp.Rational(1, 8), b: 4, x: sp.Rational(1, 20)})))
# grid scan (generic dimensionless values, not product values)
import itertools
mx1 = 0; mn_diff = 10
for xv, bv, ev in itertools.product([sp.Rational(k, 20) for k in (1, 2, 4, 8, 12, 20)], [sp.Rational(1, 4), sp.Rational(1, 2), 1, 2], [sp.Rational(1, 4), sp.Rational(1, 2), 1, 2, 4]):
    v1 = float(rat1.subs({x: xv, b: bv, eF: ev*eB}).subs(eB, 1)); v2 = float(rat2.subs({x: xv, b: bv}))
    mx1 = max(mx1, v1, v2); mn_diff = min(mn_diff, v2 - v1)
print(f"[4] grid: max ratio = {mx1:.4f} (<1 expected); min(rat2 - rat1) = {mn_diff:.4f} (>0 means r1 charge loses more leverage than r2 charge)")

# [5] MFIS-like limit (no GBL, tB = 0): full channel-side compensation of bound charge at r1
y = sp.symbols('y', positive=True)   # tF / r1
# const |P|: MW change from full compensation relative to polarization MW
#   dV_P = P0 tF/epsF ; dV_comp(r1) = -(2 pi r1 * (P0))/(2 pi) * ln(r2/r1)/epsF  for P outward, comp = +P0? use magnitudes
res_c = 1 - sp.log(1+y)/y            # residual fraction of polarization MW left after full r1 compensation
res_d = sp.simplify(1 - (sp.log(1+y))/(sp.log(1+y)))  # P ~ r1/r: polarization term = P0 r1 ln(1+y)/epsF
print("[5] residual MW fraction after full r1 compensation, const |P|:", res_c, " series:", sp.series(res_c, y, 0, 3).removeO())
print("[5] same, P ~ 1/r:", res_d, " (planar: 0)")
print("[5] check planar (y->0) limit const |P|:", sp.limit(res_c, y, 0))

# [6] Residual field in FE at V_G = 0 with full r1 compensation (no GBL, IL kept), constant |P|
#   short circuit: solve Qch from V_G = 0
Vsc = Vc.subs({Qt2: 0, r3: r2})
sol = sp.solve(sp.Eq(Vsc.subs(Qt1, -2*sp.pi*r1*(-P0)), 0), Qch)[0]  # P outward -> bound at r1 = -P0, comp = +P0
EF = ((sol + 2*sp.pi*r1*P0)/(2*sp.pi*r) - P0)/eF
print("[6] Qch at short circuit:", sp.simplify(sol))
EF1 = sp.simplify(EF.subs(r, r1)); EF2 = sp.simplify(EF.subs(r, r2))
print("[6] E_F(r1)*epsF/P0 =", sp.simplify(EF1*eF/P0), "; E_F(r2)*epsF/P0 =", sp.simplify(EF2*eF/P0))
meanEF = sp.simplify(sp.integrate(EF, (r, r1, r2))/(r2-r1))
print("[6] mean E_F over FE =", meanEF, "(planar with full comp.: 0)")
# [6'] CORRECTED 2026-12-03 (review 2-M1). The earlier expansion held the IL thickness w fixed while y -> 0,
#       which is valid only for y*epsI/epsF << w; it was then reported as a "no GBL" result without the IL condition.
#       Here the IL/FE thickness ratio kappa = t_I/t_F is held fixed (same physical stack shape), r1 = 1, r0 = 1 - kappa*y.
kap, uu = sp.symbols('kappa u', nonnegative=True)   # u = (r - r1)/t_F in [0, 1]
ndk = {r1: 1, r2: 1+y, r0: 1-kap*y}
EFk = sp.simplify((EF*eF/P0).subs(ndk))
print("[6'] exact E_F epsF/P0 (r1=1, r0=1-kappa*y):", EFk)
EFku = EFk.subs(r, 1+uu*y)
ser6 = sp.simplify(sp.series(EFku, y, 0, 2).removeO())
f_def = (1/eF)/(1/eF + kap/eI)     # = (t_F/eps_F)/(t_F/eps_F + t_I/eps_I)
print("[6'] first order in y:", ser6)
print("[6'] check  == y*(f/2 - u), f=(tF/epsF)/(tF/epsF+tI/epsI):", sp.simplify(ser6 - y*(f_def/2 - uu)) == 0)
EF0 = sp.simplify(EFk.subs(kap, 0))
print("[6'] no IL (kappa=0) exact:", EF0, " == y/((1+u y) ln(1+y)) - 1 at r=1+u*y:",
      sp.simplify(EF0.subs(r, 1+uu*y) - (y/((1+uu*y)*sp.log(1+y)) - 1)) == 0)
print("[6'] sign change inside FE at u = f/2 (first order); field parallel to P for u < f/2, antiparallel for u > f/2")
# FE voltage (field integral) relative to P0 tF/epsF: should be O(y^2) -> sign-changing field nearly integrates to zero
Kr = sp.simplify((EFk + 1)*r)                 # EFk = K/r - 1 with K independent of r
print("[6'] K independent of r:", sp.diff(Kr, r) == 0)
VFE = sp.expand_log((Kr*sp.log(1+y) - y)/y, force=True)   # (int E_F dr)*epsF/(P0*t_F), t_F = y (r1 = 1)
print("[6'] int_FE E_F dr / (P0 tF/epsF), series:", sp.simplify(sp.series(VFE, y, 0, 3).removeO()))
print("[6'] no-IL case same integral (exact):", sp.simplify(VFE.subs(kap, 0)))
print("[6'] mean of E_F epsF/P0 over FE, first order: y*(f/2 - 1/2) =", sp.simplify(ser6.subs(uu, sp.Rational(1, 2))))
# old reported expression = flat band (Qch = 0) field: check it needs nonzero V_G
EFfb = ((2*sp.pi*r1*P0)/(2*sp.pi*r) - P0)/eF
VGfb = -sp.integrate(EFfb, (r, r1, r2))
print("[6'] old expression -(r-r1)/r1 is E_F at Qch=0 (flat band); V_G needed =", sp.simplify(VGfb),
      "-> series", sp.series(sp.simplify(VGfb.subs({r1: 1, r2: 1+y})*eF/P0), y, 0, 3).removeO(), "(x P0 r1/epsF; nonzero, so not short circuit)")
for yv, kv, ef, ei in ((sp.Rational(1,5), 0, 25, sp.Rational(39,10)), (sp.Rational(1,5), sp.Rational(1,4), 25, sp.Rational(39,10)),
                       (sp.Rational(1,50), sp.Rational(1,4), 25, sp.Rational(39,10))):
    e_ = EFk.subs({y: yv, kap: kv, eF: ef, eI: ei})
    print(f"[6'] generic check y={yv}, kappa={kv}, epsF/epsI={sp.N(ef/ei,3)}: E(r1)={sp.N(e_.subs(r,1),4)}, E(r2)={sp.N(e_.subs(r,1+yv),4)},"
          f" first-order r1 = {sp.N((f_def/2*yv).subs({kap: kv, eF: ef, eI: ei}),4)}")

# [7] Field change at the channel-side and gate-side boundaries when P switches (fixed V_G, no trapped charge), const |P|
dVP = 2*P0*(r2-r1)/eF
S = sp.log(r1/r0)/eI + sp.log(r2/r1)/eF + sp.log(r3/r2)/eB
dQ = 2*sp.pi*dVP/S
dE_ch = dQ/(2*sp.pi*eI*r0); dE_g = dQ/(2*sp.pi*eB*r3)
Sp = tI/eI + tF/eF + tB/eB
dE_ch_p = (dVP/Sp)/eI; dE_g_p = (dVP/Sp)/eB
geo = {r0: Rb, r1: Rb+tI, r2: Rb+tI+tF, r3: Rb+tI+tF+tB}
ratio_ch = sp.simplify((dE_ch/dE_ch_p).subs(geo)); ratio_g = sp.simplify((dE_g/dE_g_p).subs(geo))
print("[7] channel-side boundary dE coax/planar:", ratio_ch)
print("[7] gate-side boundary dE coax/planar:", ratio_g)
print("[7] limits R->oo:", sp.limit(ratio_ch, Rb, sp.oo), sp.limit(ratio_g, Rb, sp.oo))
# bound: t/(r_out) <= ln(r_out/r_in) <= t/r_in  -> r0*S <= Sp <= r3*S
mnc = 10; mxg = 0
for Rv, tIv, tFv, tBv, ei, ef, eb in itertools.product([1, 2, 5, 20], [sp.Rational(1, 10), sp.Rational(1, 2)], [sp.Rational(1, 2), 1, 2], [sp.Rational(1, 4), 1], [1], [2, 8], [1, 3]):
    s = {Rb: Rv, tI: tIv, tF: tFv, tB: tBv, eI: ei, eF: ef, eB: eb}
    mnc = min(mnc, float(ratio_ch.subs(s))); mxg = max(mxg, float(ratio_g.subs(s)))
print(f"[7] grid: min channel-side ratio = {mnc:.4f} (>1 expected), max gate-side ratio = {mxg:.4f} (<1 expected)")

# [8] Dimensional checks (sympy.physics.units; pint/uncertainties not installed in this venv)
C, m, V = u.coulomb, u.meter, u.volt
eps = u.farad/m
checks = {
    "P0/epsF [V/m]": ((C/m**2)/eps, V/m),
    "P0*tF/epsF [V]": ((C/m**2)*m/eps, V),
    "Q'/(2 pi eps r) [V/m]": ((C/m)/(eps*m), V/m),
    "Q'/(2 pi eps) ln() [V]": ((C/m)/eps, V),
}
for k, (expr, target) in checks.items():
    ok = sp.simplify(u.convert_to(expr/target, [u.kg, u.m, u.s, u.A]))
    print(f"[8] {k}: ratio to target in SI base = {ok}")
# [10] channel-side MW-gain boundary, planar, full compensation |sigma_t1| = P_r (constant |P|)
Pr, dPr = sp.symbols('P_r dP_r', positive=True)
lhs = 2*dPr*tF/eF; rhs = 2*Pr*(tF/eF + tB/eB)
print("[10] MW gain iff dP_r >", sp.simplify(sp.solve(sp.Eq(lhs, rhs), dPr)[0]), "= P_r*(1 + tB*epsF/(tF*epsB)):",
      sp.simplify(sp.solve(sp.Eq(lhs, rhs), dPr)[0] - Pr*(1 + tB*eF/(tF*eB))) == 0)
print("[9] No uncertainty propagation: the source gives no measured inputs; all results above are symbolic/dimensionless.")
