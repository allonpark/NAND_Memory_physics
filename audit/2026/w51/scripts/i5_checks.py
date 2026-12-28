# Checks for item 5 (GaN HEMT reliability review). Inputs are values printed in the review unless marked ASSUMED.
import math
import sympy as sp
k = 8.617333262e-5          # eV/K, CODATA
YH = 8766.0; YS = YH*3600   # hours, seconds per year (365.25 d)
def p(*a): print(*a)

p("== C1 bookkeeping of records and references")
p("rules:", 456+311+218+140+1113, "| after rules:", 4643-326-2238, "| 752+1327 =", 752+1327, "| 207+117+428 =", 207+117+428)
p("refs:", 184+22+82, "| by type:", 196+53+17+8+6+3+5, "| Q2..Q6:", 13+1+8)
def wilson(x, n, z=1.959964):
    ph = x/n; d = 1+z*z/n; c = ph+z*z/(2*n); h = z*math.sqrt(ph*(1-ph)/n+z*z/(4*n*n))
    return (c-h)/d, (c+h)/d
for x in (4, 7):
    lo, hi = wilson(x, 50)
    p(f"{x}/50 = {x/50:.2f}, Wilson95 {lo:.3f}-{hi:.3f}; of 1327: {x/50*1327:.0f} ({lo*1327:.0f}-{hi*1327:.0f})")

p("== C2 Eq.(1) gate model")
V, T, A, Bv, V0, m, c, dT = sp.symbols('V T A B V0 m c dT', positive=True)
M = A/(1-c*dT)*sp.exp((Bv/(V+V0))**m)
num = {A: 1.7e-6, Bv: 57.0, V0: 1.0, m: sp.Rational(19, 10), c: 6.5e-3}
f = sp.lambdify((V, dT), M.subs(num), 'math')
p("1/c =", 1/6.5e-3, "K")
for v in (6, 7, 8, 9, 10):
    p(f"V={v}: MTTF(25C) = {f(v,0):.3g} s = {f(v,0)/3600:.3g} h = {f(v,0)/YS:.3g} y")
for h in (3, 2000):
    v = 57/(math.log(h*3600/1.7e-6))**(1/1.9)-1
    p(f"V at which MTTF(25C) = {h} h: {v:.2f} V")
Bsens = sp.simplify(sp.diff(sp.log(M), Bv)*Bv)
s6 = float(Bsens.subs(num).subs({V: 6}))
p("dlnMTTF/dlnB =", Bsens, "-> at 6 V", round(s6, 1), "; +1% B: x", round(math.exp(57**1.9/7**1.9*(1.01**1.9-1)), 2), "; +5% B: x", round(math.exp((57/7)**1.9*(1.05**1.9-1)), 0))
# apparent activation energy Ea = d ln MTTF / d(1/kT)
Tk = sp.symbols('Tk', positive=True)
lnM = -sp.log(1-c*(Tk-sp.Float(298.15)))
Ea = sp.simplify(sp.diff(lnM, Tk)*(-sp.Float(k)*Tk**2))
for tc in (-40, 25, 75, 125, 150):
    p(f"Tj={tc} C: temperature factor {1/(1-6.5e-3*(tc-25)):.2f}, apparent Ea {float(Ea.subs({c:6.5e-3, Tk:tc+273.15})):.3f} eV")

p("== C3 1 ppm at 25 y vs MTTF of Eq.(1) at 6 V")
eta_over = lambda b: 1/math.gamma(1+1/b)
from math import log, exp
MY = f(6, 0)/YS
g = lambda b: 1-exp(-((25/(MY*eta_over(b)))**b)) if (25/(MY*eta_over(b)))**b > 1e-12 else (25/(MY*eta_over(b)))**b
lo, hi = 0.3, 2.0
for _ in range(100):
    mid = (lo+hi)/2
    if g(mid) > 1e-6: lo = mid
    else: hi = mid
p(f"MTTF(6 V, 25 C) = {MY:.3g} y; Weibull shape needed for 1 ppm at 25 y: {lo:.3f}")
p(f"with shape 1.3: F(25 y) = {g(1.3):.2g}")
for dt in (100,):
    MY2 = f(6, dt)/YS; p(f"same at dT=100 K: MTTF {MY2:.3g} y")

p("== C4 percentile vs mean, Weibull")
for b in (1.0, 1.3, 3.6, 7.0):
    r = (-math.log1p(-1e-6))**(1/b)/math.gamma(1+1/b)
    r1 = (-math.log1p(-1e-2))**(1/b)/math.gamma(1+1/b)
    p(f"shape {b}: t(1 ppm)/MTTF = {r:.3g}; t(1 %)/MTTF = {r1:.3g}; 2e3 y MTTF -> 1 ppm at {2e3*r:.3g} y = {2e3*r*365.25:.3g} d")

