# W51 item 2 checks: positive-feedback (PF) split word-line 3D NAND logic (abstract only).
# The abstract gives NO number. Every number below is ILLUSTRATIVE or a constant.
# The PF model is this report's minimal framework, NOT the paper's TCAD model (not read).
# Run: venv_sympy python -I
import sys, json, os, re
sys.stdout.reconfigure(encoding="utf-8")
import sympy as sp, mpmath as mp
from sympy.physics import units as u
print("sympy", sp.__version__)
Z = lambda e: sp.simplify(e) == 0
f = lambda v, n=4: sp.N(v, n)

# [0] source trace
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "quarantine", "w51-s2")
m = json.load(open(os.path.join(Q, "crossref.json"), encoding="utf-8"))["message"]
o = json.load(open(os.path.join(Q, "openalex.json"), encoding="utf-8"))
print("[0]", m["title"][0], "|", m["volume"], m["issue"], m["page"], "| created", m["created"]["date-time"],
      "| online", m["published-online"]["date-parts"], "| print", m["published-print"]["date-parts"], "| OpenAlex", o["publication_date"], "| refs", m["reference-count"])
print("    licence/link versions:", sorted({l["content-version"] for l in m["license"]+m.get("link", [])}))
ab = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m["abstract"])).strip()
pg = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", open(os.path.join(Q, "landing.html"), encoding="utf-8").read()))
print("    Crossref abstract also on publisher page:", ab in pg)
for p in ["positive-feedback (PF)-based split word-line 3D cylindrical NAND flash structure", "N-type region and an independent control gate in the string select line region to control PF triggering",
          "Programmed states of the parallel split word lines modulate carrier injection", "multiple logic operations within the same array", "Technology computer-aided design simulations",
          "potential well and carrier injection", "steep switching induced by positive feedback", "reconfigurable AND and OR operations through CG bias modulation",
          "XOR operation was also implemented using complementary input combinations", "feasibility", "within a single 3D NAND flash array"]:
    assert p in ab, p; print("    phrase present:", p)
print("    digits in abstract (outside '3D'):", re.findall(r"\d+", ab.replace("3D", "")))
for w in ["experiment", "measured", "fabricat", "calibrat", "mV", "swing", "hysteresis", "latch", "transient", "temperature", "grain", "poly", "variation", "retention",
          "endurance", "disturb", "reliab", "P-type", "hole", "semicircular", "energy", "margin", "NAND logic", "thickness"]:
    print("    in abstract?", repr(w), w.lower() in ab.lower())

# [1] static PF model: I = I0 exp[(eta V + k I)/vT], k = f tau / C  (stored charge q = f I tau lowers the barrier by q/C)
I, I0, k, eta, V, vT, tau, C, fr = sp.symbols("I I_0 k eta V v_T tau C f", positive=True)
Vof = (vT*sp.log(I/I0) - k*I)/eta
SS = sp.simplify(sp.diff(Vof, I)*I*sp.log(10))
assert Z(SS - sp.log(10)*vT/eta*(1-k*I/vT))
Is = sp.solve(sp.diff(Vof, I), I)[0]; Vs = Vof.subs(I, Is)
assert Z(Is - vT/k); assert Z(sp.expand_log(Vs - vT/eta*(sp.log(vT/(k*I0))-1), force=True)); assert sp.simplify(sp.diff(Vof, I, 2)).is_negative
print("\n[1] SS = ln10 (vT/eta)(1 - I/I*), I* = vT/k, V* = (vT/eta)[ln(vT/(k I0)) - 1] : verified (V(I) concave: maximum at I*)")
s = sp.symbols("s", positive=True)
assert Z(sp.expand_log(Vs.subs(I0, s*I0)-Vs + vT/eta*sp.log(s), force=True)); assert Z(sp.expand_log(Vs.subs(k, s*k)-Vs + vT/eta*sp.log(s), force=True))
print("    multiplying I0 or k by s shifts V* by -(vT/eta) ln s : verified")
print("    k*I unit (V):", sp.simplify(u.convert_to(u.ampere*u.second/u.farad, u.volt)))
kq = sp.Float("1.380649e-23")/sp.Float("1.602176634e-19")
for T in (300, 358): print(f"    T={T} K: vT={float(kq*T*1e3):.2f} mV, ln10*vT={float(kq*T*sp.log(10)*1e3):.1f} mV/dec, ln2*vT={float(kq*T*sp.log(2)*1e3):.1f} mV")
print("    SS/SS0 at I/I* = 0.01,0.1,0.5,0.9:", [f(1-x, 3) for x in (0.01, 0.1, 0.5, 0.9)])

