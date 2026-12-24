"""Item 2 checks (InOx FET NBTI preprint). Printed inputs = text/Table 1 of the source; 'fig' = approximate pixel readings (i2_figread.py)."""
import sympy as sp, math
from sympy import Rational as R
q=1.602176634e-19; e0=8.8541878128e-14; kB=8.617333262e-5   # C, F/cm, eV/K
print("sympy",sp.__version__)
eS,eH,eA,eC=3.9,14.5,5.6,8.9; ND=1e19; tc=2.3e-7
C_S=eS*e0/16e-7; Cst=lambda tH:e0/(tH*1e-7/eH+1e-7/eA); C5,C9=Cst(5),Cst(9)
print("\nC1 areal capacitance uF/cm2: SiO2 %.4f, 5 nm stack %.3f, 9 nm stack %.3f; EOT 5 nm %.2f nm, 9 nm %.2f nm; C5/C_S %.2f, C5/C9 %.2f"%(C_S*1e6,C5*1e6,C9*1e6,3.9*(5/eH+1/eA),3.9*(9/eH+1/eA),C5/C_S,C5/C9))
D=q*ND*tc
print("C2 depletion charge q*ND*t = %.3e C/cm2 = %.2e /cm2; saturated mean channel field = %.3f MV/cm (figure 5b about 0.22)"%(D,ND*tc,D/(2*eC*e0)/1e6))
print("\nC3 closed form EC-EF at z=0+: = -Vg + WF - chi_InOx - D/C (fully depleted, no holes, no trapped charge)")
def dE(Vg,WF,C): return -Vg+WF-4.45-D/C
a,b,c,d=dE(-5,5.15,C_S),dE(-3,5.65,C5),dE(-3,5.65,C9),dE(-3.11,5.65,C9)
print("  SiO2 -5 V %.3f; 5 nm -3 V %.3f; 9 nm -3 V %.3f; 9 nm -3.11 V %.3f eV (figure: about 4.0)"%(a,b,c,d))
print("  matching Vg for 9 nm to 5 nm at -3 V: %.3f V"%(-3-(D/C9-D/C5)))
print("  band gap 2.9 -> EF below EV by %.2f (SiO2), %.2f (5 nm) eV"%(a-2.9,b-2.9))
print("  Vg at which EF reaches EV: SiO2 %.2f V, 5 nm %.2f V"%(-(2.9-0.70+D/C_S),-(2.9-1.20+D/C5)))
print("  dielectric field in this model (same D in all layers), MV/cm: SiO2 %.2f, HfOx %.2f, AlOx %.2f; drop in SiO2 %.2f V, 5 nm stack %.2f V, 9 nm stack %.2f V"%(D/(eS*e0)/1e6,D/(eH*e0)/1e6,D/(eA*e0)/1e6,D/C_S,D/C5,D/C9))
print("  Pt/HfOx electron barrier from Table 1: %.2f eV"%(5.65-2.5))
print("\nC4 onset of depletion: model vs measured (Fig. 4, Fig. 5b)")
print("  model flat part ends (fig): SiO2 -1.15 V, stack +0.85 V, difference 2.00 V; closed form difference at equal EF-EC: %.2f V"%((5.65-D/C5)-(5.15-D/C_S)))
mS={-11:-1.456,-10:-1.339,-9:-1.142}; mH={-11:-0.560,-10:-0.480,-9:-0.379}
for k in mS:
    df=mH[k]-mS[k]; print("  I=1e%d A: measured difference %.2f V; depth below own onset: SiO2 %.2f V, stack %.2f V, deficit of stack %.2f V; stack bias for equal depth %.2f V"%(k,df,-(-5-mS[k]),-(-3-mH[k]),(5+mS[k])-(3+mH[k]),mH[k]-(5+mS[k])))
print("\nC5 the same channel charge expressed in the other stack (mV)")
for name,v in (("stress end, printed",188.9),("25C stress end, printed",30.1),("residual after 1 h recovery, fig 55",55),("fig 75",75)):
    Q=v*1e-3*C_S
    ext=lambda Cg,f: 1/Cg+f*tc/(eC*e0)       # f=0 interface, 0.5 mid (uniform), 1 far surface
    r=[(ext(C5,f)/ext(C_S,f),ext(C9,f)/ext(C_S,f)) for f in (0,.5,1)]
    print("  SiO2 %-36s %6.1f mV -> %.2e /cm2; 5 nm: %s mV; 9 nm: %s mV"%(name,v,Q/q,'/'.join('%.1f'%(v*x[0]) for x in r),'/'.join('%.1f'%(v*x[1]) for x in r)))
