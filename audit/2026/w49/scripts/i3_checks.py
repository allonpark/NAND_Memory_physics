# Checks for item 3. Run: venv python (sympy 1.14.0) -I i3_checks.py
import sympy as sp, mpmath as mp, statistics as st, math, itertools
print("sympy",sp.__version__)
E,T,x=sp.symbols('E T x',positive=True); j=sp.symbols('j',integer=True,positive=True)
print("\nC1 single-site sum and polarizon number")
a=(1-E)/T; b=(1+E)/T
Zb=1+1/(sp.exp(a)-1)+1/(sp.exp(b)-1)
om=sp.sinh(E/T)/(sp.cosh(1/T)-sp.cosh(E/T))
d=T*sp.diff(sp.log(Zb),E)-om
print("  T dlogZ/dE - omega =",sp.simplify(d.rewrite(sp.exp)), "| numeric",[sp.N(d.subs({E:.3,T:.4}),5),sp.N(d.subs({E:.8,T:3}),5)])
phi=(sp.cosh(1/T)*sp.cosh(E/T)-1)/(sp.cosh(1/T)-sp.cosh(E/T))**2
print("  T domega/dE - varphi =",sp.simplify((T*sp.diff(om,E)-phi).rewrite(sp.exp)))
y=sp.symbols('y',positive=True)
print("  T>>1: omega/T ->",sp.simplify(sp.limit((y*om.subs(T,1/y)),y,0)))
print("  0<=E<1 needed for the geometric series; omega->oo as E->1:",sp.limit(om.subs(T,1),E,1,'-'))

print("\nC2 BaTiO3 parameter set (SI-Figs. 2, 3)")
kB=1.380649e-23; e0=8.8541878128e-12; Tk=300.; xi=1e-9; Eb=34e6; pb=4e-7*1e-6/1e-6; chi=100.
vc=xi**3; Th=kB*Tk/(vc*pb*Eb); print("  pb* = 4e-7 uC/mm2 = %.1e C/m2 ; dipole pb*vc = %.2e C m = %.2e e*Angstrom"%(pb,pb*vc,pb*vc/1.602176634e-19/1e-10))
print("  T_hat(300K)=%.3e ; at -50,+50 C: %.2e %.2e"%(Th,Th*223.15/300,Th*323.15/300))
def omf(e,t): return mp.sinh(e/t)/(mp.cosh(1/mp.mpf(t))-mp.cosh(e/mp.mpf(t)))
mp.mp.dps=40
def pol(e): return chi*e0*e*Eb, float(pb*omf(mp.mpf(e),mp.mpf(Th)))
for e in (0.5,): print("  E/EBr=%.2f (%.0f kV/mm): p_nb=%.4f p_b=%.4f total=%.4f C/m2 (=uC/mm2)"%(e,e*34,*pol(e),sum(pol(e))))
e19=mp.findroot(lambda e: chi*e0*e*Eb+pb*omf(e,mp.mpf(Th))-0.19,0.5); print("  p=0.19 reached at E/EBr=%.4f -> %.2f kV/mm"%(float(e19),float(e19)*34))
pbth=0.19-chi*e0*float(e19)*Eb; ph=12e6*pbth
e19l=mp.findroot(lambda e: chi*e0*e*Eb+pb*omf(e-12e6*(0.19-chi*e0*e*Eb)/Eb,mp.mpf(Th))-0.19,0.55); print("  local-interaction case (12 m/uF): E/EBr=%.4f -> %.2f kV/mm ; phi=%.2f kV/mm"%(float(e19l),float(e19l)*34,12e6*(0.19-chi*e0*float(e19l)*Eb)/1e6))
print("  pb* changed x100 and /100 at fixed E/EBr=0.5: p_b =",[round(float(pb*f*omf(mp.mpf('0.5'),mp.mpf(Th/f))),5) for f in (100,1,.01)],"C/m2 ; limit 2kT/(vc EBr) *e/(1-e^2) = %.5f"%(2*kB*Tk/(vc*Eb)*.5/.75))
ee=lambda e,t: chi*(1+pb/(chi*e0*Eb*t)*float((mp.cosh(1/mp.mpf(t))*mp.cosh(e/mp.mpf(t))-1)/(mp.cosh(1/mp.mpf(t))-mp.cosh(e/mp.mpf(t)))**2))+1
print("  eps_eff at E=0: %.0f (-50C) %.0f (300K) %.0f (50C); E/EBr=0.5, 300K: %.0f"%(ee(0,Th*223.15/300),ee(0,Th),ee(0,Th*323.15/300),ee(.5,Th)))

