# Checks for item 2 (SymPy 1.14.0). Inputs marked T = text of the source, F = approximate figure reading (i2_figread.py), E = by eye, A = assumption of this report.
import sympy as sp, mpmath as mp
from sympy.physics.units import convert_to, volt, meter, farad, joule, coulomb, second, ampere, kelvin, eV
R=sp.Rational
def u(expr,vals):  # vals: {sym:(x,ux)}; first-order propagation, independent inputs
    x0={s:v[0] for s,v in vals.items()}
    var=sum((sp.diff(expr,s).subs(x0)*v[1])**2 for s,v in vals.items())
    return float(expr.subs(x0)),float(sp.sqrt(var))
um=R(1,10**6)*meter; A=(50*um)**2; pF=farad*R(1,10**12); fF=farad*R(1,10**15); pJ=joule*R(1,10**12)
print('C1 area',convert_to(A,meter), '= 2500 um^2')
print('C2 read energy, C=3 pF, V=0.5 V [T]:',sp.N(convert_to(R(1,2)*3*pF*(volt/2)**2,joule)/pJ),'pJ (source 0.37)')
for c in (R(3087,100),R(3209,100)):
    C=c*fF/um**2*A; print('C3 C from Fig 6b',c.evalf(5),'fF/um2 [F]:',sp.N(C/pF,4),'pF; ratio to 3 pF',sp.N(C/(3*pF),4),'; read energy',sp.N(convert_to(R(1,2)*C*(volt/2)**2,joule)/pJ,4),'pJ; area for 3 pF',sp.N(3000/c,4),'um2')
