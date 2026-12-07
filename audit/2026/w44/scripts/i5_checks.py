# W44 item 5 consistency checks and labelled derivations.
# Source inputs = values printed in the source text (pdftotext UTF-8 extraction) only.
# Values NOT from the source are marked ASSUMPTION and are used only for coefficient-type inferences.
# Run: venv_sympy\Scripts\python.exe -I i5_checks.py
import sys, math, random
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp
from sympy.physics import units as u

R = sp.Rational
print("sympy", sp.__version__)

# Exact SI constants (2019 SI definitions; exact) and eps0 (CODATA 2022 value, typed with source note)
q = R('1.602176634e-19')          # C, exact
kB = R('1.380649e-23')            # J/K, exact
eps0 = R('8.8541878188e-12')      # F/m, CODATA 2022 (relative u ~1.6e-10)
kB_eV = kB / q                    # eV/K

# ---------------------------------------------------------------- [1] Eq. 1 Gaussian normalisation
# Source: N_T,shallow = Int 1.15e19 cm^-3 eV^-1 * exp(-(E_T - mu)^2/(2 sigma^2)) dE_T ~ 0.6e19 cm^-3,
# Table 2: mu_T = 0.84 eV, sigma_T = 0.2 eV, N_T shallow 0.6e19, deep 3.5e19 cm^-3 (E_T 1.8 eV).
E, mu, sig, A = sp.symbols('E mu sigma A', positive=True)
I = sp.integrate(A*sp.exp(-(E-mu)**2/(2*sig**2)), (E, -sp.oo, sp.oo))
print("[1] symbolic integral =", sp.simplify(I))
val = I.subs({A: R('1.15e19'), sig: R('0.2')})
print("[1] numeric =", sp.N(val, 5), "cm^-3 (source: ~0.6e19) ; relative gap to 0.6e19 =",
      sp.N((val/R('0.6e19')-1)*100, 3), "%")
# Gaussian tail below E_T = 0 (unphysical part) with mu=0.84, sigma=0.2
z = R('0.84')/R('0.2')
print("[1b] fraction of the Gaussian below E_T = 0 eV: Phi(-4.2) =", sp.N((1+sp.erf(-z/sp.sqrt(2)))/2, 3))

# ---------------------------------------------------------------- [2] R_Deep arithmetic (Sec 3.3)
# Source: R_Deep 0.82 -> 0.85 'corresponds to an approximately 20% reduction in the STL electron population'.
# Eq. 9: R_Deep = n_DTL/(n_STL+n_DTL).
R1, R2 = R('0.82'), R('0.85')
fixed_total = (1-R2)/(1-R1) - 1                 # n_STL change if n_STL+n_DTL fixed
fixed_deep = ((1-R2)/R2)/((1-R1)/R1) - 1        # n_STL change if n_DTL fixed
print("[2a] n_STL change at fixed total trapped charge =", sp.N(fixed_total*100, 4), "%")
print("[2b] n_STL change at fixed n_DTL            =", sp.N(fixed_deep*100, 4), "%")
print("[2c] n_STL/n_DTL ratio: 0.82 ->", sp.N((1-R1)/R1, 4), "; 0.85 ->", sp.N((1-R2)/R2, 4))

# ---------------------------------------------------------------- [3] Table 3 relative changes
tau = [R('3575.4'), R('3716.1'), R('4856.7')]
dV = [R('0.27'), R('0.2'), R('0.18')]
for i in (1, 2):
    print(f"[3] R_Deep step {i}: tau change vs 0.82 = {sp.N((tau[i]/tau[0]-1)*100, 4)} %, "
          f"dVth change vs 0.82 = {sp.N((dV[i]/dV[0]-1)*100, 4)} %")
print("[3b] tau 0.82 in hours =", sp.N(tau[0]/3600, 4), "; 0.85 in hours =", sp.N(tau[2]/3600, 4))
print("[3c] dVth*(STL fraction) check: dVth/(1-R) =", [sp.N(dV[i]/(1-r), 4) for i, r in enumerate([R1, R('0.84'), R2])],
      "(V per unit STL fraction; constant would mean dVth_sat proportional to STL share)")

