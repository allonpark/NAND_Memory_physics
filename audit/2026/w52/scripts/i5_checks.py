"""Item 5 checks (SymPy 1.14.0). Usage: python -I i5_checks.py DIR   (DIR holds i5_figread_out.json)"""
import sys, json, math
import sympy as sp
sys.stdout.reconfigure(encoding="utf-8")
print("sympy", sp.__version__); print("labels = check numbers of the supplementary table of item 5; C6-C8 are in the model-run output; aux = not in the table")
kB = 1.380649e-23; q = 1.602176634e-19; A3 = 1e-30
T = lambda c: c+273.15
arr = lambda c, E, t: c*math.exp(-E*q/(kB*T(t)))
# C1 planar flux balance -> Eq. 6
C, N, D, k, h, X, Co, Ci, al = sp.symbols('C N D k h X C_o C_i alpha', positive=True)
s = sp.solve([h*(C-Co)-k*Ci, D/X*(Co-Ci)-k*Ci], [Co, Ci], dict=True)[0]
F = sp.simplify(k*s[Ci]/N); B = 2*D*C/N; A = 2*D*(1/k+1/h)
print("C1 dX/dt - B/(A+2X) =", sp.simplify(F-B/(A+2*X)))
# C2 thin-regime factor Eq. 9 reproduces Eq. 8 (C*=N=1), E = extra rate/(B/A), 1/A taken with finite h
E_ = sp.symbols('E', positive=True); eps = k*(X/D+1/h); Q = 1/(1+eps)+E_; kp = k*Q/(1-Q*eps)
print("C1 rate with k' minus [k/(1+eps) + k*E] =", sp.simplify(1/(1/kp+X/D+1/h)-(k/(1+eps)+k*E_)))
# C3 radial flow, linear viscosity: pressure uniform, sign set by curvature
r, a, b, eta, K = sp.symbols('r a b eta K', positive=True); u = sp.symbols('u', positive=True)
tau = 2*eta*K/r**2
srr_vex = -sp.integrate(2*(tau.subs(r, u))/u, (u, r, b)); P_vex = sp.simplify(-tau-srr_vex)
srr_cav = -sp.integrate(2*(tau.subs(r, u))/u, (u, b, r)); P_cav = sp.simplify(tau-srr_cav)
print("C2 convex: P =", P_vex, "; sigma_nn(a) =", sp.factor(srr_vex.subs(r, a)), "| concave: P =", P_cav, "; sigma_nn(a) =", sp.factor(srr_cav.subs(r, a)))
t0 = sp.symbols('tau_0', positive=True)
print("C2 constant shear stress: sigma_nn(a) convex =", sp.simplify(-sp.integrate(2*t0/u, (u, a, b))), "; C19 coaxial dV =", sp.simplify(sp.integrate(sp.symbols('Qp')/(2*sp.pi*sp.symbols('epsilon')*u), (u, a, b))))
# C4 rate constants and times
Bw = arr(386, .78, 1000); BAw = arr(9.70e7, 2.05, 1000); print(f"C3 wet 1000 C: D={Bw/2:.4f} um2/h, ks={BAw:.3f} um/h (source 0.157, 0.74)")
def tm(X, xn, B, BA, h=100): A = B/BA+B/h; return (X*X+A*X-xn*xn-A*xn)/B
def thick(t, xn, B, BA, h=100): A = B/BA+B/h; c = xn*xn+A*xn+B*t; return (-A+math.sqrt(A*A+4*c))/2
for c in (900, 1000): print(f"C3 dry {c} C, 2 nm -> 350 nm: {tm(.35,.002,arr(772,1.23,c),arr(3.71e6,2.0,c)):.1f} h (source 67, 19.5)")
pl = thick(.25, .015, Bw, BAw); print(f"C4 planar wet 1000 C 0.25 h from 15 nm: {pl*1e3:.1f} nm (source 149)")
print(f"C4 planar C_i/C* at 141 nm: {1/(1+BAw*.141/(Bw/2)):.3f} (source 0.60)")
# C5 stresses
tc = 2*kB*T(1000)/(300*A3); print(f"C5 critical shear stress 1000 C {tc/1e9:.3f} GPa; exp(-P VD/kT) wet, 0.3 GPa: {math.exp(-.3e9*42*A3/(kB*T(1000))):.3f}")
for c, P in ((920, .23e9), (1000, .18e9)): print(f"aux {c} C, mean beak pressure {P/1e9} GPa: factor {math.exp(-P*42*A3/(kB*T(c))):.3f}")
G = 3e10
def e0(w, c): e, E = ((3.96e13, 4.66) if w == 'wet' else (1.08e17, 6.73)); return e*math.exp(E*q/kB*(1/T(c)-1/1273.15))
De = {}
for w, X0, cs in (('wet', .5, (800, 900, 1000, 1100, 1200)), ('dry', .35, (900, 1000, 1100, 1200))):
    for c in cs:
        B_, BA_ = (arr(386, .78, c), arr(9.70e7, 2.05, c)) if w == 'wet' else (arr(772, 1.23, c), arr(3.71e6, 2.0, c))
        tr = e0(w, c)/G/3600; tx = tm(X0, .002, B_, BA_); t10 = tm(.010, .002, B_, BA_)
        De[w, c] = tr/tx; print(f"C16 {w} {c} C: eta0/G = {tr:.3g} h, t_ox({X0*1e3:.0f} nm) = {tx:.3g} h, ratio {tr/tx:.3g}; t_ox(10 nm, no thin-regime term) = {t10:.3g} h, ratio {tr/t10:.3g} ({tx/t10:.0f}x)")
