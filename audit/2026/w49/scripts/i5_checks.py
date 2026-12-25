# W49 item 5 checks: conversion ratio (CR) between direct- and indirect-trapping models, 3D NAND (abstract only).
# Paper inputs used: ONLY "less than 4%", "x1500", "16 KB". Everything else (x, L/a, V0, W/V0, p, s) is ILLUSTRATIVE.
# The trapping equations are this report's minimal framework, NOT the paper's formulation (not read).
# Run: venv_sympy python -I, sympy 1.14.0
import sys, json, os, re, math
sys.stdout.reconfigure(encoding="utf-8")
import sympy as sp
from sympy.physics import units as u
print("sympy", sp.__version__)
f = lambda v, n=4: sp.N(v, n)
Z = lambda e: sp.simplify(e) == 0

# [0] bibliographic and wording trace (local copies of the Crossref record and the publisher landing page)
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "quarantine", "w49-s5")
m = json.load(open(os.path.join(Q, "crossref.json"), encoding="utf-8"))["message"]
g = lambda k: m[k]["date-parts"][0]
print("\n[0] authors:", "; ".join(a["given"]+" "+a["family"] for a in m["author"]))
print("    vol/issue/page", m["volume"], m["issue"], m["page"], "| created", m["created"]["date-time"], "| online", g("published-online"),
      "| print", g("published-print"), "| link versions", sorted({l["content-version"] for l in m["link"]}))
page = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", open(os.path.join(Q, "iop_landing.html"), encoding="utf-8").read()))
for d in ["Received 16 April 2026", "Revised 12 August 2026", "Accepted 18 August 2026", "Published 1 September 2026"]:
    assert d in page; print("    landing page:", d)
ab = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m["abstract"])).strip()
for ph in ["model-bridging framework", "employed here as a model-dependent scaling factor",
           "equating volumetric trapping rates from validated IT-based formulations",
           "capture cross section, mobility, and electrical field",
           "less than 4% error with experiment-calibrated technology computer-aided design for incremental step pulse program operation",
           "up to x1500 faster runtimes", "physically intuitive tendency across various device parameters", "16 KB-scale simulation",
           "program and erase operations"]:
    assert ph in ab, ph; print("    phrase present:", ph)
for w in ["cylind", "gate-all-around", "planar", "radius", "thickness", "temperature", "retention", "silicon", "measured", "nitride",
          "tail", "sigma", "error rate", "slope", "hole", "GIDL"]:
    print("    in abstract?", repr(w), w.lower() in ab.lower())

# [1] minimal local matching: R_IT = sIT*v*n*(Nt-nt), F = mu*E*n ; R_DT = sDT*F*(Nt-nt)
sIT, sDT, v, n, Nt, nt, mu, E, L, a, r, F0, x = sp.symbols("s_IT s_DT v n N_t n_t mu E L a r F_0 x", positive=True)
CR = sp.solve(sp.Eq(sDT*mu*E*n*(Nt-nt), sIT*v*n*(Nt-nt)), sDT)[0]/sIT
assert Z(CR - v/(mu*E))
print("\n[1] local matching: CR =", CR, "; d ln CR/d ln E =", sp.simplify(E*sp.diff(CR, E)/CR), "; no dependence on s_IT")
print("    field +10% -> CR change (%):", f(100*(1/sp.Rational(11, 10)-1)))
cm, s_, V = u.centimeter, u.second, u.volt
print("    dimension CR:", sp.simplify((cm/s_)/((cm**2/V/s_)*(V/cm))), "| dimension of mu*E/(s v Nt):",
      sp.simplify((cm**2/V/s_)*(V/cm)/(cm**2*(cm/s_)*cm**-3)))