# ---------------------------------------------------------------- [4] Poole-Frenkel emissivity ratios (Eq. 4)
# Eq. 4: e_n = nu0 * exp(-(E_T - beta*sqrt(F))/kT). beta symbol lost in extraction; nu0 value not printed.
# ENGINEERING_INFERENCE: ratios at equal nu0 and equal field, T = 25 C (Fig. 7 calibration temperature).
T = R('298.15')
kT = kB_eV*T
print("[4] kT(25 C) =", sp.N(kT, 6), "eV")
def ratio(dE): return sp.exp(-R(dE)/kT)
print("[4a] e_n(1.8 eV)/e_n(0.84 eV) =", sp.N(ratio('0.96'), 3))
print("[4b] e_n(mu+sigma=1.04)/e_n(mu-sigma=0.64) =", sp.N(ratio('0.40'), 3),
      "; mu+2sigma vs mu-2sigma =", sp.N(ratio('0.80'), 3))
print("[4c] emissivity change per +0.1 eV of E_T =", sp.N(ratio('0.1'), 3))
# PF barrier lowering coefficient: dphi = sqrt(q F /(pi eps)) [V]; eps_r is ASSUMPTION (not in source)
F = sp.symbols('F', positive=True)
for epsr in (R('7.5'), R('4')):
    dphi = sp.sqrt(q*F/(sp.pi*epsr*eps0))
    v1 = dphi.subs(F, R('1e8'))   # 1 MV/cm = 1e8 V/m
    print(f"[4d] PF lowering at F = 1 MV/cm, eps_r = {epsr} (ASSUMPTION): {sp.N(v1, 4)} eV ; scales as sqrt(F);"
          f" exp(dphi/kT) = {sp.N(sp.exp(v1/kT), 3)}")
# order-of-magnitude: effective rate 1/tau (Table 3, 0.82) vs exp(-0.84/kT)
eff = 1/tau[0]
print("[4e] 1/tau(0.82) =", sp.N(eff, 4), "s^-1 ; implied nu0*exp(beta sqrt F/kT) if tau = 1/e_n at E_T = mu:",
      sp.N(eff/sp.exp(-R('0.84')/kT), 3), "s^-1 (INFERENCE ONLY: SEF tau is not 1/e_n of one level)")

# ---------------------------------------------------------------- [5] Geometry from Table 1 (extraction order) and Eq. 2 factor
# Table 1 (UTF-8 extraction, labels and values in the same order): R_f 20, t_channel 8, t_TOX 5, t_CTL 6, t_BOX 8, L_WL 22 nm.
Rf, tch, ttox, tctl, tbox, Lwl = [R(x) for x in (20, 8, 5, 6, 8, 22)]
r_ch = Rf + tch; r_tox = r_ch + ttox; r_ctl = r_tox + tctl; r_box = r_ctl + tbox
print("[5] radii (nm): channel outer", r_ch, ", r_TOX", r_tox, ", r_CTL", r_ctl, ", r_BOX", r_box,
      "(r_TOX = TOX outer radius, consistent with Eq. 10 charge between r_TOX and r_CTL)")
print("[5a] Eq. 2 flux factor r_TOX/(r_TOX + t_CTL/2) =", r_tox/(r_tox+tctl/2), "=", sp.N(r_tox/(r_tox+tctl/2), 4))
print("[5b] radius ratios: r_TOX/r_ch =", sp.N(r_tox/r_ch, 4), ", r_CTL/r_TOX =", sp.N(r_ctl/r_tox, 4),
      ", r_BOX/r_CTL =", sp.N(r_box/r_ctl, 4))
Vctl_nm3 = sp.pi*(r_ctl**2 - r_tox**2)*Lwl
print("[5c] CTL volume per cell pi(r_CTL^2-r_TOX^2)L_WL =", sp.N(Vctl_nm3, 5), "nm^3 =", sp.N(Vctl_nm3*R('1e-21'), 4), "cm^3")
print("[5d] deep-trap sites per cell (3.5e19 cm^-3 * V) =", sp.N(R('3.5e19')*Vctl_nm3*R('1e-21'), 4),
      "; shallow (0.6e19) =", sp.N(R('0.6e19')*Vctl_nm3*R('1e-21'), 4))

