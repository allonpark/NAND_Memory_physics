# W46 item 1 checks: dynamic reprogramming voltage for 3D TLC NAND (Crossref abstract only).
# The abstract contains NO numerical result, so no source number is propagated anywhere below.
# Every numeric input is a dimensionless illustrative grid, NOT a paper value and NOT a product value.
# Run with the sympy 1.14.0 venv; units via sympy.physics.units.
import sys, json, os, re, html
sys.stdout.reconfigure(encoding="utf-8")
import sympy as sp
from sympy.physics import units as u
print("sympy", sp.__version__)

# ---------------------------------------------------------------- [0] record and abstract wording
here = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(here, "..", "quarantine", "w46-s1", "crossref.json"), encoding="utf-8"))["message"]
ab = m["abstract"]
print("\n[0]", m["title"][0], "|", [a["given"] + " " + a["family"] for a in m["author"]],
      "| online", m["published-online"]["date-parts"][0], "| vol", m["volume"], "issue", m["issue"], "page", m["page"],
      "|", m["license"][0]["content-version"], m["license"][0]["URL"])
for ph in ["long-term data retention degradation and persistent cell loss",
           "effectively boost storage density and memory endurance",
           "proposes a dynamic write voltage design and optimization scheme",
           "extracts physical-layer channel parameters from real flash chips",
           "integrates them into the threshold voltage distribution model",
           "from MLC mode to TLC mode",
           "for reliable data refresh in SSD controllers"]:
    assert ph in ab, ph
    print("    phrase present:", ph)
plain = html.unescape(re.sub(r"<[^>]+>", "", ab))
left = [c for c in plain.replace("3D", "") if c.isdigit()]
assert not left
print("    digits outside '3D': none -> no numerical result in the abstract")
for w in ["error rate", "RBER", "lifetime", "charge", "trap", "cylind", "layer count", "temperature", "erase", "ISPP", "simulat"]:
    print(f"    word '{w}' in abstract:", w.lower() in plain.lower())

# ---------------------------------------------------------------- [1] coaxial basics
Qp, eps, r, rin, rout, t, sig = sp.symbols("Qp epsilon r r_in r_out t sigma", positive=True)
dV = sp.integrate(Qp/(2*sp.pi*eps*r), (r, rin, rout))
assert sp.simplify(dV - Qp/(2*sp.pi*eps)*sp.log(rout/rin)) == 0
lim = sp.limit(Qp.subs(Qp, sig*2*sp.pi*rin)/(2*sp.pi*eps)*sp.log((rin+t)/rin), rin, sp.oo)
assert sp.simplify(lim - sig*t/eps) == 0
print("\n[1] coaxial DeltaV integral OK; planar limit", lim,
      "; unit of Q'/eps:", u.convert_to((u.coulomb/u.meter)/(u.farad/u.meter), u.volt))

