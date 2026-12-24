"""Item 4 checks. Inputs are printed values of arXiv:2611.25096v1 (Sec. III, Tables I-III).
Everything derived here is ENGINEERING_INFERENCE, not a source result."""
import itertools
import sympy as sp
from sympy import Rational as R, log, exp
print("sympy", sp.__version__)
kB = 8.617333262e-5            # eV/K, exact SI ratio k/e (rounded)
T = lambda c: c + 273.15
# printed slacks (ps)
P = {1: 41.5, 2: 40.2, 3: 32.5, 4: 31.0, 5: 4.0, 6: 2.5, 7: 2.1, 8: 1.7}
# rounding half-width by printed digits: integers +-0.5, one decimal +-0.05
W = {1: .05, 2: .05, 3: .05, 4: .5, 5: .5, 6: .05, 7: .05, 8: .05}
def rng(f, keys):
    v = [f(*[P[k] + s*W[k] for k, s in zip(keys, sg)]) for sg in itertools.product((-1, 1), repeat=len(keys))]
    return f(*[P[k] for k in keys]), min(v), max(v)

print("\nC1 fresh setup budget at zero slack (single cycle, 1 GHz)")
Tck, Ll, Lc, ts = sp.symbols('T_ck L_l L_c t_su')
print("  t_su+margins =", sp.solve(Tck + Lc - Ll - ts, ts)[0], "=", 1000 + 450 - 1400, "ps")

print("\nC2 slack loss with fractional path ageing: S = L_l*l_h - L_c*k_c ; uniform-hot U = L_l*l_h - L_c*k_h")
lh, kh, kc, rho = sp.symbols('l_h k_h k_c rho', positive=True)
S = Ll*lh - Lc*kc; U = Ll*lh - Lc*kh
print("  S-U =", sp.factor(S - U))
print("  bound (k_h=rho*l_h, k_c>=0): U/S >=", sp.simplify((U/S).subs({kh: rho*lh, kc: 0})))
for r in (1, 2): print("   rho=%d: U/S >= %.3f" % (r, 1 - r*450/1400))
for c in (1, 3): print("   case %d, rho=1: l_h between %.2f%% and %.2f%%; U between %.1f and %.1f ps" % (c, 100*P[c]/1400, 100*P[c]/950, P[c]*950/1400, P[c]))

print("\nC3 gradient-only part of setup loss, from the hold table: S_hold = 900*(k_h-k_c)")
for a, h in ((1, 5), (3, 7)):
    g = rng(lambda x: 450/900*x, (h,)); f = rng(lambda s, x: 100*0.5*x/s, (a, h)); u = rng(lambda s, x: s - .5*x, (a, h))
    print("  cases %d/%d: 450*(k_h-k_c) = %.2f ps [%.2f,%.2f]; share %.1f%% [%.1f,%.1f]; uniform-hot loss %.1f ps [%.1f,%.1f]" % (a, h, *g, *f, *u))
    print("     k_h-k_c = %.3f%% of 900 ps ; per degC (linear over 15): %.3f ps/K" % (100*P[h]/900, P[h]/15))
print("  hold loss under uniform ageing with matched paths: 900*(k-k) = 0")

print("\nC4 duty-cycle effect (cool side 50% -> 10%): slack change")
for a, b, L, t in ((1, 2, 450, 110), (3, 4, 450, 90), (5, 6, 900, 110), (7, 8, 900, 90)):
    d = rng(lambda x, y: x - y, (a, b))
    print("  cases %d->%d (%d C): +%.1f ps [%.2f,%.2f] = %.3f%% [%.3f,%.3f] of %d ps ; removes %.0f%% of loss" % (a, b, t, *d, *(100*x/L for x in d), L, 100*d[0]/P[a]))

print("\nC5 ratio 125/110 pair over 105/90 pair")
for a, b in ((1, 3), (2, 4), (5, 7), (6, 8)):
    print("  case %d/%d: %.2f [%.2f,%.2f]" % (a, b, *rng(lambda x, y: x/y, (a, b))))

print("\nC6 apparent Arrhenius energy (one prefactor, same ageing fraction law on both paths)")
x = sp.symbols('x')
ar = lambda E, c: sp.exp(-E/(kB*T(c)))
def Ea(L1, L2, r):
    f = L1*ar(x, 125) - L2*ar(x, 110) - r*(L1*ar(x, 105) - L2*ar(x, 90))
    g = sp.lambdify(x, f*sp.exp(x/(kB*T(125))), 'math')
    lo, hi = 1e-4, 3.0
    s = g(lo) if abs(g(lo)) > 0 else -1
    # bisection
    if g(lo)*g(hi) > 0: return float('nan')
    for _ in range(200):
        m = (lo + hi)/2
        if g(lo)*g(m) <= 0: hi = m
        else: lo = m
    return (lo + hi)/2
