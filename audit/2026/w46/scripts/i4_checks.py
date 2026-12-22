# W46 item 4 checks: gateless 1T-DRAM at cryogenic temperature (abstract only).
# Paper inputs used: ONLY the abstract numbers 0.26 V (300 K), 2.26 V (4 K), 414 uA (4 K), >500 s (77 K, 4 K), >1000 s.
# All other numbers (barriers, gain, exponent, Eg, curvature grids, sample sizes) are ILLUSTRATIVE, not paper or product values.
# Run: venv_sympy python, sympy 1.14.0. Units via sympy.physics.units (pint/uncertainties not installed in this venv).
import sys, json, os
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp
from sympy.physics import units as u
print("sympy", sp.__version__)
P = dict(positive=True)
kB = sp.Rational(1380649, 10**29); q = sp.Rational(1602176634, 10**28)   # exact SI values, J/K and C
kev = kB/q                                                              # eV/K
f = lambda v, n=4: sp.N(v, n)

# ---------------- [0] abstract wording trace
here = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(here, "..", "quarantine", "w46-s4", "crossref.json"), encoding="utf-8"))["message"]
ab = " ".join(m["abstract"].split())   # normalises no-break/thin spaces only
print("\n[0]", m["title"][0], "|", m["container-title"][0], m["volume"], m["issue"], m["article-number"],
      "| online", m["published-online"]["date-parts"][0], "| issue date", m["published"]["date-parts"][0],
      "|", m["license"][0]["content-version"], m["license"][0]["URL"])
print("    authors:", "; ".join(a["given"] + " " + a["family"] for a in m["author"]))
for ph in ["a gateless one-transistor DRAM (1T-DRAM) operation is demonstrated at cryogenic temperatures",
           "the latch window expands from 0.26 V at 300 K to 2.26 V at 4 K",
           "a large sensing margin of 414 μA at 4 K",
           "Suppressed Shockley–Read–Hall recombination at cryogenic temperatures improves static retention exceeding 500 s at 77 and 4 K",
           "with dynamic retention exceeding 1000 s",
           "potential of gateless 1T-DRAM for high-density cryogenic memory applications"]:
    assert ph in ab, ph
    print("    phrase present:", ph)
for w in ["silicon", "simulat", "TCAD", "measured", "fabricat", "floating", "impact", "bipolar", "hole", "bias", "nanowire", "trap"]:
    print("    word in abstract?", w, w.lower() in ab.lower())

# ---------------- [1] arithmetic on the abstract numbers
w3, w4 = sp.Rational(26, 100), sp.Rational(226, 100); h = sp.Rational(5, 1000)
print("\n[1] window ratio", f(w4/w3), "| rounding-only bounds", f((w4-h)/(w3+h)), "to", f((w4+h)/(w3-h)),
      "| difference", f(w4-w3), "V")
for T in (300, 77, 4):
    print("    kT/q at", T, "K =", f(kev*T*1000), "mV")
print("    window/(kT/q): 300 K", f(w3/(kev*300)), "; 4 K", f(w4/(kev*4)), "; kT ratio 300/4 =", 300/4)

# ---------------- [2] SRH: recombination at fixed n,p does not vanish with n_i
n, p, ni, tn, tp, k, T, Et, phi, nS = sp.symbols("n p n_i tau_n tau_p k T E_t phi_b n_S", **P)
a = sp.symbols("a", real=True)   # trap level: n1 = ni e^a, p1 = ni e^-a
n1, p1 = ni*sp.exp(a), ni*sp.exp(-a)
U = (p*n - ni**2)/(tp*(n + n1) + tn*(p + p1))
U0 = sp.simplify(sp.limit(U, ni, 0)); print("\n[2] U(n_i->0) =", U0)
assert sp.simplify(U0 - p*n/(tp*n + tn*p)) == 0
loss = sp.expand(sp.simplify(p/U0)); print("    p/U =", loss)
assert sp.simplify(loss - (tp + tn*p/n)) == 0
G = -U.subs({n: 0, p: 0}); print("    generation limit (n=p=0): G =", sp.simplify(G), "; midgap a=0:", sp.simplify(G.subs(a, 0)))
b = sp.symbols("b", **P)          # b = 1/(kT)
lt = sp.log((tn*p/n).subs(n, nS*sp.exp(-phi*b)))
print("    p/n needed for p/U = 500 s, illustrative tau_n = 1 us (tau_p neglected):", f(500*10**6))
print("    n = n_S exp(-phi_b/kT): d ln(tau)/d(1/kT) =", sp.simplify(sp.diff(sp.expand_log(lt), b)), "(tau_n, n_S, p held T-independent)")

# ---------------- [3] sensitivity of an activated retention time to the abstract's temperatures (illustrative barriers)
def dinv(Tc, Th): return (sp.Rational(1, Tc) - sp.Rational(1, Th))/kev   # 1/eV
print("\n[3] (1/kT_c - 1/kT_h): 300->77 K", f(dinv(77, 300)), "/eV ; 77->4 K", f(dinv(4, 77)), "/eV")
for e in (1, 10, 100):
    Ea = sp.Rational(e, 1000)
    print("    Ea =", e, "meV: log10 ratio 300->77 K =", f(Ea*dinv(77, 300)/sp.log(10)), "; 77->4 K =", f(Ea*dinv(4, 77)/sp.log(10)))