# ---------------------------------------------------------------- [2] ISPP tracking with trapped charge at r_t
# Inner electrode r_c, thin trapped sheet (electron magnitude N' > 0, C/m) at r_t, gate r_g.
# F' = inward flux per length entering the channel (C/m). Field lines from the gate end on N' or on the channel:
#   flux in blocking layer = F' + N';  V_G - V_FB0 = F'/(2 pi)*[ln(rt/rc)/e1 + ln(rg/rt)/e2] + N'/(2 pi e2)*ln(rg/rt)
rc, rt, rg, e1, e2, V, Np, Fp = sp.symbols("r_c r_t r_g e1 e2 V N F", positive=True)
lb = sp.log(rg/rt)
Fsol = sp.solve(sp.Eq(V, Fp/(2*sp.pi)*(sp.log(rt/rc)/e1 + lb/e2) + Np/(2*sp.pi*e2)*lb), Fp)[0]
Ec = Fsol/(2*sp.pi*e1*rc)
dVth = Np*lb/(2*sp.pi*e2)                       # flat-band shift: F'=0
assert sp.simplify(V.subs(V, sp.solve(sp.Eq(Fsol, 0), V)[0]) - dVth) == 0
s = sp.symbols("s", positive=True)               # raise V and dVth by the same amount
Ec2 = Ec.subs({V: V + s, Np: Np + s*2*sp.pi*e2/lb}, simultaneous=True)
assert sp.simplify(sp.expand_log(sp.expand(Ec2 - Ec), force=True)) == 0
print("\n[2] DeltaVth = N' ln(rg/rt)/(2 pi e2); channel-side field unchanged when V_PGM and DeltaVth rise equally")
print("    => ideal ISPP slope 1 in any radius; charge per volt dN'/dVth = 2 pi e2/ln(rg/rt)")
y = sp.symbols("y", positive=True)               # y = t_b/r_t
ratio = y/sp.log(1+y)                            # areal charge per volt at r_t, coax/planar
print("    areal charge per volt (at r_t), coax/planar = y/ln(1+y), series", sp.series(ratio, y, 0, 3))
S = 1 - (y/(1+y))/sp.log(1+y)
# loss of fixed areal density at r_t: dV = sigma r_t ln(1+t/r_t)/eps ; d ln dV / d ln r_t = S
g = rt*sp.log(1 + t/rt)
assert sp.simplify((rt*sp.diff(g, rt)/g).subs(t, y*rt) - S) == 0
# channel field at fixed V: E = V/(r_c ln(1+t/r_c)) ; d ln E/d ln r_c = -S ; iso-field: d ln V/d ln r_c = +S
f = 1/(rc*sp.log(1 + t/rc))
assert sp.simplify((rc*sp.diff(f, rc)/f).subs(t, y*rc) + S) == 0
for Y in (sp.Rational(1, 2), 1, 2):
    print(f"    y={Y}: y/ln(1+y) = {float(ratio.subs(y, Y)):.4f}; ln(1+y)/y = {float(1/ratio.subs(y, Y)):.4f}; S(y) = {float(S.subs(y, Y)):.4f}")

# ---------------------------------------------------------------- [3] Gaussian levels
def Q(z): return sp.erfc(z/sp.sqrt(2))/2
h, d = sp.symbols("h delta", positive=True)
phi = sp.exp(-h**2/2)/sp.sqrt(2*sp.pi)
ser = sp.series(Q(h+d) + Q(h-d), d, 0, 3).removeO()
assert sp.simplify(ser - (2*Q(h) + h*phi*d**2)) == 0
print("\n[3] Q(h+u)+Q(h-u) = 2Q(h)[1 + h phi(h)/(2Q(h)) u^2 + O(u^4)]")
print("    read reference off by delta: u = delta/sigma; write level off by delta with re-optimized read: u = delta/(2 sigma) -> penalty 1/4")
mua, mub, sa, sb = sp.symbols("mu_a mu_b sigma_a sigma_b", positive=True)
VR = (sb*mua + sa*mub)/(sa+sb)
assert sp.simplify((VR-mua)/sa - (mub-mua)/(sa+sb)) == 0 and sp.simplify((mub-VR)/sb - (mub-mua)/(sa+sb)) == 0
print("    equal-z read level: z = (mu_b-mu_a)/(sigma_a+sigma_b)  OK")
# equal shift of all states: gap unchanged
c = sp.symbols("c", real=True)
assert sp.simplify(((mub-c)-(mua-c)) - (mub-mua)) == 0
print("    common shift leaves every z unchanged once the read level follows")

# ---------------------------------------------------------------- [4] max-min gap allocation over 8 states
sg = sp.symbols("s0:8", positive=True); dl = sp.symbols("d0:8", real=True); W = sp.symbols("W", positive=True)
Sig = sum(sg[k]+sg[k+1] for k in range(7))
hs = (W - (dl[7]-dl[0]))/Sig
G = [(dl[k+1]-dl[k]) + (sg[k]+sg[k+1])*hs for k in range(7)]
assert sp.simplify(sum(G) - W) == 0
assert all(sp.simplify((G[k]-(dl[k+1]-dl[k]))/(sg[k]+sg[k+1]) - hs) == 0 for k in range(7))
print("\n[4] h* = [W-(d7-d0)]/sum(s_k+s_k+1); gaps G_k = (d_k+1-d_k) + (s_k+s_k+1) h*  (sum = W, all z equal) OK")
# equal widths: linear vs quadratic state dependence of loss, D = d7-d0, q = D/W
q = sp.symbols("q", positive=True)
lin = [sp.Rational(k, 7) for k in range(8)]; quad = [sp.Rational(k, 7)**2 for k in range(8)]
for name, sh in (("linear", lin), ("quadratic", quad)):
    # Python-level min over exact gap losses
    worst = max(sh[k+1]-sh[k] for k in range(7))
    print(f"    {name}: equal gaps -> h_min/h0 = 1 - {7*worst} q ; optimal -> 1 - q")