print("  setup, cases 1,3: %.3f eV [%.3f,%.3f]" % rng(lambda a, b: Ea(1400, 450, a/b), (1, 3)))
print("  hold,  cases 5,7: %.3f eV [%.3f,%.3f]" % rng(lambda a, b: Ea(900, 900, a/b), (5, 7)))
print("  hold, if '4' means 4.0+-0.05: [%.3f,%.3f]" % (Ea(900, 900, 3.95/2.15), Ea(900, 900, 4.05/2.05)))
E1 = Ea(1400, 450, 41.5/32.5)
A = 41.5/float(1400*ar(E1, 125) - 450*ar(E1, 110))
a = {c: A*float(ar(E1, c)) for c in (125, 110, 105, 90)}
print("  setup-fit ageing fractions (%):", {c: round(100*v, 2) for c, v in a.items()})
print("  hold predicted by the setup fit: %.1f ps (printed 4), %.1f ps (printed 2.1)" % (900*(a[125]-a[110]), 900*(a[105]-a[90])))
E2 = Ea(900, 900, 4/2.1)
for E in (E1, E2):
    print("  Ea=%.3f eV: rate factor 125/110 = %.2f, 105/90 = %.2f" % (E, float(ar(E, 125)/ar(E, 110)), float(ar(E, 105)/ar(E, 90))))

print("\nC7 thermal field equivalence, rate ~ exp(gamma*E - Ea/kT) (background)")
g, dE, Es, k, Th, Tc = sp.symbols('gamma dE E_a k T_h T_c', positive=True)
print("  dE_eq =", sp.factor(sp.solve(g*dE - Es/k*(1/Tc - 1/Th), dE)[0]))

print("\nC8 coaxial vs planar (background)")
Q, e, r, ri, ro, xx = sp.symbols('Q e r r_i r_o x', positive=True)
V = sp.integrate(Q/(2*sp.pi*e*r), (r, ri, ro))
print("  dV =", sp.simplify(V), "; check:", sp.simplify(sp.expand_log(V - Q/(2*sp.pi*e)*log(ro/ri), force=True)))
inner = sp.simplify((Q/(2*sp.pi*e*ri))/(Q/(2*sp.pi*e)*log(1+xx)/(xx*ri)))
print("  E(r_in)/(V/t) =", inner, "; x=0.5: inner %.2f outer %.2f" % (float(inner.subs(xx, .5)), float((inner/(1+xx)).subs(xx, .5))))

print("\nC9 prediction of the setup-only fit (C6) for untested scenario-A temperature maps, 50% duty")
f = lambda Tl, Tc_: 1400*A*float(ar(E1, Tl)) - 450*A*float(ar(E1, Tc_))
for Tl, Tc_ in ((125, 110), (125, 125), (110, 110), (110, 125)):
    print("  launch %d C, capture %d C: setup loss %.1f ps" % (Tl, Tc_, f(Tl, Tc_)))

print("\nC10 how far C2 and C3 depend on their assumptions (added after the first review)")
r = sp.symbols('rho', positive=True)
lim = sp.solve(sp.Eq(1 - r*R(450, 1400), R(1, 2)), r)[0]
print("  C2 bound exceeds 1/2 for rho <", lim, "= %.3f" % float(lim))
U_S = lambda rho_, kap: (1400 - 450*rho_)/(1400 - 450*rho_*kap)   # kap = k_c/k_h of the capture path
print("  U/S above that limit depends on kap = k_c/k_h: rho=2:", {k: round(U_S(2, k), 2) for k in (0, .5, .8)}, "; rho=2.5:", {k: round(U_S(2.5, k), 2) for k in (0, .5, .8)})
for a_, h_ in ((1, 5), (3, 7)):
    need = P[a_]/2/450; have = P[h_]/900
    print("  cases %d/%d: gradient part = half of setup loss needs k_h-k_c = %.2f%% ; C3 infers %.3f%% ; factor %.1f" % (a_, h_, 100*need, 100*have, need/have))
H, fA, fB, dq, dh = sp.symbols('H f_A f_B dt_cq dt_h', positive=True)
dk = sp.solve(sp.Eq(H, 900*fB*r - dq + dh), r)[0]
print("  with clock fractions f_A, f_B at module temperature, launch clk-to-Q ageing dt_cq and hold-time ageing dt_h: gradient part =", sp.factor(450*fA*dk), "; f_A=f_B, dt=0:", sp.simplify((450*fA*dk).subs({fA: 1, fB: 1, dq: 0, dh: 0})))