print("  (three numbers: charge at gate-side interface / uniform / far surface of the channel)")
for n,v,C in (("5 nm overshoot, fig",69,C5),("9 nm overshoot -3 V, fig",88,C9),("9 nm overshoot -3.11 V, fig",63,C9)):
    N=v*1e-3*C/q; u=N*math.hypot(5/v,0.10); print("  %-28s -%d mV -> %.2e /cm2 (u about %.1e: +-5 mV reading, 10%% capacitance)"%(n,v,N,u))
N5=69e-3*C5/q; Ns=188.9e-3*C_S/q; Nr=[55e-3*C_S/q,75e-3*C_S/q]
print("  ratio of 5 nm overshoot charge to SiO2 stress-end charge %.1f; to SiO2 residual charge %.1f-%.1f"%(N5/Ns,N5/Nr[1],N5/Nr[0]))
x=sp.symbols('x'); 
f=1.0; ext=lambda Cg: 1/Cg+tc/(eC*e0); print("  same ratios, charge at far surface: %.1f; %.1f-%.1f"%(69/ (188.9*ext(C5)/ext(C_S)),69/(75*ext(C5)/ext(C_S)),69/(55*ext(C5)/ext(C_S))))
print("  equal channel charge predicts 9 nm/5 nm overshoot ratio in volts: %.2f (interface) %.2f (uniform) %.2f (far); read %.2f (-3 V), %.2f (-3.11 V)"%(C5/C9,(1/C9+tc/(2*eC*e0))/(1/C5+tc/(2*eC*e0)),ext(C9)/ext(C5),88/69,63/69))
print("\nC6 thickness scaling of the positive part")
t1,t2,n,ep,xx=sp.symbols('t1 t2 n epsilon x',positive=True)
bulk=lambda t: sp.integrate(n*xx/ep,(xx,0,t)); print("  uniform bulk density: dV =",bulk(t1),"-> ratio",sp.simplify(bulk(t2)/bulk(t1)),"=",R(9,5)**2,"= 3.24; sheet at HfOx/AlOx interface: ratio 9/5 = 1.8")
for T,p5,p9 in ((25,3,63.7),(65,34,370.5),(85,73,828.1)):
    M=sp.symbols('M'); s=lambda r: float(sp.solve(sp.Eq(p9+M,r*(p5+M)),M)[0])
    print("  %d C net ratio %.1f; equal hidden negative part needed: %.0f mV (ratio 3.24), %.0f mV (ratio 1.8)"%(T,p9/p5,s(3.24),s(1.8)))
print("  85 C ratio after adding the SiO2-derived negative part (24, 37 mV): %.1f; after adding the read overshoot (69, 88 mV): %.1f"%((828.1+37)/(73+24),(828.1+88)/(73+69)))
print("\nC7 effective read delay: sweep -1 V to 2 V in 0.1 s (range from Fig. 7, 5 nm stack; one linear up-sweep assumed)")
for V in (-0.5,-0.2,0.0,0.2):
    t=100e-9+0.1*(V+1)/3; print("  Vth read at %.1f V: %.1f ms after stress end = %.1f decades longer than 100 ns"%(V,t*1e3,math.log10(t/1e-7)))
print("  alternative range -2 V to 2 V (Fig. 4b, initial curve), one linear up-sweep assumed:")
for V in (-0.5,0.2):
    t=100e-9+0.1*(V+2)/4; print("  Vth read at %.1f V: %.1f ms = %.1f decades longer than 100 ns"%(V,t*1e3,math.log10(t/1e-7)))
print("\nC8 fast loss between stress-end point and 1 s recovery point (85/65/25 C)")
for n,a1,b1 in (("9 nm 85C",828.1,600),("9 nm 65C",370.5,250),("9 nm 25C",63.7,33),("5 nm 85C",73,68)):
    print("  %s: %.0f -> %.0f mV, loss %.0f mV (%.0f%%); if read at 0.02 s: %.0f mV/decade"%(n,a1,b1,a1-b1,100*(a1-b1)/a1,(a1-b1)/math.log10(1/0.02)))