# ---------------------------------------------------------------- [6] Coaxial electrostatics with trapped charge in the CTL
# ENGINEERING_INFERENCE (own derivation): retention, channel surface at r_a and gate at r_g both at 0 V,
# uniform trapped electron density n_t (rho = -q n_t) in r_TOX<r<r_CTL, no other volume charge.
r, a, b, c, g = sp.symbols('r r_a r_TOX r_CTL r_g', positive=True)
e1, e2, e3, rho = sp.symbols('eps_TOX eps_CTL eps_BOX rho', real=True)
D0 = sp.symbols('D0', real=True)  # D at r_a (= -surface charge per area on the channel side electrode... sign by Gauss)
# Gauss: D(r) r = D0 a + rho (r^2 - b^2)/2 inside CTL, + rho (c^2-b^2)/2 beyond.
D_tox = D0*a/r
D_ctl = (D0*a + rho*(r**2-b**2)/2)/r
D_box = (D0*a + rho*(c**2-b**2)/2)/r
V = sp.integrate(D_tox/e1, (r, a, b)) + sp.integrate(D_ctl/e2, (r, b, c)) + sp.integrate(D_box/e3, (r, c, g))
V = sp.expand(V)
D0sol = -V.subs(D0, 0)/sp.diff(V, D0)       # V is linear in D0; avoids log-combining in solve()
Vcheck = V.subs(D0, D0sol)   # verified numerically below after substitution
E_ctl = (D_ctl/e2).subs(D0, D0sol)
print("[6a] E_CTL(r) form: coefficient of r =", sp.expand(E_ctl*r).coeff(r, 2), "; constant/r term present ->",
      "matches source Eq. 6 form F(r) = -C/r - q n_t r/(2 eps_CTL) with rho = -q n_t")
# check divergence: (1/r) d(r E)/dr = rho/eps inside CTL
print("[6b] Gauss check in CTL: (1/r)d(rE)/dr - rho/eps_CTL =", sp.simplify(sp.diff(r*E_ctl, r)/r - rho/e2))
Qin = 2*sp.pi*a*D0sol      # charge per length flux through inner layer (TOX)
Qout = 2*sp.pi*(a*D0sol + rho*(c**2-b**2)/2)  # flux through BOX
print("[6c] flux per length through TOX vs BOX differ by the trapped line charge pi rho (r_CTL^2-r_TOX^2):",
      sp.simplify(Qout - Qin - sp.pi*rho*(c**2-b**2)) == 0)
# numeric coefficients with source radii (nm) and ASSUMED permittivities eps_TOX = eps_BOX = 3.9, eps_CTL = 7.5
subsn = {a: r_ch*R('1e-9'), b: r_tox*R('1e-9'), c: r_ctl*R('1e-9'), g: r_box*R('1e-9'),
         e1: R('3.9')*eps0, e2: R('7.5')*eps0, e3: R('3.9')*eps0}
nt = R('1e25')  # 1e19 cm^-3 in m^-3 -> coefficient per 1e19 cm^-3
subsn[rho] = -q*nt
Etox_in = (D0sol*a/a/e1).subs(subsn)
Etox_out = (D0sol*a/b/e1).subs(subsn)
Ebox_in = (D_box/e3).subs(D0, D0sol).subs(r, c).subs(subsn)
Ebox_out = (D_box/e3).subs(D0, D0sol).subs(r, g).subs(subsn)
print("[6d] per n_t = 1e19 cm^-3 (coefficient, ASSUMED eps), MV/cm: E_TOX at channel side =", sp.N(Etox_in/1e8, 4),
      ", at TOX/CTL =", sp.N(Etox_out/1e8, 4), ", E_BOX at CTL/BOX =", sp.N(Ebox_in/1e8, 4), ", at gate =", sp.N(Ebox_out/1e8, 4))
# E_CTL = (K + rho r^2/2)/(eps r) -> zero at r0 = sqrt(-2K/rho), K = D0 a - rho b^2/2
Kc = (D0sol*a - rho*b**2/2).subs(subsn)
r0 = sp.sqrt(-2*Kc/subsn[rho])
print("[6e] zero-field radius inside CTL (nm):", sp.N(r0*R(10)**9, 4), "(CTL spans", r_tox, "-", r_ctl, "nm)")
print("[6e'] check E_CTL(r0) =", sp.N(E_ctl.subs(subsn).subs(r, r0), 3))
print("[6e''] E inside CTL per 1e19 cm^-3 (MV/cm): at r_TOX+ =", sp.N(E_ctl.subs(subsn).subs(r, b.subs(subsn))/1e8, 4),
      ", at r_CTL- =", sp.N(E_ctl.subs(subsn).subs(r, c.subs(subsn))/1e8, 4),
      "; |E| is linear in n_t (superposition, fixed electrodes at 0 V)")
