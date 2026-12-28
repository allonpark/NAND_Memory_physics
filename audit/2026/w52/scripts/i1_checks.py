# W52 item 1 checks: convex channel hole / spacer charge against lateral migration (abstract only).
# Paper inputs used: ONLY 21.1 %, 85 C, 100 s. Everything else is an illustrative, dimensionless choice of this report.
# Run: venv_sympy python -I ; sympy 1.14.0
import sys, os, re, html, random
sys.stdout.reconfigure(encoding="utf-8")
import sympy as sp, mpmath as mp
print("sympy", sp.__version__)
R = sp.Rational
f4 = lambda v, n=4: sp.N(v, n)

# [0] trace of bibliographic data and abstract wording
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "quarantine", "w52-s1", "iop_landing.html")
t = open(Q, encoding="utf-8", errors="replace").read()
s = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style).*?</\1>", "", t))))
ab = s[s.index("Abstract In this paper"):s.index("Export citation and abstract")]
P = ["single-erase scheme that suppresses lateral migration (LM)", "electric field (E-field) concentration of the convex channel hole profile",
     "concentrated beneath the word line (WL) rather than in the spacer region", "After an all-WL program, a single block erase removes electrons from the WL region",
     "electrons remain trapped in the spacer region", "TCAD simulations calibrated to measured data", "reduces the lateral E-field",
     "decreases the Vth shift at 85 °C for 100 s by 21.1 % compared with the conventional structure", "predicting improved retention",
     "Interference is not degraded relative to the conventional structure", "Beyond our SSDM2026 report", "quantitative E-field and trapped-electron-density profiles",
     "cell-to-cell interference analysis with its electrostatic origin", "the profile parameters, and the operational overhead"]
for p in P: assert p in ab, p
for p in ["Received 27 October 2026", "Revised 3 December 2026", "Accepted 21 December 2026", "Accepted Manuscript online 22 December 2026"]: assert p in s, p
print("[0] abstract phrases matched:", len(P), "; four page dates matched")
for w in ["cylind", "erased", "programmed", "neighbo", "pattern", "cycl", "vertical", "activation", "nm", " V ", "ms", "fabricat", "hole", "nitride"]:
    print("    in abstract?", repr(w), w in ab)

# [1] coaxial basis and a doubly curved gate stack (one dielectric, parallel faces, field along the normals)
x, a, b, th, R1, R2, V, Qp, e = sp.symbols("x a b t R_1 R_2 V Q epsilon", positive=True)
dV = sp.integrate(Qp/(2*sp.pi*e*x), (x, a, b))
assert sp.simplify(sp.expand_log(dV - Qp/(2*sp.pi*e)*sp.log(b/a), force=True)) == 0
F = R1*R2/(R2-R1)*sp.log((1+x/R1)/(1+x/R2))          # antiderivative of 1/((1+x/R1)(1+x/R2))
assert sp.simplify(sp.diff(F, x) - 1/((1+x/R1)*(1+x/R2))) == 0
print("\n[1] coaxial dV = Q'/(2 pi eps) ln(b/a): verified")
print("    limits: R2->oo gives R1 ln(1+t/R1):", sp.limit(F.subs(x, th), R2, sp.oo), "; R2=R1 gives t/(1+t/R1):", sp.simplify(sp.integrate(1/(1+x/R1)**2, (x, 0, th))))
def g(ta, k):    # E_channel * t / V ; ta = t/a ; k = a/R2 (axial curvature; + : channel bulges toward the WL)
    return 1/mp.quad(lambda u: 1/((1+ta*u)*(1+ta*k*u)), [0, 1])
ta = mp.mpf(1)/3
g0 = g(ta, 0); assert abs(g0 - 1/(3*mp.log(mp.mpf(4)/3))) < 1e-12
print("    t/a = 1/3: field at channel surface in units of V/t, and ratio to the straight coaxial hole")
for lab, k in [("straight", 0), ("R2=+3a", mp.mpf(1)/3), ("R2=+a", 1), ("R2=-3a", -mp.mpf(1)/3), ("R2=-a", -1)]:
    v = g(ta, k); print("     %-9s %.4f  ratio %.4f" % (lab, v, v/g0))
print("    J ~ exp(-B/E): factor in J for the ratios +5 %, +10 % at B/E = 20, 30: " + ", ".join("%.1f" % mp.exp(BE*(1-1/r)) for r in (mp.mpf("1.05"), mp.mpf("1.1")) for BE in (20, 30)))

