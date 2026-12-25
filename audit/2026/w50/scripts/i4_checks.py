# SymPy checks for item 4 (10.3390/electronics15245842). run: venv_sympy python -I i4_checks.py
import sympy as sp
from math import comb,log,exp,sqrt,pi
print('sympy',sp.__version__)
V,m,s2,k,A=sp.symbols('V m s2 k A',positive=True); u=sp.symbols('u')
# C1 second-order expansion, SI eqs (1),(2): ID=E[I0(V-dV)], ln I0=L
L=sp.Function('L'); x=sp.symbols('x')
I0=sp.exp(L(x)); second=sp.simplify(sp.diff(I0,x,2)/I0)
print('C1 I0\'\'/I0 =',second,' -> ln ID = L + s2/2*(L\'\'+L\'^2)')
corr=sp.diff(s2/2*(sp.diff(L(x),x,2)+sp.diff(L(x),x)**2),x); print('C1 d/dV of correction =',sp.expand(corr))
print('C1 pure exponential: correction to slope =',sp.simplify(corr.subs(L(x),k*x).doit()))
# exact: exponential with gaussian spread keeps slope; shift of the curve at fixed current = mean - s2*k/2 (more negative)
w=sp.symbols('w',real=True); mu=sp.symbols('mu',real=True)
I=sp.simplify(sp.integrate(sp.exp(-(w-mu)**2/(2*s2))/sp.sqrt(2*sp.pi*s2)*sp.exp(k*(V-w)),(w,-sp.oo,sp.oo)))
print('C1 ln I =',sp.expand(sp.log(I),force=True),'; swing 1/slope =',sp.simplify(1/sp.diff(sp.expand(sp.log(I),force=True),V)))
SS=.2; kk=log(10)/SS
for sd in(.1,.2,.3): print('C1 SS 200 mV/dec, sd %.1f V: apparent shift beyond mean = %.3f V'%(sd,-sd**2*kk/2))
# C2 overdrive feedback
Vov=18-4.35; print('C2 overdrive %.2f V; 2 V shift: +%.1f%%'%(Vov,200/Vov))
print('C2 energy rise mean shift 1.4 V linear %.1f%%, 1.8 V square %.1f%%'%(100*1.4/Vov,100*((1+1.8/Vov)**2-1)))
lo=.069/Vov; hi=(1+.090/Vov)**2-1; print('C2 per 0.1 V: energy +%.2f..%.2f%%'%(100*lo,100*hi))
for n,a,b in(('600 V 25C',9.1,9.3),('600 V 75-125C',14.2,21.4),('400 V 25C',9.5,9.7)): print('C2 life factor',n,'%.2f..%.2f'%((1+hi)**-b,(1+lo)**-a))
# C3 Weibull 10-90 width
z=log(-log(.1))-log(-log(.9)); print('C3 ln ratio t90/t10 = %.3f sigma'%z,[round(exp(z*s),2) for s in(.183,.105,.245)],'Weibull shape 1/sigma',[round(1/s,1) for s in(.183,.105,.245)])
print('C3 life factor for the matched-condition SD of shift: 600V/5us/25C SD 0.094 V, 0.751^(0.94)= %.2f'%(.751**.94))
# C4 acceleration per conducting time and per energy
for f in(4.01,4.11,4.35,4.50): print('C4 pulses %.2f -> short-circuit time x7/5 %.2f'%(f,f*7/5))
print('C4 mean power ratio 600/400: 75C %.2f 125C %.2f'%((106.53/5)/(105.24/7),(105.17/5)/(102.08/7)))
# C5 energy mismatch with uncertainty (three-waveform SD, not SEM)
for T,(e6,s6),(e4,s4),ms,R in((75,(106.531,.468),(105.244,.399),(14.2,18.0,15.2),1185/436.5),(125,(105.168,.610),(102.082,.306),(20.8,21.4,12.2),962/284.5)):
    q=e6/e4; uq=q*sqrt((s6/e6)**2+(s4/e4)**2)
    for mm in ms: print('C5 %d C energy ratio %.4f+/-%.4f m=%.1f factor %.2f (%.2f-%.2f) life ratio %.2f -> %.2f'%(T,q,uq,mm,q**mm,(q-uq)**mm,(q+uq)**mm,R,R/q**mm))
# C6 authors' interface-trap estimate for ref [19]
q=1.602177e-19; kT=1.380649e-23*298/q; Cox=3.9*8.8541878e-14/68e-7
print('C6 ln10 kT/q at 298 K = %.1f mV; Cox %.1f nF/cm2; dDit %.2e /cm2/eV; dV %.2f V'%(1e3*log(10)*kT,1e9*Cox,.260*Cox/(q*log(10)*kT),.260/(log(10)*kT)*.24))
# C7 minimum areal charge equivalents not computed: oxide thickness of the tested device not stated
# C8 Table 1 lifetime ratios
print('C8 1185/437=%.2f 962/285=%.2f ; T factors %.2f %.2f'%(1185/437,962/285,1185/962,437/285))
# C9 coaxial background
r,ri,ro,e,Q,t,sig=sp.symbols('r r_i r_o epsilon Q t sigma',positive=True)
print('C9 dV =',sp.simplify(sp.integrate(Q/(2*sp.pi*e*r),(r,ri,ro))))
uu=sp.symbols('u',positive=True); cyl=(2*sp.pi*ri*sig)/(2*sp.pi*e)*sp.log(1+t/ri); print('C9 cylinder/planar =',sp.simplify((cyl/(sig*t/e)).subs(t,uu*ri)),'limit',sp.limit(sp.log(1+uu)/uu,uu,0))
