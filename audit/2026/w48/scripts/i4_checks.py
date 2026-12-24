# W48 item 4 checks: flexible DPP-DTT charge-trap memory, HfO2/PPX-C (abstract only).
# Paper input used: ONLY "1 V memory window". Every other number (permittivities, times, layer ratios, device
# counts, capacitance) is ILLUSTRATIVE or background, not a paper value and not a product value.
# Run: venv_sympy python -I, sympy 1.14.0. Units via sympy.physics.units.
import sys, json, os
sys.stdout.reconfigure(encoding="utf-8")
import sympy as sp
from sympy.physics import units as u
print("sympy", sp.__version__)
f = lambda v, n=4: sp.N(v, n)
kB, q = sp.Rational(1380649, 10**29), sp.Rational(1602176634, 10**28)   # exact SI
kev = kB/q

# [0] bibliographic and wording trace
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "quarantine", "w48-s4")
m = json.load(open(os.path.join(Q, "crossref_recheck.json"), encoding="utf-8"))["message"]
print("\n[0]", m["title"][0], "|", m["container-title"][0], "| online", m["published-online"]["date-parts"][0])
print("    authors:", "; ".join(a["given"]+" "+a["family"] for a in m["author"]))
print("    history:", [(a["label"], a["value"]) for a in m["assertion"][:3]], "| license versions:", [l["content-version"] for l in m["license"]])
o = json.load(open(os.path.join(Q, "openalex.json"), encoding="utf-8"))
d = {p: w for w, ps in o["abstract_inverted_index"].items() for p in ps}
ab = " ".join(d[k] for k in sorted(d)); print("    OpenAlex date", o["publication_date"], "| abstract words", len(d))
for ph in ["flexible, solution-processable, three-terminal charge-trap flash (CTF) short-term memory device",
           "utilized as both the substrate and dielectric layer to ensure mechanical stability",
           "its performance was compared with that of an HfO 2 single-layer device",
           "The bilayer device exhibited a 1 V memory window",
           "paired-pulse facilitation (PPF) and spike-rate-dependent plasticity (SRDP)",
           "is consistent with modified charge-trapping and detrapping dynamics introduced by the additional PPX-C layer",
           "acts as a structural buffer, enabling endurance and retention under repetitive electrical stress"]:
    assert ph in ab, ph
    print("    phrase present:", ph)
for w in ["planar", "bottom-gate", "top-gate", "cylind", "p-type", "hole", "electron ", "bending", "radius", "cycles",
          "seconds", "temperature", "simulat", "thickness", "tunnel", "blocking", "single-layer device exhibited"]:
    print("    in abstract?", repr(w), w.lower() in ab.lower())

# [1] window -> charge per area for the gate-to-charge capacitance (any geometry, per unit reference area)
C = 1*u.micro*u.farad/u.centimeter**2
N = u.convert_to(C*1*u.volt/(q*u.coulomb), [u.farad, u.volt, u.coulomb, u.centimeter])
print("\n[1] N per (uF/cm2) at 1 V:", f(sp.Rational(1, 10**6)/q), "cm^-2 ; at illustrative 0.1 uF/cm2:", f(sp.Rational(1, 10**7)/q))

# [2] one-population trap filling/emission: PPF ratio and steady-state gain
n0, ninf, k, tp, dt, tau, t = sp.symbols("n0 n_inf k t_p Dt tau t", positive=True)
F = sp.Function("F")
sol = sp.dsolve(sp.Eq(F(t).diff(t), k*(ninf - F(t))), F(t), ics={F(0): n0}).rhs
after = lambda start: sol.subs({n0: start, t: tp}) if start != 0 else ninf*(1 - sp.exp(-k*tp))
assert sp.simplify(sol.subs({n0: 0, t: tp}) - after(0)) == 0
a1 = after(0); a2 = after(a1*sp.exp(-dt/tau))
ppf = sp.simplify(a2/a1)
target = 1 + sp.exp(-k*tp)*sp.exp(-dt/tau)
assert sp.simplify(ppf - target) == 0
fr = sp.symbols("f", positive=True)
print("\n[2] A2/A1 = 1 + (1-f) exp(-Dt/tau), f = 1-exp(-k t_p): verified; upper bound 2 (f->0, Dt->0)")
x = sp.symbols("x", positive=True); g = (1-fr)*sp.exp(-dt/tau)
ss = sp.solve(sp.Eq(x, fr + g*x), x)[0]
assert sp.simplify(ss/fr - 1/(1-g)) == 0
print("    steady-state gain A_inf/A1 = 1/(1-(1-f)exp(-Dt/tau)): verified")
for ff in (sp.Rational(1, 10), sp.Rational(1, 2)):
    for r in (sp.Rational(1, 10), 1, 3):
        G = (1-ff)*sp.exp(-r)
        print("    f =", ff, " Dt/tau =", r, " A2/A1 =", f(1+G), " A_inf/A1 =", f(1/(1-G)))

