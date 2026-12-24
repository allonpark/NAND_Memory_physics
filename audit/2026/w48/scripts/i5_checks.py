# W48 item 5 checks: wake-up and fatigue in TiN/Hf0.5Zr0.5O2/TiN capacitors (abstract only).
# The abstract contains NO numerical result. Every number below is ILLUSTRATIVE (not a paper or product value).
# Run: venv_sympy python, sympy 1.14.0. Units via sympy.physics.units (pint not installed in this venv).
import sys, json, os, re
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp
from sympy.physics import units as un
R = sp.Rational
f = lambda v, n=4: sp.N(v, n)
print("sympy", sp.__version__)

# [0] abstract wording trace
here = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(here, "..", "quarantine", "w48-s5", "crossref.json"), encoding="utf-8"))
m = m.get("message", m)
ab = " ".join(re.sub(r"<[^>]+>", "", m["abstract"]).split())
print("[0]", m["title"][0], "|", m["container-title"][0], m["volume"], m["issue"], m["article-number"], "| online", m["published-online"]["date-parts"][0])
for ph in ["defect-mediated changes in domain pinning without resolvable changes in phase composition",
           "in situ piezoresponse force microscopy", "domain depinning during wake-up and domain repinning during fatigue",
           "no systematic phase transformations or irreversible ferroelastic switching during electrical cycling",
           "wake-up originates from redistribution of pre-existing charged defects",
           "driven first by charge accumulation on these defects and later by defect generation",
           "a key factor in polarization instability"]:
    assert ph in ab, ph
    print("    phrase present:", ph)
for w in ["planar", "thickness", "nm", "MV/cm", "cycles", "oxygen", "vacanc", "temperature", "leakage", "imprint", "endurance", "orthorhombic", "NAND", "transistor"]:
    print("    word in abstract?", w, w.lower() in ab.lower())
print("    digits outside the formula:", re.findall(r"\d+(?:\.\d+)?", ab.replace("Hf0.5Zr0.5O2", "")))

# [1] parallel-plate film (ASSUMED local geometry), shorted ideal electrodes, uniform P; sheet sigma at depth u*d
s, e, d, u, z = sp.symbols("sigma epsilon d u z", positive=True)
E1 = sp.symbols("E1", real=True)
E1s = sp.solve(E1*u*d + (E1 + s/e)*(1-u)*d, E1)[0]          # Gauss jump sigma/eps; integral E dz = V = 0
E2s = sp.simplify(E1s + s/e)
print("\n[1] sheet: E(z<ud) =", sp.factor(E1s), "; E(z>ud) =", sp.factor(E2s))
assert sp.simplify(E1s + s*(1-u)/e) == 0 and sp.simplify(E2s - s*u/e) == 0
mean = sp.simplify(E1s*u + E2s*(1-u)); ms = sp.factor(E1s**2*u + E2s**2*(1-u))
Eu = s/(e*d)*(z - d/2)                                       # same areal charge spread uniformly
assert sp.simplify(sp.integrate(Eu, (z, 0, d))) == 0 and sp.simplify(sp.diff(Eu, z) - s/(e*d)) == 0
msu = sp.simplify(sp.integrate(Eu**2, (z, 0, d))/d)
print("    mean field:", mean, "| <E^2> sheet:", ms, "| <E^2> uniform:", msu)
assert mean == 0 and sp.simplify(ms/msu - 12*u*(1-u)) == 0
us = sp.solve(12*u*(1-u) - 1, u); print("    <E^2> equal at u =", us, [f(v) for v in us])
for v in (R(1,20), R(1,10), R(1,4), R(1,2)):
    r = 12*v*(1-v); print("    u =", v, " <E^2> ratio sheet/uniform =", f(r), " rms ratio =", f(sp.sqrt(r)), " peak-field ratio =", f(sp.Max(v, 1-v)*2))
# peak field: sheet max(u,1-u) sigma/eps ; uniform sigma/(2 eps)
assert sp.simplify(Eu.subs(z, d) - s/(2*e)) == 0

# [2] scales with units
q = R(1602176634, 10**28)*un.coulomb; e0 = sp.Float("8.8541878188e-12")*un.farad/un.meter
N = 10**16/un.meter**2                                        # 1e12 cm^-2
print("\n[2] 1 uC/cm^2 =", f((R(1,100)*un.coulomb/un.meter**2/q)*un.meter**2/10**4), "elementary charges per cm^2")
Ec = un.convert_to(q*N/(2*30*e0), [un.volt, un.meter]); print("    mid-film sheet, 1e12 cm^-2, eps_r = 30 (assumed): +/-", Ec)
Emv = float(Ec*un.meter/un.volt)/1e8
print("    in MV/cm:", round(Emv, 5), "| density for 1 MV/cm:", "%.3g cm^-2" % (1e12/Emv))

