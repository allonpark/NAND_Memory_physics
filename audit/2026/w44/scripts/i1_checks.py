# W44 item 1 checks: HCI-based V-NAND programming (abstract only).
# Framework calculations only. No geometry, bias or material value from the paper is used
# (none is available: abstract only). The only source numbers used are the two percentages
# stated in the abstract (46.3 % disturb reduction, 37.3 % Z-interference improvement).
# All other inputs are symbolic or dimensionless illustrative grids, NOT product values.
import sys, math, random
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp
from sympy.physics import units as u

print("sympy", sp.__version__)

# ---------------------------------------------------------------- [1] ideal coaxial layer
# Gauss law, axially infinite, same Q' through the layer, no volume charge in the layer.
Qp, eps, r, rin, rout, t = sp.symbols("Qp epsilon r r_in r_out t", positive=True)
E = Qp/(2*sp.pi*eps*r)
dV = sp.integrate(E, (r, rin, rout))
print("\n[1] E(r) =", E)
print("    DeltaV = int E dr =", sp.simplify(dV))
assert sp.simplify(dV - Qp/(2*sp.pi*eps)*sp.log(rout/rin)) == 0
# planar limit: rout = rin + t, rin -> oo, Q' = sigma*2*pi*rin
sig = sp.symbols("sigma", positive=True)
lim = sp.limit((Qp/(2*sp.pi*eps)*sp.log((rin + t)/rin)).subs(Qp, sig*2*sp.pi*rin), rin, sp.oo)
print("    planar limit (Q'=2 pi r_in sigma, r_in->oo):", lim)
assert sp.simplify(lim - sig*t/eps) == 0
# field at inner / outer surface relative to V/t at the same V, x = t/r_in
x = sp.symbols("x", positive=True)
gin = x/sp.log(1 + x)            # E(r_in)/(V/t)
gout = x/((1 + x)*sp.log(1 + x))  # E(r_out)/(V/t)
print("    E(r_in)/(V/t)  =", gin, " series:", sp.series(gin, x, 0, 3))
print("    E(r_out)/(V/t) =", gout, " series:", sp.series(gout, x, 0, 3))
for X in (0.1, 0.5, 1.0, 2.0):
    a, b = float(gin.subs(x, X)), float(gout.subs(x, X))
    assert a > 1 > b
print("    checked on x in {0.1,0.5,1,2}: E(r_in) > V/t > E(r_out)  (dimensionless, not product values)")
# unit check of E and DeltaV
Eu = (1*u.coulomb/u.meter)/(2*sp.pi*(1*u.farad/u.meter)*(1*u.meter))
print("    unit of E (numeric factor 1/(2 pi) is from the formula):", u.convert_to(Eu, u.volt/u.meter))
print("    unit of DeltaV:", u.convert_to((1*u.coulomb/u.meter)/(1*u.farad/u.meter), u.volt))

# ---------------------------------------------------------------- [2] Chynoweth-type field sensitivity
# alpha(E) = A exp(-B/E). If a disturb metric M_d is proportional to alpha at the peak lateral field
# (assumption, not from the paper), a relative reduction p of M_d corresponds to a relative peak-field
# reduction delta:  exp(-b*delta/(1-delta)) = 1-p,  b = B/E_peak  =>  delta = L/(b+L), L = -ln(1-p).
A, B, Ep, d, p, b, L = sp.symbols("A B E_p delta p b L", positive=True)
alpha = A*sp.exp(-B/Ep)
print("\n[2] d ln(alpha)/d ln(E) =", sp.simplify(sp.diff(sp.log(alpha), Ep)*Ep))
ratio = sp.exp(-B/(Ep*(1 - d)))/sp.exp(-B/Ep)
eq = sp.Eq(sp.simplify(sp.log(ratio)).subs(B, b*Ep), -L)
sol = sp.solve(eq, d)
print("    solve exp(-b d/(1-d)) = exp(-L) for d:", sol)
assert sp.simplify(sol[0] - L/(b + L)) == 0
for pname, pv in (("disturb 46.3 %", sp.Rational(463, 1000)), ("Z-int 37.3 %", sp.Rational(373, 1000))):
    Lv = -sp.log(1 - pv)
    print(f"    {pname}: L = -ln(1-p) = {sp.N(Lv, 6)}, factor (1-p) = {sp.N(1-pv, 4)}")
    row = []
    for bv in (5, 10, 20, 40):
        dv = Lv/(bv + Lv)
        row.append(f"b={bv}: delta={sp.N(dv*100, 4)}% (first order L/b={sp.N(Lv/bv*100, 4)}%)")
    print("     ", "; ".join(row))
print("    NOTE: b values are an illustrative grid; b and the M_d-alpha proportionality are UNKNOWN for the paper.")

