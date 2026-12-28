# Checks for W52 item 4 (tutorial on P(E) loops). SymPy 1.14.0.
import json, sys, math
import sympy as sp
F=json.load(open(sys.argv[1]))
print('sympy',sp.__version__)
S,E0,f,t,T=sp.symbols('sigma E_m f t T',positive=True)
# C1 leakage charge per half cycle and apparent remanence of the centred loop
tri=2*sp.integrate(S*E0*(4*t/T),(t,0,T/4)); sine=sp.integrate(S*E0*sp.sin(2*sp.pi*t/T),(t,0,T/2))
print('C1 half-cycle charge: triangle',sp.simplify(tri.subs(T,1/f)),' sine',sp.simplify(sine.subs(T,1/f)),' apparent P_r (half of it):',sp.simplify(tri.subs(T,1/f)/2),sp.simplify(sine.subs(T,1/f)/2))
# C2 Landau: remanence, intrinsic coercive field, slope (c=0)
a,b,P,e0=sp.symbols('alpha b P epsilon_0',positive=True)   # a=-alpha below T0
E=-a*P+b*P**3
Ps=sp.sqrt(a/b); Pc=sp.sqrt(a/(3*b)); Ec=-E.subs(P,Pc)
print('C2 E(Ps)=',sp.simplify(E.subs(P,Ps)),' Ec=',sp.simplify(Ec),' Ec/(alpha*Ps)=',sp.simplify(Ec/(a*Ps)),' dE/dP at Ps=',sp.simplify(sp.diff(E,P).subs(P,Ps)))
print('   => Ec = Ps/(3*sqrt(3)*eps0*chi):',sp.simplify(Ec-Ps*sp.diff(E,P).subs(P,Ps)/(3*sp.sqrt(3))))
print('   chi needed for Ec = 1 kV/cm with Ps = 3 uC/cm2: %.0f'%(0.03/(3*math.sqrt(3)*8.8541878188e-12*1e5)))
# C3 PUND
A,B,U,D,sw,ns=sp.symbols('P_p N_p U_p D_p P_r ns',real=True)
print('C3 [(P-U)-(N-D)]/2 with P=2Pr+ns,U=ns,N=-(2Pr+ns),D=-ns :',sp.simplify(((2*sw+ns-ns)-(-(2*sw+ns)+ns))/2))
# C4 trap-only PUND residue: first-order filling fraction F per pulse, survival th=exp(-td/tau)
Fr,th=sp.symbols('F theta',positive=True)
p=Fr; u=(1-Fr*th)*Fr
print('C4 trap only (P-U)/Q_T =',sp.factor(p-u),'; F=1:',sp.simplify((p-u).subs(Fr,1)))
for r in (0.01,0.1,1,3): print('    t_d/tau=%g  theta=%.3f'%(r,math.exp(-r)))
print('    fall by 10 %% needs t_d = %.3f tau; by 90 %% needs %.2f tau'%(-math.log(.9),-math.log(.1)))
# C5 frequency exponents from figure readings, mean |P| at E=0
m=lambda ax,q:sum(abs(v) for v in F[ax][q]['P_at_E0'])/2
def ex(ax,q1,q2): return -math.log(m(ax,q2)/m(ax,q1))/math.log(float(q2)/float(q1))
for ax,qs,n in (('7b',('1.23','123','1230'),'TGS'),('7e',('15','100','1060'),'PZT'),('8b',('60','305','3000'),'banana'),('8d',('505','1000','3000'),'diode circuit')):
    print('C5',n,[round(m(ax,q),4) for q in qs],'n =',[round(ex(ax,qs[i],qs[i+1]),2) for i in range(2)],'overall',round(ex(ax,qs[0],qs[2]),2),' ratio %.1f over f ratio %.1f'%(m(ax,qs[0])/m(ax,qs[2]),float(qs[2])/float(qs[0])))
print('   banana: implied sigma_eff ratio 3 kHz/60 Hz = %.1f'%(50/(m('8b','60')/m('8b','3000'))))
print('   diode circuit with 11 nC/cm2 (by eye) at 505 Hz: n = %.2f'%(math.log(11/m('8d','3000'))/math.log(3000/505)))
# C6 Sawyer-Tower discharge, 1.23 Hz
d=dict((round(x,1),y) for x,y in F['7c_decay']); Em=3.45; fr=1.23
dt=(3.2-1.4)/(4*Em*fr); ds=(math.asin(3.2/Em)-math.asin(1.4/Em))/(2*math.pi*fr); L=math.log(d[1.4]/d[3.2])
print('C6 ln ratio %.3f; triangle dt %.4f s tau %.4f s; sine dt %.4f s tau %.4f s'%(L,dt,dt/L,ds,ds/L))
for n_,ff,p2,p0 in (('5.73 Hz, by eye',5.73,1.48,1.05),('26.6 Hz, by eye',26.6,2.56,2.32)):
    q=2/(4*Em*ff); print('   %s: E 2->0, tau %.3f s'%(n_,q/math.log(p2/p0)))
