# W50 item 5 checks: taper in a 3D DRAM cell (abstract only).
# Paper inputs used: ONLY 0-4 deg, 3 stacks, 0.7 deg, 15 stacks, T_ch 5 and 4 nm, 1.8 V, 1.11 %. Everything else is ILLUSTRATIVE.
# Models below are this report's framework, NOT the paper's TCAD models (not read).
# Run: venv_sympy python -I, sympy 1.14.0
import sys, json, os, re
sys.stdout.reconfigure(encoding="utf-8")
import sympy as sp
from sympy.physics import units as u
print("sympy", sp.__version__)
f = lambda v, n=4: sp.N(v, n)
Z = lambda e: sp.simplify(e) == 0
R_ = sp.Rational

# [0] bibliographic and wording trace (Crossref, OpenAlex records)
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "quarantine", "w50-s5")
m = json.load(open(os.path.join(Q, "crossref.json"), encoding="utf-8"))["message"]
o = json.load(open(os.path.join(Q, "openalex.json"), encoding="utf-8"))
g = lambda k: m[k]["date-parts"][0]
print("\n[0]", m["title"][0]); print("    authors:", "; ".join(a["given"]+" "+a["family"] for a in m["author"]))
print("    vol/issue/article", m["volume"], m["issue"], m["article-number"], "| created", m["created"]["date-time"],
      "| online", g("published-online"), "| print", g("published-print"), "| OpenAlex", o["publication_date"], o["open_access"]["oa_status"])
ab = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m["abstract"])).strip()
for ph in ["relative contributions", "previously identified floating-body effect", "Using TCAD simulations", "3-stack bottom cell over taper angles from 0° to 4°",
           "realistic 0.7° taper angle in a 15-stack structure", "minimum configuration required for an area advantage over 4F2 DRAM",
           "weakens GCC, while suppressing the FBE", "indicates that the effect of GCC weakening outweighs the benefit of FBE suppression",
           "from 5 to 4 nm", "storage-node voltage fluctuations below those of the non-tapered cell", "retaining a higher drive current",
           "requiring a 1.8 V word line", "same write time at 1.11% lower WL voltage", "physical design guideline"]:
    assert ph in ab, ph; print("    phrase present:", ph)
for w in ["silicon", "calibrat", "experiment", "measured", "cylind", "gate-all-around", "nanosheet", "double-gate", "planar", "temperature", "GIDL",
          "band-to-band", "hole", "body contact", "bit line", "capacit", "width", "trap", "retention time", "second", "vertical", "horizontal", "variation"]:
    print("    in abstract?", repr(w), w.lower() in ab.lower())

# [1] 1.8 V and 1.11 %
V0 = R_(18, 10)
print("\n[1] 1.11 % of 1.8 V (mV):", f(V0*R_(111, 10000)*1000), "; 20 mV/1.8 V (%):", f(R_(2, 100)/V0*100), "; reduced V_WL (V):", f(V0*(1-R_(111, 10000)), 5))
print("    range of dV for 1.105..1.115 % (mV):", f(V0*R_(1105, 100000)*1000), f(V0*R_(1115, 100000)*1000))
print("    V^2 reduction if WL low level is 0 V (%):", f((1-(1-R_(111, 10000))**2)*100, 3))
Vov, dV = sp.symbols("V_ov dV", positive=True)
print("    fractional linear-overdrive drive change for 20 mV, V_ov=0.3,0.5,1.0 V (%):", [f(100*R_(2, 100)/x, 3) for x in (R_(3, 10), R_(1, 2), 1)])

# [2] angle equivalence: lateral offset of a straight sidewall = N * pitch * tan(theta), equal pitch in both structures
d = sp.pi/180
t4, t07 = sp.tan(4*d), sp.tan(R_(7, 10)*d)
print("\n[2] tan4/tan0.7 (local slope ratio):", f(t4/t07))
for name, a, b in [("full depth  3 vs 15", 3, 15), ("mid-cell  2.5 vs 14.5", R_(5, 2), R_(29, 2)), ("top of bottom cell 2 vs 14", 2, 14)]:
    eq = sp.atan(sp.S(b)/a*t07)/d
    print("   ", name, "| offset/pitch", f(a*t4), "vs", f(b*t07), "| ratio 3-stack/15-stack", f(a*t4/(b*t07)), "| angle for equal offset (deg)", f(eq))
print("    width change across one layer of height h: 2*tan(theta) =", f(2*t4), "(4 deg),", f(2*t07), "(0.7 deg) in units of h")

# [3] what the sign of a net change identifies
G, F = sp.symbols("G F", positive=True)   # G: loss of ln(retention) from weaker gate control ; F: gain from FBE suppression
print("\n[3] net = F - G < 0  <=> G > F ; ratio G/F for the same net -0.5 (F=0.1,1,5):", [f((x+R_(1, 2))/x, 3) for x in (R_(1, 10), 1, 5)])
a0, a4, b0, b4 = sp.symbols("L0_on L4_on L0_off L4_off", real=True)   # ln retention
gcc = b4-b0; fbe = (a4-b4)-(a0-b0)
assert Z(gcc+fbe-(a4-a0)); print("    2x2 identity: [L4-L0]_off + ([on-off]_4 - [on-off]_0) = [L4-L0]_on : verified")
# thickness arm
c = sp.symbols("L45_on L44_on L05_on L04_on", real=True)
print("    (4deg,4nm)-(0deg,5nm) = thickness effect at 4deg + taper effect at 5nm :", Z((c[1]-c[2]) - ((c[1]-c[0])+(c[0]-c[2]))))
print("    (4deg,4nm)-(0deg,4nm) needs the 0deg/4nm cell; difference between the two comparisons =", sp.simplify((c[1]-c[2])-(c[1]-c[3])))

