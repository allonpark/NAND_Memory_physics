# Item 4 (W44) consistency checks and labelled derivations.
# Inputs = values printed in the source text only (Garcia & Wirth, J. Electron. Test., DOI 10.1007/s10836-026-06265-y).
# Run: ..\venv_sympy\Scripts\python.exe -I i4_checks.py > i4_checks_out.txt
# Labels: [SR-CHECK] = arithmetic check of source-reported numbers; [EI] = ENGINEERING_INFERENCE (our derivation).
import sys
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp
from sympy.physics import units as u

R = sp.Rational

def D(x):
    """Reduce a ratio of unit quantities to a pure number (fails loudly if not dimensionless)."""
    v = sp.simplify(u.convert_to(x, u.second))
    if v.has(u.second) or v.has(u.hertz):
        raise ValueError(f'not dimensionless: {v}')
    return v

print("sympy", sp.__version__)

# ---------------------------------------------------------------- [1] Eq. 1 timing chain
f_osc = 10 * 10**9 * u.hertz          # VCO design frequency / PLL reference (source, Sec 3.1.1)
s = 5                                   # number of RO stages (source, Fig. 3)
T = 1 / f_osc
tdelay = T / (2 * s)                    # Eq. 1: T = 2 s tdelay
print("[1] SR-CHECK T =", u.convert_to(T, u.picosecond), "; tdelay = T/(2s) =",
      u.convert_to(tdelay, u.picosecond), "(source text: 'approximately 0.1 ns' period, '10 ps' propagation delay)")

# ---------------------------------------------------------------- [2] loop bandwidth vs cycles
for bw_ghz in (1, R(1, 10)):
    BW = bw_ghz * 10**9 * u.hertz
    t_resp = 1 / BW
    n_cyc = D(t_resp / T)
    print(f"[2] SR-CHECK BW = {bw_ghz} GHz: 1/BW =", u.convert_to(t_resp, u.nanosecond),
          "; cycles to reach 1/BW =", n_cyc, "(source: ~10 cycles for 1 GHz, ~100 cycles for 0.1 GHz)")
print("[2] SR-CHECK BW = f_ref/10 with f_ref = 10 GHz ->", u.convert_to(f_osc / 10, u.hertz))

# ---------------------------------------------------------------- [3] trap time-constant range vs timing scales
tau_lo = 100 * u.picosecond
tau_hi = 1 * u.microsecond         # text reads '1 [mu]s' after decoding the PDF math-italic mu (see notes)
print("[3] SR-CHECK tau range decades =", sp.log(D(tau_hi / tau_lo), 10))
print("[3] EI tau_lo / tdelay =", D(tau_lo / tdelay), "; tau_lo / T =", D(tau_lo / T),
      "-> the simulated tau range starts one decade ABOVE the inverter delay and at one oscillation period")
print("[3] EI largest window in Figs. 5, 9-11 (N = 1e4 cycles) -> N*T =", u.convert_to(10**4 * T, u.microsecond),
      "= tau_hi of the BASELINE log-uniform distribution (Fig. 5 setup).",
      "Fig. 8 tau axis (rendered p.11) ends at 1e-7 s, so Fig. 8 does not reach tau_hi")
print("[3] EI if tau_hi were 1 s (as in the manifest), N*T = 1 s would need", D(1 * u.second / T),
      "cycles per run (not plausible for transient SPICE) -> supports reading '1 us'")

# ---------------------------------------------------------------- [4] Eq. 5-13 structure
N, ss, alpha, k, tmin, tmax = sp.symbols('N s alpha k t_min t_max', positive=True)
td, BWs = sp.symbols('t_d BW', positive=True)
Tsym = 2 * ss * td
eq5 = ss * k**2 * sp.log(tmax / tmin)
abs_free = N**alpha * sp.log(N * 2 * ss) / ss        # Eq. 7 (proportionality)
per_free = sp.log(N * 2 * ss) / ss                   # Eq. 9
c2c = sp.log(4 * ss) / ss                            # Eq. 11
print("[4a] SR-CHECK Eq.5 with tmin=td, tmax=N*T, normalised by T^2 (k->1, prefactor dropped):",
      sp.simplify(eq5.subs({tmin: td, tmax: N * Tsym}) / ss), "-> matches log(2Ns)")
print("[4b] SR-CHECK Eq.9 at N=2 minus Eq.11 =", sp.simplify(per_free.subs(N, 2) - c2c),
      "(cycle-to-cycle = period jitter at N=2, as the source states)")
# Eq. 12/13 argument. Page render (p.14, PyMuPDF 1.26.5, 150 dpi) shows Eqs. (12)(13) as STACKED fractions
# 1/(BW_PLL * t_delay): dimensionally correct. The inline sentence 'tmax/tmin is equal to 1/BWPLL . tdelay'
# is written linearly and is read as the same fraction.
BWq = 1 * 10**9 * u.hertz
argB = D(1 / (BWq * tdelay))
print("[4c] SR-CHECK Eqs.(12)(13) argument 1/(BW*tdelay) is dimensionless; value at 1 GHz:", argB,
      "(stacked fraction on the rendered p.14; dimensionally consistent)")
