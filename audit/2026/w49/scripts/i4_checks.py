# W49 item 4 checks. Python + SymPy 1.14.0 only. Printed inputs: Fig.1(b), Fig.3(d,e), Sec.III-B, Table I.
import random, math
import sympy as sp
from sympy.stats import Normal, cdf
def Phi(z): return 0.5*(1+math.erf(z/math.sqrt(2)))
print("SymPy",sp.__version__)

print("\n[C1] coaxial relation: Gauss law + integration")
r,ri,ro,Q,eps=sp.symbols("r r_i r_o Q eps",positive=True)
E=Q/(2*sp.pi*eps*r)
print(" div E (cyl) =",sp.simplify(sp.diff(r*E,r)/r)," dV =",sp.simplify(sp.integrate(E,(r,ri,ro))-Q/(2*sp.pi*eps)*sp.log(ro/ri)),"(residual)")

print("\n[C2] radii from printed means (nm)")
names=["Rf","Tsi","To1","Tn1","To2","Tn2","To3"]
mu=dict(zip(names,[25,8,1.67,1.69,1.67,5,8])); sd=dict(zip(names,[2,1]+[0.8]*5))
def radii(p):
    x=0; out=[]
    for n in names: x+=p[n]; out.append(x)
    return out
R=radii(mu); print(" outer radius of Rf,Tsi,To1,Tn1,To2,Tn2,To3:",[round(x,2) for x in R])
st=sum(mu[n] for n in names[1:]); print(" Si + dielectric stack %.2f nm; 25 nm - stack = %.2f nm (Rf cannot be the etched-hole radius)"%(st,25-st))

print("\n[C3] fields at given Q'; EOT_cyl = eps_ox r_ch sum ln(ro/ri)/eps_i ; k_ox 3.9, k_SiN 7.5 are background values")
kox,kn=3.9,7.5
def eot(p,kn1=kn,rch=None):
    rr=radii(p) if rch is None else [rch-p["Tsi"],rch]+[rch+sum(p[n] for n in names[2:2+i+1]) for i in range(5)]
    k=[kox,kn1,kox,kn,kox]
    return sum(kox*rr[1]*math.log(rr[i+2]/rr[i+1])/k[i] for i in range(5))
def eotp(p,kn1=kn): return p["To1"]+p["Tn1"]*kox/kn1+p["To2"]+p["Tn2"]*kox/kn+p["To3"]
for lab,k1 in (("Tn1 nitride",7.5),("Tn1 oxide",3.9)):
    c,p=eot(mu,k1),eotp(mu,k1)
    print(" %s: EOT_cyl %.2f, planar sum %.2f nm, channel-field ratio cyl/planar at same V %.3f"%(lab,c,p,p/c))
print(" same Q': E(To1 inner)/E(To3 outer) = %.3f ; E(To1 inner)/E(To3 inner) = %.3f"%(R[6]/R[1],R[5]/R[1]))
base=eot(mu)*1.0
rr=R; k=[kox,kn,kox,kn,kox]; tot=sum(math.log(rr[i+2]/rr[i+1])/k[i] for i in range(5))
print(" voltage shares To1,Tn1,To2,Tn2,To3 cyl:",["%.3f"%(math.log(rr[i+2]/rr[i+1])/k[i]/tot) for i in range(5)])
pt=[mu[n]*kox/kk for n,kk in zip(names[2:],k)]; print("                        planar:",["%.3f"%(x/sum(pt)) for x in pt])

print("\n[C4] steady-state ISPP: VT = VPGM - const - E_ch*EOT_cyl ; dEOT_cyl for +1 sigma of each input (symbolic derivative)")
s=sp.symbols(names,positive=True); cum=[sum(s[:i+1]) for i in range(7)]
K=[sp.Rational(39,10),sp.Rational(75,10),sp.Rational(39,10),sp.Rational(75,10),sp.Rational(39,10)]
EO=sp.Rational(39,10)*cum[1]*sum(sp.log(cum[i+2]/cum[i+1])/K[i] for i in range(5))
sub={a:sp.nsimplify(mu[n]) for a,n in zip(s,names)}
for a,n in zip(s,names):
    dv=float(sp.diff(EO,a).subs(sub)); up=dict(mu); up[n]+=sd[n]; dn=dict(mu); dn[n]-=sd[n]
    print("  %-4s dEOT/dx %.4f ; x 1 sigma = %.3f nm (= V per 1 V/nm) ; finite diff %.3f ; planar %.3f"%(n,dv,dv*sd[n],(eot(up)-eot(dn))/2,(eotp(up)-eotp(dn))/2))