print("  9 nm 85 C 1-10 s: %.0f mV/decade"%(600-443))
print("  illustration only: %.0f mV/decade carried back from 0.02 s to 100 ns (%.1f decades) = %.2f V"%(228.1/math.log10(50),math.log10(0.02/1e-7),228.1/math.log10(50)*math.log10(0.02/1e-7)/1e3))
print("  9 nm 85 C recovery read at 700 s: 198 mV after -3.11 V, 87 mV after -3 V, ratio %.1f"%(198/86.5))
print("\nC9 time dependence (fig)")
pw=lambda t1,v1,t2,v2: math.log(v2/v1)/math.log(t2/t1)
print("  5 nm 85C exponent 100-3600 s %.2f, 1000-3600 s %.2f; 9 nm 85C 100-1000 s %.2f, 1000-3600 s %.2f; 9 nm 65C 1000-3600 s %.2f"%(pw(100,21.3,3600,71.5),pw(1000,51,3600,71.5),pw(100,100,1000,270),pw(1000,270,3600,821.5),pw(1000,134.7,3600,366.7)))
li=lambda t1,v1,t2,v2: 10**(math.log10(t1)+(math.log10(t2)-math.log10(t1))*v1/(v1-v2))
print("  zero crossing (s): 5 nm 85C %.0f; 9 nm 85C %.0f (-3 V), 9 nm 85C %.0f (-3.11 V); 9 nm 65C %.0f; 9 nm 25C %.0f; 5 nm 65C %.0f"%(li(700,5.5,1000,-8.7),li(1500,3,2000,-28.6),li(1500,35.5,2000,-4.5),li(700,13.4,1000,-3.3),li(100,2.4,400,-6.6),li(2000,3.9,2500,-0.7)))
print("  slope at the end, mV per 1000 s (2500-3600 s): 5 nm 85C %.0f; 9 nm 85C %.0f"%((-69+47.7)/1.1,(-88.6+47.6)/1.1))
print("\nC10 two-component form dV = P0 exp(-t/tp) - N0 exp(-t/tn)")
P,N,tp,tn,t=sp.symbols('P0 N0 tau_p tau_n t',positive=True)
F=P*sp.exp(-t/tp)-N*sp.exp(-t/tn)
ts=sp.log(P/N)/(1/tp-1/tn); print("  zero at t* =",ts," check:",sp.simplify(sp.expand_log(sp.log(P)-ts/tp-sp.log(N)+ts/tn,force=True)))
print("  t*>0 needs P0>N0 and tau_p<tau_n; since P(t)>=0, N0 >= N(t) >= |overshoot(t)|")
print("  lower bounds at stress end, 85 C: 5 nm N>=%d, P>=%.0f mV (at least %.0f%% of P is hidden); 9 nm N>=%d, P>=%.0f mV (%.0f%%)"%(69,73+69,100*69/142,88,828+88,100*88/916))
print("\nC11 two-point apparent Ea of the net shift (eV)")
Ea=lambda a,b,T1,T2: kB*math.log(b/a)/(1/(T1+273.15)-1/(T2+273.15))
print("  SiO2 25-85: %.2f; 5 nm 65-85: %.2f; 9 nm 25-65: %.2f, 65-85: %.2f"%(Ea(30.1,188.9,25,85),Ea(34,73,65,85),Ea(63.7,370.5,25,65),Ea(370.5,828.1,65,85)))
print("\nC12 charge needed for the largest shift: 828.1 mV x C9 = %.2e C/cm2 = %.1e /cm2; over 100 um x 50 um and 3600 s = %.1e A (Fig. 4 floor about 1e-13 A)"%(.8281*C9,.8281*C9/q,.8281*C9*100e-4*50e-4/3600))
print("\nC13 recovery bias relative to onset (I=1e-9 A, fig): channel charge at 0 V, C*(0-Von): SiO2 %.2f, stack %.2f uC/cm2"%(C_S*1.142e6,C5*0.379e6))
print("\nC14 coaxial background: line charge lam on a cylinder r_s, gate at r_g > r_s, one dielectric")
rs,h,e,sg=sp.symbols('r_s h epsilon sigma',positive=True)
dV=sg*rs/e*sp.log((rs+h)/rs); pl=sg*h/e
print("  dV =",dV,"; dV/planar -> limit h/r_s->0:",sp.limit(dV/pl,h,0),"; at h/r_s = 1/4, 1/2, 1:",[round(float((dV/pl).subs(h,k*rs)),3) for k in (R(1,4),R(1,2),1)])
print("\nC15 SiO2 device, read from Figs. 6b, 6d (V at fixed current; initial, after stress, after recovery)")
for I,a1,b1,c1 in ((5e-9,-0.96,-1.104,-1.030),(1e-8,-0.805,-0.965,-0.864),(3e-8,-0.448,-0.635,-0.505)):
    print("  I=%.0e A: stress shift %.0f mV, left after recovery %.0f mV (%.0f%% recovered)"%(I,(b1-a1)*1e3,(c1-a1)*1e3,100*(c1-b1)/(a1-b1)))