# share of total induced charge on channel vs gate electrode
Qline = sp.pi*rho*(c**2-b**2)
print("[6c'] gate-to-channel potential with this D0 (must be 0) =", sp.N(Vcheck.subs(subsn), 3), "V")
fin = (-Qin/Qline).subs(subsn)
print("[6f] fraction of image charge on channel side =", sp.N(fin, 4), "; on gate side =", sp.N(1-fin, 4))
# planar comparison: same layer thicknesses, same areal charge at CTL centroid -> sheet-charge planar estimate
# areal density = n_t * t_CTL; planar both-grounded with sheet at CTL centre: E_tox = sigma * d_gate_side/(eps*...)
dt = lambda t, ep: t/ep
s1 = dt(ttox, R('3.9')) + dt(tctl/2, R('7.5')); s2 = dt(tctl/2, R('7.5')) + dt(tbox, R('3.9'))
sig_area = q*nt*tctl*R('1e-9')
Etox_planar = sig_area*s2/(s1+s2)/(R('3.9')*eps0)
print("[6g] planar sheet-at-centroid estimate of E_TOX per 1e19 cm^-3:", sp.N(Etox_planar/1e8, 4),
      "MV/cm ; coax/planar at channel side =", sp.N(sp.Abs(Etox_in)/Etox_planar, 4), ", at TOX/CTL =", sp.N(sp.Abs(Etox_out)/Etox_planar, 4))

# ---------------------------------------------------------------- [7] Dimensional checks (sympy.physics.units)
C_F = 1*u.farad; dV1 = 1*u.volt; vol = 1*u.centimeter**3
n_eq7 = C_F*dV1/(u.elementary_charge*vol)
print("[7a] Eq. 7 with C_NG in F, V_CTL in cm^3 ->", u.convert_to(n_eq7, 1/u.centimeter**3).simplify().args[-1] if hasattr(u.convert_to(n_eq7,1/u.centimeter**3),'args') else n_eq7)
Cs = 1*u.farad/u.centimeter**2
dV14 = u.elementary_charge*(1/u.centimeter**3)*vol/Cs
print("[7b] Eq. 14 with Table 4 units (C_CTL in F/cm^2, VOL in cm^3) -> dimension of dVth:",
      u.convert_to(dV14, u.volt*u.centimeter), "(= V*cm^2, not V: Table 4 unit of C_CTL (F/cm^2) inconsistent with Eq. 14 unless C_CTL is in F)")
m = 1*u.kilogram; Et = 1*u.joule; Fd = 1*u.volt/u.meter
expo = sp.sqrt(m)*Et**R(3, 2)/(u.elementary_charge*u.hbar*Fd)
expo_si = u.convert_to(expo, [u.kilogram, u.meter, u.second, u.ampere])
print("[7c] Eq. 13 exponent 4 sqrt(2m) E_T^1.5/(3 q hbar F): unit-free after SI reduction ->",
      not expo_si.has(u.Quantity), "(dimensionless, as required for an exponent)")
pf = sp.sqrt(u.elementary_charge**3*(u.volt/u.meter)/(u.farad/u.meter))
print("[7d] Eq. 4 PF term sqrt(q^3 F/(pi eps)) in joule ->", u.convert_to(pf, u.joule).has(u.joule))

# ---------------------------------------------------------------- [8] Electrons per cell behind dVth (inference) + GUM/MC uncertainty
# ENGINEERING_INFERENCE: C_NG approximated by ideal coaxial BOX capacitance 2 pi eps0 eps_BOX L / ln(r_BOX/r_CTL)
# (no fringing, no WL-WL field, sheet at r_CTL). eps_BOX = 3.9 +/- 0.2 rectangular (ASSUMPTION).
# dVth = 0.27 V and 0.18 V (Table 3) taken as exact-to-printed-digit, +/- 0.005 V rectangular (rounding).
epsB, dVs = sp.symbols('epsB dV', positive=True)
Cng = 2*sp.pi*eps0*epsB*Lwl*R('1e-9')/sp.log(r_box/r_ctl)
Ne = Cng*dVs/q
for dv in (R('0.27'), R('0.18')):
    x0 = {epsB: R('3.9'), dVs: dv}
    uep, udv = R('0.2')/sp.sqrt(3), R('0.005')/sp.sqrt(3)
    c1 = sp.diff(Ne, epsB).subs(x0); c2 = sp.diff(Ne, dVs).subs(x0)
    uc = sp.sqrt((c1*uep)**2 + (c2*udv)**2)
    print(f"[8] dVth = {dv} V: C_NG = {sp.N(Cng.subs(x0), 4)} F, N_e = {sp.N(Ne.subs(x0), 4)},"
          f" u_c = {sp.N(uc, 3)} (k=1, GUM, model-form error NOT included),"
          f" Poisson sqrt(N)/N = {sp.N(1/sp.sqrt(Ne.subs(x0)), 3)}")
