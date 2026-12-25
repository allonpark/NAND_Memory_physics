# W50 item 1 checks: 3D flash program-pulse stress alleviation (abstract only).
# Paper input used: ONLY "74% improvement in defect-parts per million". Everything else is ILLUSTRATIVE.
# All models here are this report's framework, NOT the paper's (body not read).
# Run: venv_sympy python -I, sympy 1.14.0
import sys, json, os, re
sys.stdout.reconfigure(encoding="utf-8")
import sympy as sp, mpmath as mp
print("sympy", sp.__version__, "mpmath", mp.__version__)
R = sp.Rational
f = lambda v, n=4: sp.N(v, n)
Z = lambda e: sp.simplify(sp.expand_log(sp.simplify(e), force=True)) == 0

# [0] bibliographic and wording trace
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "quarantine", "w50-s1")
m = json.load(open(os.path.join(Q, "crossref.json"), encoding="utf-8"))["message"]
g = lambda k: m[k]["date-parts"][0]
print("\n[0]", "; ".join(a["given"]+" "+a["family"] for a in m["author"]), "|", m["title"][0])
print("    vol/issue/page", m["volume"], m["issue"], m["page"], "| created", m["created"]["date-time"], "| online", g("published-online"),
      "| print", g("published-print"), "| link versions", sorted({l["content-version"] for l in m["link"]}),
      "| licence versions", [l["content-version"] for l in m["license"]])
page = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", open(os.path.join(Q, "iop_landing.html"), encoding="utf-8").read()))
for d in ["Received 26 October 2026", "Revised 24 November 2026", "Accepted 29 November 2026", "Published 11 December 2026"]:
    assert d in page; print("    landing page:", d)
ab = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m["abstract"])).strip()
assert ab in page; print("    Crossref abstract = landing-page abstract: True")
for ph in ["effects of program pulse stress techniques on 3D Flash Memory", "influence on fail modes manifestation",
           "extract the electrostatic potentials and electric fields in the memory cells",
           "74% improvement in defect-parts per million can be achieved",
           "proposed program pulse stress alleviating techniques",
           "tailored based on its severity for early detection, screen and diagnosis", "extend memory products lifetime"]:
    assert ph in ab, ph; print("    phrase present:", ph)
for w in ["NAND", "cylind", "gate-all-around", "charge trap", "word", "calibrat", "measured", "silicon", "wafer", "temperature", "voltage",
          "Weibull", "breakdown", "leakage", "short", "cycl", "endurance", "retention", "disturb", "program time", "speed", "threshold", "mechanical"]:
    print("    in abstract?", repr(w), w.lower() in ab.lower())

# [1] meaning of 74%
q = 1 - R(74, 100)
print("\n[1] remaining fraction if DPPM falls by 74%:", q, "=", f(q), " fold:", f(1/q), "| other reading, 1/1.74 =", f(1/R(174, 100)), "-> reduction %", f(100*(1-1/R(174, 100))))
for a in (R(1, 100), R(1, 10), 1, 2):
    print("    unit aggregation: expected defects per large unit", a, "-> reduction % at large unit", f(100*(1-(1-sp.exp(-q*a))/(1-sp.exp(-a)))))

# [2] DPPM = p*(1-C)
print("\n[2] outgoing DPPM = p*(1-C); same 0.26 from coverage alone or mixed")
for C0 in (R(1, 2), R(9, 10)):
    print("    C0 =", C0, "-> C' (p unchanged) =", f(1-q*(1-C0)), " | C' if p halves =", f(1-q*(1-C0)/R(1, 2)))

# [3] exact 95% interval of the ratio of two Poisson counts, equal exposure (Clopper-Pearson on n1/(n0+n1))
def cp(k, n, al=0.05):
    F = lambda p: mp.betainc(k, n-k+1, 0, p, regularized=True)
    G = lambda p: mp.betainc(k+1, n-k, 0, p, regularized=True)
    bis = lambda h, t: mp.findroot(lambda p: h(p)-t, (mp.mpf("1e-9"), 1-mp.mpf("1e-9")), solver="bisect", tol=1e-14, maxsteps=200, verify=False)
    return bis(F, al/2), bis(G, 1-al/2)
print("\n[3] reduction and exact 95% interval (equal exposure, independent fails)")
for n0, n1 in ((19, 5), (50, 13), (100, 26), (400, 104)):
    lo, hi = cp(n1, n0+n1); rl, rh = float(lo/(1-lo)), float(hi/(1-hi))
    print(f"    {n0} -> {n1}: reduction {100*(1-n1/n0):.1f}% ; interval {100*(1-rh):.1f}% to {100*(1-rl):.1f}%")
print("    units per arm for 50 baseline fails at an illustrative 100 DPPM:", R(50)/(R(100, 10**6)))

# [4] latent-defect wear-out: H = (damage-equivalent time/eta)^beta ; s = ratio of damage rate (softened/original)
ts, tu, eta, b, s1, s2, s = sp.symbols("t_s t_u eta beta s_1 s_2 s", positive=True)
H = lambda x, y: ((x*ts+y*tu)**b-(x*ts)**b)/eta**b      # fails in use after surviving screen (small H)
assert Z(H(s, s)/H(1, 1)-s**b)
lim = lambda x, y, bb: sp.limit((H(x, y)/H(1, 1)).subs(b, bb).subs(eta, 1), tu, 0)
print("\n[4] both softened: ratio = s^beta (exact in t_s, t_u): verified")
for bb in (R(1, 2), 1, 2):
    both, scr, use = q**bb, lim(q, 1, bb), lim(1, q, bb)
    assert Z(scr-q**(sp.S(bb)-1)) and Z(use-q)
    print("    beta", bb, "| both s=0.26:", f(both), "| screen only (t_u<<t_s) s^(beta-1):", f(scr), "| use only:", f(use),
          "| s needed for 0.26 if both:", f(q**(1/sp.S(bb))), "fold", f(q**(-1/sp.S(bb))))