print("\nC3 local log-slope of E = Einf + A lam^(-2s)")
A,Ei,s,l=sp.symbols('A E_inf s lambda',positive=True); L=sp.symbols('L',real=True)
f=Ei+A*sp.exp(-2*s*L); sl=sp.simplify(sp.diff(sp.log(f),L)); cur=sp.factor(sp.simplify(sp.diff(sp.log(f),L,2)))
print("  slope =",sl," ; L->-oo (thin):",sp.limit(sl.subs({A:1,Ei:1,s:sp.Rational(1,4)}),L,-sp.oo)," (=-2s for s=1/4) ; L->oo:",sp.limit(sl.subs({A:1,Ei:1,s:sp.Rational(1,4)}),L,sp.oo))
print("  curvature d2logE/dlog2 =",cur,">0 (convex)")
print("  fitted slope m gives 2s = |m|/(1-Einf/E): for |m|=0.45 and Einf/E=0, .25, .5 ->",[round(.45/(1-r),3) for r in (0,.25,.5)])

print("\nC4 volume average of the nonlocal part: sum_ij J_ij (r_j - r_i), J symmetric, 5 sites")
r=sp.symbols('r0:5'); J={}
for i in range(5):
    for k in range(i+1,5): J[i,k]=J[k,i]=sp.Symbol(f'J{i}{k}')
print("  =",sp.expand(sum(J[i,k]*(r[k]-r[i]) for i in range(5) for k in range(5) if i!=k)))
print("  trace of J with zero diagonal = 0 -> eigenvalues of 2x2 example [[0,1],[1,0]]:",list(sp.Matrix([[0,1],[1,0]]).eigenvals()))

print("\nC5 Table I (source SI)")
tab={'BaTiO3 N':(3.604,'c'),'BaTiO3 M':(3.505,'c'),'BaTiO3 S':(3.041,'c'),'TiO2 L':(2.975,'c'),'TiO2 N':(3.397,'c'),'TiO2 C':(3.329,'c'),'Al2O3 N':(3.450,'c'),'Al2O3 K':(3.071,'c'),'Al2O3 Li':(3.006,'c'),'Al2O3 DW':(3.032,'c'),'Al2O3 St':(3.357,'c'),'Al2O3 D1':(3.321,'c'),'Al2O3 D3':(3.459,'c'),'Al2O3 D5':(3.442,'c'),'SrTiO3':(3.008,'c'),
'dia p':(3.343,'o'),'dia h':(3.158,'o'),'paper':(3.046,'o'),'PMMA H':(3.424,'h'),'PMMA N':(2.857,'h'),'PS B':(3.397,'h'),'PS Br':(3.158,'h'),'PS N':(3.071,'h'),'PVC':(3.587,'h'),
'PE':(3.375,'s'),'VHB c':(3.775,'s'),'VHB 50':(3.278,'s'),'VHB 5':(3.423,'s'),'VHB K':(3.704,'s'),'Zru c':(3.710,'s'),'Zru 50':(3.365,'s'),'PTFE':(4.332,'s')}
print("  entries",len(tab),"; s range (alpha>=3): %.3f-%.3f"%(min((v[0]-3)/2 for v in tab.values() if v[0]>=3),max((v[0]-3)/2 for v in tab.values())))
srt=sorted(v[0] for v in tab.values()); print("  three largest",srt[-3:],"; below 3:",[k for k,v in tab.items() if v[0]<3])
for g,n in (('c','ceramics'),('h','hard polymers'),('s','soft polymers')):
    v=[t[0] for t in tab.values() if t[1]==g]; print("  %s n=%d median %.3f"%(n,len(v),st.median(v)))
thin=['BaTiO3 S','TiO2 L','Al2O3 K','Al2O3 Li','Al2O3 DW','SrTiO3']; thick=[k for k,v in tab.items() if v[1]=='c' and k not in thin]
print("  ceramics below 1 um:",[(k,tab[k][0]) for k in thin],"\n  ceramics above 1 um: n=%d range %.3f-%.3f median %.3f"%(len(thick),min(tab[k][0] for k in thick),max(tab[k][0] for k in thick),st.median(tab[k][0] for k in thick)))
print("  soft without PTFE: median %.3f"%st.median(v[0] for k,v in tab.items() if v[1]=='s' and k!='PTFE'))
print("  Weibull thickness exponent equivalent 1/(2s): alpha 3.450 -> %.2f ; 3.071 -> %.1f ; 3.006 -> %.0f ; 4.332 -> %.2f"%tuple(1/(q-3) for q in (3.450,3.071,3.006,4.332)))