print("    Ea giving a factor 10: 300->77 K", f(1000*sp.log(10)/dinv(77, 300)), "meV ; 77->4 K", f(1000*sp.log(10)/dinv(4, 77)), "meV")
Eg = sp.Rational(112, 100)   # illustrative gap (Si-like); the abstract does not name the channel material
for Tc in (77, 4):
    l = (sp.Rational(3, 2)*sp.log(sp.Rational(Tc, 300)) - Eg/2*dinv(Tc, 300))/sp.log(10)
    print("    log10[n_i(%d K)/n_i(300 K)] for Eg = 1.12 eV (T-independent, Nc,Nv ~ T^1.5):" % Tc, f(l))

# ---------------- [4] latch condition beta (M-1) = 1 with Miller M
V, BV, be, m_ = sp.symbols("V BV beta m", **P)
M = 1/(1 - (V/BV)**m_)
VL = BV*(1 + be)**(-1/m_)
assert sp.simplify((be*(M - 1)).subs(V, VL) - 1) == 0
print("\n[4] V_L = BV (1+beta)^(-1/m) satisfies beta(M-1)=1 : True ; dV_L/dbeta =", sp.simplify(sp.diff(VL, be)))
for mm in (3, 5):
    print("    m =", mm, " V_L/BV for beta = 1/10, 1, 10, 100:", [str(f((1 + bb)**sp.Rational(-1, mm))) for bb in (sp.Rational(1, 10), sp.Integer(1), sp.Integer(10), sp.Integer(100))])
bu, bd = sp.symbols("beta_up beta_dn", **P)
W = BV*((1 + bu)**(-1/m_) - (1 + bd)**(-1/m_))
print("    dW/dbeta_up =", sp.simplify(sp.diff(W, bu)), "(<0); dW/dbeta_dn =", sp.simplify(sp.diff(W, bd)), "(>0)")

# ---------------- [5] read dissipation at 4 K
pw = u.convert_to(414*sp.Rational(1, 10**6)*u.ampere*1*u.volt, u.watt)
print("\n[5] 414 uA x 1 V =", f(pw/u.watt*10**6), "uW (lower bound per volt if margin = I1 - I0); cells per 1 W and 1 V, continuous:", f(1/(414*sp.Rational(1, 10**6)), 5))

# ---------------- [6] right-censored retention
al = sp.Rational(5, 100)
print("\n[6] zero losses among N cells at t: exponential mean lower 95% bound = N t / (-ln 0.05);  -ln0.05 =", f(-sp.log(al), 5))
print("    N = 1, t = 500 s:", f(500/(-sp.log(al))), "s")
for pf in (sp.Rational(1, 100), sp.Rational(1, 10**4), sp.Rational(1, 10**6)):
    print("    N for loss fraction <=", f(pf, 2), "at 95% with zero losses:", sp.ceiling(sp.N(sp.log(al)/sp.log(1 - pf), 20)))
print("    one carrier per 500 s =", f(q/500), "A")

# ---------------- [7] coaxial layer (VNAND default) and floating-channel boost loss by generation
Qp, eps, r, ri, ro, t, ts, g, s = sp.symbols("Qp epsilon r r_in r_out t t_s G sigma", **P)
dV = sp.integrate(Qp/(2*sp.pi*eps*r), (r, ri, ro))
assert sp.simplify(sp.expand_log(dV - Qp/(2*sp.pi*eps)*sp.log(ro/ri))) == 0
assert sp.simplify(sp.limit((Qp/(2*sp.pi*eps)*sp.log((ri + t)/ri)).subs(Qp, 2*sp.pi*ri*s), ri, sp.oo) - s*t/eps) == 0
print("\n[7] coaxial DeltaV and planar limit sigma t/eps: True")
print("    units: E", u.convert_to((u.coulomb/u.meter)/((u.farad/u.meter)*u.meter), u.volt/u.meter), "; DeltaV", u.convert_to((u.coulomb/u.meter)/(u.farad/u.meter), u.volt))
rc, e0, x, y = sp.symbols("r_ch q x y", **P)
Cp = 2*sp.pi*eps/sp.log((rc + t)/rc)                        # F/m
Ip = e0*g*sp.pi*(rc**2 - (rc - ts)**2)                      # A/m, uniform G in the tube
rate = Ip/Cp
ratio = sp.simplify((rate/(e0*g*ts*t/eps)).subs({t: x*rc, ts: y*rc}))
target = (1 - y/2)*sp.log(1 + x)/x
assert sp.simplify(ratio - target) == 0
print("    |dV/dt| coax =", sp.factor(rate), "\n    ratio to planar q G t_s t/eps = (1 - y/2) ln(1+x)/x : True ; limit x,y->0:", sp.limit(sp.limit(target, y, 0), x, 0))
print("    unit of q G t_s t/eps:", u.convert_to(u.coulomb/(u.meter**3*u.second)*u.meter*u.meter/(u.farad/u.meter), [u.volt, u.second]))
for yy in (sp.Rational(1, 10), sp.Rational(1, 4), sp.Rational(1, 2)):
    print("    y =", yy, ":", [(str(xx), str(f(target.subs({x: xx, y: yy})))) for xx in (sp.Rational(1, 4), sp.Rational(1, 2), sp.Integer(1))])
print("\nall asserts passed (arithmetic/algebra only; says nothing about the paper's device)")