# [2] flux attenuation, planar and coaxial, empty traps, steady state, no volume charge
lam = mu*E/(sIT*v*Nt)
Fp = sp.Function("F")
pl = sp.dsolve(sp.Eq(Fp(r).diff(r), -Fp(r)/lam), Fp(r), ics={Fp(0): F0}).rhs
assert Z(pl - F0*sp.exp(-r/lam))
G = sp.Function("G"); lam_r = lam*a/r          # |E(r)| = E*a/r, E = field magnitude at r=a ; G = r*F
cy = sp.dsolve(sp.Eq(G(r).diff(r), -G(r)/lam_r), G(r), ics={G(a): a*F0}).rhs
depth = sp.simplify(sp.integrate(1/lam_r, (r, a, a+L)))
assert Z(depth - (L/lam)*(1+L/(2*a)))
assert Z(cy.subs(r, a+L)/(a*F0) - sp.exp(-depth))
print("\n[2] planar capture depth x = L*s*v*Nt/(mu*E); coaxial depth = x*(1+L/(2a)): verified by dsolve and integral")
for q in (sp.Rational(1, 4), sp.Rational(1, 2), 1): print("    L/a =", q, " factor 1+L/(2a) =", f(1+sp.S(q)/2))
# local CR kept -> DT with local flux gives the same coaxial attenuation
assert Z(sp.integrate((v*r/(mu*E*a))*sIT*Nt, (r, a, a+L)) - depth)
print("    DT with local flux and local CR(r)=v r/(mu E a) gives the same depth: verified")
# DT with injected (unattenuated) flux: equal total captured charge
CRt = sp.solve(sp.Eq(sDT*F0*Nt*L, F0*(1-sp.exp(-L/lam))), sDT)[0]/sIT
assert Z(CRt - (v/(mu*E))*(1-sp.exp(-L/lam))/(L/lam))
print("    DT with injected flux: CR = (v/(mu E))*(1-exp(-x))/x  -> depends on s_IT, mu, E: verified")
print("    limits of (1-exp(-x))/x: x->0", sp.limit((1-sp.exp(-x))/x, x, 0), " x->oo", sp.limit((1-sp.exp(-x))/x, x, sp.oo))

# [3] uniform trapped charge: |E(r)| = [E a + rho (r^2-a^2)/(2 eps)]/r  (rho = magnitude of electron charge, gate outside, program)
rho, eps, sg = sp.symbols("rho epsilon s", positive=True)
Er = (E*a + rho*(r**2-a**2)/(2*eps))/r
assert Z(sp.diff(r*Er, r)/r - rho/eps)
k = sp.symbols("k", positive=True)            # k = L/a ; s = rho L/(eps E)
ratio = sp.simplify((Er.subs(r, a+L)/E).subs(rho, sg*eps*E/L).subs(L, k*a))
assert Z(ratio - (1+sg*(1+k/2))/(1+k))
print("\n[3] Gauss law (coaxial, uniform trapped charge) verified; E(outer)/E(inner) = [1+s(1+k/2)]/(1+k)")
print("    s=0,k=1/2:", f(ratio.subs({sg: 0, k: sp.Rational(1, 2)})), "| s=1,k=1/2:", f(ratio.subs({sg: 1, k: sp.Rational(1, 2)})), "| planar k->0,s=1:", ratio.subs({sg: 1, k: 0}))

# [4] ISPP with exponential injection: dVT/dt = K*P*exp((VG-VT)/V0)
VG, VT, V0, K, P, tp, dV, c, y = sp.symbols("V_G V_T V_0 K P t_p DV c y", positive=True)
t = sp.symbols("t", positive=True); X = sp.Function("X")   # X = exp(VT/V0)
sol = sp.dsolve(sp.Eq(X(t).diff(t), K*P/V0*sp.exp(VG/V0)), X(t))
print("\n[4] with X=exp(VT/V0) the pulse equation is linear in t:", sol)
# per pulse Y = exp((VT-VG)/V0): Y_end = Y_start + kappa ; Y_start(next) = Y_end*exp(-DV/V0)
kap = K*P*tp/V0
Ys = sp.solve(sp.Eq(y, y*sp.exp(-dV/V0) + kap), y)[0]
off = sp.simplify(V0*sp.log(Ys.subs(P, c*P)/Ys))
assert Z(sp.expand_log(off, force=True) - V0*sp.log(c))
print("    steady state: slope dVT/dVG = 1 for constant P ; P -> c*P shifts VT by V0*ln(c): verified")
def ispp(cf, nst=60, d=0.5, k0=1e-4):          # numbers in units of V0
    out, Y = [], math.exp(-12.0)
    for i in range(nst):
        Y += k0*cf; out.append(i*d + math.log(Y)); Y *= math.exp(-d)
    return out