# [2] linear lateral diffusion in the trap layer: spacer charge is a common offset
def evolve(q, steps, r=0.25):   # explicit, reflecting ends
    for _ in range(steps):
        n = len(q)
        q = [q[i] + r*((q[i-1] if i else q[i]) - 2*q[i] + (q[i+1] if i < n-1 else q[i])) for i in range(n)]
    return q
NW, LG, LS = 12, 20, 20
random.seed(1)
def build(pat, f):
    q = []
    for p in pat: q += [f]*(LS//2) + [float(p)]*LG + [f]*(LS//2)
    return q
def cells(q): return [sum(q[i*(LG+LS)+LS//2:i*(LG+LS)+LS//2+LG])/LG for i in range(NW)]
print("\n[2] linear diffusion, 12 cells, L_WL = L_spacer = 20 grid points")
rnd = [random.choice([0, R(1, 3), R(2, 3), 1]) for _ in range(NW)]
for st in (100, 400, 1600):
    out = {f: cells(evolve(build([1]*NW, f), st)) for f in (0.0, 0.211, 0.5)}
    er = {f: cells(evolve(build([0]*NW, f), st)) for f in (0.0, 0.211, 0.5)}
    L0 = 1-out[0.0][5]
    print("    sqrt(Dt)/L_WL = %.2f: all programmed: loss(f=0) = %.4f ; loss(f)/loss(0) = %.4f (f=.211), %.4f (f=.5) ; all erased: gain(f)/loss(0) = %.4f, %.4f"
          % ((0.25*st)**0.5/LG, L0, (1-out[0.211][5])/L0, (1-out[0.5][5])/L0, er[0.211][5]/L0, er[0.5][5]/L0))
    c0 = cells(evolve(build(rnd, 0.0), st)); c5 = cells(evolve(build(rnd, 0.5), st))
    d = [c5[i]-c0[i] for i in range(NW)]
    print("      random 4-level pattern: offset added by f=.5 per cell: min %.6f max %.6f" % (min(d), max(d)))

# [3] what 21.1 % fixes: R = s * r_L (vertical part unchanged)
Rm = R(211, 1000)
print("\n[3] R = s*r_L = 0.211 ; pairs (s, r_L):", [(str(k), str(f4(Rm/k, 3))) for k in (1, R(3, 4), R(1, 2), R(1, 4), Rm)])
print("    if the vertical loss rises by 10 % in the new shape, needed r_L at s = 0.5:", f4((Rm+R(1, 2)*R(1, 10))/R(1, 2), 3))
print("    with residual spacer filling f0 in the reference (linear, s=1): f = f0 + R(1-f0):", [(str(k), str(f4(k+Rm*(1-k), 3))) for k in (0, R(1, 10), R(3, 10))])

# [4] flux laws at the two edges, short time, s = 1
print("\n[4] law: f that gives 0.211 ; gain of an erased cell ; window closure (P loss + E gain), all relative to an empty spacer")
f = sp.symbols("f", positive=True)
for lab, Pl, Eg in [("diffusion  (1-f), f", 1-f, f), ("drift      (1-f), f^2", 1-f, f**2), ("step^2     (1-f)^2, f^2", (1-f)**2, f**2)]:
    sol = [z for z in sp.solve(sp.Eq(Pl, 1-Rm), f) if 0 < z < 1][0]
    W = Pl+Eg
    st = [z for z in sp.solve(sp.diff(W, f), f)]
    print("    %-24s f = %.4f ; P loss %.4f ; E gain %.4f ; closure %.4f ; stationary f %s closure %s ; E gain at f=1/2 %s"
          % (lab, sol, Pl.subs(f, sol), Eg.subs(f, sol), W.subs(f, sol), st, [W.subs(f, z) for z in st], Eg.subs(f, R(1, 2))))

# [5] thermal voltage and what 100 s at 85 C means at a lower temperature
kB = mp.mpf("8.617333262e-5")
print("\n[5] kT/q at 85 C = %.2f mV" % (kB*mp.mpf("358.15")*1000))
for Ea in (0.5, 1.0, 1.5):
    AF = mp.exp(Ea/kB*(1/mp.mpf("313.15")-1/mp.mpf("358.15")))
    print("    Ea = %.1f eV: 85 C -> 40 C factor %.1f ; 100 s -> %.3g s = %.2f h" % (Ea, AF, 100*AF, 100*AF/3600))
yr = 365.25*86400
print("    decades from 100 s to 1 year %.2f ; to 10 years %.2f" % (mp.log10(yr/100), mp.log10(10*yr/100)))
