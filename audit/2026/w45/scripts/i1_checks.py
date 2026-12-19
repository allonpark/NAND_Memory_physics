# Item 1 (W45) consistency checks and labelled derivations.
# Source: Li, Meng, Hu, Scientific Reports, Article in Press, DOI 10.1038/s41598-026-78001-7 (24-page AiP PDF).
# Inputs = numbers printed in the source (text, tables, rendered inline equations) only.
# Run: ..\..\venv_sympy\Scripts\python.exe -I i1_checks.py > i1_checks_out.txt
# Labels: [SR-CHECK] arithmetic/internal-consistency check of source-reported numbers;
#         [EI] ENGINEERING_INFERENCE (our derivation, not a statement of the source);
#         [BG] background physics, not from the source.
import sys, math, random
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp
from sympy.physics import units as u
from sympy.stats import StudentT, cdf

R = sp.Rational
print("sympy", sp.__version__)

# ------------------------------------------------------------ C1 dataset / split bookkeeping (p.9-11)
WL, ST = 248, 7
print("[C1] SR-CHECK 248*7 =", WL * ST, "(text 1,736); 49*7 =", 49 * ST, "(343); 13*7 =", 13 * ST,
      "(91); 186*7 =", 186 * ST, "(1302)")
rows = list(range(WL))
pool = rows[0::4]; test = [r for r in rows if r not in pool]
val = pool[0::5]; train = [r for r in pool if r not in val]
print("[C1] SR-CHECK split rule (every 4th id -> pool, every 5th of pool -> validation):",
      len(train), len(val), len(test), "(text 49/13/186)")
