# Checks for W50 item 2. usage: python i2_checks.py i2_figread_out.json   (sympy 1.14.0)
import sys, json, math, statistics as st
import sympy as sp
D=json.load(open(sys.argv[1])); e0=8.8541878188e-12; t=136e-9; A1=4200e-12
print('sympy',sp.__version__)
print('C1 series divider, equal thickness and permittivity: V2/V = r/(1+r)')
V,c1,c2,r=sp.symbols('V C1 C2 r',positive=True); v2=sp.simplify((V*c1/(c1+c2)).subs(c1,r*c2)); print('  V2 =',v2)
for R in (1,2,3,5):
    f=R/(1+R); print(f"  r={R}: V2/V {f:.3f}; V2 at 5,10,25,60 V: {[round(f*x,2) for x in (5,10,25,60)]}; V1 at 25,60 V: {[round((1-f)*x,2) for x in (25,60)]}; E2 at 5,25 V: {[round(f*x/t/1e6,1) for x in (5,25)]} MV/m")
print(f"  field at 8 V on 136 nm: {8/t/1e6:.0f} MV/m (only if the SI-3 capacitor has 136 nm)")
print('C2 Fig. 2g: least squares Qr vs A2')
g=D['2g']; ar=[840,1400,2100,4200]; q=[y for _,y in g]; n=4; mx=sum(ar)/n; my=sum(q)/n
b=sum((x-mx)*(y-my) for x,y in zip(ar,q))/sum((x-mx)**2 for x in ar); a=my-b*mx
print(f"  areas read {[x for x,_ in g]}; Qr {q}; slope {b*1e2*1:.4f} nC/100um2 = {b*1e-9/1e-8*1e6:.2f} uC/cm2; intercept {a:.4f} nC; Qr/A2 {[round(y*1e-9/(x*1e-8)*1e6,2) for x,y in zip(ar,q)]} uC/cm2")
print('C3 linear slope of the upper branch (0 -> 60 V), Fig. 2d, 1000 Hz')
s=[(h-l)/60*1e3 for l,h in zip(D['2d_0V'],D['2d_60V'])]; x=[1/(1+R) for R in (1,2,3,5)]; mx=sum(x)/4; ms=sum(s)/4
C0=sum((u-mx)*(w-ms) for u,w in zip(x,s))/sum((u-mx)**2 for u in x); Cp=ms-C0*mx
print(f"  slopes {[round(k,2) for k in s]} pF; fit Cp + C0/(1+r): C0 = {C0:.2f} pF (one 4200 um2 capacitor), Cp = {Cp:.2f} pF; eps_r = {C0*1e-12*t/(A1*e0):.1f}; residuals {[round(w-Cp-C0*u,2) for u,w in zip(x,s)]}")
err=math.sqrt(2)*(1/225.6)/60*1e3; print(f"  1 px = {1/225.6*1e3:.1f} pC -> slope error {err:.2f} pF -> C0 error about {err/math.sqrt(sum((u-mx)**2 for u in x)):.2f} pF")
Cmax=2*s[0]; print(f"  upper bound with no parallel path: C0 <= 2*slope(r=1) = {Cmax:.1f} pF")
print('C4 charge on C1 at remanence (series, neutral floating gate: Q1 = Q2)')
for R,qr in zip((2,3,5),(q[2],q[1],q[0])):
    print(f"  r={R}: Qr/A1 = {qr*1e-9/(A1*1e4)*1e6:.2f} uC/cm2; V1 if C1 were linear = Qr/C1 = {qr*1e3/C0:.0f} V (C0), {qr*1e3/Cmax:.1f} V (upper-bound C)")
print('C5 external Qr that a linear C1 can hold after full leakage through C2, at 60 V')
print(f"  C1*60 V = {C0*60e-3:.2f} nC (C0), {Cmax*60e-3:.2f} nC (bound); switched polarization of C1 area = {7.33e-6*A1*1e4*1e9:.2f} nC (7.33 uC/cm2), measured r=1: {q[3]:.2f} nC; r=5 at 0.1 Hz: {D['2i'][0][1]:.2f} nC")
print('C6 Fig. 2h,i'); h=[y for _,y in D['2h']]; k=[y for _,y in D['2i']]
print(f"  r=2: {D['2h']} mean {st.mean(h):.3f}, sd {st.stdev(h):.3f}, range {min(h):.3f}-{max(h):.3f}"); base=st.mean(k[-2:])
print(f"  r=5: {D['2i']} excess over 10-1000 Hz mean: {[round(y-base,3) for y in k[:4]]}; half period {[round(.5/f,2) for f in (.1,.2,.5,1,10,1000)]} s; Qr ratio 0.1/1000 Hz {k[0]/k[-1]:.1f}")
print('C7 floating-gate charge equivalent to a window: Q = MW*C2')
for R,m in ((2,D['3_MW_r2'][0]),(5,D['3_MW_r5'][0])): print(f"  r={R}: MW {m} V -> {m*C0/R:.1f} pC (C0), {m*Cmax/R:.1f} pC (bound)")
print('C8 programming, Fig. 3d-f ON/OFF at 10 ms, 1 ms, 500 us, 50 us')
for R in (2,3,5):
    o=D[f'3_onoff_r{R}']; print(f"  r={R}: {[float('%.2g'%(u/w)) for u,w in o]}; ON(10 ms)/ON(50 us) = {o[0][0]/o[3][0]:.0f}")
