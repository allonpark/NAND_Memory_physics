# W51 item 1 checks: TID TCAD of a charge-trap 3D NAND cell (abstract only).
# Paper inputs used: ONLY 2 Mrad(Si), "10 % safety margin", ~200 krad(Si), ~80 krad(Si).
# Geometry in [4]-[6]: dimensions PRINTED in another paper (W49 item 4), NOT this paper.
# Pair-creation energy 17 +/- 1 eV and SiO2 density 2.2 g/cm3: background values, primary sources not re-read (grade C).
# Run: venv_sympy python -I ; sympy 1.14.0
import sys, json, os, re
sys.stdout.reconfigure(encoding="utf-8")
import sympy as sp, mpmath as mp
print("sympy", sp.__version__)
f = lambda v, n=4: sp.N(v, n)
R = sp.Rational

# [0] trace of bibliographic data and abstract wording
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "quarantine", "w51-s1")
m = json.load(open(os.path.join(Q, "crossref.json"), encoding="utf-8"))["message"]
o = json.load(open(os.path.join(Q, "openalex.json"), encoding="utf-8"))
print("\n[0]", m["title"][0], "|", len(m["author"]), "authors | vol", m["volume"], "issue", m["issue"])
print("    created", m["created"]["date-time"], "| published-online present:", "published-online" in m,
      "| print", m["published-print"]["date-parts"], "| OpenAlex", o["publication_date"], "| refs", m["reference-count"])
ab = re.sub(r"<[^>]+>", "", m["abstract"])
P = ["Synopsys Sentaurus TCAD", "验证其写入、保持和擦除功能", "传统Frozen方法易使Si3N4电荷捕获层功能失效", "PMIUserField", "等效陷阱电荷",
     "Radiation模型获得的局域损伤分布作为SFactor参数耦合至陷阱电荷设置", "氧化层正陷阱电荷主导阈值电压负向漂移", "编程态对辐照退化更为敏感",
     "总剂量超过2 Mrad (Si)", "编程态漏电流超过读取临界值", "引入10%安全裕量为判据", "约为200krad (Si)", "金属—半导体界面X射线剂量增强效应",
     "约降低至80 krad (Si)", "可能存在低剂量率增强效应", "X射线检测剂量控制"]
for p in P:
    assert p in ab, p
print("    phrases matched:", len(P))
for w in ["校准", "标定", "实验", "实测", "测量", "圆柱", "环栅", "垂直", "多晶硅", "温度", "剂量率", "偏置", "界面态", "电子损失", "空穴", "分布", "退火", "60Co", "nm", " V"]:
    print("    in abstract?", w, w in ab)

# [1] ratios of the three doses
Df, Ds, Dx = 2000, 200, 80      # krad(Si)
print("\n[1] Ds/Df =", R(Ds, Df), "; implied enhancement Ds/Dx =", f(R(Ds, Dx)))
print("    if 'about' means +/-5 % on both: enhancement", f(R(190, 84), 3), "to", f(R(210, 76), 3))
print("    ordinary 10 % dose margin 0.9*Df (krad):", f(R(9, 10)*Df))
print("    same factor applied to the failure dose (krad):", Df*R(Dx, Ds))

# [2] margin consumption x = (D/Df)^m : dose at which 10 % of the margin is used
mm, x = sp.symbols("m x", positive=True)
sol = sp.solve(sp.Eq(R(Ds, Df)**mm, R(1, 10)), mm); print("\n[2] exponent m for 10 % use at 200 krad and 100 % at 2 Mrad:", sol)
for e in (R(1, 2), R(2, 3), 1, R(3, 2)):
    print("    m =", e, ": D(10 %) =", f(Df*R(1, 10)**(1/e)), "krad")

# [3] margin put on the leakage current itself: I = I_c 10^(-(M - s)/SS), s = M D/Df
print("\n[3] I = 0.9 I_c is reached at D/Df = 1 - log10(1/0.9) SS/M ; log10(1/0.9) =", f(sp.log(R(10, 9), 10)))
for k in (3, 5, 10):
    print("    M/SS =", k, ": D =", f(Df*(1-sp.log(R(10, 9), 10)/k)), "krad ; I/I_c at 200 krad =", f(10**(-R(9, 10)*k), 3))

# [4] coaxial threshold shift of oxide charge; channel surface r0, gate at b
q, eps0 = 1.602176634e-19, 8.8541878188e-12
r, a, b, rho, e1 = sp.symbols("r a b rho epsilon", positive=True)
S = sp.integrate(r*sp.log(b/r), (r, a, b)); Sc = (b**2-a**2)/4 - a**2/2*sp.log(b/a)
assert sp.simplify(sp.expand_log(S-Sc)) == 0
t = sp.symbols("t", positive=True)
print("\n[4] |dVth| = (rho/eps)[(b^2-a^2)/4 - (a^2/2) ln(b/a)] for uniform rho in a<r<b, gate at b : verified")
print("    planar limit t/a -> 0 :", sp.series(sp.expand_log(Sc.subs(b, a+t)), t, 0, 4).removeO(), "(times rho/eps)")

