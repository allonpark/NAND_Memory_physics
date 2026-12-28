# W52 item 2 checks: asymmetric dual-gate read of charge-trap flash (abstract only).
# Paper inputs used: ONLY the wording of the abstract ("over 100%", alpha, beta). V_B = alpha*V_F + beta is OUR reading.
# Geometry in [4]-[6]: nominal means of the structural-variable distributions of W49 item 4; outer channel radius 33 nm = 25 + 8 (our sum);
# the inner back gate and its oxide thickness are ASSUMED by this report. Background constants: eps 3.9/7.5/11.7, ni 1e10 cm^-3.
# Run: venv_sympy python -I ; sympy 1.14.0
import sys, os, re, html, math
sys.stdout.reconfigure(encoding="utf-8")
import sympy as sp
print("sympy", sp.__version__)

# [0] abstract wording and publisher-page metadata
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "quarantine", "w52-s2", "iop_landing.html")
raw = open(P, encoding="utf-8").read()
txt = re.sub(r"(?s)<script.*?</script>|<style.*?</style>|<head.*?</head>", "", raw)
txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", txt)))
ab = txt[txt.index("This work investigates symmetric"):txt.index("Export citation and abstract")]
for p in ["symmetric dual-gate biasing (SDGB) and asymmetric dual-gate biasing (ADGB) read schemes",
          "Poly-Si channel simulations show that SDGB increases the maximum transconductance by over 100%",
          "compared to conventional single-gate and fixed back-gate voltage references",
          "validated experimentally using fabricated IGZO channel DG CTF devices",
          "conduction near the back-gate interface reduces the sensitivity of the extracted threshold voltage",
          "increasing the program voltage required to achieve a target",
          "Simulation results show that the scaling factor", "mainly controls this trade-off",
          "fine tuning through carrier redistribution across the channel", "flexible design framework"]:
    assert p in ab, p
print("[0] 10 abstract phrases matched")
for w in ["cylind", "vertical", "planar", "retention", "endurance", "disturb", "reliab", "noise", "time", "speed", "temperature", " nm", "calibrat", "mobility", "string"]:
    print("    in abstract?", w, w in ab)
for k in ["Received 26 October 2026", "Revised 4 December 2026", "Accepted 8 December 2026", "Published 21 December 2026", "Purchase this article", "SSDM2026"]:
    print("    page:", k, k in txt)
print("    references registered on the page:", raw.count('name="citation_reference"'))

# [1] general identity: I = F(V_F - W, V_B), V_B = alpha V_F + beta
V, W, al, be = sp.symbols("V W alpha beta", real=True)
F = sp.Function("F"); x, y = sp.symbols("x y")
I = F(V-W, al*V+be)
gf, gb = sp.symbols("g_f g_b", positive=True)
def named(e):
    e = e.doit()
    for s in list(e.atoms(sp.Subs)):
        e = e.subs(s, gf if s.point[0] == V-W else gb)
    return e
dV, dW = named(sp.diff(I, V)), named(sp.diff(I, W))
s = sp.simplify(-dW/dV)
print("\n[1] gm_tot = dI/dV_F =", dV, "; dI/dW =", dW, "; s = dVth/dW =", s, "; s*gm_tot =", sp.simplify(s*dV))
assert sp.simplify(s-gf/(gf+al*gb)) == 0

# [2] linear two-surface model (no mobile charge below threshold, C per unit length)
C1, C2, Cs = sp.symbols("C1 C2 Cs", positive=True); ps, a, u, v = sp.symbols("psi a u v", real=True)
eqs = [sp.Eq(C1*(V-W-u), Cs*(u-v)), sp.Eq(C2*(al*V+be-v), Cs*(v-u))]
Vf = sp.solve([e.subs(u, ps) for e in eqs], [V, v], dict=True)[0][V]
Vb = sp.solve([e.subs(v, ps) for e in eqs], [V, u], dict=True)[0][V]
g1 = Cs*C2/(C1*(Cs+C2)); g2 = C2*(C1+Cs)/(Cs*C1)
assert sp.simplify(sp.diff(Vf, W)-1/(1+al*g1)) == 0 and sp.simplify(sp.diff(Vb, W)-1/(1+al*g2)) == 0
print("[2] s_front = 1/(1+alpha*a_f), a_f = Cs C2/[C1(Cs+C2)] ; s_back = 1/(1+alpha*a_b), a_b = C2(C1+Cs)/(Cs C1) : verified")
print("    a_b - a_f =", sp.factor(sp.simplify(g2-g1)), "(> 0)")
assert sp.simplify(sp.diff(Vf, W, be)) == 0 and sp.simplify(sp.diff(Vb, W, be)) == 0
print("    beta does not enter either slope: verified")
bs = sp.solve(sp.Eq(Vf, Vb), be)[0]; print("    beta* (both surfaces turn on together) =", sp.simplify(bs))
print("    W* = ", sp.simplify(sp.solve(sp.Eq(bs, be), W)[0]))