b, h = ispp(1.0), ispp(1.25)
print("    numeric: slope", round((b[-1]-b[-2])/0.5, 6), " offset for c=1.25:", round(h[-1]-b[-1], 6), " ln 1.25 =", f(sp.log(sp.Rational(5, 4))))
# state-dependent P: VT = VG - V* + V0 ln P(VT)
Pf = sp.Function("P"); VTf = sp.Function("VT")
eq = VTf(VG) - VG - V0*sp.log(Pf(VTf(VG)))
sl = sp.solve(sp.diff(eq, VG).doit(), sp.diff(VTf(VG), VG))
w = sp.symbols("w", positive=True)             # test case P = exp(-VT/w): exact line, slope 1/(1+V0/w)
tst = sp.solve(sp.Eq(VT, VG + V0*(-VT/w)), VT)[0]
assert Z(sp.diff(tst, VG) - 1/(1+V0/w))
print("    quasi-steady slope = 1/(1 - V0 dlnP/dVT); test case P=exp(-VT/w) gives 1/(1+V0/w): verified")
print("    'percent of range' tolerance: offset = 0.04 W -> c = exp(0.04 W/V0); W/V0=10:", f(sp.exp(sp.Rational(4, 10))), " W/V0=5:", f(sp.exp(sp.Rational(2, 10))))

# [5] table: how weakly VT constrains CR
Pc = lambda z: 1-sp.exp(-z)
sens = sp.simplify(x*sp.diff(sp.log(Pc(x)), x)); assert Z(sens - x/(sp.exp(x)-1))
print("\n[5] dlnP/dlnCR = x/(exp(x)-1): verified. columns x = 0.3, 1, 3")
xs = [sp.Rational(3, 10), sp.S(1), sp.S(3)]
row = lambda name, fn: print("    %-52s" % name, [str(f(fn(z), 3)) for z in xs])
row("P planar", Pc)
row("P coaxial, L/a=1/2", lambda z: Pc(z*sp.Rational(5, 4)))
row("offset/V0, planar CR used in coaxial cell", lambda z: -sp.log(Pc(z*sp.Rational(5, 4))/Pc(z)))
row("dlnP/dlnCR", lambda z: z/(sp.exp(z)-1))
row("offset/V0, CR x2", lambda z: sp.log(Pc(2*z)/Pc(z)))
row("offset/V0, CR /2", lambda z: sp.log(Pc(z/2)/Pc(z)))
row("largest possible offset/V0, CR->oo", lambda z: -sp.log(Pc(z)))
row("loss of P for CR 4% low (%)", lambda z: 100*(1-Pc(sp.Rational(96, 100)*z)/Pc(z)))

# [6] sample size and speed-up arithmetic
N = 16*1024*8
z = sp.symbols("z", positive=True)
q1 = sp.nsolve(sp.erfc(z/sp.sqrt(2))/2 - sp.Rational(1, N), z, 4)
print("\n[6] 16 KB =", N, "bits; 1/N =", f(sp.Rational(1, N)), "; one-sided normal quantile z =", f(q1),
      "; 95% upper bound for zero events =", f(1-sp.Rational(5, 100)**sp.Rational(1, N)))
for p in (sp.Rational(9, 10), sp.Rational(99, 100), sp.Rational(999, 1000)):
    print("    accelerated share", p, "-> overall speed-up", f(1/((1-p)+p/1500)))