for bw_ghz in (1, R(1, 10)):
    BW = bw_ghz * 10**9 * u.hertz
    print(f"[4c] EI 1/(BW*tdelay) at BW={bw_ghz} GHz =", D(1 / (BW * tdelay)))
r_log = sp.log(1000) / sp.log(100)
print("[4d] EI Eq.12/13 plateau ratio (0.1 GHz vs 1 GHz) with ONE shared constant = ln(1000)/ln(100) =", r_log,
      "=", sp.N(r_log, 4))
# continuity of free-running Eq.7/9 and plateau Eq.12/13 at N* T = 1/BW
Nstar = sp.symbols('N_star', positive=True)          # N* = 1/(BW T)
plateau = sp.log(2 * ss * Nstar)                     # 1/(BW td) = 2 s N*
c_abs = sp.simplify(abs_free.subs(N, Nstar) / plateau)
c_per = sp.simplify(per_free.subs(N, Nstar) / plateau)
print("[4e] EI constant ratio needed for continuity at N=N*: absolute", c_abs, "; period", c_per)
vals = {ss: 5, alpha: 2}
for ns in (10, 100):
    print(f"[4e] EI N*={ns}: absolute ratio =", c_abs.subs(vals).subs(Nstar, ns), "; period ratio =",
          c_per.subs(vals).subs(Nstar, ns))
ratio_cont = (abs_free.subs(vals).subs(N, 100)) / (abs_free.subs(vals).subs(N, 10))
print("[4f] EI if the absolute plateau equals Eq.7 evaluated at N* (continuity), 0.1 GHz/1 GHz plateau ratio =",
      sp.nsimplify(ratio_cont), "=", sp.N(ratio_cont, 5), "(alpha = 2) vs", sp.N(r_log, 3), "from Eq.12 alone")
ratio_cont_per = (per_free.subs(vals).subs(N, 100)) / (per_free.subs(vals).subs(N, 10))
print("[4f] EI same for period jitter (Eq.9 at N*):", sp.N(ratio_cont_per, 4), "= Eq.13 ratio -> period FORMULAS agree with each other")

# [4g] Fig. 9 visual readings from the page render (p.12). APPROXIMATE, read by eye on log/linear axes;
# not digitised data. Ranges cover reading uncertainty and the drift of the 0.1 GHz absolute curve.
abs_1G = (R('1.8e-4'), R('2.2e-4'))     # 1 GHz absolute plateau, N ~ 25..1e4
abs_01G = (R('6.5e-3'), R('1.0e-2'))    # 0.1 GHz absolute: ~6.5e-3 at N ~ 400-1600, rising to ~1e-2 at N ~ 6e3-1e4
per_1G = R('1.365e-5'); per_01G = R('1.665e-5')   # period plateaus (linear axis, x1e-5)
lo = abs_01G[0] / abs_1G[1]; hi = abs_01G[1] / abs_1G[0]
print("[4g] FIG-READ absolute plateau ratio 0.1 GHz / 1 GHz ~", sp.N(lo, 3), "to", sp.N(hi, 3),
      "-> neither 1.5 (fixed-constant Eq.12) nor 150 (continuity with Eq.7)")
print("[4g] FIG-READ period plateau ratio ~", sp.N(per_01G / per_1G, 4), "-> not the 1.5 of Eq.13 with one shared constant")
print("[4g] FIG-READ Fig.5 PLL (baseline, text says BW = 1 GHz): absolute flattens only near N ~ 100-200 at ~6-7e-3,",
      "like the 0.1 GHz curve of Fig.9; period plateau ~1.37e-5 near N ~ 25-50, like the 1 GHz curve.")
print("[4g] FIG-READ Fig.5 c2c: rises up to N ~ 100 (VCO ~3.5e-6 -> 4.9e-6, PLL ~5.3e-6 -> 7.6e-6), then flat;",
      "text says c2c is independent of N")
print("[4g] FIG-READ Fig.11 (PLL fits): 1/BW marker at N ~ 1e2 and plateaus ~6.5e-3 (abs), ~1.66e-5 (period),",
      "matching the 0.1 GHz curves of Fig.9, not 1 GHz. Cause of the Fig.5/9/11 mismatch: UNKNOWN")

# ---------------------------------------------------------------- [5] tmin rule stated in Sec 5.1
# Source rule: tmin = inverter delay, or the fastest trap's tau if that is slower than the delay.
tmin_rule = sp.Max(tdelay, tau_lo, evaluate=False)
print("[5] EI rule-consistent tmin for the log-uniform setup =", u.convert_to(tau_lo, u.picosecond),
      "(tau_lo > tdelay) whereas Eqs. 7/9/11 use tmin = tdelay =", u.convert_to(tdelay, u.picosecond))
