# Checks for item 3 (AlScN ferroelectric-diode crossbar, arXiv v1). Inputs: numbers printed in the source,
# or figure readings listed in i3_figread_out.txt. No data are created here.
import sympy as sp, math
from sympy.physics.units import convert_to, coulomb, meter, volt, joule, farad
R=sp.Rational
print('sympy',sp.__version__)
eps0=8.8541878188e-12; q=1.602176634e-19; kB=1.380649e-23

print('\nC1 geometry and density')
for dn in (200,100,5000): print(f'  d={dn} nm: area {math.pi*(dn/2000)**2:.5f} um2')
print('  area ratio (5 um/200 nm)^2 =',R(5000,200)**2)
for F in (200,100): print(f'  4F2 at F={F} nm: {1/(4*(F*1e-6)**2)/1e6:.2f} Mbit/mm2')
print('  as-built 8 um line pitch: %.0f bit/mm2 ; projected/as-built = %.0f'%(1/(8e-3)**2,(8/0.4)**2))
print('  283/16384 = %.2f %%'%(28300/16384))

print('\nC2 read margin M=(1-1/r)/(1+(N-1)/NL) as printed in the introduction')
N,NL,r,M=sp.symbols('N NL r M',positive=True)
marg=(1-1/r)/(1+(N-1)/NL)
nl=sp.solve(sp.Eq(marg,M),NL)[0]; nn=sp.solve(sp.Eq(marg,M),N)[0]
print('  NL needed:',sp.simplify(nl)); print('  N allowed:',sp.simplify(nn))
for n in (26,128,512): print(f'  N={n}: NL needed (M=0.1) r=42.8: {float(nl.subs({N:n,M:R(1,10),r:42.8})):.1f} ; r->inf: {float(sp.limit(nl.subs({N:n,M:R(1,10)}),r,sp.oo)):.1f}')
for x in (22,60.8,37.1): print(f'  if RR={x} is used as NL: N allowed = {float(nn.subs({NL:x,M:R(1,10),r:42.8})):.0f}')
print('  margin at N=26, NL=22, r=42.8: %.2f ; at N=128: %.2f'%(marg.subs({N:26,NL:22,r:42.8}),marg.subs({N:128,NL:22,r:42.8})))
print('  alternative: floating lines, sneak limited by (N-1)^2 reverse cells: M=(1-1/r)/(1+(N-1)^2/RR)')
m2=(1-1/r)/(1+(N-1)**2/NL)
k=(1-1/42.8)/.1-1
for x in (22,60.8): print(f'   RR={x}: N = {1+math.sqrt(k*x):.0f}')
print('   RR needed for N=26: %.0f ; for N=128: %.0f (%.0fx of 22)'%(25**2/k,127**2/k,127**2/k/22))

print('\nC3 statistics of the 283 cells (log-normal reading)')
for lab,mean,sd,med in (('ON/OFF',42.8,33.2,35.6),('RR',60.8,74.2,37.1)):
    cv=sd/mean; s1=math.sqrt(math.log(1+cv*cv)); s2=math.sqrt(2*math.log(mean/med)); mu=math.log(med)
    F=lambda s:.5*math.erfc(mu/s/math.sqrt(2))
    print(f'  {lab}: CV {cv:.2f}; sigma_ln {s1:.2f} (CV) {s2:.2f} (mean/median); harmonic mean {mean/(1+cv*cv):.1f} (CV) {med**2/mean:.1f} (median); P(<1) {F(s1):.1e} / {F(s2):.1e} -> expected cells in 283: {283*F(s1):.3f} / {283*F(s2):.3f}; SEM {sd/math.sqrt(283):.1f}')
low=[.78,1.71]; print('  share of sum(1/RR) carried by the lowest marker RR=0.78 if the harmonic mean is 22: %.0f %%'%(100*(1/.78)/(283/22)))
H=[(-12.62,3),(-12.47,3),(-12.32,12),(-12.17,19),(-12.01,30),(-11.86,60),(-11.71,56),(-11.56,43),(-11.40,39),(-11.25,14),(-11.10,5)]
off=H[1:]+[(-10.94,2)]; on=[(-10.94,2),(-10.79,2),(-10.64,5),(-10.49,41),(-10.33,53),(-10.18,82),(-10.03,56),(-9.87,21),(-9.72,13),(-9.57,4),(-9.42,2),(-9.26,1)]
st=[]
for lab,h in (('OFF',off),('ON',on)):
    n=sum(c for _,c in h); m=sum((x+.0765)*c for x,c in h)/n; s=math.sqrt(sum(c*(x+.0765-m)**2 for x,c in h)/(n-1)); st.append((m,s,n)); print(f'  {lab} histogram: n={n}, log10 mean {m:.2f}, sd {s:.2f} decade')