for bb in (R(1, 2), 1, 2):
    v = (H(q, 1)/H(1, 1)).subs({b: bb, eta: 1, ts: 1, tu: 1}); print("    screen only, t_u = t_s, beta", bb, ":", f(v))
gam, dE = sp.symbols("gamma DeltaE", positive=True)
sol = sp.solve(sp.Eq(-b*gam*dE, sp.log(q)), dE)[0]
print("    with s = exp(-gamma*DeltaE), both: DeltaE =", sp.simplify(sol), "-> gamma*beta*DeltaE =", f(-sp.log(q)))

# [5] coaxial stack with an electron sheet q' (C/m) at r_c between tunnel (in) and blocking (out) parts; gate outside, V>0
r, rin, rc, rout, e1, e2, Qi, qp, V = sp.symbols("r r_in r_c r_out epsilon_1 epsilon_2 Q_i q' V", positive=True)
Vtot = sp.integrate(Qi/(2*sp.pi*e1*r), (r, rin, rc)) + sp.integrate((Qi+qp)/(2*sp.pi*e2*r), (r, rc, rout))
Si, So = sp.log(rc/rin)/(2*sp.pi*e1), sp.log(rout/rc)/(2*sp.pi*e2); S = Si+So
qi = sp.solve(sp.Eq(Vtot, V), Qi)[0]
assert sp.simplify(sp.expand_log(qi-(V-qp*So)/S, force=True)) == 0
assert sp.simplify(sp.expand_log(qi+qp-(V+qp*Si)/S, force=True)) == 0
print("\n[5] Q'_tun = (V - q' S_out)/S ; Q'_blk = (V + q' S_in)/S = Q'_tun + q' : verified; q'=0 -> both V/S (fields scale with V)")
A, B, u, dVT = sp.symbols("S_in S_out u DeltaV_T", positive=True)
Qb = ((u+dVT)+(dVT/B)*A)/(A+B)
assert sp.simplify(Qb-(u/(A+B)+dVT/B)) == 0
print("    with u = V - DeltaV_T and DeltaV_T = q' S_out: Q'_tun = u/S, Q'_blk = u/S + DeltaV_T/S_out: verified")
UG = sp.symbols("V_G", positive=True)
slope = sp.simplify(sp.diff(Qb.subs(u, UG-dVT), dVT)); print("    dQ'_blk/dDeltaV_T at fixed V_G =", sp.factor(slope), "(>0: blocking peaks at pulse end, tunnel at pulse start)")
k = sp.symbols("k", positive=True); print("    single layer, inner/outer field = r_out/r_in; planar average understates inner field by k/ln(1+k): k=1/2 ->", f((k/sp.log(1+k)).subs(k, R(1, 2))))

# [6] ISPP: dVT/dt = K exp(u/V0), u = V_G - V_T ; steady state slope 1, step D, width tp
V0, K, tp, D, d, u0, ue = sp.symbols("V_0 K t_p D d u_0 u_e", positive=True)
U0 = V0*sp.log((sp.exp(D/V0)-1)*V0/(K*tp)); UE = U0-D
assert sp.simplify(sp.exp(-UE/V0)-sp.exp(-U0/V0)-K*tp/V0) == 0
print("\n[6] peak overdrive u0 = V0 ln[(e^(D/V0)-1) V0/(K tp)], end overdrive ue = u0 - D: verified")
RR = sp.symbols("R", positive=True)
assert sp.simplify(sp.limit((sp.exp(D/V0)-1)*V0/(K*(D/RR)), D, 0)-RR/K) == 0
print("    continuous ramp R=D/tp, D->0: u0 = V0 ln(R/K); 10x slower ramp: -V0*", f(sp.log(10)))
P = lambda dd, tt: sp.log((sp.exp(dd)-1)/tt)          # u0/V0 up to a constant
Ee = lambda dd, tt: P(dd, tt)-dd
def sim(dd, tt, n=200):                                # exact pulse solution, V0=K=1
    vt, vg = 0.0, 0.0
    for i in range(n):
        vg += dd; pk = vg-vt; vt = float(mp.log(mp.exp(vt)+tt*mp.exp(vg)))
    return pk, vg-vt
for dd in (1, 2):
    dd = sp.S(dd)
    for name, D2, t2 in (("D/2, same tp (2x time)", dd/2, 1), ("D/2 and tp/2 (same time)", dd/2, R(1, 2)), ("D same, 2 tp (2x time)", dd, 2)):
        dp, de = P(D2, t2)-P(dd, 1), Ee(D2, t2)-Ee(dd, 1)
        a, c = sim(float(D2), float(t2)), sim(float(dd), 1.0)
        assert abs(a[0]-c[0]-float(dp)) < 1e-9 and abs(a[1]-c[1]-float(de)) < 1e-9
        print("    d = D/V0 =", dd, "|", name, "| change of tunnel peak /V0:", f(dp), "| change of final V_G at same V_T target /V0:", f(de))
print("    recursion agrees with closed form")

# [7] dimension checks
from sympy.physics import units as un
print("\n[7] Q'/(eps r):", sp.simplify((un.coulomb/un.meter)/((un.farad/un.meter)*un.meter)).subs(un.farad, un.coulomb/un.volt), "(V/m)",
      "| q' S:", sp.simplify((un.coulomb/un.meter)/(un.farad/un.meter)).subs(un.farad, un.coulomb/un.volt))