# Monte Carlo check (pure python, seeded) of the dVth = 0.27 V case
random.seed(20261120)
f = sp.lambdify((epsB, dVs), Ne, 'math')
smp = sorted(f(random.uniform(3.7, 4.1), random.uniform(0.265, 0.275)) for _ in range(200000))
mean = sum(smp)/len(smp); sd = (sum((s-mean)**2 for s in smp)/(len(smp)-1))**0.5
print(f"[8b] MC (2e5, seed 20261120): mean {mean:.3f}, sd {sd:.3f}, 95% equal-tail [{smp[5000]:.2f}, {smp[195000]:.2f}]")
print("[8c] difference 0.27 V -> 0.18 V in electrons:", sp.N((Ne.subs({epsB: R('3.9'), dVs: R('0.27')}) - Ne.subs({epsB: R('3.9'), dVs: R('0.18')})), 4))
n_t_027 = Ne.subs({epsB: R('3.9'), dVs: R('0.27')})/(Vctl_nm3*R('1e-21'))
print("[8d] implied mean Delta n_t for 0.27 V (Eq. 7 with this C_NG) =", sp.N(n_t_027, 4), "cm^-3 ; vs N_T total 4.1e19:",
      sp.N(n_t_027/R('4.1e19')*100, 3), "%")

# ---------------------------------------------------------------- [9] ISPP time bookkeeping (Sec 2.4)
# Source: tPGM = tVerify = 10 us; 1st program +600 mV steps from 10 V; 2nd program +200 mV steps.
k = sp.symbols('k', positive=True, integer=True)
print("[9] one ISPP step = tPGM + tVerify =", R(20), "us ; a k-step program lasts 20k us; 1 ms interval = 50 steps of another cell")
print("[9b] steps per 1 V of Vpgm: 1st program", sp.N(1/R('0.6'), 3), ", 2nd program", 1/R('0.2'))

# ================================================================ FIX ROUND (2026-12-03, response to independent review)
# ---------------------------------------------------------------- [10] Source Eq. 6 constant C (read from the rendered PDF, p.4)
# C = q n eps_TOX/(2 eps_CTL^2 alpha) * [ r_TOX^2 ln(r_CTL/r_TOX) - 1/2 (r_CTL^2 - r_TOX^2) (1 + 2 eps_CTL/eps_BOX ln(r_BOX/r_CTL)) ]
#     - q n r_TOX^2/(2 eps_CTL)
# alpha = eps_TOX/eps_BOX ln(r_BOX/r_CTL) + ln(r_TOX/r_f) + eps_TOX/eps_CTL ln(r_CTL/r_TOX)
# F_n(r) = -C/r - q n r/(2 eps_CTL)
nn, rf_s = sp.symbols('n r_f', positive=True)
alpha = e1/e3*sp.log(g/c) + sp.log(b/rf_s) + e1/e2*sp.log(c/b)
C_src = q*nn*e1/(2*e2**2*alpha)*(b**2*sp.log(c/b) - R(1, 2)*(c**2-b**2)*(1 + 2*e2/e3*sp.log(g/c))) - q*nn*b**2/(2*e2)
F_src = -C_src/r - q*nn*r/(2*e2)
# own solution with inner electrode at r_f and eps_TOX over r_f..r_TOX (gate at r_g = r_BOX), rho = -q n
own_B = E_ctl.subs(a, rf_s).subs(rho, -q*nn)
import random as _rnd
_rnd.seed(1)
mx = 0
for _ in range(20):
    vals = {rf_s: _rnd.uniform(10, 25), e1: _rnd.uniform(3, 5), e2: _rnd.uniform(6, 9), e3: _rnd.uniform(3, 10), nn: 1}
    vals[b] = vals[rf_s] + _rnd.uniform(5, 15); vals[c] = vals[b] + _rnd.uniform(3, 10); vals[g] = vals[c] + _rnd.uniform(3, 10)
    rr = _rnd.uniform(float(vals[b]), float(vals[c]))
    x1 = sp.N(F_src.subs(vals).subs(r, rr), 30); x2 = sp.N(own_B.subs(vals).subs(r, rr), 30)
    mx = max(mx, abs((x1-x2)/x2))
