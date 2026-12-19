# Item 2 (W45) consistency checks and labelled derivations.
# Source: Delhomme, Cottom, Olsson, arXiv 2611.04652v1 (preprint, 3 Nov 2026), main text + Supplementary Information.
# Inputs = numbers printed in the source only, plus standard constants (Avogadro, IUPAC abridged atomic weights).
# Run: ..\..\venv_sympy\Scripts\python.exe -I i2_checks.py > i2_checks_out.txt
# Labels: [SR-CHECK] arithmetic/consistency check of source-reported numbers;
#         [EI] ENGINEERING_INFERENCE (this report's derivation, not a source statement);
#         [FIG] approximate by-eye reading of a rendered figure (not digitized data);
#         [BG] background formula, not from the source.
import sys
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp
from sympy.physics import units as u

R = sp.Rational
print("sympy", sp.__version__)

# ------------------------------------------------------------------ [C1] cell composition and candidate sites
n_Si, n_O = 64, 128
print("[C1] SR-CHECK atoms =", n_Si + n_O, "(source 192); SiO2 units =", n_O // 2, "(source 64)")
print("[C1] SR-CHECK O-Si-O angles per SiO4 = C(4,2) =", sp.binomial(4, 2),
      "; sites per cell =", n_Si * sp.binomial(4, 2), "(source 384)")

# ------------------------------------------------------------------ [C2] cell volume from reported density
M_Si = R(28085, 1000)   # g/mol, IUPAC abridged (background constant)
M_O = R(15999, 1000)
M_SiO2 = M_Si + 2 * M_O
NA = u.avogadro_number
mass_cell = 64 * M_SiO2 * u.gram / NA      # 64 SiO2 per cell
def vol(rho):
    V = mass_cell / (rho * u.gram / u.centimeter**3)
    return u.convert_to(V, u.centimeter**3)
V_avg = vol(R(226, 100))
V_lo = vol(R(248, 100))
V_hi = vol(R(210, 100))
A3 = lambda V: sp.N(u.convert_to(V, u.angstrom**3) / u.angstrom**3, 5)
print("[C2] EI M(SiO2) =", sp.N(M_SiO2, 6), "g/mol; cell volume at 2.26 g/cm3 =", A3(V_avg), "A^3",
      "; range (2.48..2.10 g/cm3) =", A3(V_lo), "..", A3(V_hi), "A^3")
print("[C2] EI cube edge at 2.26 g/cm3 =", sp.N((u.convert_to(V_avg, u.angstrom**3) / u.angstrom**3) ** R(1, 3), 4), "A",
      "(Fig. S1 reports ~3371 A^3 average for 192-atom cells in the 5000 K melt, not the final glass)")
n_Si_density = sp.N(u.convert_to(64 / V_avg, u.centimeter**-3) * u.centimeter**3, 5)
print("[C2] EI Si number density at 2.26 g/cm3 =", n_Si_density, "cm^-3")

# ------------------------------------------------------------------ [C3] O-Si-O > 132 deg concentration vs per-cell counts
c132 = R(91, 10) * 10**18      # cm^-3, source Sec. IV A (this work)
c_ES = R(44, 10) * 10**19      # cm^-3, source Sec. IV A (El-Sayed et al., as cited)
Vcm3 = lambda V: u.convert_to(V, u.centimeter**3) / u.centimeter**3
per_cell = c132 * Vcm3(V_avg)
print("[C3] EI angles >132 deg per 192-atom cell =", sp.N(per_cell, 4),
      "(bounds over density range:", sp.N(c132 * Vcm3(V_lo), 4), "..", sp.N(c132 * Vcm3(V_hi), 4), ")")
print("[C3] EI expected count in 200 cells =", sp.N(200 * per_cell, 3), "; in 1865 cells =", sp.N(1865 * per_cell, 3),
      "-> compare source: only 5 of 174 Ed precursors satisfy >=132 deg (assumes the concentration refers to the",
      "same ensemble and density; the source does not state which ensemble -> UNKNOWN; the 200-model subset was",
      "also manually enriched with the 5 models having the largest O-Si-O angle (SI S1 C), so the match may be by construction)")
print("[C3] SR-CHECK ratio El-Sayed / this work =", sp.N(c_ES / c132, 3), "(source calls the two 'similar')")
print("[C3] SR-CHECK Intro value 'of order 4 x 10^19' vs Sec. IV A 4.4 x 10^19: consistent to stated precision")

# ------------------------------------------------------------------ [C4] Table II and Table S4 bookkeeping
one_e = {"Ed": 174, "F": 9, "F-F": 1, "Si3": 1, "NT": 15}
two_e = {"bi-Si3": 136, "bi-Si3-Ed/F": 13, "bi-Ed": 6, "bi-EdEd/EdF/FF": 40, "NT": 5}
print("[C4] SR-CHECK 1e- total =", sum(one_e.values()), "; trapped =", sum(one_e.values()) - one_e["NT"], "(source 185)")
print("[C4] SR-CHECK 2e- total =", sum(two_e.values()), "; trapped =", sum(two_e.values()) - two_e["NT"], "(source 195)")
S4 = [("Ed", "bi-Si3", 121), ("F", "bi-Si3", 7), ("NT", "bi-Si3", 7), ("Si3", "bi-Si3", 1),
      ("Ed", "bi-Si3-Ed", 6), ("Ed", "bi-Si3-F", 6), ("F", "bi-Si3-F", 1),
      ("Ed", "bi-Ed", 6),
      ("Ed", "bi-Ed-Ed", 15), ("NT", "bi-Ed-Ed", 1), ("Ed", "bi-Ed-F", 20), ("NT", "bi-Ed-F", 1),
      ("F", "bi-F-F", 1), ("F-F", "bi-F-F", 1), ("NT", "bi-F-F", 1),
      ("NT", "NT", 5)]
from collections import Counter
src_c, dst_c = Counter(), Counter()
for a, b, n in S4:
    src_c[a] += n
    grp = {"bi-Si3": "bi-Si3", "bi-Si3-Ed": "bi-Si3-Ed/F", "bi-Si3-F": "bi-Si3-Ed/F", "bi-Ed": "bi-Ed",
           "bi-Ed-Ed": "bi-EdEd/EdF/FF", "bi-Ed-F": "bi-EdEd/EdF/FF", "bi-F-F": "bi-EdEd/EdF/FF", "NT": "NT"}[b]
    dst_c[grp] += n
print("[C4] SR-CHECK Table S4 row sums by 1e- origin:", dict(src_c), "== Table II 1e- :", dict(src_c) == one_e)
print("[C4] SR-CHECK Table S4 row sums by 2e- motif:", dict(dst_c), "== Table II 2e- :", dict(dst_c) == two_e)
nt_to_trap = sum(n for a, b, n in S4 if a == "NT" and b != "NT")
print("[C4] EI 1e- non-trapping cells that trap both electrons =", nt_to_trap, "of", one_e["NT"])
ed_to_si3 = sum(n for a, b, n in S4 if a == "Ed" and b.startswith("bi-Si3"))
print("[C4] EI Ed polarons ending in an Si3-containing bipolaron =", ed_to_si3, "of 174 =", sp.N(R(ed_to_si3, 174), 3))

# ------------------------------------------------------------------ [C5] network-alteration fractions
si3_cont = two_e["bi-Si3"] + two_e["bi-Si3-Ed/F"]
altered = si3_cont + two_e["bi-EdEd/EdF/FF"]
print("[C5] SR-CHECK Si3-containing =", si3_cont, "(source 149); O1 + OSi5 =", 94 + 55)
print("[C5] SR-CHECK altered (Si-O rupture or new Si-Si) =", altered, "/ 195 =", sp.N(R(altered, 195), 4), "(source 97%)")

# ------------------------------------------------------------------ [C6] precursor ranking recall
print("[C6] SR-CHECK angle-only rank-1: 61/174 =", sp.N(R(61, 174), 4), "(Table IV 35%)")
print("[C6] SR-CHECK composite rank-1: 104/174 =", sp.N(R(104, 174), 4), "(Table IV 60%; Table S3 optimised count 104)")
print("[C6] SR-CHECK Table S3: 6-descriptor set with R_l^min weight 0.0 reproduces the 5-descriptor result (104) -> consistent")
print("[C6] FLAG source text: neighbour-of-largest-angle count is 25 (Sec. III A, p.19) vs 21 (Sec. III E, p.27); both rendered")
print("[C6] FLAG h = 2.49 defined as 'smallest score for a rank-1 prediction' (Sec. II I, p.16) vs",
      "'lowest score for an actual precursor site' (SI S3 A); these coincide only if the lowest-scoring precursor is rank 1")
print("[C6] EI composite weights sum =", sum([R(7, 10), R(3, 10), R(2, 10), R(5, 10), R(4, 10)]),
      "; score is a weighted sum of z-scores, so h = 2.49 is in z-units, not a physical quantity")

# ------------------------------------------------------------------ [C7] Table S5 singlet/triplet recomputation
S5 = [  # E^S_uncor, E^S_i, E^S_pa, E^T_uncor, dEuncor, dE1, dE2 (as printed); E^T_i1=1.09, E^T_i2=0.55, E^T_pa=0.43
    ("-62914.38", "1.10", "0.62", "-62913.36", "1.02", "0.81", "0.26"),
    ("-62918.28", "1.08", "0.67", "-62917.35", "0.93", "0.70", "0.15"),
    ("-62919.72", "1.08", "0.24", "-62918.11", "1.60", "1.81", "1.26"),
    ("-62918.26", "1.08", "0.24", "-62917.59", "0.67", "0.86", "0.32"),
    ("-62913.17", "1.10", "0.50", "-62912.39", "0.78", "0.70", "0.15"),
    ("-62916.58", "1.09", "0.28", "-62916.36", "0.22", "0.38", "-0.17"),
    ("-62915.34", "1.10", "-0.02", "-62912.58", "2.76", "3.20", "2.65"),
    ("-62916.64", "1.09", "0.21", "-62915.81", "0.83", "1.05", "0.51"),
    ("-62919.70", "1.07", "0.66", "-62919.02", "0.69", "0.48", "-0.07"),
    ("-62915.83", "1.09", "0.35", "-62915.43", "0.40", "0.48", "-0.06"),
    ("-62915.92", "1.09", "0.45", "-62915.35", "0.57", "0.55", "0.01"),
    ("-62918.17", "1.08", "0.83", "-62917.37", "0.80", "0.42", "-0.13"),
    ("-62915.66", "1.09", "0.46", "-62915.52", "0.14", "0.11", "-0.43"),
    ("-62916.12", "1.09", "0.30", "-62915.15", "0.97", "1.09", "0.54"),
    ("-62919.17", "1.09", "0.37", "-62916.79", "2.38", "2.45", "1.90"),
    ("-62919.28", "1.09", "0.66", "-62918.48", "0.80", "0.58", "0.03"),
    ("-62915.15", "1.10", "0.57", "-62914.36", "0.78", "0.64", "0.09"),
    ("-62919.14", "1.08", "0.44", "-62917.87", "1.28", "1.28", "0.73"),
    ("-62913.64", "1.11", "0.26", "-62912.42", "1.23", "1.38", "0.83"),
    ("-62919.90", "1.08", "0.77", "-62918.61", "1.29", "0.97", "0.42"),
]
Ti1, Ti2, Tpa = R("1.09"), R("0.55"), R("0.43")
maxdev = [0, 0, 0]
pr = {"u": [], "1": [], "2": []}
for row in S5:
    ES, ESi, ESpa, ET, dU, d1, d2 = [R(x) for x in row]
    cu = ET - ES
    c1 = (ET + Ti1 + Tpa) - (ES + ESi + ESpa)
    c2 = (ET + Ti2 + Tpa) - (ES + ESi + ESpa)
    for k, (c, p) in enumerate([(cu, dU), (c1, d1), (c2, d2)]):
        maxdev[k] = max(maxdev[k], abs(c - p))
    pr["u"].append(dU); pr["1"].append(d1); pr["2"].append(d2)
print("[C7] SR-CHECK recomputed from printed components (Eqs. S23-S25): max |recomputed - printed| =",
      [sp.N(x, 2) for x in maxdev], "eV (dEuncor, dE1, dE2); consistent with 0.01-eV rounding of four inputs")
for k, lab in [("u", "dEuncor"), ("1", "dE1"), ("2", "dE2")]:
    v = pr[k]
    print(f"[C7] SR-CHECK {lab}: mean = {sp.N(sum(v) / len(v), 3)}, min = {min(v)}, max = {max(v)},",
          "count < 0 =", sum(1 for x in v if x < 0))
print("[C7] FLAG Table S5 (rendered p.61) has five negative dE2 (samples 6, 9, 10, 12, 13);",
      "main text Sec. IV B (rendered p.35) says 'four triplet configurations became lower'. Range -0.43..2.65 and mean 0.45 agree.")
print("[C7] EI |dE2| <= 0.17 eV in four of the five negative cases; only sample 13 reaches -0.43 eV")

# ------------------------------------------------------------------ [C8] charged-cell correction scaling
print("[C8] EI leading image-charge term scales as q^2: 4 x 0.27 =", sp.N(4 * R(27, 100), 3),
      "eV vs reported q=-2 average 1.09 eV; and E^T_i2 = 2 x q=-1 average: 2 x 0.27 =", sp.N(2 * R(27, 100), 3),
      "vs 0.55 printed (rounding of the unrounded average)")

# ------------------------------------------------------------------ [C9] statistical metrics: bounds
x1, y1, x2, y2 = sp.symbols('x1 y1 x2 y2', real=True)
dmax = sp.sqrt((1 - 0)**2 + (1 - 0)**2)
print("[C9] SR-CHECK largest point separation in the min-max-normalised unit square =", dmax,
      "-> WS2D in [0, sqrt(2)] as stated; threshold 0.01 =", sp.N(R(1, 100) / dmax, 3), "of the maximum")
M = sp.symbols('M', positive=True, integer=True)
c = sp.symbols('c', positive=True)
ipr_uniform = sp.simplify((M * c**4) / (M * c**2)**2)
print("[C9] SR-CHECK IPR of a state spread equally over M basis functions =", ipr_uniform, "; single function = 1")

# ------------------------------------------------------------------ [C10] tail density vs Si density (figure reading)
rho_tail_lo, rho_tail_hi = R(84, 100) * 10**22, R(134, 100) * 10**22   # [FIG] Fig. 8(b), 0.01 and 100 K/ps, 192 atoms
print("[C10] FIG Fig. 8(b) reading: rho_tail ~ 0.84e22 (0.01 K/ps) .. 1.34e22 (100 K/ps) per cm^3; ratio =",
      sp.N(rho_tail_hi / rho_tail_lo, 3))
print("[C10] EI fraction of Si atoms counted in the tail =", sp.N(rho_tail_lo / n_Si_density, 3), "..",
      sp.N(rho_tail_hi / n_Si_density, 3),
      "(Si density at 2.26 g/cm3; MD-stage densities not reported per quench rate -> approximate)")
print("[C10] EI per 192-atom cell at 2.26 g/cm3:", sp.N(rho_tail_lo * Vcm3(V_avg), 3), "..",
      sp.N(rho_tail_hi * Vcm3(V_avg), 3), "Si atoms of 64 -> the tail metric is a relative index, not a trap concentration")
print("[C10] FIG axis label of Fig. 8(b) reads 'cm3'; a volume density should be cm^-3 (label typo, rendered p.34)")

# ------------------------------------------------------------------ [C11] coaxial background (not from source)
Qp, eps, r, rin, rout, t, rt, rg = sp.symbols("Qp epsilon r r_in r_out t r_t r_g", positive=True)
E = Qp / (2 * sp.pi * eps * r)
dV = sp.integrate(E, (r, rin, rout))
print("[C11] BG dV = integral E dr =", sp.expand_log(sp.simplify(dV), force=True), "(r_out > r_in > 0)")
ratio = sp.simplify(sp.integrate(E, (r, rin, rin + t)) / ((Qp / (2 * sp.pi * rin)) * t / eps))
x = sp.symbols('x', positive=True)   # x = t / r_in
rx = sp.simplify(ratio.subs(t, x * rin))
print("[C11] BG coaxial/planar dV at equal Q' and equal inner sheet density =", rx,
      "; limit x->0 =", sp.limit(rx, x, 0), "; x = 0.1, 0.5, 1 ->", [sp.N(rx.subs(x, v), 3) for v in (R(1, 10), R(1, 2), 1)])
print("[C11] BG field ratio inner/outer surface of one layer = r_out/r_in; at x = t/r_in: 1 + x ->",
      [1 + v for v in (R(1, 10), R(1, 2), 1)])
Qs = sp.symbols("Q_s", real=True)    # signed line charge of a trapped-charge sheet at r_t
dVFB = -Qs / (2 * sp.pi * eps) * sp.log(rg / rt)
print("[C11] BG flat-band shift of a signed sheet Q_s at r_t, gate at r_g > r_t:", dVFB,
      "; d|dVFB|/d r_t for |Q_s| =", sp.simplify(sp.diff(sp.Abs(Qs) / (2 * sp.pi * eps) * sp.log(rg / rt), rt)))
print("[C11] BG electrons (Q_s < 0) -> dVFB > 0; this uses no source number. A single trapped polaron is a point charge,",
      "which violates the 'no volume charge / uniform sheet' condition locally.")

import math  # review round 1 addition

# ---------------------------------------------------------------- review round 1 (M2): radius-class comparison
# BACKGROUND (not from source), ideal coaxial electrostatics, linear dielectrics, axially uniform.
print("\n======== R1-M2 radius-class split: field confound and stack/sheet-position dependence (background)")
_x = sp.symbols("x", positive=True)
_g = sp.log(1 + _x) / _x
print("single layer, equal V: channel-surface field coax/planar = 1/g(x) = x/ln(1+x):",
      ", ".join("x=%s: %.3f" % (v, float(1 / _g.subs(_x, v))) for v in (sp.Rational(1, 2), 1, 2)))
# two radius classes with the same single-layer oxide t at equal gate voltage: E(r_ch) = V/(r_ch ln(1+t/r_ch))
_t = 1
for a1, a2 in ((1, 2), (2, 4)):
    e1 = 1 / (a1 * math.log(1 + _t / a1)); e2 = 1 / (a2 * math.log(1 + _t / a2))
    print("  r_ch/t = %s vs %s at equal V: surface-field ratio small/large radius = %.3f "
          "(injection J, fluence and recovery kinetics differ unless E is matched)" % (a1, a2, e1 / e2))
# multilayer stack: sheet sigma at radius r_s inside the tunnel oxide (fraction s of its thickness from the channel);
# dV_FB = sigma*r_s*[ln(r_T/r_s)/eps_T + ln(r_N/r_T)/eps_N + ln(r_B/r_N)/eps_B]  (all layers outside r_s)
_rch, _tT, _tN, _tB, _eT, _eN, _eB, _s, _sig = sp.symbols("r_ch t_T t_N t_B eps_T eps_N eps_B s sigma", positive=True)
_rs = _rch + _s * _tT
_rT, _rN, _rB = _rch + _tT, _rch + _tT + _tN, _rch + _tT + _tN + _tB
dV_coax = _sig * _rs * (sp.log(_rT / _rs) / _eT + sp.log(_rN / _rT) / _eN + sp.log(_rB / _rN) / _eB)
dV_plan = _sig * ((1 - _s) * _tT / _eT + _tN / _eN + _tB / _eB)
lim = sp.limit(dV_coax.subs(_rch, 1 / _x), _x, 0)
print("  multilayer dV_FB(sheet in tunnel oxide) =", dV_coax)
print("  planar limit r_ch -> oo:", sp.simplify(lim - dV_plan) == 0)
# dimensionless illustrative stack (NOT product values): thicknesses in units of t_T, textbook eps_r 3.9/7.5/3.9
ill = {_tT: 1, _tN: 1, _tB: 1, _eT: sp.Rational(39, 10), _eN: sp.Rational(75, 10), _eB: sp.Rational(39, 10), _sig: 1}
f = sp.lambdify((_rch, _s), dV_coax.subs(ill), "math")
fp = sp.lambdify((_s,), dV_plan.subs(ill), "math")
print("  illustrative stack t_T:t_N:t_B = 1:1:1, eps_r 3.9/7.5/3.9 (dimensionless example only):")
for a1, a2 in ((1, 2), (2, 4)):
    rr = [f(a1, sv) / f(a2, sv) for sv in (0.0, 0.5, 1.0)]
    single = [float((_g.subs(_x, 1 / sp.Integer(a1))) / (_g.subs(_x, 1 / sp.Integer(a2))))]
    print("    r_ch/t_T = %s vs %s: dV_FB ratio small/large radius at s = 0, 0.5, 1: %.3f, %.3f, %.3f "
          "(single-layer g-ratio with x = t_T/r_ch: %.3f)" % (a1, a2, rr[0], rr[1], rr[2], single[0]))
    print("      coax/planar at r_ch/t_T = %s: s = 0 %.3f, s = 1 %.3f" % (a1, f(a1, 0.0) / fp(0.0), f(a1, 1.0) / fp(1.0)))
print("  => the predicted radius-class ratio depends on the whole stack and on the sheet position s; with s unknown"
      " it is an interval (endpoints s = 0 and s = 1), not the single-layer g(x) ratio")
