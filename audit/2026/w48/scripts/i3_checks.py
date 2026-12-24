"""Item 3 checks. usage: python -I i3_checks.py fr.json f4.json   (sympy 1.14.0; numpy/scipy optional not used)"""
import sys, json, math
import sympy as sp
sys.stdout.reconfigure(encoding="utf-8")
print("sympy", sp.__version__)
R=json.load(open(sys.argv[1])); F4=json.load(open(sys.argv[2]))
q=1.602176634e-19; eps0=8.8541878128e-14; kT=8.617333262e-5*300
Phi=lambda z:.5*(1+math.erf(z/math.sqrt(2)))

print("\n[C1] Eq.(2) as the solution of a rate equation, sum rule, limit to Eq.(3)")
D,x,u=sp.symbols("D x u",positive=True); lam,kap,b,Dc=sp.symbols("lambda kappa beta D_c",positive=True)
I=sp.Function("I")   # I(x)=int_0^x u^(b-1) e^u du
Np=lam*kap*Dc**b*sp.exp(-D/Dc)*b*I(D/Dc)
dNp=sp.diff(Np,D).doit().subs(sp.Derivative(I(D/Dc),D),(D/Dc)**(b-1)*sp.exp(D/Dc)/Dc)
dNp=dNp.replace(lambda e:isinstance(e,sp.Subs),lambda e:(D/Dc)**(b-1)*sp.exp(D/Dc))
rhs=lam*kap*b*D**(b-1)-Np/Dc
print(" dNp/dD - [lam*kap*beta*D^(beta-1) - Np/Dc] =",sp.simplify(sp.powsimp(sp.expand(dNp-rhs),force=True)))
Not=(1-lam)*kap*D**b+Np; Nit=lam*kap*D**b-Np
print(" Not+Nit =",sp.simplify(Not+Nit),"  (free of lambda and Dc)")
I1=sp.integrate(sp.exp(u),(u,0,x)); N1=(kap*Dc*sp.exp(-x)*I1).subs(x,D/Dc)
print(" beta=1, lam=1: Np - kap*Dc*(1-exp(-D/Dc)) =",sp.simplify(N1-kap*Dc*(1-sp.exp(-D/Dc))))
def g(xx,bb):      # e^-x * beta * int_0^x u^(b-1)e^u du, series
    s=0;t=xx**bb/bb*1.0;k=0;term=xx**bb
    tot=0.0
    if xx>60: # asymptotic by quadrature substitution
        n=4000;h=1.0
        f=lambda s_:(1-s_/xx)**(bb-1)*math.exp(-s_)
        m=min(xx*.999,60);N=6000;hh=m/N
        return bb*xx**(bb-1)*sum((f(i*hh)+4*f((i+.5)*hh)+f((i+1)*hh))*hh/6 for i in range(N))
    c=1.0
    for k in range(0,400):
        tot+=c*xx**(bb+k)/(bb+k); c/=(k+1)
        if k>xx and c*xx**(bb+k+1)<1e-14*tot: break
    return math.exp(-xx)*bb*tot
def model(Dk,l,k,bb,dc):
    n=l*k*dc**bb*g(Dk/dc,bb); return (1-l)*k*Dk**bb+n, l*k*Dk**bb-n
num=sp.N(sp.exp(-3)*sp.Rational(2,3)*sp.Integral(u**(sp.Rational(2,3)-1)*sp.exp(u),(u,0,3)),12)
print(" numeric g(3,2/3): series",round(g(3,2/3),9)," sympy",num)

print("\n[C2] Fig.8 parameters put into Eq.(2) reproduce Fig.1(c) and Fig.6 (units: 1e10 cm-2, krad)")
rates=["167u","1m","0.1","1"]; pan={"1":"ab","0.1":"cd","1m":"ef","167u":"gh"}
P={}
for i,r in enumerate(rates):
    f=R["fig8"]; P[r]=dict(k=f["kappa"]["partial"][i][1],b=f["beta"]["partial"][i][1],dc=1/f["invDc"]["partial"][i][1],l=f["lambda"]["partial"][i][1])