lim=sp.limit(EO.subs(dict(zip(s[1:],[sub[a] for a in s[1:]]))),s[0],sp.oo); print("  limit Rf->oo of EOT_cyl =",sp.N(lim,6),"(planar sum)")
print("  Rf at 21, 25, 29 nm: EOT_cyl",["%.3f"%eot({**mu,"Rf":x}) for x in (21,25,29)])

print("\n[C5] Gaussian thickness: P(T<=0)")
pn=1
for n in ("To1","Tn1","To2","Tn2","To3"):
    q=Phi(-mu[n]/sd[n]); pn*=1-q; print("  %s mean/sd %.2f P %.3e"%(n,mu[n]/sd[n],q))
print("  any layer <=0: %.2f%% ; x131072 = %.0f ; x8192 = %.0f (if samples were independent and untruncated)"%(100*(1-pn),131072*(1-pn),8192*(1-pn)))

print("\n[C6] unit of RMSE: sigma_target = RMSE/sqrt(1-R2), with rounding interval of R2")
for n,e,r2,h in (("DNN",.1314,.99835,.000005),("RF",.3235,.99,.005),("XGB",.1015,.999,.0005)):
    f=lambda x:e/math.sqrt(1-x); print("  %s %.3f [%.2f, %.2f]"%(n,f(r2),f(r2-h),f(r2+h)))
print("  reductions vs DNN, RF: %.1f%%, %.1f%%"%(100*(1-.1015/.1314),100*(1-.1015/.3235)))
print("  z-scored target has sigma 1; min-max target has sigma <= 0.5; range >= 2 sigma (Popoviciu) = %.1f"%(2*3.235))
sE=(-2.31+2.86)/(2*math.sqrt(2*math.log(10))); print("  erased-state sigma from Fig.5(a) width at 10%% of peak: %.3f V ; (RMSE/sigma)^2 = %.2f"%(sE,(.1015/sE)**2))

print("\n[C7] read noise: 32 waveforms")
n=32; print("  SE of mean = %.1f mV ; relative SE of sigma = %.1f%%"%(106/math.sqrt(n),100/math.sqrt(2*(n-1))))
def chi2inv(p,k):
    x=sp.symbols("x"); return float(sp.nsolve(sp.N(sp.lowergamma(sp.Rational(k,2),x/2)/sp.gamma(sp.Rational(k,2)))-p,x,k))
a,b=chi2inv(.975,31),chi2inv(.025,31); print("  chi2 95%% interval of sigma: %.0f - %.0f mV"%(106*math.sqrt(31/a),106*math.sqrt(31/b)))
def emax(N):  # expected max of N normals, numeric
    s=0;h=.002;x=-8
    while x<8: s+=x*N*math.exp(-x*x/2)/math.sqrt(2*math.pi)*Phi(x)**(N-1)*h; x+=h
    return s
for N in (32,131072): print("  expected max of %d normals: %.2f sigma = %.0f mV"%(N,emax(N),106*emax(N)))
print("  reported extremes -230/+250 mV = %.2f / %.2f sigma"%(230/106,250/106))
print("  waveforms for 5%% relative SE of sigma: %d"%round(1+1/(2*.05**2)))

print("\n[C8] averaging of 50 mV / 10 ns piecewise-linear white noise x 2.4 V/V")
def avgsd(N): # trapezoid average over N intervals
    w=[.5]+[1]*(N-1)+[.5]; return 50*math.sqrt(sum(x*x for x in w))/N
print("  at a sample node %.0f mV ; random instant (sqrt(2/3)) %.0f mV ; 0.1 us average %.0f mV ; 1.0 us average %.0f mV ; reported 106 mV"%(120,120*math.sqrt(2/3),2.4*avgsd(10),2.4*avgsd(100)))