print("\nC6 log-log fits of digitised Fig. 3 markers (x: 1e-4 mm at 804.6 px, 1 mm at 1619.3 px; y: 1e3 at 78, 10 at 1137.6 kV/mm)")
X=lambda p:-4+(p-804.6)/((1619.3-804.6)/4); Y=lambda q:3-(q-78)/((1137.6-78)/2)
S={'TiO2 Lee':([(601.3,445.5),(636,445.6),(674,442),(699,440)],2.975),
'SrTiO3 Baumert':([(758.5,351.8),(820.7,378.4),(820.7,327.5)],3.008),
'Al2O3 Li':([(599.2,194),(661,194),(698,194),(723,198)],3.006),
'Al2O3 Kolodzey':([(806.6,217),(806.6,234.5),(932.5,250.8)],3.071),
'PMMA Neusel':([(861.8,350),(940.9,400.4),(1001,302.2),(1057,297)],2.857),
'PS Neusel':([(864.2,361.5),(998,403),(1086,401)],3.071),
'BaTiO3 Neusel':([(1530,1067),(1609.5,1218),(1665.3,1278.2)],3.604),
'PTFE Kim':([(799,606),(836.7,749),(870,888),(951.5,1195),(990.4,1280),(1021,1363.5)],4.332),
'PE Oakes':([(1254.2,266.4),(1314,236.5),(1375,297),(1411,334),(1434.4,307.9),(1472,401),(1498,453),(1516.5,483),(1531.4,519.2)],3.375),
'Diamond poly':([(839.4,294.1),(899,295.5),(961,305.5),(978,322),(1021.7,365.6),(1054.3,466.2),(1077.4,525.1),(1105.1,514.6),(1173,518)],3.343)}
def tcrit(df): return float(mp.findroot(lambda t: mp.betainc(df/2.,.5,0,df/(df+t*t),regularized=True)-.05,(2,14) if df>1 else (12,13),solver='anderson'))
def ols(P,deg):
    M=sp.Matrix([[sp.Float(p[0],25)**k for k in range(deg+1)] for p in P]); yv=sp.Matrix([sp.Float(p[1],25) for p in P]); N=(M.T*M).inv(); c=N*M.T*yv; r=yv-M*c; df=len(P)-deg-1; s2=(r.T*r)[0]/df
    return [float(v) for v in c],[float(sp.sqrt(s2*N[i,i])) for i in range(deg+1)],df
for n,(px,al) in S.items():
    P=[(X(p),Y(q)) for p,q in px]; c,se,df=ols(P,1); tc=tcrit(df)
    print("  %-15s n=%d t %.2g-%.2g mm slope %+.3f (Table %+.3f) SE %.3f 95%% CI [%.3f, %.3f] -> alpha [%.2f, %.2f]"%(n,len(P),10**P[0][0],10**P[-1][0],c[1],3-al,se[1],c[1]-tc*se[1],c[1]+tc*se[1],3-c[1]-tc*se[1],3-c[1]+tc*se[1]))
    if len(P)>=6:
        c2,se2,df2=ols(P,2); m0=c2[1]+2*c2[2]*P[0][0]; m1=c2[1]+2*c2[2]*P[-1][0]
        print("      quadratic term %+.3f SE %.3f (t=%.1f, df=%d, crit %.2f); local slope thin end %+.2f, thick end %+.2f"%(c2[2],se2[2],c2[2]/se2[2],df2,tcrit(df2),m0,m1))
    if n.startswith('PTFE'): print("      V=E t:",["%.1f"%(10**(p[0]+p[1])*1e3) for p in P],"V")
    if n.startswith('PE'): print("      V=E t:",["%.0f"%(10**(p[0]+p[1])) for p in P],"kV")
print("  V = E t ~ t^(1-2s): increasing only for 2s<1, i.e. alpha<4")

print("\nC7 surface-cooled Joule heating, conductivity sigma, transfer h, limit dT")
sg,h,dT,t=sp.symbols('sigma h dT t',positive=True); Eq=sp.solve(sp.Eq(sg*x**2*t,2*h*dT),x)[0]
print("  E =",Eq," log-slope",sp.simplify(t*sp.diff(sp.log(Eq),t))," -> would read as alpha =",3-sp.simplify(t*sp.diff(sp.log(Eq),t)))

print("\nC8 coaxial background")
Q,ep,r1,r2,rr=sp.symbols('Q epsilon r_in r_out r',positive=True)
F=Q/(2*sp.pi*ep*rr); dV=sp.integrate(F,(rr,r1,r2)); print("  dV =",sp.logcombine(sp.simplify(dV),force=True)," div:",sp.simplify(sp.diff(rr*ep*F,rr)))
u=sp.symbols('u',positive=True); print("  E(r_in)/(V/t) with u=t/r_in:",sp.simplify(u/sp.log(1+u))," at u=0.5,1:",[round(float((q/sp.log(1+q)).evalf()),3) for q in (sp.Rational(1,2),sp.Integer(1))])
sl9=sp.simplify(u*sp.diff(sp.log(sp.log(1+u)/u),u)); print("\nC9 constant critical field at r_in, single coaxial layer: V_BD/t ~ ln(1+u)/u, apparent log-slope vs t =",sl9," at u=0.1,0.5,1:",[round(float(sl9.subs(u,q)),3) for q in (.1,.5,1)])
print("  planar limit u->0:",sp.limit(sl9,u,0))