a,c=model(10,P["1"]["l"],P["1"]["k"],P["1"]["b"],P["1"]["dc"]); print(" 1 rad/s, 10 krad: Not %.3f Nit %.3f sum %.3f ; Fig.1c 7.606 2.312 sum 9.917"%(a,c,a+c))
for r in rates:
    p=P[r]; ea=R["fig6"][pan[r][0]]["curve"]; eb=R["fig6"][pan[r][1]]["curve"]
    d1=max(abs(model(X,p["l"],p["k"],p["b"],p["dc"])[0]-Y) for X,Y in ea if X>.05); d2=max(abs(model(X,p["l"],p["k"],p["b"],p["dc"])[1]-Y) for X,Y in eb if X>.05)
    print(" %-5s kappa %.2f beta %.3f Dc %.3f krad lam %.3f | max |curve-model| Not %.2f Nit %.2f"%(r,p["k"],p["b"],p["dc"],p["l"],d1,d2))
q0={"1":1.0,"0.1":.1,"1m":1e-3,"167u":1.67e-4}
print(" tau_c = Dc/q (s):",{r:"%.2e"%(P[r]["dc"]*1e3/q0[r]) for r in rates}," ratio max/min %.0f"%((P["167u"]["dc"]*1e3/1.67e-4)/(P["1"]["dc"]*1e3)))
print(" decades in dose rate: %.2f"%math.log10(1/1.67e-4))
print(" exposure time: 60 krad@1 rad/s %.1f h; 50 krad@0.1 %.1f d; 10 krad@1 mrad/s %.0f d; 3 krad@0.167 mrad/s %.0f d"%(6e4/3600,5e5/86400,1e7/86400,3e3/1.67e-4/86400))

print("\n[C3] held-out points")
def pt(p,k,X): return min(R["fig6"][p][k],key=lambda a:abs(a[0]-X))[1]
for n,(pa,pb,X) in {"1 rad/s 60 krad":("a","b",60),"0.1 rad/s 50 krad":("c","d",50),"1 mrad/s 5 krad":("e","f",5)}.items():
    o,i=pt(pa,"exp",X),pt(pb,"exp",X); po,pi_=pt(pa,"pred",X),pt(pb,"pred",X)
    print(" %s: Not pred %.2f meas %.2f (%+.0f%%); Nit %.2f / %.2f (%+.0f%%); total %.2f / %.2f (%+.1f%%)"%(n,po,o,100*(po/o-1),pi_,i,100*(pi_/i-1),po+pi_,o+i,100*((po+pi_)/(o+i)-1)))
print(" largest measured dose in 6e, 6f:",max(a[0] for a in R["fig6"]["e"]["exp"]),max(a[0] for a in R["fig6"]["f"]["exp"])," orange points at",[a[0] for a in R["fig6"]["e"]["pred"]])

print("\n[C4] what the 60-krad total tests: independent refits to the plotted 1 rad/s points, D<=10 krad")
A=[a for a in R["fig6"]["a"]["exp"] if a[0]<11]; B=[a for a in R["fig6"]["b"]["exp"] if a[0]<11]
def nm(f,x0,step,it=4000):
    n=len(x0);S=[list(x0)]+[[x0[j]+(step[j] if j==i else 0) for j in range(n)] for i in range(n)];V=[f(s) for s in S]
    for _ in range(it):
        o=sorted(range(n+1),key=lambda i:V[i]);S=[S[i] for i in o];V=[V[i] for i in o]
        if V[-1]-V[0]<1e-13: break
        c=[sum(s[j] for s in S[:-1])/n for j in range(n)];r=[2*c[j]-S[-1][j] for j in range(n)];fr=f(r)
        if fr<V[0]:
            e=[3*c[j]-2*S[-1][j] for j in range(n)];fe=f(e);S[-1],V[-1]=(e,fe) if fe<fr else (r,fr)
        elif fr<V[-2]: S[-1],V[-1]=r,fr
        else:
            k=[.5*c[j]+.5*S[-1][j] for j in range(n)];fk=f(k)
            if fk<V[-1]: S[-1],V[-1]=k,fk
            else:
                S=[S[0]]+[[.5*(S[0][j]+s[j]) for j in range(n)] for s in S[1:]];V=[f(s) for s in S]
    return S[0],V[0]
def power(data):
    s,v=nm(lambda p:sum((math.exp(p[0])*X**p[1]-Y)**2 for X,Y in data),[0,.7],[.3,.1]); return math.exp(s[0]),s[1],v