wl = lambda r: 12 * (r // 4) + [2, 5, 8, 11][r % 4]
print("[C1] SR-CHECK wl(r) for r=0..5:", [wl(r) for r in range(6)], "(text 2,5,8,11,14,...)")
r374 = [r for r in rows if wl(r) == 374]
print("[C1] SR-CHECK wordline 374 -> row", r374, "; stack", 1 if r374[0] <= 123 else 2,
      "; in pool:", r374[0] in pool, "; validation:", r374[0] in val, "; training:", r374[0] in train,
      "(text: Fig. 9 wordline 374 belongs to the training pool)")
print("[C1] EI max wordline id =", wl(247), "-> 248 measured rows map onto a sparse id space; physical meaning UNKNOWN")
# total-budget allocation (p.10-11)
for B in (2, 4, 8, 16):
    nv = max(1, B // 4); nt = B - nv
    print(f"[C1] SR-CHECK B={B}: train/val = {nt}/{nv}, K = {7 * nt}")
print("[C1] SR-CHECK runs = 5 seeds x 6 targets x 4 budgets =", 5 * 6 * 4, "(text 120)")
ck = lambda n: len(range(1, n, 5)) + (0 if (n - 1) % 5 == 0 else 1)
print("[C1] SR-CHECK checkpoints at epochs 1,6,11,...,final: 200 ep ->", ck(200), "; 300 ep ->", ck(300),
      "(text 41, 61); epochs 1,11,...,191,200 ->", len(range(1, 200, 10)) + 1, "(text 21)")

# ------------------------------------------------------------ C2 retention encoding / acceleration (p.4, p.9)
Tm = sp.symbols('T', positive=True)
teq = 720 * Tm
print("[C2] SR-CHECK t_eq = 720 T h; source T=6 -> t_eq/4320 =", (teq / 4320).subs(Tm, 6), "; PE/10000 =", R(5000, 10000))
for T in (4, 6, 9, 11):
    print(f"[C2] SR-CHECK T={T} months: t_eq = {720*T} h, input t_eq/4320 = {sp.nsimplify(R(720*T,4320))}, "
          f"70 C bake = {sp.N(R(264,100)*T,4)} h")
AF = R(720) / R(264, 100)
print("[C2] EI acceleration factor 720 h / 2.64 h =", sp.N(AF, 5))
kB_eV = R(8617333262, 10**14)       # Boltzmann constant in eV/K (exact SI-derived value 8.617333262e-5)
T1, T2 = R(29815, 100), R(34315, 100)
Ea = sp.log(AF) * kB_eV / (1 / T1 - 1 / T2)
print("[C2] EI IF Arrhenius (source states no model): Ea = ln(AF) k_B /(1/298.15 K - 1/343.15 K) =", sp.N(Ea, 4), "eV")
# uncertainty from rounding of '2.64 h' (rectangular +/-0.005 h); temperatures taken as exact set points
h = sp.symbols('h', positive=True)
Ea_h = sp.log(720 / h) * kB_eV / (1 / T1 - 1 / T2)
sens = sp.diff(Ea_h, h).subs(h, R(264, 100))
u_h = 0.005 / math.sqrt(3)
print("[C2] EI GUM: dEa/dh =", sp.N(sens, 4), "eV/h ; u(h) =", round(u_h, 5), "h (rect) ; u(Ea) =",
      sp.N(abs(sens) * u_h, 3), "eV")
random.seed(20261208)
f = sp.lambdify(h, Ea_h)
s = [float(f(2.64 + random.uniform(-0.005, 0.005))) for _ in range(200000)]
m = sum(s) / len(s); sd = (sum((x - m) ** 2 for x in s) / (len(s) - 1)) ** 0.5
print(f"[C2] EI Monte Carlo (2e5, rect h): mean {m:.4f} eV, sd {sd:.5f} eV (agrees with GUM)")
print("[C2] EI note: 1-K uncertainty in the 70 C set point would dominate:",
      sp.N(abs(sp.diff(sp.log(AF) * kB_eV / (1 / T1 - 1 / sp.Symbol('t2')), sp.Symbol('t2')).subs(sp.Symbol('t2'), T2)), 3),
      "eV per K")

# ------------------------------------------------------------ C3 voltage coordinates (p.9)
step = R(75, 10000) * u.volt
inc = 8 * step
print("[C3] SR-CHECK 8 x 0.0075 V =", u.convert_to(inc, u.volt), "; 80 bins span", u.convert_to(80 * inc, u.volt),
      "; default search +/-12 bins =", u.convert_to(12 * inc, u.volt))
dflt = [12, 24, 36, 47, 57, 68]
print("[C3] SR-CHECK default bin spacings:", [b - a for a, b in zip(dflt, dflt[1:])], "bins")

# ------------------------------------------------------------ C4 restricted RBER definition (p.5)
Nbit = 131072
print("[C4] SR-CHECK N_bit = 131072 = 2^", sp.log(Nbit, 2), "bits per logical page")
code = ['111', '101', '100', '110', '010', '000', '001', '011']
hd = [sum(a != b for a, b in zip(x, y)) for x, y in zip(code, code[1:])]
print("[C4] SR-CHECK Hamming distance of consecutive states ER..P7:", hd, "; all codes distinct:", len(set(code)) == 8)
for rb in (R(1503, 10**6), R(23306, 10**6)):
    print(f"[C4] EI restricted RBER {sp.N(rb,4)} -> counted cells per wordline E = RBER*3*N_bit = {sp.N(rb*3*Nbit,4)}")

# ------------------------------------------------------------ C5 Gaussian crossing and count-optimal reference (Eq. 1-2)
x, a1, a2, b1, b2, c = sp.symbols('x a1 a2 b1 b2 c', positive=True)
f1 = a1 * sp.exp(-((x - b1) / c) ** 2); f2 = a2 * sp.exp(-((x - b2) / c) ** 2)
xs = sp.solve(sp.Eq(sp.log(f1), sp.log(f2)), x)
print("[C5] EI equal-width crossing:", [sp.simplify(v) for v in xs])
print("[C5] EI   = (b1+b2)/2 + c^2 ln(a1/a2)/(2(b2-b1)); a1=a2 -> midpoint:",
      sp.simplify(xs[0].subs(a2, a1) - (b1 + b2) / 2) == 0)
rr = sp.symbols('r', real=True)
F1, F2 = sp.Function('f_i'), sp.Function('f_ip1')
err = sp.Integral(F1(x), (x, rr, sp.oo)) + sp.Integral(F2(x), (x, -sp.oo, rr))
print("[C5] EI d/dr [lower-state tail above r + upper-state tail below r] =", sp.diff(err, rr),
      "-> zero where count curves cross (crossing is count-optimal only if the fitted curves are exact)")
sg = sp.symbols('sigma', positive=True)
print("[C5] EI Eq.1 width c vs sigma: exp(-((x-b)/c)^2) = exp(-(x-b)^2/(2 sigma^2)) -> c =", sp.solve(sp.Eq(c**2, 2*sg**2), c),
      "; area = a c sqrt(pi):", sp.simplify(sp.integrate(a1 * sp.exp(-((x - b1) / c) ** 2), (x, -sp.oo, sp.oo))))
# rough figure-scale consistency (Fig. 9; ASSUMPTION: one cell per page bit, 8 equally populated states)
cells_state = R(Nbit, 8)
for apk in (3200, 4300):
    cc = cells_state / (apk * sp.sqrt(sp.pi))
    print(f"[C5] EI Fig.9 peak ~{apk} counts/bin with {cells_state} cells/state -> c ~ {sp.N(cc,3)} bins, sigma ~ {sp.N(cc/sp.sqrt(2),3)} bins"
          f" ~ {sp.N(cc/sp.sqrt(2)*inc/u.volt*1000,3)} mV (nominal 60 mV/bin)")

# ------------------------------------------------------------ C6 abstract vs body; statistics (p.1, p.14, p.15, p.19-20)
t4 = StudentT('t4', 4)
tq = sp.nsolve(cdf(t4)(sp.Symbol('q')) - R(975, 1000), sp.Symbol('q'), 2.7)
print("[C6] SR-CHECK t_{0.975,4} =", sp.N(tq, 6))
def ci_back(mean, lo, hi, name):
    hw_lo, hw_hi = mean - lo, hi - mean
    se = (hw_lo + hw_hi) / 2 / tq
    t = mean / se
    p = 2 * (1 - cdf(t4)(t))
    print(f"[C6] SR-CHECK {name}: mean {mean}, half-widths {hw_lo:.2f}/{hw_hi:.2f} (symmetric t-interval), "
          f"implied SE {sp.N(se,4)}, seed-level SD {sp.N(se*sp.sqrt(5),4)}, t {sp.N(t,4)}, two-sided p {sp.N(p,3)}")
    return se
ci_back(42.1, 34.7, 49.5, "abstract 42.1% [34.7, 49.5] (text p = 9.21e-5)")
# rounding sensitivity of the p check (CI bounds +/-0.05)
ps = []
for lo in (34.65, 34.75):
    for hi in (49.45, 49.55):
        for mn in (42.05, 42.15):
            se = (hi - lo) / 2 / tq; ps.append(float(2 * (1 - cdf(t4)(mn / se))))
print("[C6] SR-CHECK p range under +/-0.05 rounding of mean and bounds:", f"{min(ps):.3g}-{max(ps):.3g}")
ci_back(83.0, 67.2, 98.8, "abstract 83.0% [67.2, 98.8] = Table 9 B=2 vs scratch")
gains = [R('17.1'), R('27.7'), R('53.8'), R('46.5'), R('57.3'), R('50.2')]
print("[C6] SR-CHECK mean of six Table 5 condition gains =", sp.N(sum(gains) / 6, 4), "(aggregate 42.1%)")
t5 = {'PE5000/T11': (17.1, 5.5, 28.6), 'PE5000/T9': (27.7, 15.1, 40.3), 'PE10000/T11': (53.8, 38.1, 69.4),
      'PE10000/T4': (46.5, 21.0, 72.0), 'PE10000/T6': (57.3, 35.2, 79.4), 'PE10000/T9': (50.2, 41.9, 58.5)}
for k, (m_, l_, h_) in t5.items():
    print(f"[C6] SR-CHECK Table 5 {k}: half-widths {m_-l_:.1f}/{h_-m_:.1f}")
holm = sorted([0.0598, 0.0433, 0.0862, 0.0862, 0.0598, 0.0006])
print("[C6] SR-CHECK Holm-adjusted p sorted:", holm, "non-decreasing:", holm == sorted(holm),
      "; count < 0.05 =", sum(p < 0.05 for p in holm), "(text: two of six)")
t9 = {'B2 vs MSE': (45.2, 30.7, 59.7), 'B4 vs MSE': (37.2, 9.5, 65.0), 'B8 vs MSE': (39.9, 26.6, 53.2),
      'B16 vs MSE': (52.6, 47.3, 58.0), 'B4 vs scratch': (41.9, -0.1, 83.9), 'B8 vs scratch': (0.8, -34.7, 36.4),
      'B16 vs scratch': (-22.9, -48.2, 2.4), 'B2 vs interp': (-201.0, -301.2, -100.8), 'B4 vs interp': (-167.5, -226.6, -108.4),
      'B8 vs interp': (-207.5, -235.5, -179.6), 'B16 vs interp': (-208.1, -240.4, -175.9)}
for k, (m_, l_, h_) in t9.items():
    print(f"[C6] SR-CHECK Table 9 {k}: half-widths {m_-l_:.1f}/{h_-m_:.1f}")
print("[C6] EI relative reduction -200% means the comparator's RBER is about 1/3 of the transfer RBER "
      "(if reduction = 1 - ours/comparator): ours/comparator =", 1 + 2.0)

# ------------------------------------------------------------ C7 Table 4 / Table 8 cross-checks (p.13-14, p.18)
T4 = {'PE10000/T6': dict(reuse=2.519, table=0.898, interp=0.705, sMSE=7.107, sRB=2.980, fomaml=3.359, ftMSE=3.956, ftRB=1.503),
      'PE10000/T11': dict(reuse=3.936, table=1.132, interp=0.874, sMSE=8.914, sRB=3.761, fomaml=4.374, ftMSE=5.059, ftRB=2.109),
      'PE5000/T11': dict(reuse=0.327, table=0.495, interp=0.357, sMSE=8.183, sRB=1.696, fomaml=3.834, ftMSE=2.137, ftRB=1.759)}
T8default = {'PE5000/T11': 4.512, 'PE5000/T9': 4.312, 'PE10000/T11': 29.644, 'PE10000/T4': 17.453, 'PE10000/T6': 23.306, 'PE10000/T9': 28.198}
T8gru = {'PE5000/T11': 11.761, 'PE5000/T9': 6.012, 'PE10000/T11': 20.829, 'PE10000/T4': 2.852, 'PE10000/T6': 4.561, 'PE10000/T9': 12.176}
T8sint = {'PE5000/T11': 0.350, 'PE5000/T9': 0.336, 'PE10000/T11': 4.110, 'PE10000/T4': 1.689, 'PE10000/T6': 2.656, 'PE10000/T9': 3.799}
T8sglob = {'PE5000/T11': 0.495, 'PE5000/T9': 0.467, 'PE10000/T11': 5.268, 'PE10000/T4': 2.231, 'PE10000/T6': 3.419, 'PE10000/T9': 4.837}
for k, v in T4.items():
    print(f"[C7] SR-CHECK {k}: FT/RBER reduction vs default (ratio of means) = {100*(1-v['ftRB']/T8default[k]):.1f}%;"
          f" FT/RBER vs FT/MSE ratio-of-means reduction = {100*(1-v['ftRB']/v['ftMSE']):.1f}%;"
          f" FT/RBER / interpolation = {v['ftRB']/v['interp']:.2f}; best of all rows = "
          f"{min(v, key=v.get)}")
print("[C7] EI source reuse / 13-WL interpolation:", {k: round(v['reuse'] / v['interp'], 2) for k, v in T4.items()})
print("[C7] SR-CHECK text: 61.0%-93.6% vs default at K=32 (min/max over six targets; three are tabulated)")
print("[C7] SR-CHECK zero-shot GRU < default:", {k: T8gru[k] < T8default[k] for k in T8gru},
      "(text: better on four PE10000 targets, worse on two PE5000)")
print("[C7] SR-CHECK source interp < zero-shot GRU on all six:", all(T8sint[k] < T8gru[k] for k in T8gru))
print("[C7] SR-CHECK PE5000/T11 reuse 0.327 vs histogram minimum 0.310: (0.327-0.310)/0.310 =",
      f"{100*(0.327-0.310)/0.310:.2f}%; rounding range {100*(0.3265/0.3105-1):.2f}-{100*(0.3275/0.3095-1):.2f}% (text 5.35%)")
print("[C7] EI PE5000/T11 trueABC 0.780 / histogram minimum 0.310 =", f"{0.780/0.310:.2f}",
      "; FT/RBER 1.759 / trueABC 0.780 =", f"{1.759/0.780:.2f}", "(Table 3: 2.25)")
print("[C7] EI per-WL vs global source references (Source global / Source interp):",
      {k: round(T8sglob[k] / T8sint[k], 2) for k in T8sint})
print("[C7] EI default / Source interp at PE5000:", {k: round(T8default[k] / T8sint[k], 1) for k in ('PE5000/T11', 'PE5000/T9')})
T7 = {'0080/1/T11': (14.634, 0.078, 0.155), '009E/5000/T10': (2.961, 0.376, 4.253), '009E/5000/T11': (3.099, 0.373, 4.550),
      '00A2/10000/T10': (3.681, 0.872, 25.723), '00A2/10000/T11': (3.503, 0.862, 27.350), '00A4/15000/T11': (16.568, 1.656, 68.522),
      '00BC/1000/T12': (9.993, 0.136, 0.461), '00C1/3000/T12': (4.779, 0.196, 1.737)}
print("[C7] SR-CHECK Table 7 model < default:", {k: v[0] < v[2] for k, v in T7.items()})
print("[C7] SR-CHECK Table 7 interp < model all eight:", all(v[1] < v[0] for v in T7.values()),
      "; model/default for 0080/1/T11 =", round(14.634 / 0.155, 1))
T6 = {('GRU', 32): (1.616, 2.153, 1.757), ('GRU', 128): (1.678, 2.290, 1.886), ('MLPpm', 32): (1.833, 3.249, 1.357),
      ('MLPpm', 128): (1.220, 1.721, 0.821), ('nocond', 32): (1.213, 1.457, 1.439), ('nocond', 128): (1.326, 1.430, 1.500),
      ('shared', 32): (1.060, 1.418, 1.024), ('shared', 128): (0.995, 1.286, 0.923), ('sepc', 32): (1.077, 1.496, 0.877),
      ('sepc', 128): (1.150, 1.563, 0.783)}
for var in ('MLPpm', 'nocond', 'shared', 'sepc'):
    n = sum(T6[(var, K)][i] < T6[('GRU', K)][i] for K in (32, 128) for i in range(3))
    print(f"[C7] SR-CHECK Table 6: {var} lower mean RBER than GRU-independent-heads in {n}/6 comparisons")

# ------------------------------------------------------------ C8 model size and MACs (p.11, p.19-20)
def gru_params(i, hdim, layers):
    tot = 0
    for L in range(layers):
        inp = i if L == 0 else hdim
        tot += 3 * (hdim * inp + hdim * hdim + 2 * hdim)
    return tot
def lin(i, o): return i * o + o
H = 128
gru = gru_params(5, H, 2); trunk = lin(H, H); head = lin(H, H) + lin(H, 1)
print("[C8] EI reconstruction GRU(5->128,2 layers) + trunk Linear(128,128) + 3 x [Linear(128,128), Linear(128,1)]:",
      gru, "+", trunk, "+", 3 * head, "=", gru + trunk + 3 * head, "(text 217,347)")
mac = 3 * (H * 5 + H * H) + 3 * (2 * H * H) + H * H + 3 * (H * H + H)
print("[C8] EI MACs of the same reconstruction (weights only):", mac, "(text 215,296); x7 =", 7 * mac, "(text 1,507,072)")
mlp_same = lin(5, 128) + lin(128, 128) + lin(128, 128) + 3 * (lin(128, 128) + lin(128, 1))
W_ = 208; mlp_pm = lin(5, W_) + lin(W_, W_) + lin(W_, W_) + 3 * (lin(W_, W_) + lin(W_, 1))
print("[C8] EI MLP reconstructions (encoder Linear(5,w)+Linear(w,w), trunk, heads): w=128 ->", mlp_same,
      "(text 83,715); w=208 ->", mlp_pm, "(text 219,235)")
nb = 217347 * 4; nb2 = nb + 14 * 4
print("[C8] SR-CHECK FP32 bytes", nb, "=", sp.N(R(nb, 1024), 5), "KiB (text 849.0); +14 FP32 constants =", nb2, "bytes =",
      sp.N(R(nb2, 1024), 5), "KiB (text 869,444 B, 849.1 KiB); 1 byte/weight =", sp.N(R(217347, 1024), 5), "KiB (text 212.3)")
reps = {'Global six-bin': (1, False), 'Sparse 2-WL': (2, True), 'Sparse 4-WL': (4, True), 'Sparse 8-WL': (8, True),
        'Sparse 16-WL': (16, True), 'Sparse 49-WL source': (49, True), 'Dense 248-WL': (248, False)}
for k, (n, sparse) in reps.items():
    b1 = n * (6 + (2 if sparse else 0)) + 8; b2 = n * (12 + (2 if sparse else 0)) + 8
    print(f"[C8] SR-CHECK Table 10 {k}: {b1} B / {b2} B; break-even ceil({nb2}/{b1}) = {math.ceil(nb2 / b1)}")

# ------------------------------------------------------------ C9 coaxial background (not from the source)
Qp, r, eps, r_in, r_out, r_t, r_g, t = sp.symbols("Q' r epsilon r_in r_out r_t r_g t", positive=True)
E = Qp / (2 * sp.pi * eps * r)
print("[C9] BG integral of E_i(r)=Q'/(2 pi eps_i r) over [r_in, r_out] =", sp.simplify(sp.integrate(E, (r, r_in, r_out))))
fac = sp.simplify(sp.integrate(E, (r, r_in, r_in + t)) / (Qp * t / (2 * sp.pi * r_in * eps)))
print("[C9] BG coaxial/planar (same Q', planar sheet density Q'/(2 pi r_in)) =", fac, "; limit r_in->oo:", sp.limit(fac, r_in, sp.oo))
Qs = sp.symbols('Q_s', real=True)
e1, e2, r1, r2 = sp.symbols('epsilon_1 epsilon_2 r_1 r_2', positive=True)
# signed sheet Q_s at r_t, two dielectric layers r_t..r_1 (eps1) and r_1..r_g (eps2), flat band at channel
dV = -(Qs / (2 * sp.pi)) * (sp.log(r1 / r_t) / e1 + sp.log(r_g / r1) / e2)
dV_int = -(sp.integrate(Qs / (2 * sp.pi * e1 * r), (r, r_t, r1)) + sp.integrate(Qs / (2 * sp.pi * e2 * r), (r, r1, r_g)))
print("[C9] BG two-layer flat-band shift by direct integration equals the sum form:", sp.simplify(dV - dV_int) == 0)
Vbin = sp.symbols('V_bin', positive=True)
print("[C9] EI charge-per-length per one bin shift (sign aside):", sp.solve(sp.Eq(Vbin, (Qp / (2 * sp.pi)) * (sp.log(r1 / r_t) / e1 + sp.log(r_g / r1) / e2)), Qp),
      "-> needs r_t, r_1, r_g, eps_i: all UNKNOWN for this source")
print("done")