h0 = 3
print("    quadratic loss, equal widths, fresh z h0 = 3 (illustrative):")
for qq in (sp.Rational(1, 20), sp.Rational(1, 10), sp.Rational(1, 5)):
    a, b = 1 - sp.Rational(13, 7)*qq, 1 - qq
    Qa, Qb = float(Q(h0*a)), float(Q(h0*b))
    print(f"      D/W={float(qq):.2f}: equal {float(a):.4f}, optimal {float(b):.4f}, Q {Qa:.3e} vs {Qb:.3e}, worst-boundary ratio {Qa/Qb:.2f}")
print("    MLC (3 gaps) vs TLC (7 gaps), same window and widths: h_MLC/h_TLC =", sp.Rational(7, 3))
for hT in (2, sp.Rational(5, 2), 3):
    print(f"      h_TLC={float(hT)}: Q = {float(Q(hT)):.3e}; h_MLC={float(hT*sp.Rational(7,3)):.3f}: Q = {float(Q(hT*sp.Rational(7,3))):.3e}")

# ---------------------------------------------------------------- [5] one-way (no erase) constraint
print("\n[5] upward-only reachable TLC levels from MLC state i (0..3)")
for name, lv in (("spread placement 2i", [0, 2, 4, 6]), ("compact placement i", [0, 1, 2, 3])):
    n = [8-v for v in lv]
    avg = sum(sp.log(k, 2) for k in n)/4
    print(f"    {name}: reachable {n}; min log2 = {float(sp.log(min(n),2)):.3f} bit; mean log2 = {float(avg):.3f} bit")
U, mu, sd, tau = sp.symbols("U mu s tau", positive=True)
muf, sdf = sp.Function("mu")(tau), sp.Function("s")(tau)
z = (U - muf)/sdf
dz = sp.diff(z, tau)
assert sp.simplify(dz - (-sp.diff(muf, tau) - z*sp.diff(sdf, tau))/sdf) == 0
print("    overshoot z=(U-mu)/s: dz/dt = (-mu' - z s')/s -> retention lowers overshoot iff -mu' > z s'")
# ISPP placement: uniform in one step
x, D = sp.symbols("x Delta", positive=True)
var = sp.integrate((x-D/2)**2/D, (x, 0, D)); assert sp.simplify(var - D**2/12) == 0
print("    ISPP uniform landing in one step: variance", var)

# ---------------------------------------------------------------- [6] value of adaptation vs estimation error
M2, s2, gg = sp.symbols("M2 s2 g", positive=True)
L = (1-gg)**2*M2 + gg**2*s2
gs = sp.solve(sp.diff(L, gg), gg)[0]
assert sp.simplify(gs - M2/(M2+s2)) == 0 and sp.simplify(L.subs(gg, gs) - M2*s2/(M2+s2)) == 0
assert sp.simplify(L.subs(gg, 1) - s2) == 0 and sp.simplify(L.subs(gg, 0) - M2) == 0
print("\n[6] residual mean square: fixed M^2, full adaptation s_e^2, gain g* = M^2/(M^2+s_e^2) -> M^2 s_e^2/(M^2+s_e^2)")
for R in (sp.Rational(1, 2), 1, 2):
    rr = sp.Integer(1)*R**2
    print(f"      s_e/M={float(R)}: full {float(rr):.3f}, g*={float(1/(1+rr)):.3f}, best {float(rr/(1+rr)):.3f} (units of M^2)")
print("\nall assertions passed")