T=[(a[0],a[1]+b_[1]) for a,b_ in zip(A,B)]; mt=pt("a","exp",60)+pt("b","exp",60)
k,e,v=power(T); print(" power law on total only: %.3f D^%.3f -> total(60) %.1f (measured %.1f, %+.0f%%)"%(k,e,k*60**e,mt,100*(k*60**e/mt-1)))
ko,eo,_=power(A); ki,ei,_=power(B); so,si=ko*60**eo,ki*60**ei
print(" two independent power laws: Not %.3f D^%.3f -> %.1f ; Nit %.4f D^%.2f -> %.1f ; total %.1f (%+.0f%%)"%(ko,eo,so,ki,ei,si,so+si,100*((so+si)/mt-1)))
print(" Fig.8 kappa,beta: total(60) = %.2f ; fully coupled linear kappa*D = %.1f"%(P["1"]["k"]*60**P["1"]["b"],R["fig8"]["kappa"]["full"][3][1]*60))
hk=(R["fig8"]["kappa"]["partial"][3][2][1]-R["fig8"]["kappa"]["partial"][3][2][0])/2; hb=(R["fig8"]["beta"]["partial"][3][2][1]-R["fig8"]["beta"]["partial"][3][2][0])/2
print(" bars: kappa +-%.3f beta +-%.4f -> total(60) rel. %.1f%% if uncorrelated"%(hk,hb,100*math.hypot(hk/P["1"]["k"],math.log(60)*hb)))
print(" lambda profile (kappa,beta,Dc refitted at each lambda; SSE in (1e10)^2):")
def sse(p,l):
    kk,bb,dd=math.exp(p[0]),p[1],math.exp(p[2])
    if not(.2<bb<1.3 and .02<dd<500): return 1e6
    return sum((model(X,l,kk,bb,dd)[0]-Y)**2 for X,Y in A)+sum((model(X,l,kk,bb,dd)[1]-Y)**2 for X,Y in B)
for l in (.25,.3,.35,.4476,.6,.75,.8937,1.0):
    s,v=min((nm(lambda p:sse(p,l),[math.log(2.1),.67,math.log(dd)],[.1,.05,.5]) for dd in (1,6,20)),key=lambda z:z[1])
    kk,bb,dd=math.exp(s[0]),s[1],math.exp(s[2]); m=model(60,l,kk,bb,dd)
    print("  lam %.3f SSE %.3f rms %.3f | kappa %.2f beta %.3f Dc %.2f | 60 krad: Not %.1f Nit %.1f total %.1f"%(l,v,math.sqrt(v/12),kk,bb,dd,m[0],m[1],sum(m)))

v=sum((model(X,P["1"]["l"],P["1"]["k"],P["1"]["b"],P["1"]["dc"])[0]-Y)**2 for X,Y in A)+sum((model(X,P["1"]["l"],P["1"]["k"],P["1"]["b"],P["1"]["dc"])[1]-Y)**2 for X,Y in B)
print("  SSE at the Fig.8 parameters %.3f ; resolution floor of one 0.2 V gate step: 0.617/sqrt(12) = %.2f e10"%(v,.617/12**.5))

print("\n[C5] oxide capacitance and the conversion actually used in Fig.6")
cox=3.9*eps0/.75e-4; print(" 3.9*eps0/0.75 um = %.3e F/cm2 (printed 4.60e-9); Cox/q = %.3f e10 cm-2/V"%(cox,cox/q/1e10))
pk={"1 rad/s":("a",["pre","1","2","5","10"],"a",[1,2,5,10]),"0.1 rad/s":("b",["pre","1","2"],"c",[1,6])}
rat=[]
for n,(f5,ks,f6,ds) in pk.items():
    v0=R["fig5"][f5]["pre_exp"]["Vpk"]
    for kk,dd in zip(ks[1:],ds):
        dv=v0-R["fig5"][f5][kk+"_exp"]["Vpk"]; N=pt(f6,"exp",dd); rat.append(N/dv); print("  %s %2g krad: peak shift %.1f V, plotted Not %.3f -> %.3f e10 /V ; printed Cox would give %.2f"%(n,dd,dv,N,N/dv,dv*cox/q/1e10))