print("\n[C9] false verify-pass: same noise, different approach to the verify level (this report's Monte Carlo; V relative to verify level)")
random.seed(20261225)
def run(m,s0,noise,mode,N=60000,step=(.061,.104)):
    v=[]
    for _ in range(N):
        x=random.gauss(m,s0); e=random.gauss(0,noise)
        while True:
            if mode=="redraw": e=random.gauss(0,noise)
            if x+e>=0: break
            x+=random.uniform(*step)
        v.append(x)
    v.sort(); below=sum(1 for q in v if q<0)/N
    mu_=sum(v)/N; sd_=math.sqrt(sum((q-mu_)**2 for q in v)/N)
    return below,v[int(.001*N)],mu_,sd_,v[int(.999*N)]
for lab,m in (("vehicle-like start (centre +0.37 V, sd 0.2 V)",.37),("centre +0.30 V",.30),("centre +0.20 V",.20),("all cells climb from far below (centre -3.8 V)",-3.8)):
    i=run(m,.2,0,"frozen"); print("  %s: ideal sd %.0f mV, 0.1-99.9%% width %.2f V"%(lab,1e3*i[3],i[4]-i[1]))
    for mode in ("frozen","redraw"):
        q=run(m,.2,.106,mode); print("     noise %s: below verify %.1f%%, 0.1st pct shift %.0f mV"%(mode,100*q[0],1e3*(q[1]-i[1])))

print("\n[C10] Table I arithmetic, gaps, conclusion")
T=[(-1.5,-1.05,-.61,.89,-1.81,-1.21,-.61,1.19,.307),(-.5,-.08,.34,.84,-.80,-.22,.34,1.15,.315),(.5,.89,1.29,.79,.18,.73,1.28,1.10,.313),(1.5,1.71,1.93,.43,1.20,1.64,2.08,.87,.443),(2.5,2.63,2.76,.21,2.19,2.60,3.00,.81,.556),(3.5,3.61,3.72,.22,3.19,3.60,4.01,.81,.596),(4.5,4.60,4.70,.20,4.17,4.57,4.98,.80,.609)]
for i,t in enumerate(T):
    g=lambda j:(T[i+1][j]-t[j+2]) if i<6 else float("nan")
    print("  PV%d midpoint %.3f/%.3f width %.2f/%.2f dW %.2f (printed %.3f) left %.2f right %+.2f gap to next: %.2f -> %.2f"%(i+1,(t[0]+t[2])/2,(t[4]+t[6])/2,t[2]-t[0],t[6]-t[4],t[7]-t[3],t[8],t[4]-t[0],t[6]-t[2],g(0),g(4)))
print("  Table dWidth range 0.307-0.609 V vs conclusion 0.12-0.19 V: smallest table value / largest conclusion value = %.2f"%(.307/.19))
print("\n[C11] ISPP slope of the lookup table: %.2f - %.2f V/V"%(61/100,104/100))
print("  sigma in quadrature: E sqrt(201^2+106^2)=%.0f (reported up to 223), min sqrt(176^2+106^2)=%.0f (reported 211)"%(math.hypot(201,106),math.hypot(176,106)))
print("\n[C12] build order: source samples from the inside out; a real hole is filled from the outside in")
print("  hole radius sd implied by independent inside-out sampling: %.2f nm (mean %.2f)"%(math.sqrt(4+1+5*.64),R[6]))
H=sp.symbols("H",positive=True); EH=EO.subs(s[0],H-sum(s[1:])); sh=dict(sub); sh[H]=sp.nsimplify(R[6])
print("  dEOT per 1 sigma at fixed hole radius:",{n:round(float(sp.diff(EH,a).subs(sh))*sd[n],3) for a,n in zip(s[1:],names[1:])}," per 1 nm of hole radius: %.4f"%float(sp.diff(EH,H).subs(sh)))
print("\n[C13] share of P4 vehicle cells within 0.26 V above verify (centre +0.37, sd 0.2): %.0f%% ; below verify before extra pulses: %.1f%%"%(100*(Phi((.26-.37)/.2)-Phi(-.37/.2)),100*Phi(-.37/.2)))
print("  SHAP span ratios to To1 (Fig.3f reading): To3 %.2f Tsi %.2f Tn2 %.2f Tn1 %.2f To2 %.2f"%tuple(x/.76 for x in (.68,.66,.53,.42,.27)))
print("  EOT 1-sigma ratios to To1: To3 %.2f Tsi %.2f Tn2 %.2f Tn1 %.2f To2 %.2f Rf %.2f"%tuple(x/.573 for x in (.517,.070,.223,.208,.556,.140)))