print("[10] source Eq. 6 (as rendered) vs own Poisson solution with inner electrode at r_f and eps_TOX on r_f..r_TOX:"
      " max relative difference over 20 random parameter sets =", sp.N(mx, 3))

# ---------------------------------------------------------------- [11] Electrode-radius cases (ENGINEERING_INFERENCE; eps ASSUMED)
# General layered coax, both electrodes at 0 V, uniform rho only in the CTL. Layers: list of (r_in, r_out, eps_r, has_charge)
def coax(layers, rho_v):
    D0v = sp.symbols('D0v')
    rin0 = layers[0][0]
    Vtot = 0; enc = 0
    prof = []
    for (ri, ro, er, chg) in layers:
        rr_ = sp.symbols('rr', positive=True)
        if chg:
            Dexpr = (D0v*rin0 + enc + rho_v*(rr_**2 - ri**2)/2)/rr_
        else:
            Dexpr = (D0v*rin0 + enc)/rr_
        Vtot += sp.integrate(Dexpr/(er*eps0), (rr_, ri, ro))
        prof.append((ri, ro, er, Dexpr, rr_))
        if chg:
            enc += rho_v*(ro**2 - ri**2)/2
    Vtot = sp.expand(Vtot)
    d0 = -Vtot.subs(D0v, 0)/sp.diff(Vtot, D0v)
    return d0, prof, D0v
nm = R('1e-9'); rho_v = -q*R('1e25')
cases = {
 'A: inner electrode at channel/TOX surface r=28 nm (channel excluded)':
   [(28*nm, 33*nm, R('3.9'), False), (33*nm, 39*nm, R('7.5'), True), (39*nm, 47*nm, R('3.9'), False)],
 'B: inner electrode at r_f=20 nm, eps_TOX on 20-33 nm (source Eq. 6 boundary)':
   [(20*nm, 33*nm, R('3.9'), False), (33*nm, 39*nm, R('7.5'), True), (39*nm, 47*nm, R('3.9'), False)],
 'C: inner electrode at r_f=20 nm, depleted channel eps_Si=11.7 on 20-28 nm (sensitivity only)':
   [(20*nm, 28*nm, R('11.7'), False), (28*nm, 33*nm, R('3.9'), False), (33*nm, 39*nm, R('7.5'), True), (39*nm, 47*nm, R('3.9'), False)],
}
for name, L in cases.items():
    d0, prof, D0v = coax(L, rho_v)
    def E_at(rv):
        for (ri, ro, er, Dexpr, rr_) in prof:
            if ri <= rv <= ro:
                return sp.N(Dexpr.subs(D0v, d0).subs(rr_, rv)/(er*eps0)/1e8, 5)
    # CTL layer
    ri, ro, er, Dexpr, rr_ = [p for p in prof if p[0] == 33*nm][0]
    K = (Dexpr*rr_).subs(D0v, d0) - rho_v*rr_**2/2
    r0v = sp.sqrt(-2*sp.expand(K)/rho_v)
    img_in = sp.N(-2*sp.pi*L[0][0]*d0/(sp.pi*rho_v*((39*nm)**2-(33*nm)**2)), 4)
    print(f"[11] {name}\n     per 1e19 cm^-3 (MV/cm): E(28 nm)={E_at(28*nm)}, E(33- TOX side)={sp.N(E_at(33*nm),5)},"
          f" E_CTL(33+)={sp.N((Dexpr.subs(D0v,d0).subs(rr_,33*nm))/(er*eps0)/1e8,5)}, E_CTL(39-)={sp.N((Dexpr.subs(D0v,d0).subs(rr_,39*nm))/(er*eps0)/1e8,5)},"
          f" E_BOX(39+)={E_at(R('39.0000001')*nm)}, E(47)={E_at(47*nm)}; zero-field radius {sp.N(r0v/nm,5)} nm; inner-electrode image share {img_in}")
    if name.startswith('A'):
        assert abs(sp.N(r0v/nm, 6) - sp.N(r0*R(10)**9, 6)) < 1e-6   # consistent with [6]