# [2] additive injection from two parallel split word lines: I0 -> I0*N, N = a+b, each term 1 (injecting) or r (blocked)
r = sp.symbols("r", positive=True)
N = {"00": 2*r, "10": 1+r, "11": sp.Integer(2)}
wAND = sp.log(N["11"]/N["10"]); wOR = sp.log(N["10"]/N["00"])
print("\n[2] window AND (vT/eta units) =", wAND, "; limit r->0 =", sp.limit(wAND, r, 0), "; window OR =", wOR)
v3 = kq*300*1e3
for rr in ("1e-1", "1e-2", "1e-4", "1e-6"):
    q = sp.Rational(sp.Float(rr)).limit_denominator(10**7)
    print("    r =", rr, "| AND window (mV/eta, 300 K)", f(v3*wAND.subs(r, q)), "| OR window", f(v3*wOR.subs(r, q)))
print("    half AND window, r->0 (mV/eta):", f(v3*sp.log(2)/2), "; sigma for 3-sigma each side:", f(v3*sp.log(2)/6))
# truth table by threshold on N
for name, th in (("low threshold (1/2)", sp.Rational(1, 2)), ("high threshold (3/2)", sp.Rational(3, 2))):
    print("    ", name, [(a, b, int(bool(a+b > th))) for a in (0, 1) for b in (0, 1)])
# polarity: blocked = logic 1
print("     polarity reversed (logic 1 = blocked): low thr ->", [(a, b, int((1-a)+(1-b) > 0.5)) for a in (0, 1) for b in (0, 1)], "= NAND ; high thr ->",
      [(a, b, int((1-a)+(1-b) > 1.5)) for a in (0, 1) for b in (0, 1)], "= NOR")
# XOR on one additive node: need w1>t, w2>t, 0<=t, w1+w2<=t. Sum of first two: w1+w2>2t>=t since t>=0 -> contradicts the last.
w1, w2, t = sp.symbols("w1 w2 t", real=True)
from itertools import product
bad = [(a, b, c) for a, b, c in product([sp.Rational(i, 4) for i in range(-12, 13)], repeat=3) if a > c and b > c and 0 <= c and a+b <= c]
print("     XOR on one additive threshold: grid solutions found:", len(bad), "(analytic: w1+w2 > 2t >= t, contradiction)")
print("     two-term form a(1-b)+(1-a)b, high threshold on each term:", [(a, b, int(a+(1-b) > 1.5 or (1-a)+b > 1.5)) for a in (0, 1) for b in (0, 1)])

# [3] dynamics: dq/dt = f I - q/tau, u = q/(C vT), I = I0 exp(eta V/vT + u) -> du/dx = A e^u - u, x = t/tau; latch if A > 1/e
U = sp.symbols("U", positive=True)
assert sp.solve(sp.diff(U*sp.exp(-U), U), U) == [1]
print("\n[3] static threshold A = max(u e^-u) = 1/e at u=1 (same point as I*=vT/k); A e = exp[eta (V-V*)/vT]")
mp.mp.dps = 20
def delay(g):                      # g = A e ; time to runaway from empty body
    A = mp.mpf(g)/mp.e
    return mp.quad(lambda x: 1/(A*mp.exp(x)-x), [0, 0.5, 0.9, 1, 1.1, 1.5, 3, 10, 60])
for g in (1.001, 1.01, 1.1, mp.sqrt(2), 2, 10):
    print("     A e =", mp.nstr(g, 5), "| overdrive (mV/eta, 300 K)", mp.nstr(float(v3)*mp.log(g), 4), "| delay/tau", mp.nstr(delay(g), 4), "| pi sqrt(2/eps)", mp.nstr(mp.pi*mp.sqrt(2/(mp.mpf(g)-1)), 4))