g = mp.mpf(100)*mp.mpf(1e-7)/mp.mpf(q)*mp.mpf("2.2")/17     # pairs cm^-3 rad^-1 : 100 erg/g -> eV/g * g/cm3 / eV
print("    pair density in SiO2: %s cm^-3 rad^-1 ; relative u from 17+/-1 eV: %.1f %%" % (mp.nstr(g, 4), 100/17))
nm = 1e-9
L = [("To1", 1.67, 3.9, 1), ("Tn1", 1.69, 7.5, 0), ("To2", 1.67, 3.9, 1), ("Tn2 trap", 5.0, 7.5, 0), ("To3", 8.0, 3.9, 1)]
r0 = 33.0*nm
rr = [r0]
for _, th, _, _ in L: rr.append(rr[-1]+th*nm)
rg = rr[-1]; print("    channel radius %.2f nm, gate radius %.2f nm (dimensions of another paper)" % (r0/nm, rg/nm))
def epsr(x):
    for i, (_, _, e, _) in enumerate(L):
        if x < rr[i+1]: return e*eps0
    return L[-1][2]*eps0
def w(x):     # integral_x^rg dr/(eps r)
    s = 0
    for i, (_, _, e, _) in enumerate(L):
        lo, hi = max(x, rr[i]), rr[i+1]
        if hi > lo: s += mp.log(hi/lo)/(e*eps0)
    return s
def shift(D, prof=lambda x, i: 1.0, layers=(0, 2, 4), cut=()):   # cut = radii where prof jumps (quadrature split there);   # V, all pairs separated, all holes trapped where made
    n = g*1e6*D
    return {L[i][0]: q*n*mp.quad(lambda x: x*w(x)*prof(x, i), [rr[i], *[c for c in cut if rr[i] < c < rr[i+1]], rr[i+1]]) for i in layers}
def enclosed(D):   # independent route: V = int Q_enc/(eps r)
    n = g*1e6*D
    def Qe(x):
        s = 0
        for i in (0, 2, 4):
            lo, hi = rr[i], min(x, rr[i+1])
            if hi > lo: s += (hi**2-lo**2)/2
        return q*n*s
    return sum(mp.quad(lambda x: Qe(x)/(epsr(x)*x), [rr[i]+1e-18, rr[i+1]-1e-18]) for i in range(5))
def allatchannel(D):
    n = g*1e6*D
    return q*n*sum((rr[i+1]**2-rr[i]**2)/2 for i in (0, 2, 4))*w(r0)
def planar(D):
    n = g*1e6*D; s = 0; d = [th*nm for _, th, _, _ in L]
    for i in (0, 2, 4):
        above = sum(d[j]/(L[j][2]*eps0) for j in range(i+1, 5))
        s += d[i]*above + d[i]**2/(2*L[i][2]*eps0)
    return q*n*s
print("    ceiling of |dVth| from holes made in the three oxide layers (yield 1, trapping 1):")
for D in (8e4, 2e5, 2e6):
    s = shift(D); tot = sum(s.values())
    print("     D=%7.0f krad: in place %.4f V (To1 %.4f, To2 %.4f, To3 %.4f) | Gauss route %.4f V | all at channel surface %.4f V | planar in place %.4f V"
          % (D/1e3, tot, s["To1"], s["To2"], s["To3"], enclosed(D), allatchannel(D), planar(D)))
tot2 = sum(shift(2e6).values())
print("    planar/coaxial (in place) = %.3f" % (planar(2e6)/tot2))
print("    hole density at 2 Mrad: %s cm^-3" % mp.nstr(g*2e6, 4))
for y in (0.5, 0.2, 0.1):
    print("     yield x trapping = %.1f : in place at 2 Mrad %.3f V, at 200 krad %.4f V" % (y, y*tot2, y*tot2/10))

# [5] does a dose enhancement near the gate count fully? weight -> 0 at the gate
mid = (rr[4]+rr[5])/2
def pr(F): return lambda x, i: (F if (i == 4 and x > mid) else 1.0)
b0 = shift(1.0)["To3"]
ha = shift(1.0, lambda x, i: 1.0 if x > mid else 0.0, (4,), (mid,))["To3"]/b0
va = (rr[5]**2-mid**2)/(rr[5]**2-rr[4]**2)
F = 1+(2.5-1)/va
print("\n[5] blocking oxide: outer half holds %.3f of the volume but %.3f of the Vth weight (planar 0.5, 0.25)" % (va, ha))
print("    mean enhancement 2.5 made only in the outer half (local factor %.2f): Vth factor %.2f ; uniform: 2.50" % (F, 1+(F-1)*ha))

# [6] superposition: the same fixed charge gives the same shift in both states
sP, sE, k, ho, W = sp.symbols("Delta_P Delta_E k h W", real=True)
# programmed: oxide charge h_P + loss fraction k of stored window W ; erased: h_E
print("\n[6] Delta_P - Delta_E = (h_P - h_E) + k W ; zero if h_P = h_E and k = 0 (Poisson equation linear at flat band)")
for WW in (3, 5):
    print("    W = %d V: loss fraction k that gives 0.5 V : %.3f ; ceiling at 2 Mrad as k: %.2f" % (WW, 0.5/WW, float(tot2)/WW))

# [7] tail cell with linear shift
print("\n[7] first failing dose of a cell delta below nominal, D = Df (1 - delta/M):", {str(d): int(Df*(1-d)) for d in (R(1, 5), R(3, 10), R(1, 2))}, "krad")
print("    delta/M at which the tail fails at 200 krad:", 1-R(Ds, Df))