(mo,so,_),(mn,sn,_)=st; z=(mn-mo)/(so+sn); p=.5*math.erfc(z/math.sqrt(2))
print('  fixed reference at equal z: z=%.2f, tail per state %.1e -> 283: %.2f cells, 16384: %.0f cells (normal in log10; illustration)'%(z,p,p*283,p*16384))
print('  weakest ON 1.05e-11 / strongest OFF 8.3e-12 = %.2f'%(1.05e-11/8.3e-12))

print('\nC4 energy')
for dn in (200,100): print(f'  16 pJ/um2 x area(d={dn}) = {16*math.pi*(dn/2000)**2:.3f} pJ')
f=lambda P,E,t: float(convert_to(P*R(1,100)*coulomb/meter**2*E*10**8*volt/meter*t*R(1,10**9)*meter,joule)/ (joule/meter**2)) if False else P*1e-2*E*1e8*t*1e-9
for P,E in ((200,5),(200,7),(270,7)): print(f'  2Pr*Ec*t, 2Pr={P} uC/cm2, Ec={E} MV/cm, 10 nm: {f(P,E,10):.1f} J/m2 = pJ/um2')
A=math.pi*25.0
print('  area r=5 um: %.1f um2 ; VI integral 872 pJ, 1148 pJ -> %.1f, %.1f pJ/um2'%(A,872/A,1148/A))
for lab,Q in (('P-U',30),('N-D',56)):
    for a in (A,55): print(f'  {lab} {Q} pC over {a:.1f} um2: {Q*1e-12/(a*1e-8)*1e6:.0f} uC/cm2 = {Q*1e-4/a*1e6/200:.2f} / {Q*1e-4/a*1e6/270:.2f} of 2Pr 200/270')
print('  peak pulse voltage 5.7-5.9 V on 10 nm = 5.7-5.9 MV/cm, against Ec about 7 MV/cm at 10 kHz')
print('  min. write energy 2Pr*A*V for a 200 nm cell at 17.5 V, 2Pr=200: %.2f pJ'%(2*math.pi*(1e-7)**2*17.5*1e12))

print('\nC5 permittivity from C-V (about 1.8 pF, assuming r=5 um and 10 nm AlScN only)')
er=1.8e-12*10e-9/(eps0*A*1e-12); print('  eps_r = %.0f'%er)

print('\nC6 MFIM voltage division (planar layers, no interface charge): E_FE = (V - P t_IL/eps_IL)/(t_FE + t_IL eps_FE/eps_IL)')
V,P,tf,ti,ef,ei,Ef,Ei,sg=sp.symbols('V P t_F t_I e_F e_I E_F E_I sigma')
sol=sp.solve([sp.Eq(Ef*tf+Ei*ti,V),sp.Eq(ei*Ei-(ef*Ef+P),sg)],[Ef,Ei],dict=True)[0]
print('  E_F =',sp.simplify(sol[Ef])); 
chk=sp.simplify(sol[Ef]-(V-(P+sg)*ti/ei)/(tf+ti*ef/ei)); print('  residual of printed form with sigma:',chk)
num={tf:10e-9,ti:4e-9,ef:20*eps0,ei:20*eps0}
print('  illustration eps_F=eps_I=20: linear share of V on FE = %.2f'%float((sol[Ef].subs({P:0,sg:0})*tf/V).subs(num)))
for v in (5,6,9,17.5): print(f'   V={v}: linear E_FE = {float(sol[Ef].subs({P:0,sg:0,V:v}).subs(num))/1e8:.1f} MV/cm')
print('  uncompensated Pr=100 uC/cm2: field step across IL P/eps_IL = %.0f MV/cm -> needs compensation charge'%(1/(20*eps0)/1e8))
print('  depolarization field at V=0 without compensation: %.0f MV/cm (Pr=100, eps 20/20)'%(float(sol[Ef].subs({P:1,sg:0,V:0}).subs(num))/1e8))

print('\nC7 field slope of the transport fits, ln ratio against sqrt(E); eps_r implied')
b=lambda k:math.sqrt(q/(k*math.pi*eps0))
for d_ in (10e-9,14e-9):
    s=lambda v:math.sqrt(v/d_); kT=kB*300/q
    te=math.log(1.75e-12/2.1e-13)   # drawn HRS fit line, about 4.5 V / 0.25 V
    pf=math.log((3.2e-9/7)/(7.9e-12/3)) # LRS mids 7 V / 3 V
    print(f'  d={d_*1e9:.0f} nm: HRS thermionic eps_r = {(b(4)*(s(4.5)-s(.25))/kT/te)**2:.0f} ; LRS Poole-Frenkel eps_r = {(b(1)*(s(7)-s(3))/kT/pf)**2:.0f}')