# [3] cost of a compressed ruler
print("\n[3] s : stored shift needed W/dVth = 1/s ; extra program voltage for dVth = 1, 3 V if W follows V_PGM one to one")
for q in (0.8, 0.6, 0.5): print("    s =", q, ":", round(1/q, 3), "; ", round(1/q-1, 3), round(3*(1/q-1), 3), "V")

# [4] coaxial capacitances /(2 pi eps0)
r1, r2 = 25.0, 33.0
stack = [(1.67, 3.9), (1.69, 7.5), (1.67, 3.9), (5.0, 7.5), (8.0, 3.9)]
def c1cyl():
    r, S = r2, 0
    for t, e in stack: S += math.log((r+t)/r)/e; r += t
    return 1/S, r
c1, rg = c1cyl(); cs = 11.7/math.log(r2/r1); c2 = lambda tb: 3.9/math.log(r1/(r1-tb))
Cc = 1/sum(t/e for t, e in stack); Cp = lambda tb: 3.9/tb; CsP = 11.7/(r2-r1)   # planar, per area
sl = lambda a1, a2, a3, al: (1/(1+al*a3*a2/(a1*(a3+a2))), 1/(1+al*a2*(a1+a3)/(a3*a1)))
print("\n[4] gate radius %.2f nm ; C1 %.3f, Cs %.3f (units 2 pi eps0)" % (rg, c1, cs))
teq = r1-r1*math.exp(-3.9/c1)
print("    back-oxide thickness for C2 = C1 : coaxial %.2f nm ; planar %.2f nm" % (teq, 3.9/Cc))
for tb in (5, 7.5, 10, 15):
    print("    t_b = %4.1f nm : C2 %.2f ; 1 + C2/C1 coax %.2f, planar %.2f" % (tb, c2(tb), 1+c2(tb)/c1, 1+Cp(tb)/Cc))
    for A in (0.25, 0.5, 0.75, 1.0):
        f, b = sl(c1, c2(tb), cs, A); fp, bp = sl(Cc, Cp(tb), CsP, A)
        print("        alpha %.2f : s_front %.3f s_back %.3f | planar %.3f %.3f | strong inversion 1/(1+alpha C2/C1) %.3f" % (A, f, b, fp, bp, 1/(1+A*c2(tb)/c1)))

# [5] independent numerical check: 1-D radial Poisson with electrons, I = int n r dr (constant mobility, small V_D)
q, e0, vT, ni = 1.602176634e-19, 8.8541878188e-12, 0.025852, 1e16
N = 160; rr = [(r1+(r2-r1)*k/N)*1e-9 for k in range(N+1)]; h = rr[1]-rr[0]
vol = [(min(rr[k]+h/2, rr[-1])**2-max(rr[k]-h/2, rr[0])**2)/2 for k in range(N+1)]
G = [11.7*e0*(rr[k]+h/2)/h for k in range(N)]
def current(VF, VB, tb, start=None):   # VF already minus W
    A1, A2 = c1*e0, c2(tb)*e0
    p = start[:] if start else [0.4]*(N+1)
    for it in range(400):
        lo, di, up, rh = [0]*(N+1), [0]*(N+1), [0]*(N+1), [0]*(N+1)
        for k in range(N+1):
            n = ni*math.exp(p[k]/vT)
            f = -q*n*vol[k]; d = -q*n*vol[k]/vT
            if k > 0: f += G[k-1]*(p[k-1]-p[k]); d -= G[k-1]; lo[k] = G[k-1]
            else: f += A2*(VB-p[k]); d -= A2
            if k < N: f += G[k]*(p[k+1]-p[k]); d -= G[k]; up[k] = G[k]
            else: f += A1*(VF-p[k]); d -= A1
            di[k], rh[k] = d, -f
        for k in range(1, N+1):
            m = lo[k]/di[k-1]; di[k] -= m*up[k-1]; rh[k] -= m*rh[k-1]
        dx = [0]*(N+1); dx[N] = rh[N]/di[N]
        for k in range(N-1, -1, -1): dx[k] = (rh[k]-up[k]*dx[k+1])/di[k]
        mx = max(abs(z) for z in dx)
        p = [a_+max(-0.05, min(0.05, z)) for a_, z in zip(p, dx)]
        if mx < 1e-11: break
    else: raise RuntimeError("no convergence")
    n = [ni*math.exp(z/vT)*w for z, w in zip(p, vol)]
    tot = sum(n); cen = sum(z*r_ for z, r_ in zip(n, rr))/tot*1e9
    return tot, cen, p
def vth(Wv, A, B, tb, It):
    lo, hi = -8.0, 12.0
    for _ in range(60):
        m = (lo+hi)/2
        if current(m-Wv, A*m+B, tb)[0] < It: lo = m
        else: hi = m
    return (lo+hi)/2
