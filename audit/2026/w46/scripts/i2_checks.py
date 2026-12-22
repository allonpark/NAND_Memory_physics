"""Item 2 checks (SymPy). Inputs: printed source numbers [S], figure readings [F], assumptions of this report [A]."""
import sympy as sp
from sympy.physics import units as u
from sympy.physics.units import convert_to
print("SymPy", sp.__version__)
R = sp.Rational
q = R('1.602176634e-19')*u.coulomb; kB = R('1.380649e-23')*u.joule/u.kelvin
e0 = R('8.8541878188e-12')*u.farad/u.meter
V, A, nm, cm, s, pA, pW = u.volt, u.ampere, u.nanometer, u.centimeter, u.second, u.ampere*R(1, 10**12), u.watt*R(1, 10**12)
def num(x, unit): return float(sp.N(convert_to(x/unit, [u.meter, u.kilogram, u.second, u.ampere, u.kelvin]).simplify()))

print("\nC1 standby power P = I*V [S]")
for n, I, Vh, src in (("ours", '4.5', '0.8', 3.61), ("biristor", 1350, '1.31', 1760), ("TRAM I=0.65 (text)", '0.65', '0.55', .36), ("TRAM I=0.36 (figure label)", '0.36', '0.55', .36)):
    print(f"  {n}: {num(R(I)*pA*R(Vh)*V, pW):.4g} pW (source {src})")
print("C2 Table 1 ratios:", float(R(167000)/R('61.7')), float(R(2280)/R('61.7')))
print("C3 read ratio:", float(R('1.5e-6')/R('1e-12')))

print("\nC4 Eq.(1): I_A = M*beta*I_Btot with I_Btot = I_B + (M-1)*beta*I_Btot")
M, b, IB, IBt = sp.symbols('M beta I_B I_Bt', positive=True)
sol = sp.solve(sp.Eq(IBt, IB + (M-1)*b*IBt), IBt)[0]
print("  residual vs source:", sp.simplify(M*b*sol - M*b*IB/(1-(M-1)*b)), "; pole at M =", sp.solve(1-(M-1)*b, M))

print("\nC5 mean of V*I over 0.4 V for constant slope S: I = I0*10^((V-V0)/S)")
v, V0, S, W, I0 = sp.symbols('v V0 S W I0', positive=True)
expr = sp.integrate((V0+v)*I0*sp.exp(v*sp.log(10)/S), (v, 0, W))/W
for n, i0, vv0, ss in (("ours", 4.5, .8, .22), ("TRAM", .65, .55, .072)):
    print(f"  {n}: {float(expr.subs({I0: i0, V0: vv0, S: ss, W: .4})):.4g} pW")
print("  I multiplier per +0.1 V: S=220:", round(10**(.1/.22), 2), " S=151 (local, F):", round(10**(.1/.151), 2), " S=72:", round(10**(.1/.072), 1))
print("  V_hold - V_LD2 =", 0.8-0.76, "V;  V_LD1 - V_hold =", round(1.42-.8, 2), "V")

print("\nC6 carrier count in P2 = p*Area*L")
vol = (20*nm)**2*50*nm
for n, p in (("hold '1' 6.3e17", '6.3e17'), ("after write-0 3.0e17", '3.0e17'), ("no buffer 7.1e17", '7.1e17'), ("acceptors P2 1.1e18", '1.1e18'), ("acceptors P3 1e17", '1e17')):
    N = num(R(p)/cm**3*vol, 1); print(f"  {n}: {N:.3g}  (Poisson sqrt(N)/N = {N**-.5:.2f})")
print("  residual fraction 3.0/6.3 =", round(3/6.3, 3))
print("  electron spacing at 4.5 pA:", num(q/(R('4.5')*pA), u.nanosecond), "ns")
print("  charge-control scale q*N/tau_h (tau_h = 5e-7 s [S], N = 12.6):", num(q*R('12.6')/(R('5e-7')*s), pA), "pA")