# [3] same population: window left after t
print("\n[3] W/W0 at t/tau = 1, 3, 10:", [f(sp.exp(-r)) for r in (1, 3, 10)])
tr, ts = 10**4, sp.Rational(1, 10)
tr_tau = tr/sp.log(2)
print("    illustrative: PPF tau = 0.1 s; 50% left at 1e4 s needs tau =", f(tr_tau), "s ; ratio =", f(tr_tau/ts),
      "; energy gap kT ln(ratio) at 300 K =", f(kev*300*sp.log(tr_tau/ts)), "eV")
print("    kT ln10 at 300 K =", f(kev*300*sp.log(10)*1000), "meV per decade; 1 s -> 10 y (3.156e8 s):", f(kev*300*sp.log(sp.Float("3.156e8"))), "eV")

# [4] log-uniform emission times between t1 and t2: log-time decay
t1, t2 = sp.symbols("t1 t2", positive=True)
occ = lambda tt, a, b: (sp.expint(1, tt/b) - sp.expint(1, tt/a))/sp.log(b/a)
chk = sp.Integral(sp.exp(-sp.Integer(5)/x)/x, (x, sp.Rational(1, 10), 10**5)).evalf(8)/sp.log(10**6)
print("\n[4] closed form vs integral (t=5 s, 0.1..1e5 s):", f(occ(sp.Integer(5), sp.Rational(1, 10), sp.Integer(10)**5), 8), f(chk, 8))
assert abs(occ(sp.Integer(5), sp.Rational(1, 10), sp.Integer(10)**5).evalf() - chk) < 1e-6
v = [occ(sp.Integer(10)**e, sp.Rational(1, 10), sp.Integer(10)**5).evalf() for e in range(0, 5)]
print("    fraction left at 1,10,1e2,1e3,1e4 s:", [f(z, 3) for z in v], "| mid-range drop per decade:", f(v[1]-v[2], 4), "vs 1/6 =", f(sp.Rational(1, 6)))

# [5] interface condition (any geometry) and coaxial voltage share of a low-k layer
eP, eH, r0, t0, Qp, r = sp.symbols("e_P e_H r0 t0 Qp r", positive=True)
E = lambda e, rr: Qp/(2*sp.pi*e*rr)
rb = r0 + t0
assert sp.simplify(E(eP, rb)/E(eH, rb) - eH/eP) == 0
dV = lambda e, a, b: sp.Integral(E(e, r), (r, a, b)).doit()
assert sp.simplify(sp.expand_log(dV(eP, r0, rb) - Qp/(2*sp.pi*eP)*sp.log(rb/r0), force=True)) == 0
print("\n[5] E_P/E_H at the shared interface = e_H/e_P (no interface charge); illustrative 3 and 20 ->", f(sp.Rational(20, 3)))
print("    planar limit share of low-k layer, equal thickness:", f(sp.Rational(20, 23), 3))
X = sp.symbols("X", positive=True); li, lo = sp.log(1+X), sp.log((1+2*X)/(1+X))
inn = (li/3)/(li/3 + lo/20); out = (lo/3)/(lo/3 + li/20)
assert sp.limit(inn, X, 0) == sp.Rational(20, 23) and sp.limit(out, X, 0) == sp.Rational(20, 23)
hi_in = 1/(3*(li/3 + lo/20)) * 2*X   # field at inner radius of low-k layer / (V/2t)
hi_out = 1/(3*(lo/3 + li/20)) * 2*X/(1+X)
hf_in = 1/(20*(li/3 + lo/20)) * 2*X/(1+X)   # peak HfO2 field, low-k inside
hf_out = 1/(20*(lo/3 + li/20)) * 2*X         # peak HfO2 field, low-k outside
for xv in (sp.Rational(1, 4), sp.Rational(1, 2), 1):
    print("    t/r0 =", xv, "| share inner", f(inn.subs(X, xv), 3), " outer", f(out.subs(X, xv), 3),
          "| peak E(low-k)/(V/2t): inner", f(hi_in.subs(X, xv), 3), " outer", f(hi_out.subs(X, xv), 3),
          "| peak E(HfO2)/(V/2t): low-k inner", f(hf_in.subs(X, xv), 3), " low-k outer", f(hf_out.subs(X, xv), 3))
print("    planar limit peaks: low-k", f(sp.limit(hi_in, X, 0), 3), " HfO2", f(sp.limit(hf_in, X, 0), 3))
print("    HfO2 alone filling 2t, planar: 1 ; coaxial peak at r0:", [f((2*X/sp.log(1+2*X)).subs(X, xv), 3) for xv in (sp.Rational(1, 4), sp.Rational(1, 2), 1)])

# [6] zero failures in n devices: 95% upper bound on failing fraction (binomial)
print("\n[6] 95% upper bound, zero failures:", {nn: str(f(1 - sp.Rational(5, 100)**sp.Rational(1, nn), 3)) for nn in (1, 3, 10, 59)})