eps0=8.8541878188e-12
print('C4 effective eps_r for 32 fF/um2: t=10 nm %.1f, t=11 nm %.1f ; for 3 pF/2500 um2, 11 nm: %.2f'%(0.032*10e-9/eps0,0.032*11e-9/eps0,3e-12/2.5e-9*11e-9/eps0))
Qp,Qn,Ep,En=0.85,0.78,1.19,1.27
print('C5 [F] Fig 3a at 4 K: Q/A = %.1f, %.1f uC/cm2 with A=2500 um2 (Fig 3b 2Pr = %.1f); program energy %.2f-%.2f nJ, i.e. %.0f-%.0f x the quoted 1 pJ; energy density %.2f-%.2f pJ/um2; area for 1 pJ %.1f-%.1f um2'%(Qp*1e-9/2.5e-5*1e6,Qn*1e-9/2.5e-5*1e6,16.4+16.2,Ep,En,Ep*1e3,En*1e3,Ep*1e3/2500,En*1e3/2500,2500/(En*1e3),2500/(Ep*1e3)))
print('C5b simple bound A*2Pr*V at V=1.2..3 V: %.2f..%.2f nJ'%(2.5e-5*32.6e-6*1.2*1e9,2.5e-5*32.6e-6*3*1e9))
print('C5c cycling power, one 3 V loop per 10 us (100 kHz), loop energy of the 1 kHz trace: %.2f mW, %.1f W/cm2'%((Ep+En)*1e-9*1e5*1e3,(Ep+En)*1e-9*1e5/2.5e-5))
a,b,c,d=sp.symbols('a b c d',positive=True)
print('C6 Fig 5a ratio Pr(WU300)/Pr(WU4) [F, +-0.3 each]: %.3f +- %.3f'%u((a+b)/(c+d),{a:(23.9,.3),b:(23.3,.3),c:(16.6,.3),d:(16.0,.3)}),'; 1-1/ratio = %.3f (source: 28 %%)'%(1-32.6/47.2))
print('C7 Fig 7a, 4 K, 0.1 -> 1e9 cycles [F, +-0.15 each]: Pr+ %.3f +- %.3f'%u(b/a-1,{a:(8.7,.15),b:(9.3,.15)}),' |Pr-| %.3f +- %.3f'%u(b/a-1,{a:(8.9,.15),b:(10.4,.15)}),' 2Pr %.3f +- %.3f'%u((b+d)/(a+c)-1,{a:(8.7,.15),b:(9.3,.15),c:(8.9,.15),d:(10.4,.15)}))
print('C7b at 4.5e8: 2Pr change %.3f'%((9.1+9.6)/17.6-1),'; 300 K 0.1 -> 2e6: %.3f'%((16.3+15.5)/42.8-1),'; switched charge ratio 300 K/4 K at start %.2f'%(42.8/17.6),'; time for 1e9 cycles at 100 kHz %.0f s'%(1e9/1e5))
print('C8 Fig 6a last marker 6.3e4 s: log10 =',float(mp.nstr(mp.log10(62713),4)),'; fraction of 1e5 s = %.2f'%(62713/1e5),'; marker +-1.5 px at 56.75 px/decade: %.1e-%.1e s'%(62713*10**(-1.5/56.75),62713*10**(1.5/56.75)))
kB=8.617333262e-5
def Ea(J1,T1,J2,T2): return kB*float(mp.log(J1/J2))/(1/T2-1/T1)
print('C9 leakage 300->4 K at 2.5 V [T]: drop %.2f %%, ratio >= %.0f ; device current %.1f nA -> %.0f pA'%(100*(1-.059/4.13),4.13/.059,4.13*2.5,.059*2500))
print('C9b local apparent Ea at 2.8 V [F]: 300/250 K %.2f eV, 250/200 K %.2f eV'%(Ea(9.37,300,1.24,250),Ea(1.24,250,.55,200)))
print('C9c log10 of exp(-Ea/kT) between 300 K and 4 K for Ea = 0.1, 0.25 eV:',[round(-e/kB*(1/4-1/300)/2.302585,0) for e in(.1,.25)], '; kT/q 300 K %.2f mV, 4 K %.3f mV'%(kB*300e3,kB*4e3))
P,ea,eh,ta,th,V,E0=sp.symbols('P e_a e_h t_a t_h V epsilon_0',positive=True); Ea_,Eh_=sp.symbols('E_a E_h',real=True)
sol=sp.solve([sp.Eq(Eh_*th+Ea_*ta,0),sp.Eq(E0*ea*Ea_,E0*eh*Eh_+P)],[Ea_,Eh_],dict=True)[0]
print('C10 planar FE/Al2O3 at V=0, no interface charge:',{k:sp.simplify(v) for k,v in sol.items()})
num={P:.163,ea:9,eh:30,ta:1e-9,th:1e-8,E0:eps0}
print('C10b P=16.3 uC/cm2 [F], eps 9/30 [A], 1/10 nm [T]: E_Al2O3 %.1f MV/cm, E_HZO %.2f MV/cm'%(float(sol[Ea_].subs(num))/1e8,float(sol[Eh_].subs(num))/1e8),'; sheet density P/q = %.2e cm-2'%(16.3e-6/1.602176634e-19))
print('C11 switching time 78.2 %% lower -> factor %.2f'%(1/(1-.782)))
print('C12 capacitive window at 0 V [F]: %.2f fF/um2 = %.1f %% of the low state; per step for 8 equal levels %.3f fF/um2 = %.2f %%'%(32.09-30.87,100*(32.09-30.87)/30.87,(32.09-30.87)/7,100*(32.09-30.87)/7/30.87))
print('C12b state difference x 2500 um2 [F]: %.2f pF (text: about 3 pF); read energy with C = 3.05 pF, 0.5 V: %.2f pJ'%((32.09-30.87)*2500/1000,.5*(32.09-30.87)*2.5*.25))
def chi2q(p,n): return mp.findroot(lambda x: mp.gammainc(mp.mpf(n)/2,0,x/2,regularized=True)-p,n)
print('C13 sigma from n=10: 95 %% factor %.2f-%.2f (Gaussian, independent pulses)'%(float(mp.sqrt(9/chi2q(.975,9))),float(mp.sqrt(9/chi2q(.025,9)))))
wu={'4x4 4K':(8.9,8.5),'4x8 4K':(24.5,23.6),'4x16 4K':(62.6,36.5),'8x8 4K':(52.9,30.6),'4x4 300K':(31.6,19.3),'4x8 300K':(65.4,24.0),'4x16 300K':(83.4,13.2),'8x8 300K':(82.4,11.9)}
print('C14 error probability [F top - printed increment]: wake-up =',{k:round(v[0]-v[1],1) for k,v in wu.items()})
print('C15 coax: V = int E dr')
r,ri,ro,Q,e=sp.symbols('r r_i r_o Q epsilon',positive=True); x=sp.symbols('x',positive=True)
print('   dV residual',sp.simplify(sp.integrate(Q/(2*sp.pi*e*r),(r,ri,ro))-sp.expand_log(Q/(2*sp.pi*e)*sp.log(ro/ri))))
for v in (R(1,4),R(1,2),1): print('   t/r_in =',v,': E(r_in)/(V/t) = %.3f, E(r_out)/(V/t) = %.3f, ratio %.2f'%(float(v/sp.log(1+v)),float(v/((1+v)*sp.log(1+v))),float(1+v)))
print('C16 average field 3 V: /10 nm %.1f MV/cm, /11 nm %.2f MV/cm (planar, average only)'%(3/10*10,3/11*10))
p3,p4=(23.9+23.3)/2,(16.6+16.0)/2
print('C8b expected +-Pr at 2 V [E: 0.68, 0.47 from Fig 5b]: 300 K %.1f, 4 K %.1f, ratio %.2f ; at 3 V %.1f / %.1f ; WU300 measured at 4 K, 2 V (0.11) %.1f'%(.68*p3,.47*p4,.68*p3/(.47*p4),p3,p4,.11*p3))