print("\nC7 II energy budget (band edges are figure readings, +-0.03 eV)")
kT = 8.617333262e-5*300   # eV; 300 K assumed (source gives no temperature)
for n, hi, lo in (("hold 0.8 V, Fig.2d", .45, -.87), ("write-0, buffer, Fig.5b", .63, .09), ("write-0, no buffer, Fig.5b", .61, .09)):
    d = hi-lo; print(f"  {n}: E_C drop {d:.2f} eV; minus 0.92 eV (SiGe, S): {d-.92:+.2f}; minus 1.12 eV (Si, A): {d-1.12:+.2f}")
print("  Boltzmann factor for missing 0.38 eV at 300 K [A]:", float(sp.exp(-.38/kT)))
qV, Eg = .5, .92   # |V_AC| of write "0" [S], SiGe bandgap [S]
print(f"  figure-independent check: qV = {qV:.2f} eV above the N2 Fermi level for an electron at the N1 Fermi level; Eg - qV = {Eg-qV:.2f} eV (non-degenerate N2: E_C(N2) >= E_F, so kinetic energy <= qV + thermal excess)")
print("  Boltzmann factor for 0.42 eV at 300 K [A]:", float(sp.exp(-(Eg-qV)/kT)))
print(f"  consistency: E_C(N1)-E_C(N2) = {.43-.09:.2f} eV (F) = qV - degeneracy(N1) - (E_C-E_F)(N2), i.e. N1 degeneracy does not add to qV")
print("  4.5 pA over scatter of measured off-current 3e-13..2e-12 A (Fig.1c, F):", round(4.5e-12/2e-12, 2), "to", round(4.5e-12/3e-13, 1))
print("  rate ratio no-buffer/buffer: text 1.1e28 ->", 1.1e28/1.1e26, " figure 2.1e28 ->", round(2.1e28/1.1e26, 1))
print("  pairs per nm of peak width in 6 ns:", num(R('2.1e28')/cm**3/s*(20*nm)**2*nm*6*u.nanosecond, 1), "(no buffer, 2.1e28)", num(R('1.1e26')/cm**3/s*(20*nm)**2*nm*6*u.nanosecond, 1), "(buffer)")

print("\nC8 valence-offset leverage exp(dEv/kT), dEv = 0.22 eV [S]; T not given in source [A]")
for T in (300, 358): print(f"  {T} K: {float(sp.exp(R('0.22')/(8.617333262e-5*T))):.4g}")

print("\nC9 oxide cross-section: shape factor S_f = C'/eps")
ri, t, Q, eps, r = sp.symbols('r_i t Q eps r', positive=True)
dV = sp.integrate(Q/(2*sp.pi*eps*r), (r, ri, ri+t)); Sf = sp.simplify(Q/(eps*dV)); print("  coax S_f =", Sf)
a0 = 20/sp.sqrt(sp.pi); p0 = 40/sp.pi
Sa, Sp = [float(Sf.subs({ri: k, t: 10})) for k in (a0, p0)]
print(f"  equal-area r_i={float(a0):.2f} nm: {Sa:.2f}; equal-perimeter r_i={float(p0):.2f} nm: {Sp:.2f}; planar 4 faces 80/10 = 8.00; two faces 4.00")
def square(n):   # 20 nm square in 40 nm square, one quarter by SOR, h = 10/n nm
    m = 2*n; ph = [[0.]*(m+1) for _ in range(m+1)]
    for i in range(n+1):
        for j in range(n+1): ph[i][j] = 1.
    w = 2/(1+3.14159/m)
    for it in range(20000):
        err = 0.
        for i in range(m):
            for j in range(m):
                if i <= n and j <= n: continue
                l = ph[i-1][j] if i else ph[1][j]; d = ph[i][j-1] if j else ph[i][1]
                new = .25*(l+ph[i+1][j]+d+ph[i][j+1]); de = w*(new-ph[i][j]); ph[i][j] += de; err = max(err, abs(de))
        if err < 1e-10: break
    f = 0.                                        # flux through outer boundary i=m (quarter: 2 sides)
    for j in range(m): f += (ph[m-1][j]-ph[m][j])*(.5 if j == 0 else 1.)
    return 4*2*f