print(f"aux viscosity ratio dry/wet at 1000 C {1.08e17/3.96e13:.0f}; VD ratio {42/25.5:.2f}; nitride eta/mu at 1000 C from 1.3 h: eta_N = {1.3*3600*270e9/(2*1.27):.2g} Pa s")
print(f"C17 elastic estimate, critical shear at X/a = tau_c/(2G(1-1/alpha)) = {tc/(2*G*(1-1/2.27)):.4f} (1000 C)")
# C8 film with permeability ratio
Bd = .0118; Aa = .0741; Xf, xn, ec = .0154, .0018, .0115; Ac = (Bd*3-(Xf**2-xn**2))/(Xf-xn); g = (Ac-Aa)/(2*ec)
print(f"C13 A_c={Ac:.3f} um, gamma={g:.1f}; forward: under film {(-Ac+math.sqrt(Ac**2+4*(xn**2+Ac*xn+Bd*3)))/2*1e3:.1f} nm, open planar {(-Aa+math.sqrt(Aa**2+4*(xn**2+Aa*xn+Bd*3)))/2*1e3:.1f} nm")
print(f"aux transition (text F4): 128/46 = {128/46:.2f}, 75/45 = {75/45:.2f}, 48.4/30.9 = {48.4/30.9:.2f}")
# C9 decay length under impermeable mask
x = sp.symbols('x'); tp = .015; rt = float(sp.nsolve(x*sp.tan(x)-BAw*tp/(Bw/2), .26)); print(f"C14 decay length {tp/rt*1e3:.2f} nm (source 57.08 with rounded inputs), thin-pad estimate {math.sqrt(Bw/2*tp/BAw)*1e3:.2f} nm")
rt2 = float(sp.nsolve(x*sp.tan(x)-.74*tp/.157, .26)); print(f"C14 with D=0.157, ks=0.74: {tp/rt2*1e3:.2f} nm")
# C10 3-D and grid
print(f"C18 window thinning 1-141/149 = {1-141/149:.3f}; lift ratio {54.7/35.0:.2f}; corner/edge {113.4/79.9:.2f}")
g5 = [145.2, 143.3, 142.2, 141.5]; d = [g5[i]-g5[i+1] for i in range(3)]
print("C15 2-D field oxide 0.25 h, thinning vs planar", [f"{1-v/(pl*1e3):.3f}" for v in g5], "orders", [f"{math.log2(d[i]/d[i+1]):.2f}" for i in (0, 1)], f"Richardson limit {g5[3]-d[2]/(d[1]/d[2]-1):.1f} nm")
print(f"C18 wall-time ratios: {33/23:.2f} {86/47:.2f} {5.6/5.9:.2f}; steps {1008/320:.2f} {275/176:.2f} {2811/590:.2f}; time shares {95/171:.2f} {15/27:.2f} {44/251:.2f}")
print(f"C12 LOCOS shift per standard error of wet VD (linear): {17*4.5/14.5:.1f} to {36*4.5/14.5:.1f} nm")
# ---- figures
o = json.load(open(sys.argv[1]+'/i5_figread_out.json'))
rms = lambda v: math.sqrt(sum(z*z for z in v)/len(v)); mean = lambda v: sum(v)/len(v)
def ip(L, x):
    L = sorted(L)
    if x < L[0][0]: L = [(0., 1.)]+L if L[0][0] > 0 else L
    for (x0, y0), (x1, y1) in zip(L, L[1:]):
        if x0-1e-9 <= x <= x1+1e-9: return y0+(y1-y0)*(x-x0)/(x1-x0)
    return None