print('  hand reading, SI-7: MFS 10 ms 3.5e-7/1.1e-11, 50 us 2.7e-8/1e-11 ->',f"{3.5e-7/1.1e-11:.1g}, {2.7e-8/1e-11:.1g}; ON ratio {3.5e-7/2.7e-8:.0f}",'; MIMIS r=5: 1.5e-8/2e-11, 5.7e-10/2e-11, 3.0e-11/2.3e-11, 2.6e-11/2.0e-11 ->',[float('%.2g'%z) for z in (1.5e-8/2e-11,5.7e-10/2e-11,3/2.3,2.6/2)])
print('C9 window vs temperature, Fig. 3g-i (300,320,340,360,400,300 K)')
for R in (2,3,5): m=D[f'3_MW_r{R}']; print(f"  r={R}: {m}; 400 K / 300 K = {m[4]/m[0]:.2f}"+('  (400 K value is the drawn box, no bar visible: < 1 V)' if R==2 else ''))
print('  MIMIS r=5 window at 1e-9 A, SI-11b, hand reading: (704-560)/16.8 px/V = %.1f V'%((704-560)/16.8))
print('C10 cycling, SI-16, window at 1e-9 A, hand reading (20 V = 72.5 px):',{k:round(v/72.5*20,0) for k,v in {'r=3 1e5':148-45,'r=3 1e6':377-335,'r=5 1e5':1338-1228,'r=5 1e6':1550-1510}.items()},'V')
print('C11 nonlinearity'); P,x_,A=sp.symbols('P x A',positive=True); al=sp.Rational(3,1000); As=sp.solve(sp.Eq(sp.Float(1.726)/(A+sp.Float(0.162)),al),A)[0]; print(f"  A(alpha=0.003) = {float(As):.0f}; A(0.29) = {1.726/.29-.162:.1f}; A(0.0088) = {1.726/.0088-.162:.0f} pulses")
u=sp.symbols('u',positive=True); K=sp.symbols('K',positive=True); fn=(1-sp.exp(-K*u))/(1-sp.exp(-K))-u; us=sp.solve(sp.diff(fn,u),u)[0]
print('  max deviation from a line, small K:',sp.series(sp.simplify(fn.subs(u,us)),K,0,2))
for lab,a_,N in (('0.003',.003,68),('0.0088',.0088,68),('MFS 0.29',.29,25)):
    kk=N/(1.726/a_-.162); print(f"  alpha {lab}, {N} pulses: K = {kk:.3f}, max deviation {float(fn.subs({K:kk,u:us.subs(K,kk)}))*100:.1f} % of range")
w=D['SI17_alpha']; print(f"  SI-17d: LTP {w[0]} mean {st.mean(w[0]):.4f}, range {min(w[0])}-{max(w[0])}; LTD {w[1]} mean {st.mean(w[1]):.4f}, range {min(w[1])}-{max(w[1])}; |LTP| <= 0.003 in {sum(z<=.003 for z in w[0])}/15, |LTD| in {sum(z<=.003 for z in w[1])}/15")
print(f"  asymmetry |0.003-(-0.003)| = {0.006}")
print(f"C12 sigma/mu: HCS {2.31111e-7/.58e-6:.3f}, LCS {1.46445e-11/.071e-9:.3f}; tested fraction 108/500 = {108/500:.3f}")
print('C13 coaxial background'); Q,e,ri,ro,rr,sg,T=sp.symbols('Q epsilon r_i r_o r sigma t',positive=True)
print('  dV =',sp.simplify(sp.integrate(Q/(2*sp.pi*e*rr),(rr,ri,ro)))); U=sp.symbols('U',positive=True)
sh=sp.integrate(sg*ri/(e*rr),(rr,ri,ri*(1+U))); print('  sheet shift / planar =',sp.simplify(sh/(sg*U*ri/e)),'; limit U->0:',sp.limit(sp.log(1+U)/U,U,0))
L=sp.symbols('L',positive=True); C2=2*sp.pi*e*L/sp.log(ro/ri); print('  floating-shell charge Q_F: gate-referred shift = Q_F/C_outer =',sp.simplify(Q/C2))