# ---------------------------------------------------------------- [3] rounding uncertainty of L
# p is reported to 0.1 %-point: treat as rectangular half-width 0.0005 -> u(p) = 0.0005/sqrt(3)
for pv in (0.463, 0.373):
    up = 0.0005/math.sqrt(3)
    ps = sp.symbols("ps")
    c = float(sp.diff(-sp.log(1 - ps), ps).subs(ps, pv))
    uL = abs(c)*up
    random.seed(20261120)
    sm = [-math.log(1 - random.uniform(pv - 0.0005, pv + 0.0005)) for _ in range(200000)]
    m = sum(sm)/len(sm); sd = (sum((s - m)**2 for s in sm)/(len(sm) - 1))**0.5
    print(f"\n[3] p={pv}: L={-math.log(1-pv):.5f}, GUM u(L)={uL:.2e} (c={c:.4f}), MC mean={m:.5f} sd={sd:.2e}")
print("    rounding uncertainty is negligible; the unknown metric definition dominates (not quantifiable).")

# ---------------------------------------------------------------- [4] lucky-electron coupling (textbook form)
# I_g/I_d ~ C1 exp(-phi_b/(q lam E)),  I_sub/I_d ~ C2 exp(-phi_i/(q lam E))  =>  I_g/I_d ~ (I_sub/I_d)^(phi_b/phi_i)
C1, C2, pb, pi_, q, lam, Ef = sp.symbols("C1 C2 phi_b phi_i q lambda E", positive=True)
Ig = C1*sp.exp(-pb/(q*lam*Ef)); Is = C2*sp.exp(-pi_/(q*lam*Ef))
expo = sp.simplify(sp.diff(sp.log(Ig), Ef)/sp.diff(sp.log(Is), Ef))
print("\n[4] d ln(Ig)/d ln(Isub) at fixed lambda =", expo)
assert sp.simplify(expo - pb/pi_) == 0
print("    => at one location and fixed lambda, a peak-field change moves injection and impact ionization")
print("       in the same direction; separating them needs different fields in place or time (e.g. phase-wise bias).")

# ---------------------------------------------------------------- [5] lateral spreading, continuous CTL vs cut
# 1-D diffusion along z of a charge initially uniform on |z|<Lg/2 (framework stand-in for lateral
# migration; real LM is field-driven emission/drift, not pure diffusion). s = sqrt(D t).
z, s, Lg = sp.symbols("z s L_g", positive=True)
n = (sp.erf((Lg/2 - z)/(2*s)) + sp.erf((Lg/2 + z)/(2*s)))/2
Fin_closed = sp.erf(Lg/(2*s)) - 2*s/(Lg*sp.sqrt(sp.pi))*(1 - sp.exp(-Lg**2/(4*s**2)))
for tau in (0.02, 0.1, 0.3, 1.0):
    num = sp.Integral(n.subs({Lg: 1, s: tau}), (z, -sp.Rational(1, 2), sp.Rational(1, 2))).evalf(20)
    cl = Fin_closed.subs({Lg: 1, s: tau}).evalf(20)
    assert abs(num - cl) < 1e-12
    print(f"\n[5] s/Lg={tau}: fraction remaining under gate numeric={sp.N(num,8)} closed={sp.N(cl,8)}, escaped={sp.N(1-cl,6)}"
          if tau == 0.02 else
          f"    s/Lg={tau}: remaining={sp.N(cl,8)}, escaped={sp.N(1-cl,6)}")
tt = sp.symbols("tau", positive=True)
esc = 1 - Fin_closed.subs({s: tt, Lg: 1})
print("    small tau (=sqrt(Dt)/Lg) leading term of escaped fraction: 2*tau/sqrt(pi) (exp(-1/(4 tau^2)) and erfc terms are beyond all orders)")
for tv in (1e-3, 1e-2, 5e-2):
    ev = float(esc.subs(tt, tv)); lead = 2*tv/math.sqrt(math.pi)
    assert abs(ev/lead - 1) < 1e-6
print("    verified escaped/(2 tau/sqrt(pi)) -> 1 for tau in {1e-3,1e-2,5e-2}")
print("    reflecting (zero-flux) cut at the gate edges: escaped fraction = 0 for all t (no path).")
print("    => continuous CTL: escape grows ~ sqrt(Dt)/Lg (worse as Lg shrinks); cut removes the path,")
print("       but charge injected BEYOND the cut position at program time is not addressed by this model.")