for tr in (0.1, 1, 3, 10):
    lo, hi = mp.mpf("1.0001"), mp.mpf(1000)
    for _ in range(70):
        mid = mp.sqrt(lo*hi)
        if delay(mid) > tr: lo = mid
        else: hi = mid
    print("     read time/tau =", tr, "| extra trigger voltage over V* (mV/eta, 300 K)", mp.nstr(float(v3)*mp.log(hi), 4))
print("     the extra voltage depends only on read time/tau, so the window between N=1 and N=2 stays ln2*vT/eta at a common read time")
A = 1/(mp.e*mp.sqrt(2))            # one word line injecting, CG at the middle of the AND window
um, up = [mp.findroot(lambda x: A*mp.exp(x)-x, g) for g in (0.3, 2)]
print("     one-on at mid window: stable u =", mp.nstr(um, 4), ", unstable u =", mp.nstr(up, 4), "-> residual body potential for false latch (mV, 300 K):", mp.nstr(up*float(v3), 4))

# [4] window consumed by drifts: one factor of s in I0, tau or 1/C
print("\n[4] |dV*| (mV/eta, 300 K) for factor s:", {str(x): f(v3*sp.log(x), 3) for x in (sp.Rational(5, 4), 2, 10)})
# temperature: I0 = I00 exp(-phi/vT)
T, kb, phi, I00 = sp.symbols("T k_b phi I_00", positive=True)
VT = sp.expand_log((kb*T/eta)*(sp.log(kb*T/(k*I00))+phi/(kb*T)-1), force=True)
assert Z(sp.diff(VT, T) - ((eta*VT-phi)/T + kb)/eta); print("    eta dV*/dT = (eta V* - phi)/T + k_B/q (k, I00, phi constant): verified")
for d in (-0.2, -0.3, -0.4):
    a = d/300*1e3 + float(kq)*1e3; print("    eta V*-phi =", d, "V: slope (mV/K)", round(a, 3), "| K to cross one AND window at 300 K:", round(float(v3*sp.log(2))/abs(a), 1))

# [5] coaxial sector: gate spanning angle Th, same angle-normalised field, no fringing at the split
Qs, Th, e1, e2, a0, a1, a2, x = sp.symbols("Q_s Theta e1 e2 a0 a1 a2 r", positive=True)
E = Qs/(Th*e1*x)
assert Z(sp.expand_log(sp.integrate(E, (x, a0, a1)) - Qs/(Th*e1)*sp.log(a1/a0), force=True)); assert Z(E.subs(Th, 2*sp.pi) - Qs/(2*sp.pi*e1*x))
assert Z(sp.diff(x*E, x))
print("\n[5] sector: E=Q'_s/(Theta eps r), dV=Q'_s ln(ro/ri)/(Theta eps); Theta=2pi gives the full ring; div(eps E)=0: verified")
V0 = sp.symbols("V_0", positive=True); Vsum = Qs/Th*(sp.log(a1/a0)/e1+sp.log(a2/a1)/e2)
qs = sp.solve(sp.Eq(Vsum, V0), Qs)[0]
print("    at fixed voltage: Q'_s(pi)/Q'_s(2pi) =", sp.simplify(qs.subs(Th, sp.pi)/qs.subs(Th, 2*sp.pi)), "; field ratio =", sp.simplify((qs/Th).subs(Th, sp.pi)/(qs/Th).subs(Th, 2*sp.pi)))
# capacitance to outer electrode versus radius, fixed film thickness t/R=0.5 at reference
print("    C'/C'ref and V* shift through C only (tau, f, I0 fixed), t/R_ref=0.5:")
for R in (sp.Rational(9, 10), sp.Rational(8, 10), sp.Rational(7, 10)):
    c = sp.log(sp.Rational(3, 2))/sp.log(1+sp.Rational(1, 2)/R); print("     R/Rref", f(R, 2), "| C'/C'ref", f(c), "| dV* (mV/eta, 300 K)", f(v3*sp.log(c), 3), "| share of AND window", f(-sp.log(c)/sp.log(2), 3))