# [3] phase conversion needed to explain a gain g of switchable polarization at fixed Pr per polar volume
print("\n[3] converted film fraction delta = g*f0 (film-volume fraction)")
for g in (R(1,10), R(1,5), R(1,2)):
    print("    g =", g, [(str(fo), str(f(g*fo*100, 3))+"%") for fo in (R(2,5), R(3,5), R(4,5))])

# [4] phenomenology: S = 1 - fw e^{-N/Nw} - A(1 - e^{-N/Na}) - B (N/Ng)^m
n, fw, Nw, A, Na = sp.symbols("N f_w N_w A N_a", positive=True)
Sg = 1 - fw*sp.exp(-n/Nw) - A*(1 - sp.exp(-n/Na))
Ns = sp.log(fw*Na/(A*Nw))/(1/Nw - 1/Na)
vals = {fw: R(3,10), Nw: 10**3, A: R(1,5), Na: 10**6}
dS = sp.diff(Sg, n)
ident = sp.simplify(sp.expand_log(sp.log((fw/Nw)*sp.exp(-Ns/Nw)) - sp.log((A/Na)*sp.exp(-Ns/Na)), force=True))
print("\n[4] log of (wake-up rate / charging rate) at N* =", ident); assert ident == 0
print("    example N* =", f(Ns.subs(vals)), " S(N*) =", f(Sg.subs(n, Ns).subs(vals)), " dS/dN at N* =", f(dS.subs(n, Ns).subs(vals)))
print("    at N*: share released from initial pinning", f((fw*(1-sp.exp(-Ns/Nw))).subs(vals)), "| newly repinned", f((A*(1-sp.exp(-Ns/Na))).subs(vals)))
print("    charging-only limit N->oo: S ->", sp.limit(Sg, n, sp.oo), "(floor); a generation term B(N/Ng)^m has no floor in this form")

# [5] site-overlap test and counting error
f1, f2 = R(3,10), R(1,5)
print("\n[5] independent-site overlap f1*f2 =", f(f1*f2), "| full nesting min(f1,f2) =", f(min(f1, f2)))
p, h = R(1,10), R(1,20)
print("    independent regions for f = 0.10 +/- 0.05 (95%, normal approx.):", sp.ceiling(R(196,100)**2*p*(1-p)/h**2))

# [6] coaxial ferroelectric tube (EXTRAPOLATION_ONLY): radial P of constant magnitude, no free charge, V = 0
r, a, b, P, Q, x = sp.symbols("r a b P Q x", positive=True)
Er = Q/(2*sp.pi*e*r) - P/e
assert sp.simplify(sp.diff(r*(e*Er + P), r)) == 0             # div D = 0
print("\n[6] bound volume charge -div P =", sp.simplify(-sp.diff(r*P, r)/r))
Qs = sp.solve(sp.integrate(Er, (r, a, b)), Q)[0]
E0 = sp.simplify(Er.subs(Q, Qs)); print("    E(r) at V=0 =", sp.simplify(E0))
Ea = sp.simplify((E0*e/P).subs(r, a).subs(b, a*(1+x))); Eb = sp.simplify((E0*e/P).subs(r, b).subs(b, a*(1+x)))
assert sp.limit(Ea, x, 0) == 0 and sp.limit(Eb, x, 0) == 0
r0 = sp.symbols("r0", positive=True)                         # sheet sigma at r0
Qi = -2*sp.pi*r0*s*sp.log(b/r0)/sp.log(b/a)
assert sp.simplify(sp.expand_log(Qi*sp.log(r0/a) + (Qi + 2*sp.pi*r0*s)*sp.log(b/r0), force=True)) == 0
for v in (R(1,4), R(1,2), R(1,1)):
    sub = {a: 1, b: 1+v, r0: 1+v/2}
    ein = (-Qi/(2*sp.pi*a*s)).subs(sub); eout = ((Qi + 2*sp.pi*r0*s)/(2*sp.pi*b*s)).subs(sub)
    print("    x =", v, "| P-induced field, units P/eps: inner", f(Ea.subs(x, v), 3), "outer", f(Eb.subs(x, v), 3),
          "| mid-wall sheet vs planar (sigma/2eps): inner", f(2*ein, 4), "outer", f(2*eout, 4),
          "| E(in)/(V/t)", f(v/sp.log(1+v), 4), "E(out)/(V/t)", f(v/((1+v)*sp.log(1+v)), 4))

# [7] row u = 0.0918 of the table: peak-field ratio at the exact equality depth
print("\n[7] peak-field ratio at u =", f(us[0]), ":", f(2*(1-us[0])))