print("[5] EI period: tmax/tmin with tmin=tau_lo is N*T/tau_lo =", D(N * T / tau_lo),
      "-> log(N) (cf. Sec 4.2.2 'proportional to log N'); with tmin=tdelay it is 2sN = 10N")
print("[5] EI cycle-to-cycle: tmax/tmin = 4 s tdelay/tau_lo =", D(4 * s * tdelay / tau_lo),
      " vs 4s =", 4 * s)

# ---------------------------------------------------------------- [6] why a log(tmax/tmin): log-uniform tau density (EI)
tau, a, b, x1, x2 = sp.symbols('tau a b x1 x2', positive=True)
pdf = 1 / (tau * sp.log(b / a))                       # log-uniform density on [a, b]
print("[6] EI normalisation of log-uniform pdf =", sp.simplify(sp.integrate(pdf, (tau, a, b))))
frac = sp.simplify(sp.integrate(pdf, (tau, x1, x2)))
print("[6] EI fraction of traps with tau in [x1, x2] (a<=x1<x2<=b) =", frac,
      "-> proportional to log(x2/x1): one route to the log in Eq.5 (source cites a reference for Eq.5; not derived in text)")
fr = frac.subs({a: 1e-10, b: 1e-6})
print("[6] EI with a=100 ps, b=1 us: window [tau_lo, 1/BW=1 ns] holds", sp.N(fr.subs({x1: 1e-10, x2: 1e-9}), 3),
      "of traps; [1 ns, 1 us] holds", sp.N(fr.subs({x1: 1e-9, x2: 1e-6}), 3),
      "; [tau_lo, 2T] (cycle-to-cycle) holds", sp.N(fr.subs({x1: 1e-10, x2: 2e-10}), 3))

# ---------------------------------------------------------------- [7] characteristic time constant definition (EI)
tc, te = sp.symbols('tau_c tau_e', positive=True)
H = 2 / (1 / tc + 1 / te)                             # harmonic mean
tau_corner = 1 / (1 / tc + 1 / te)                    # Lorentzian corner time constant
print("[7] EI harmonic mean / corner time constant =", sp.simplify(H / tau_corner),
      "(source defines tau as the harmonic mean; the usual Lorentzian corner is half of it)")

# ---------------------------------------------------------------- [8] coaxial background (not from the source)
Qp, eps, r_in, r_out, t, r_t, r_g = sp.symbols("Q' epsilon r_in r_out t r_t r_g", positive=True)
r = sp.symbols('r', positive=True)
E = Qp / (2 * sp.pi * eps * r)
dV = sp.integrate(E, (r, r_in, r_out))
print("[8a] coaxial: integral of E_i(r) from r_in to r_out =", sp.simplify(dV), "(= Q'/(2 pi eps) ln(r_out/r_in))")
fac = sp.simplify(dV.subs(r_out, r_in + t) / (Qp * t / (2 * sp.pi * r_in * eps)))
print("[8b] coaxial / planar (same Q' per unit length, planar sheet density Q'/(2 pi r_in)) =", fac)
print("[8b] limit r_in -> oo:", sp.limit(fac, r_in, sp.oo))
for q in (R(1, 10), R(1, 2), 1):
    print(f"[8b] t/r_in = {q}: factor =", sp.N(fac.subs(t, q * r_in), 4))
# Signed derivation. Q' is SIGNED (electrons: Q' < 0). Flat band: zero field at the channel surface
# (r < r_t), channel potential V_ch = 0 reference. Gauss: E(r) = Q'/(2 pi eps r) for r_t < r < r_g (image -Q' on gate).
Qs = sp.symbols("Q_s", real=True)            # signed line charge
Es = Qs / (2 * sp.pi * eps * r)
V_t = 0                                       # no field for r < r_t -> V(r_t) = V_ch = 0
V_g = V_t - sp.integrate(Es, (r, r_t, r_g))   # V(r_g) = V(r_t) - int E dr
dVfb = sp.simplify(V_g)
print("[8c] flat-band gate shift for a signed charge sheet Q' at r_t, gate at r_g > r_t (one dielectric):", dVfb)
print("[8c] electrons (Q' = -|Q'|):", sp.simplify(dVfb.subs(Qs, -Qp)), "> 0 (V_FB rises)")
print("[8c] d|dVfb|/d r_t =", sp.simplify(sp.diff(dVfb.subs(Qs, -Qp), r_t)),
      "< 0: same |Q'| nearer the channel (smaller r_t) gives a larger |shift|")
print("[8c] planar limit check: r_g = r_t + x, r_t -> oo, per-area sigma = Q'/(2 pi r_t):",
      sp.limit(dVfb.subs(r_g, r_t + sp.Symbol('x', positive=True)) * 2 * sp.pi * r_t / Qs, r_t, sp.oo),
      "* sigma  (= -sigma*x/eps; sigma = Q'/(2 pi r_t) sheet density, x = r_g - r_t sheet-to-gate distance)")
print("[8c] conditions: no other volume charge between r_t and r_g; uniform sheet, not a single point trap")
print("done")