# [4] natural length. (a) symmetric double gate, parabolic potential
phi, A, Vg, T, t, es, eo, Cox = sp.symbols("phi A V_g T t e_s e_o C_ox", positive=True)
As = sp.solve(sp.Eq(es*2*A*T/2, Cox*(Vg-(phi+A*T**2/4))), A)[0]      # flux continuity at surface
lam2 = sp.simplify((Vg-phi)/(2*As)).subs(Cox, eo/t)                   # phi'' + 2A = 0 (no charge)
assert Z(lam2 - (es*T*t/(2*eo) + T**2/8)); print("\n[4a] double gate: lambda^2 =", sp.expand(lam2))
rat = sp.sqrt(lam2.subs(T, 4)/lam2.subs(T, 5))
print("     lambda(4)/lambda(5): thin-oxide limit", f(sp.limit(rat, t, 0)), "; thick-oxide limit", f(sp.limit(rat, t, sp.oo)))
Dr = sp.diff((lam2.subs(T, 4)/lam2.subs(T, 5)), t); print("     monotonic in t (derivative sign):", sp.factor(sp.simplify(Dr)))
for k in (R_(1, 2), 1, 2, 3):   # e_s t / e_o in nm = 3*EOT for silicon
    r_ = rat.subs({es: 3, eo: 1, t: k}); print("     EOT", f(k, 2), "nm (Si/SiO2 permittivity ratio 3): ratio", f(r_))
# short-channel term exp(-L/(2 lambda)), L in units of lambda(5)
print("     exp(-L/2lam) reduction factor, L/lam5 = 4, 6 at both limits:",
      [[f(sp.exp(-sp.S(L)/2*(1/q-1)), 3) for q in (R_(4, 5), sp.sqrt(R_(4, 5)))] for L in (4, 6)])
# (b) thin body, general: e_s * A_ch * phi'' = C'(phi - Vg)
Ro, eps = sp.symbols("R_o epsilon", positive=True)
Ach = sp.pi*(Ro**2-(Ro-T)**2); Cp = 2*sp.pi*eps/sp.log(1+t/Ro)
l2 = sp.simplify(es*Ach/Cp); lpl = es*T*t/eps
fac = (1-T/(2*Ro))*(Ro/t)*sp.log(1+t/Ro)
assert Z(l2-lpl*fac); assert sp.limit(fac, Ro, sp.oo) == 1
print("[4b] hollow cylinder, outer gate: lambda^2 = (e_s T t/eps)*(1-T/(2Ro))*(Ro/t)*ln(1+t/Ro): verified; ->planar for Ro->oo")
m_, F_ = u.meter, u.farad
print("     dimension check e_s*A/C':", sp.simplify((F_/m_)*m_**2/(F_/m_)))
q = sp.symbols("q", positive=True)
base = fac.subs({Ro: 1, t: R_(1, 2), T: R_(1, 5)})
Ein = lambda s: 1/(s*sp.log(1+R_(1, 2)/s))
print("     illustrative t/Ro=0.5, T/Ro=0.2 at the reference tier; fixed film thicknesses")
for s in (1, R_(9, 10), R_(8, 10), R_(7, 10)):
    v = fac.subs({Ro: s, t: R_(1, 2), T: R_(1, 5)})
    print("     Ro/Ro_ref", f(s, 2), "| lambda/lambda_planar", f(sp.sqrt(v)), "| lambda/lambda_ref", f(sp.sqrt(v/base)),
          "| inner field at same voltage /ref", f(Ein(s)/Ein(1)), "| C'/C'_ref", f(sp.log(R_(3, 2))/sp.log(1+R_(1, 2)/s)))
# d(lambda^2)/dRo > 0 numerically and symbolically
print("     sign check d fac/dRo at several points:", [f(sp.diff(fac, Ro).subs({Ro: 1, t: a, T: b}), 3) for a in (R_(1, 10), R_(1, 2), 2) for b in (R_(1, 10), R_(1, 2))])
# multilayer: 1/C' = sum ln/(2 pi eps_i)  <=> sum of dV_i
Qp, r0, r1, r2, r3, e1, e2, e3 = sp.symbols("Q r0 r1 r2 r3 e1 e2 e3", positive=True); r = sp.symbols("r", positive=True)
S = sum(sp.integrate(Qp/(2*sp.pi*e*r), (r, x, y)) for e, x, y in ((e1, r0, r1), (e2, r1, r2), (e3, r2, r3)))
assert Z(sp.expand_log(S - Qp/(2*sp.pi)*(sp.log(r1/r0)/e1+sp.log(r2/r1)/e2+sp.log(r3/r2)/e3), force=True)); print("     multilayer coaxial sum: verified")

# [5] confinement shift 5 -> 4 nm, infinite well, IF the channel were silicon (material not in abstract)
import math
h, me, qe, kB = 6.62607015e-34, 9.1093837139e-31, 1.602176634e-19, 1.380649e-23   # CODATA 2022
print("\n[5] infinite-well ground-state shift 5->4 nm:")
for mm in (0.916, 0.19):
    E = lambda T: h*h/(8*mm*me*(T*1e-9)**2)/qe*1000
    dE = E(4)-E(5); print("     m*/m0", mm, "| E(5), E(4), dE (meV):", round(E(5), 1), round(E(4), 1), round(dE, 1), "| ideal leakage factor exp(dE/kT) at 300 K:", round(math.exp(dE*1e-3*qe/(kB*300)), 2))

# [6] storage-node drift: same relative leakage reduction for both states?
C, I1, tt = sp.symbols("C I t_h", positive=True)
print("\n[6] dV_SN = I*t/C dimension (V):", sp.simplify(u.convert_to((u.ampere*u.second/u.farad), u.volt)))