for tau in (.055,.075): print('   R = tau/470 nF = %.2f MOhm; droop in half period: 123 Hz %.1f %%, 1230 Hz %.2f %%'%(tau/470e-9/1e6,100*(1-math.exp(-1/(246*tau))),100*(1-math.exp(-1/(2460*tau)))))
print('   1 MOhm would give tau %.2f s'%(1e6*470e-9))
ec=lambda ax,q:sum(abs(v) for v in F[ax][q]['E_at_P0'])/2
print('   Ec S-T: 123 Hz %.2f, 1230 Hz %.2f; from current loop %.2f, %.2f; ratio %.2f, %.2f'%(ec('7c','123'),ec('7c','1230'),abs(F['7b']['123']['E_at_P0'][0]),ec('7b','1230'),ec('7c','123')/abs(F['7b']['123']['E_at_P0'][0]),ec('7c','1230')/ec('7b','1230')))
# C7 diode circuit
for q in ('505','1000','3000'):
    up,dn=F['8c_6V'][q]; s=4*12*float(q)
    print('C7 %s Hz: 47 nF would carry %.2f mA; measured at +6 V up %.2f / down %.2f uA; half difference = %.1f pF; mean %.2f uA'%(q,47e-9*s*1e3,up,dn,(up-dn)/2*1e-6/s*1e12,(up+dn)/2))
print('   RC = %.1f s; |Z| of 47 nF at 505 Hz = %.1f kOhm vs 100 MOhm'%(47e-9*1e8,1/(2*math.pi*505*47e-9)/1e3))
# C8 current-peak position
a7,d7=F['7a'],F['7d']
print('C8 TGS peak |E| 123->1230 Hz: %.2f -> %.2f (x%.2f)'%((abs(a7['123'][0])+abs(a7['123'][2]))/2,(abs(a7['1230'][0])+abs(a7['1230'][2]))/2,(abs(a7['1230'][0])+abs(a7['1230'][2]))/(abs(a7['123'][0])+abs(a7['123'][2]))))
print('   PZT negative side 100->1060 Hz: %.0f -> %.0f (x%.2f); positive side: max at %.0f -> %.0f (end of sweep)'%(d7['100'][2],d7['1060'][2],d7['1060'][2]/d7['100'][2],d7['100'][0],d7['1060'][0]))
print('   volts: PZT 500 nm, 150-200 kV/cm = %.1f-%.1f V; TGS 0.5-1 mm at 1 kV/cm = %.0f-%.0f V'%(1.5e5*5e-5,2e5*5e-5,1e3*.05,1e3*.1))
# C9 W50 item 2 readings
for lo,hi,q1,q2 in ((.1,1000,.450,.047),(.1,1,.450,.106),(10,1000,.053,.047)): print('C9 W50 ratio 5, %g-%g Hz: n = %.2f'%(lo,hi,math.log(q1/q2)/math.log(hi/lo)))
# C10 coaxial shell
r,ri,ro,K,Pp,ep,k=sp.symbols('r r_i r_o K P epsilon kappa',positive=True)
Q=sp.symbols('Qp',positive=True)
print('C10 dV =',sp.simplify(sp.integrate(Q/(2*sp.pi*ep*r),(r,ri,ro))))
sol=sp.solve(sp.integrate(sp.expand((K/r-Pp)/ep),(r,ri,ro)),K)[0]
print('   shorted shell, uniform radial P, no free charge inside: Q\'/(2 pi P) =',sp.simplify(sol/Pp),'(log-mean radius)')
g=(k-1)/sp.log(k); print('   limit kappa->1 of r_lm/r_i:',sp.limit(g,k,1))
for x in (1.2,1.5,2): print('   kappa %.1f: r_lm/r_i %.3f, r_lm/r_o %.3f; field ratio inner/outer %.1f'%(x,float(g.subs(k,x)),float(g.subs(k,x)/x),x))