print('\nC8 write map (Fig. 3l): voltage for ON/OFF = 100, log interpolation of colour readings')
D={1:((14.0,46.8),(14.5,129.2)),10:((16.0,75.9),(16.5,190.3)),50:((17.0,40.5),(17.5,117.3)),100:((17.5,40.5),(18.0,117.3))}
W={}
for F_,((v1,a),(v2,c)) in D.items(): W[F_]=v1+(v2-v1)*(2-math.log10(a))/(math.log10(c)-math.log10(a)); print(f'  {F_} kHz: {W[F_]:.2f} V')
print('  shift 1->10 kHz %.2f V, 10->100 kHz %.2f V per decade'%(W[10]-W[1],W[100]-W[10]))
print('  50 ns -> 20 MHz ; 20 MHz / 10-50 kHz =',20e6/50e3,'-',20e6/10e3)

print('\nC9 retention')
yr=3.15e8; print('  decades from 5e4 s to 3.15e8 s: %.2f'%math.log10(yr/5e4))
sl=math.log10(5.21e-10/2.03e-10)/math.log10(6.7e8/1.1e5); print('  drawn LRS line slope: -%.3f decade per decade ; at 3.15e8 s: %.2e A ; window vs HRS 1.10e-12: %.0f'%(sl,5.21e-10*(yr/1.1e5)**-sl,5.21e-10*(yr/1.1e5)**-sl/1.10e-12))
print('  LRS 1.17e-9 -> 5.9e-10 A (3 s -> 5e4 s): -%.3f per decade'%(math.log10(1.17/.59)/math.log10(5e4/3)))
print('  mean level factor 100^(1/7) = %.2f ; read (Fig. 5a): 1.44 1.37 1.43 3.19 2.53 2.23 1.98, product %.0f'%(100**(1/7),1.44*1.37*1.43*3.19*2.53*2.23*1.98))
print('  window Fig. 5a %.0f ; Fig. 5b start %.0f, end %.0f'%(9.58e-9/9.46e-11,1.17e-9/1.2e-12,5.9e-10/1.1e-12))
print('  lowest level 5a / HRS 5b = %.0f ; highest 5a / LRS 5b = %.0f'%(9.46e-11/1.1e-12,9.58e-9/1.17e-9))

print('\nC10 current floor: 8e-13 A divided by area, mA/cm2')
for dn in (1000,200,100): a=math.pi*(dn*1e-7/2)**2; print(f'  d={dn} nm: {8e-13/a*1e3:.2g}')

print('\nC11 cycling loss of P-U / N-D (Fig. 2f)')
for lab,a,c in (('high +',262,137),('high -',256,254),('mid +',129,34),('mid -',188,75),('low +',59,8),('low -',102,17)): print(f'  {lab}: {100*(1-c/a):.0f} %')

print('\nC12 inference numbers: 92.16-91.70 = %.2f ; seed SD 0.12, 0.14 ; SE of difference (n=5, unpaired) %.2f'%(92.16-91.70,math.sqrt((.12**2+.14**2)/5)))

print('\nC13 coaxial background')
x=sp.symbols('x',positive=True); g=x/sp.log(1+x)
print('  E(rin)/(V/t) =',g,'; x=0.5: %.3f ; outer %.3f'%(g.subs(x,.5),(g/(1+x)).subs(x,.5)))
Q,rr,ri,ro,e=sp.symbols("Q r r_i r_o epsilon",positive=True); print('  dV =',sp.simplify(sp.integrate(Q/(2*sp.pi*e*rr),(rr,ri,ro))))
print('  white cells in supporting map 9/64 = %.0f %%'%(900/64))

print('\nC14 coaxial ferroelectric layer with uniform radial polarization P (background)')
Pp=sp.symbols('P',positive=True)
E_=(Q/(2*sp.pi*rr)-Pp)/e
print('  dV_FE =',sp.expand(sp.integrate(sp.expand(E_),(rr,ri,ro))))
print('  bound volume charge -div(P) =',sp.simplify(-sp.diff(rr*Pp,rr)/rr),' (zero in planar)')
print('  displacement check: (1/r)d(r(eps E+P))/dr =',sp.simplify(sp.diff(rr*(e*E_+Pp),rr)/rr))

print('\nC15 read bias against HRS onset (supporting Fig. 1 readings)')
print('  HRS slope 2.5-4.5 V: %.2f decade/V ; 4.5-6 V: %.2f decade/V'%(math.log10(2.2e-12/6.3e-13)/2,math.log10(7.9e-11/2.2e-12)/1.5))
print('  HRS at 6 V in sweep / HRS in Fig. 5b = %.0f ; LRS at 6 V in sweep / LRS start in Fig. 5b = %.2f'%(7.9e-11/1.1e-12,1.0e-9/1.17e-9))