p("== C5 Eq.(4)")
p("0.99/1e6 + 0.01/1e3 ->", 1/(0.99/1e6+0.01/1e3), "h; share of damage from 1% time:", (0.01/1e3)/(0.99/1e6+0.01/1e3))
import mpmath as mp   # scipy is not in this environment
def exact(ms, bs):
    et = [mm/math.gamma(1+1/b) for mm, b in zip(ms, bs)]
    S = lambda t: math.exp(-sum((t/e)**b for e, b in zip(et, bs)))
    return float(mp.quad(lambda t: S(float(t)), [0,.001,.01,.1,.5,1,2,5,10,30,60]))
for b in (0.7, 1.0, 1.3, 3.6, 7.0):
    p(f"two equal mechanisms, shape {b}: exact {2**(-1/b):.3f} (quad {exact([1,1],[b,b]):.3f}), Eq.(4) 0.500, Eq4/exact {0.5*2**(1/b):.2f}")
p("mixed shapes 1.3 and 3.6, equal MTTF: exact", round(exact([1,1],[1.3,3.6]), 3), "Eq.(4) 0.5")

p("== C6 Eq.(2) drain model")
def slope(Vd, TK, b=2.0e-5): return b*math.log(1+math.exp((Vd-100)/10))*math.sqrt(TK)*math.exp(0.092/(k*TK))
p("20% -> 32 y, 25% -> 3200 y: slope per e-fold =", 0.05/math.log(3200/32), "; life factor per 1 point of criterion:", math.exp(0.01/(0.05/math.log(100))))
for vd in (80, 100, 120):
    p(f"VDS={vd} V: b*Psi at 25 C {slope(vd,298.15):.4f}, at 125 C {slope(vd,398.15):.4f} (ratio {slope(vd,398.15)/slope(vd,298.15):.2f})")
p("EPC2045, 120 V, 20% at 2e5 min =", 2e5/60, "h;  offset a needed at 25, 75, 125 C:", [round(0.2-slope(120, t+273.15)*math.log(2e5), 3) for t in (25, 75, 125)])
p("100 kHz 2570 y vs 1 MHz 32 y: ratio", 2570/32, "(10 if only the number of switching events counts)")

p("== C7 package scaling")
for n in (2.3, 5):
    p(f"n={n}: (165/95)^n = {(165/95)**n:.2f}; (165/112)^n = {(165/112)**n:.2f}")
p("7.3e6/2208, 7.3e6/737 =", 7.3e6/2208, 7.3e6/737)
p("5000 cycles: per day over 25 y =", 5000/25/365.25, "; at one per day =", 5000/365.25, "y")

p("== C8 extrapolation ratios (upper test duration 2e3 h)")
for n, y in (("25 y", 25), ("120 y", 120), ("2e3 y", 2e3), ("8.5e9 y", 8.5e9)): p(n, "/ 2e3 h =", f"{y*YH/2e3:.3g}")

p("== C9 weak temperature dependence, 90-110 C")
d = 1/(k*363.15)-1/(k*383.15)
p("Ea 0.082 eV: life factor 90->110 C =", math.exp(0.082*d))
for b, n in ((1.3, 10), (3.6, 10)):   # ASSUMED shape and sample size
    se = math.pi/math.sqrt(6)/b*math.sqrt(2/n)
    p(f"ASSUMED shape {b}, n={n} per temperature: standard error of Ea about {se/d:.2f} eV")

p("== C10 zero failures and small samples")
p("0 of 231, 95% one-sided upper bound:", 1-0.05**(1/231))
def tail_ge(x, n, q): return sum(math.comb(n, i)*q**i*(1-q)**(n-i) for i in range(x, n+1))
def bis(fn, target):
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = (lo+hi)/2
        if fn(mid) < target: lo = mid
        else: hi = mid
    return lo
cp = lambda x, n: (bis(lambda q: tail_ge(x, n, q), .025), bis(lambda q: tail_ge(x+1, n, q), .975))
h = lambda a: math.comb(15, a)*math.comb(15, 4-a)/math.comb(30, 4)
p("1/15, 3/15 exact 95%:", [round(v, 3) for v in cp(1, 15)+cp(3, 15)], "Fisher two-sided p:", round(sum(h(a) for a in range(5) if h(a) <= h(1)*(1+1e-9)), 3))
p("30/973 =", 30/973)

p("== C11 power cycling -17.8% then +8.6%")
p("net change from the initial value: if 8.6% is of the minimum", 0.822*1.086-1, "; if in points of the initial value", -0.178+0.086)

p("== C12 coaxial background")
r, a1, a2, Q, e = sp.symbols('r r_in r_out Q epsilon', positive=True)
p(sp.simplify(sp.integrate(Q/(2*sp.pi*e*r), (r, a1, a2)) - Q/(2*sp.pi*e)*sp.log(a2/a1)) == 0)