R = {}; miss = 0
for key in sorted(k for k in o if k.endswith('_meas')):
    am, cv, t, _ = key.split('_')
    for x_, y in o[key]:
        m = ip(o[key[:-4]+'2D'], x_)
        if m is None: miss += 1; continue
        R.setdefault((am, cv), []).append((m-y, x_, y, m, int(t)))
al_ = [z[0] for v in R.values() for z in v]
print(f"C9 Fig. 5: {len(al_)} points (outside curve: {miss}); rms {rms(al_):.4f}, mean {mean(al_):+.4f} (source 0.046, -0.007)")
for kk, v in R.items():
    ys = [z[2] for z in v]; print(f"C9 {kk}: n={len(v)} rms {rms([z[0] for z in v]):.4f}; spread (sd) of data {rms([y-mean(ys) for y in ys]):.4f}; share explained {1-sum(z[0]**2 for z in v)/sum((y-mean(ys))**2 for y in ys):.2f}; radius >= {1/max(z[1] for z in v):.2f} um")
w = sorted([(z, kk) for kk, v in R.items() for z in v], key=lambda z: abs(z[0][0]))[-3:]
print("aux largest:", [(kk, z[4], f"r={1/z[1]:.2f} um", f"model {z[3]:.2f} measured {z[2]:.2f}") for z, kk in w])
print("aux points (text F2) above 1.015:", sum(1 for v in R.values() for z in v if z[2] > 1.015), "model there", f"{min(z[3] for v in R.values() for z in v if z[2]>1.015):.2f}-{max(z[3] for v in R.values() for z in v if z[2]>1.015):.2f}")
for nm in ('L920', 'L1000'):
    pts = o[nm+'_pts']; cur = o[nm+'_curve']
    def lo(x_): return min(y for (xx, y) in cur if abs(xx-x_) < .004)
    res = [(x_, lo(x_)-y) for x_, y in pts]; reg = {'x<=0.25': lambda x_: x_ <= .251, '0.3-0.65': lambda x_: .29 < x_ < .651, '>=0.7': lambda x_: x_ > .69}
    print(f"C10 {nm}: n={len(res)} rms {rms([z[1] for z in res])*1e3:.1f} nm, mean {mean([z[1] for z in res])*1e3:+.1f} nm;", {n: f"{mean([z[1] for z in res if f(z[0])])*1e3:+.0f}" for n, f in reg.items()}, "max", f"{max(abs(z[1]) for z in res)*1e3:.0f}")
    # lateral offset at fixed depth
    xs = [i*.002 for i in range(501)]; ys = [lo(v) for v in xs]
    def xat(P, yy):
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            if (y0-yy)*(y1-yy) <= 0 and y0 != y1 and x0 > .2: return x0+(yy-y0)*(x1-x0)/(y1-y0)
    print(f"C11 {nm}: lateral offset measured - computed at fixed depth", {f"{yy:.2f}": f"{(xat(pts, yy)-xat(list(zip(xs, ys)), yy))*1e3:+.0f} nm" for yy in (-.10, -.13, -.16, -.19, -.22)})
print("aux steepest point, source text: 575-480 =", 575-480, "nm; 525-443 =", 525-443, "nm")