mr=sum(rat)/len(rat); print("  mean %.3f e10 cm-2/V -> Cox %.3e F/cm2, %.1f%% above printed; equivalent oxide %.3f um"%(mr,mr*1e10*q,100*(mr*1e10*q/cox-1),3.9*eps0/(mr*1e10*q)*1e4))

print("\n[C6] round trip: simulated GS peak shift against the input Not (mid of 99% top)")
mid=lambda f,k:sum(R["fig5"][f][k]["flat"])/2
for f,k,Nn,lab in (("a","10",(P["1"],10),"1 rad/s 10 krad, fixed sigma"),("c","10",(P["1"],10),"1 rad/s 10 krad, adjusted"),("b","2",(P["0.1"],6),"0.1 rad/s 6 krad, fixed"),("d","2",(P["0.1"],6),"0.1 rad/s 6 krad, adjusted")):
    p,X=Nn; no,ni=model(X,p["l"],p["k"],p["b"],p["dc"]); s=mid(f,"pre_sim")-mid(f,k+"_sim"); m=mid(f,"pre_exp")-mid(f,k+"_exp")
    print("  %-30s sim shift %.1f V, measured %.1f V, q*Not/Cox %.2f V, q*(Not+Nit)/Cox %.2f V; Ipk sim/exp %.2f; Ib(0 V) sim/exp %.2f"%(lab,s,m,no*1e10*q/cox,(no+ni)*1e10*q/cox,R["fig5"][f][k+"_sim"]["Ipk"]/R["fig5"][f][k+"_exp"]["Ipk"],R["fig5"][f][k+"_sim"]["I_at0"]/R["fig5"][f][k+"_exp"]["I_at0"]))
print("  recombination maximum at sigma_n*n = sigma_p*p: offset from midgap (kT/2)ln(sh/se), 300 K:",{r:round(1e3*kT/2*math.log(r),0) for r in (8000,2200,500)},"meV")
print("  Fig.9 peaks (nA) exp",[a[1] for a in R["fig9"]["exp"]],"sim",[a[1] for a in R["fig9"]["sim"]])

ex=[a for a in R["fig9"]["exp"] if a[0]>-15]; sm=R["fig9"]["sim"]; g6=[a[1] for a in R["fig6"]["g"]["exp"][1:]]
print("  Fig.9 peak shifts (V), 0.43/1.66/2.1/3 krad: exp",[round(ex[0][0]-a[0],2) for a in ex[1:]],"sim",[round(sm[0][0]-a[0],2) for a in sm[1:]],"; Fig.6g Not",g6,"-> V at 3.093e10/V:",[round(a/3.093,2) for a in g6])

print("\n[C7] charge state of the Fig.7 spectra (donor: positive when above EF; range 0-1.12 eV)")
Eg=1.12
def dfrac(E,mu,s): return (Phi((Eg-mu)/s)-Phi((E-mu)/s))/(Phi((Eg-mu)/s)-Phi((0-mu)/s))
print("  peak heights: donor %.3f acceptor %.3f per eV (figure about 1.75, 4.17)"%(1/(.25*math.sqrt(2*math.pi))/(Phi(.79/.25)-Phi(-.33/.25)),1/(.1*math.sqrt(2*math.pi))/(Phi(.17/.1)-Phi(-9.5))))
print("  donors charged at midgap: width 0.25 -> %.3f, 0.29 -> %.3f, uniform lower half -> 0; acceptors below midgap %.1e"%(dfrac(.56,.33,.25),dfrac(.56,.33,.29),Phi(-.39/.1)))
pF=kT*math.log(1e15/1e10); Et=.56-pF
print("  threshold (N 1e15, ni 1e10): phiF %.3f eV, EF-Ev %.3f; donors charged: uniform %.2f, 0.25 %.2f, 0.29 %.2f"%(pF,Et,pF/.56,dfrac(Et,.33,.25),dfrac(Et,.33,.29)))
for n,f in (("uniform",pF/.56),("gauss",dfrac(Et,.33,.25))): print("   60 krad shift estimate (%s): %.1f%% of measured total"%(n,100*(19.44+f*13.44)/mt))