s1, s2, s3 = square(10), square(20), square(40)
print(f"  square-in-square (FD, h=1,0.5,0.25 nm): {s1:.4f} {s2:.4f} {s3:.4f}; analytic 8+4*0.5588 = {8+4*.5588:.3f}")
Sq = 8+4*.5588

print("\nC10 potential change of the wire when p rises by 6.3e17 cm^-3 [S]; eps_ox=3.9, eps_Si=11.7 [A]; poly equipotential, infinite uniform wire (upper bound for this charge)")
dp = R('6.3e17')/cm**3; Ar = (20*nm)**2
dpsi = lambda sf, d=dp: num(q*d*Ar/(R(str(sf))*R('3.9')*e0), V)
cen = lambda k, d=dp: num(q*d*Ar*R(str(k))/(R('11.7')*e0), V)
for n, sf, k in (("all-around square", round(Sq, 3), .0737), ("two-sided 2D slab", 4, .125)):
    print(f"  {n}: oxide {dpsi(sf):.3f} V, + centre {cen(k):.3f} V = {dpsi(sf)+cen(k):.3f} V;  with p=1e18: {(dpsi(sf)+cen(k))/.63:.3f} V")
print("  Fig.4b reading: 0.30 +- 0.03 V at P2 (state 0 -> 1)")
print("  extra positive sheet needed in the all-around case to reach 0.30 V, /q:", f"{(0.30-dpsi(Sq)-cen(.0737))*num(3.9*e0, u.farad/u.meter)*Sq/80e-9/1.602176634e-19*1e-4:.3g} cm^-2")

print("\nC11 write-1 oxide field upper bound: full 5.7 V [S] across 10 nm [S] (no band bending, no body potential) [A]")
Vw = 5.7
for n, k in (("equal-area", float(a0)), ("equal-perimeter", float(p0))):
    L = float(sp.log((k+10)/k)); print(f"  coax {n}: E(r_i) = {Vw/(k*L)*10:.2f}, E(r_o) = {Vw/((k+10)*L)*10:.2f} MV/cm")
print(f"  planar average 5.7 V/10 nm = {Vw/10*10:.2f} MV/cm (reference only)")
print(f"  body at -E_C: Fig.4a E_C(P) about -2.3 eV -> about 2.3 V: equal-area E(r_i) = {2.3/(float(a0)*float(sp.log((float(a0)+10)/float(a0))))*10:.2f} MV/cm")

print("\nC12 half-select levels on a cross-point, half-bias around V_hold [A]; V_LU 1.53, V_LD2 0.76 [S]")
for n, vs in (("write 1", 5.7), ("read", 2.7), ("write 0", -.5)): print(f"  {n}: {0.8+(vs-.8)/2:.2f} V")
print("C13 all-'1' array hold power per 2^30 cells:", num(R('4.5')*pA*R('0.8')*V*2**30, u.watt)*1e3, "mW")
print("C14 written-0 hold current (F) 10^-12.86 =", f"{10**-12.86:.2g} A; quasi-static HRS at 0.8 V (Fig.2a, F) 10^-15.2 = 6.3e-16 A; ratio {10**-12.86/10**-15.2:.0f}")
print("C15 read-1 current at 5.3 ns into the pulse (F) 10^-9.57 =", f"{10**-9.57:.2g} A -> ratio to 1 pA {10**-9.57/1e-12:.0f}")
print("C16 band offsets: 1.12-0.92-0.22 =", round(1.12-.92-.22, 2), "eV conduction-band share (1.12 eV assumed)")