# planar comparison for case B (13 nm of eps_TOX on the inner side)
s1B = dt(13, R('3.9')) + dt(tctl/2, R('7.5'))
EB_pl = sig_area*s2/(s1B+s2)/(R('3.9')*eps0)
print("[11b] planar sheet-at-centroid E in the 13 nm inner oxide-equivalent layer (case B geometry) per 1e19 cm^-3:", sp.N(EB_pl/1e8, 4), "MV/cm")

# ---------------------------------------------------------------- [12] Eq. 8 as printed
nini, n0s, ens, ts = sp.symbols('n_init n0 e_n t', positive=True)
eq8 = nini - n0s*sp.exp(-ens*ts)            # one level; printed form n_STL = n_STL,initial - sum n_t(0) exp(-e_n t)
print("[12] Eq. 8 as printed at t=0 with n_init = n0:", eq8.subs({ts: 0, nini: n0s}),
      "(should be n0); t->oo:", sp.limit(eq8.subs(nini, n0s), ts, sp.oo), "(should be 0)")
alt1 = nini - n0s*(1 - sp.exp(-ens*ts)); alt2 = n0s*sp.exp(-ens*ts)
print("[12b] candidate corrected forms agree with Eq. 5 solution:", sp.simplify(alt1.subs(nini, n0s) - alt2) == 0,
      "; d/dt alt2 + e_n alt2 =", sp.simplify(sp.diff(alt2, ts) + ens*alt2))

# ---------------------------------------------------------------- [13] Approximate readings of rendered figures (by eye, NOT source numbers)
# Fig. 9: 600 dpi render, pixel measurement (2026-12-07). y axis calibrated on major ticks (0 at row 1329.5, 3.0e19 at row 165.0).
# Marker position = pixel centroid of the colour component (triangle bbox centre is ~0.07-0.09e18 higher; see [13f]).
# Points: last marker of 1st program (x=1053), 2nd marker after the interval (x=1514; the 1st is merged with the arrow head),
# last marker (x=2000); one-shot dashed lines sampled at x=1990.
STL_rep_end1, STL_rep_after, STL_rep_fin, STL_one_fin = R('4.576e18'), R('3.087e18'), R('3.716e18'), R('4.624e18')
DTL_rep_end1, DTL_rep_fin, DTL_one_fin = R('2.193e19'), R('2.393e19'), R('2.221e19')
Rrep = DTL_rep_fin/(DTL_rep_fin+STL_rep_fin); Rone = DTL_one_fin/(DTL_one_fin+STL_one_fin)
Rrefill = DTL_rep_fin/(DTL_rep_fin+STL_rep_end1)
print("[13a] Fig.9 approx: STL interval loss", sp.N((STL_rep_after/STL_rep_end1-1)*100, 3), "%; STL recovery in 2nd program",
      sp.N(STL_rep_fin-STL_rep_after, 3), "cm^-3 vs DTL gain", sp.N(DTL_rep_fin-DTL_rep_end1, 3), "cm^-3")
print("[13b] Fig.9 approx R_Deep: reprogram", sp.N(Rrep, 3), "; one-shot", sp.N(Rone, 3),
      "; hypothetical 'STL refilled to pre-interval level' with same DTL", sp.N(Rrefill, 3))
# sensitivity of the one-shot reading to +/-0.2e18 in STL
print("[13c] one-shot R_Deep for STL 4.4e18..4.8e18 (+/-0.2e18 around the reading):",
      [sp.N(DTL_one_fin/(DTL_one_fin+R(x)), 3) for x in ('4.424e18', '4.624e18', '4.824e18')],
      "(Fig.10 short-interval plateau reads ~0.822; difference within reading uncertainty is not established)")