print("\n[C8] Fig.4 at fixed current: held-out shift error")
def get(k,c,l): return [z[0] for z in F4["%s|%s|%s"%(k,c,l)]]
print("  1 rad/s, 60 krad: ")
for l,pre in ((-9,-14.25),(-8,-14.71),(-7,-15.37),(-5,-20.61)):
    e=min(get("a","k60",l),default=None); pr=max(get("a","pred",l))
    if e is None: e=(min(get("a","k60",-8.5))+min(get("a","k60",-7.5)))/2
    print("   I=1e%d A: meas %.2f pred %.2f offset %.2f V; shift meas %.2f pred %.2f (%+.0f%%)"%(l,e,pr,pr-e,pre-e,pre-pr,100*((pre-pr)/(pre-e)-1)))
g60=-24.53; print("   Gaussian spectra at 1e-9 A: %.2f -> shift error %+.0f%%"%(g60,100*((-14.25-g60)/(-14.25+24.94)-1)))
for n,pre,e,pr,fit in (("0.1 rad/s 50 krad",-13.64,-28.40,-25.24,-27.68),("1 mrad/s 10 krad",-15.27,-25.59,-22.64,-24.64)):
    print("   %s, 1e-9 A: shift meas %.1f, pred %.1f (%+.0f%%), width refitted %+.0f%%"%(n,pre-e,pre-pr,100*((pre-pr)/(pre-e)-1),100*((pre-fit)/(pre-e)-1)))
V60=2.4/.14; print("   -14%% of Vth with a 2.4 V offset needs |Vth(60)| = %.0f V; Fig.6 total gives a shift of %.1f V (printed Cox) "%(V60,mt*1e10*q/cox))
# crude tangent on the linear scale from the 1e-5.5 and 1e-5 A crossings
def tan(v1,v2,i1=10**-5.5,i2=1e-5): s=(i2-i1)/(v1-v2); return v2+i2/s
te,tp=tan(-29.62,-32.26),tan(-27.18,-29.87); print("   crude tangent (3.2-10 uA): Vth meas %.1f pred %.1f -> %+.1f%%"%(te,tp,100*(tp/te-1)))

print("\n[C9] when is Not(D) non-monotonic? lambda_crit(beta) from Eq.(2a)")
def lcrit(bb):
    m=max((g(X,bb)/(bb*X**(bb-1))-1) for X in [10**(i/40) for i in range(-80,81)]); return 1/(1+m)
for bb in (.55,.59,.67,.683,.7,.8): print("  beta %.3f: lambda_crit %.3f"%(bb,lcrit(bb)))
for r in rates: print("   %s: lambda %.3f vs %.3f -> %s"%(r,P[r]["l"],lcrit(P[r]["b"]),"non-monotonic" if P[r]["l"]>lcrit(P[r]["b"]) else "monotonic"))
p=P["167u"]; best=max(((model(X/200,p["l"],p["k"],p["b"],p["dc"])[0],X/200) for X in range(4,1000))); print("   0.167 mrad/s peak: Not %.2f at %.2f krad; first irradiated dose 0.43 krad"%best)

print("\n[C10] manual benchmark Eq.(1): units and size")
Y=lambda F:((F+.1)/(F+1.35e6))**.9
for F in (0,1e4,1e5,1e6): print("  F=%.0e V/cm: Y=%.2e, g0*D*Y at 10 krad = %.2e cm-3"%(F,Y(F),7.6e12*1e4*Y(F)))
print("  Eq.(1b) Nit: 10 krad %.2e, 5 Mrad %.2e cm-2"%(1.1e6*1e4**.95,1.1e6*5e6**.95))

print("\n[C11] Nit share of the total at each dose (plotted points)")
for r,(pa,pb) in {"1":"ab","0.1":"cd","1m":"ef","167u":"gh"}.items():
    print("  ",r,[(round(a[0],2),round(b_[1]/(a[1]+b_[1]),2)) for a,b_ in zip(R["fig6"][pa]["exp"],R["fig6"][pb]["exp"]) if a[0]>.9])

print("\n[C12] coaxial background: sheet charge at the channel surface, single dielectric")
Q,r,ri,ro,e,t=sp.symbols("Q r r_i r_o epsilon t",positive=True)
dV=sp.integrate(Q/(2*sp.pi*e*r),(r,ri,ro)); print("  dV =",sp.simplify(dV))
ratio=lambda X:X/math.log(1+X); print("  true areal N / planar (eps/t)(dV/q), at the inner surface, t/r_in = x:",{X:round(ratio(X),3) for X in (.1,.25,.5,1.0)})