# ---------------------------------------------------------------- [6] temperature sign of net disturb (added after review 1-M2)
# Framework: M_d(T) ~ G(T) * alpha(E(T), T) * eta
#   G    : seed-carrier supply in the floating channel (thermal generation, BTBT/TAT leakage) ~ G0*exp(-Ea/(k T))
#   alpha: impact ionization A0*exp(-B(T)/E(T)); B rises with T (phonon scattering) -> textbook trend
#   E(T) : peak lateral field set by the boosted channel potential, which depends on T via leakage (sign UNKNOWN)
#   eta  : collection/injection efficiency into the victim CTL (held T-independent here; also a simplification)
Tk, kB, Ea, A0, G0 = sp.symbols("T_K k_B E_a A_0 G_0", positive=True)
Bf = sp.Function("B")(Tk); Ef_ = sp.Function("E")(Tk)
Md = G0*sp.exp(-Ea/(kB*Tk))*A0*sp.exp(-Bf/Ef_)
dln = sp.expand(sp.diff(sp.log(sp.expand_log(Md, force=True)), Tk))
print("\n[6] d ln M_d / dT =", dln)
expected = Ea/(kB*Tk**2) - sp.diff(Bf, Tk)/Ef_ + Bf*sp.diff(Ef_, Tk)/Ef_**2
assert sp.simplify(dln - expected) == 0
print("    = Ea/(k T^2) [seed supply, >=0] - B'(T)/E [ionization, <0 if B'>0] + B E'(T)/E^2 [channel potential/field, sign UNKNOWN]")
# reduced form: T*dlnM/dT = s1 - s2 + s3, s1 = Ea/(kT), s2 = T B'/E, s3 = (B/E)(T E'/E); illustrative sets, not paper values
s1, s2, s3 = sp.symbols("s1 s2 s3", real=True)
red = s1 - s2 + s3
cases = [("seed fixed (Ea=0), field fixed", {s1: 0, s2: 1, s3: 0}),
         ("thermally activated seed dominates", {s1: 5, s2: 1, s3: 0}),
         ("seed fixed, boosting weakens with T (E'<0)", {s1: 0, s2: 1, s3: -2}),
         ("seed activated, boosting weakens with T", {s1: 3, s2: 1, s3: -2})]
for name, v in cases:
    val = red.subs(v)
    print(f"    {name}: T*dlnM/dT = {val} -> sign {'+' if val > 0 else ('-' if val < 0 else '0')}")
print("    => a negative T coefficient is guaranteed only if seed supply is T-independent and the peak field does not rise with T;")
print("       a positive or zero net coefficient does NOT by itself reject impact ionization.")
print("    => discrimination needs a seed estimate that is independent of impact ionization (see [7]),")
print("       a measured/corrected channel potential, and field-step and hold-time dependence.")

# ---------------------------------------------------------------- [7] normalization: seed vs product current (added after recheck N-M1)
# Low-gain model: generated (product) hole current I_p = S*g(E,T)*w, with g = alpha (ionization per length), w = effective length;
# disturb M_d = c*S*g*w (c = collection into victim CTL, T- and E-independent here).
# (i) normalizing by the PRODUCT current cancels the ionization dependence; (ii) normalizing by an independently
# calibrated SEED S keeps it.
S, c, w, A0_, Tv, Ev = sp.symbols("S c w A_0 T_K E", positive=True)
Bt = sp.Function("B")(Tv)
g = A0_*sp.exp(-Bt/Ev)
Mdist = c*S*g*w
Ip = S*g*w
n_prod = sp.simplify(Mdist/Ip)
n_seed = sp.simplify(Mdist/S)
print("\n[7] M_d / I_product =", n_prod, " ; d/dT =", sp.simplify(sp.diff(n_prod, Tv)), " ; d/dE =", sp.simplify(sp.diff(n_prod, Ev)))
assert sp.diff(n_prod, Tv) == 0 and sp.diff(n_prod, Ev) == 0
dT_seed = sp.simplify(sp.diff(sp.log(n_seed), Tv)); dE_seed = sp.simplify(sp.diff(sp.log(n_seed), Ev))
print("    M_d / S_calibrated: d ln/dT =", dT_seed, " ; d ln/dE =", dE_seed)
assert sp.simplify(dT_seed + sp.diff(Bt, Tv)/Ev) == 0 and sp.simplify(dE_seed - Bt/Ev**2) == 0
# ratio I_product / S_calibrated estimates g*w (multiplication signature)
print("    I_product / S_calibrated =", sp.simplify(Ip/S), "-> multiplication signature (only if both are measurable on the same path)")
# seed calibration at a small field step E0 where g*w << 1: valid only if the seed itself does not depend on E
Sf = sp.Function("S")(Ev)
bias = sp.simplify(sp.log(Sf.subs(Ev, Ev)/Sf.subs(Ev, sp.Symbol("E_0", positive=True))))
print("    if seed depends on the field step (BTBT/GIDL seed), extrapolating S from E_0 biases ln(M_d/S) by", bias)
print("    => seed must be field-independent at the step (thermal generation) or measured on a separate structure; otherwise inconclusive.")
print("\nALL ASSERTIONS PASSED (arithmetic only; not a review verdict)")