# [13f] marker-position convention: triangle bbox centre instead of centroid
Rrep_b = DTL_rep_fin/(DTL_rep_fin+R('3.787e18')); Rref_b = DTL_rep_fin/(DTL_rep_fin+R('4.663e18'))
print("[13f] with bbox-centre STL readings (4.663 / 3.143 / 3.787e18): R_Deep reprogram", sp.N(Rrep_b, 3), "; refilled", sp.N(Rref_b, 3),
      "; interval loss", sp.N((R('3.143')/R('4.663')-1)*100, 3), "%")
# [14] Fig. 7: 600 dpi pixel measurement; x calibrated on decade ticks (10^-4 at col 659.2, 177 px/decade), y on ticks (0 at 946, 25 at 152).
# Hollow-square centres by perimeter template (half side 20 px); model = black curve in the same column.
f7 = [(-3.01, '2.52', '2.30'), (-2.70, '3.02', '2.76'), (-2.01, '4.97', '3.98'), (-1.69, '5.92', '4.68'), (-1.31, '7.05', '5.65'),
      (-1.00, '7.93', '6.55'), (-0.70, '9.45', '7.54'), (-0.30, '10.96', '9.07'), (-0.01, '12.03', '10.36'), (0.31, '13.73', '11.95'),
      (0.69, '15.87', '14.14'), (1.00, '17.82', '16.14')]
rat = [(t, R(m)/R(mo)) for t, m, mo in f7]
print("[14] Fig.7 measurement/model by decade position:", [(t, float(sp.N(x, 3))) for t, x in rat])
print("[14b] max ratio", float(sp.N(max(x for _, x in rat), 3)), "at 10^", max(rat, key=lambda p: p[1])[0],
      "s ; first-marker time: frame left edge col 533.5 ->", sp.N(10**(-4+(R('533.5')-R('659.2'))/177), 3),
      "s; first squares sit at about 10^-4.6..-4.4 s (fragments near the axis, approximate)")
# Fig. 10 approx: plateau ~0.822 (t < ~3e-4 s), mid-rise ~0.85 near 3e-2..1e-1 s, saturation ~0.875 (t >~ 3 s)
# Fig. 12 approx: n = 2, 3, 4 -> 0.823, 0.826, 0.833
f12 = [R('0.823'), R('0.826'), R('0.833')]; lo, hi = R('0.822'), R('0.875')
print("[13d] Fig.12 approx gain n=2->4:", sp.N(f12[2]-f12[0], 3), "= ", sp.N((f12[2]-f12[0])/(hi-lo)*100, 3),
      "% of the Fig.10 span (0.822 -> 0.875)")
# 2-cell interval ~ program time of the other cell: Fig. 9 shows ~21 2nd-program steps; 20 us per step (tPGM + tVerify)
print("[13e] 2-cell interval estimate if interval = ~21 steps x 20 us:", sp.N(21*20*R('1e-6')*1000, 3),
      "ms (INFERENCE; the source states only that one cell's PGM time becomes the other's interval)")
# [11c] case C: field on the TOX side of r = 28 nm (D continuous across the Si/TOX interface)
d0C, profC, D0vC = coax(cases[[k for k in cases if k.startswith('C')][0]], rho_v)
riC, roC, erC, DexC, rrC = profC[1]
print("[11c] case C: E_TOX(28+) =", sp.N(DexC.subs(D0vC, d0C).subs(rrC, 28*nm)/(erC*eps0)/1e8, 5), "MV/cm per 1e19 cm^-3")
# [11d] case B coax/planar ratios in the inner oxide-equivalent layer (E values from [11], planar from [11b])
EB28, EB33 = R('1.0522'), R('0.89279')
print("[11d] case B coax/planar: at 28 nm", sp.N(EB28/(EB_pl/1e8), 4), ", at 33 nm", sp.N(EB33/(EB_pl/1e8), 4))
# [11e] case B: field at the inner electrode (r_f = 20 nm) and ratio to the planar estimate (review round 2, N-B1)
d0B, profB, D0vB = coax(cases[[k for k in cases if k.startswith('B')][0]], rho_v)
riB, roB, erB, DexB, rrB = profB[0]
E20 = DexB.subs(D0vB, d0B).subs(rrB, 20*nm)/(erB*eps0)/1e8
print("[11e] case B: E(20 nm) =", sp.N(E20, 5), "MV/cm per 1e19 cm^-3 ; coax/planar =", sp.N(E20/(EB_pl/1e8), 4),
      "; E(28)/E(20) = 20/28 =", sp.N(R(20, 28), 4), "(1/r in a charge-free layer)")