tb = 7.5; It = 1e16*r2*1e-9/1e0   # 1e12 cm^-2 referred to the outer channel radius
print("\n[5] numerical, t_b = 7.5 nm, constant-current V_T at 1e12 cm^-2 (outer-radius reference)")
v0 = [vth(w, 0, 0.0, tb, It) for w in (0, 2)]; print("    alpha = 0 : V_T(W=2)-V_T(W=0) = %.6f V (exact expectation 2)" % (v0[1]-v0[0]))
v0 = [vth(w, 0, 1.0, tb, It) for w in (0, 2)]; print("    alpha = 0, V_B = +1 V (back channel on) : %.6f V ; centroid radius %.2f nm" % (v0[1]-v0[0], current(v0[0], 1.0, tb)[1]))
d = 1e-3
for A, B in ((1, 0), (0.5, 0), (0.5, -1), (0.5, 1), (0.25, 0)):
    row = []
    for Wv in (-2, 0, 2):
        vt = vth(Wv, A, B, tb, It); x0, y0 = vt-Wv, A*vt+B
        g_f = (current(x0+d, y0, tb)[0]-current(x0-d, y0, tb)[0])/(2*d); g_b = (current(x0, y0+d, tb)[0]-current(x0, y0-d, tb)[0])/(2*d)
        sn = (vth(Wv+0.01, A, B, tb, It)-vth(Wv-0.01, A, B, tb, It))/0.02
        row.append("W=%+d: V_T %.3f, s %.3f, g_f/(g_f+a g_b) %.3f, centroid %.2f nm" % (Wv, vt, sn, g_f/(g_f+A*g_b), current(x0, y0, tb)[1]))
        assert abs(sn-g_f/(g_f+A*g_b)) < 2e-3
    dv = vth(2, A, B, tb, It)-vth(-2, A, B, tb, It)
    print("    alpha %.2f beta %+d | " % (A, B)+" | ".join(row)+" | window for W -2..+2: %.3f V" % dv)
print("    back-gate-first branch with a slope s_back expected %.3f, front %.3f (alpha 1)" % (sl(c1, c2(tb), cs, 1)[1], sl(c1, c2(tb), cs, 1)[0]))

# [6] numerical maximum transconductance in V_F = -2..6 V (constant mobility, no series resistance)
def gmmax(A, B, tb):
    best = 0; vs = [-2+0.1*k for k in range(81)]; I_ = [current(z, A*z+B, tb)[0] for z in vs]
    return max((I_[k+1]-I_[k-1])/0.2 for k in range(1, 80))
print("\n[6] max gm ratio symmetric / fixed V_B = 0 (W = 0)")
for t_ in (5, 7.5, 10, 15): print("    t_b %.1f nm : numerical %.3f ; 1 + C2/C1 %.3f" % (t_, gmmax(1, 0, t_)/gmmax(0, 0, t_), 1+c2(t_)/c1))

# [7] charge at the back interface (flat-band shift W_b of the back gate), and floating-channel coupling
Wb = sp.symbols("W_b", real=True)
J = F(V-W, al*V+be-Wb)
def named2(e):
    e = e.doit()
    for z in list(e.atoms(sp.Subs)): e = e.subs(z, gf if z.point[0] == V-W else gb)
    return e
sb_ = sp.simplify(-named2(sp.diff(J, Wb))/named2(sp.diff(J, V)))
print("\n[7] dVth/dW_b =", sb_, "; s + alpha*dVth/dW_b =", sp.simplify(s+al*sb_))
print("    floating channel, grounded back gate: dV_ch/dV_WL = C1/(C1+C2) =", ["t_b %.1f: %.2f" % (t_, 1/(1+c2(t_)/c1)) for t_ in (5, 7.5, 10, 15)])
vv = [vth(w, 1, 0, 7.5, It) for w in (-2, 0, 2)]
print("    alpha 1 beta 0: V_T step for W -2->0: %.3f V, 0->+2: %.3f V" % (vv[1]-vv[0], vv[2]-vv[1]))
for A in (0, 0.25, 0.5, 0.75, 1): print("    alpha %.2f : window for W -2..+2 V at t_b 7.5 nm, beta 0: %.2f V ; max gm / max gm(alpha 0): %.2f" % (A, vth(2, A, 0, 7.5, It)-vth(-2, A, 0, 7.5, It), gmmax(A, 0, 7.5)/gmmax(0, 0, 7.5)))
# mesh check
for N_ in (80, 320):
    N = N_; rr = [(r1+(r2-r1)*k/N)*1e-9 for k in range(N+1)]; h = rr[1]-rr[0]
    vol = [(min(rr[k]+h/2, rr[-1])**2-max(rr[k]-h/2, rr[0])**2)/2 for k in range(N+1)]; G = [11.7*e0*(rr[k]+h/2)/h for k in range(N)]
    print("    mesh %d : window alpha 1 beta 0 = %.4f V" % (N, vth(2, 1, 0, 7.5, It)-vth(-2, 1, 0, 7.5, It)))
