# -*- coding: utf-8 -*-
# W44 독립 검수 검산 코드 (writer 스크립트를 import/복사하지 않고 새로 작성). sympy 1.14.0 + 표준 라이브러리.
import sympy as sp, math, sys
sys.stdout.reconfigure(encoding="utf-8")
q=1.602176634e-19; kB=1.380649e-23; e0=8.8541878128e-12
def simpson(f,a,b,n=4000):
    h=(b-a)/n; s=f(a)+f(b)
    for i in range(1,n): s+=(4 if i%2 else 2)*f(a+i*h)
    return s*h/3
def H(t): print("\n===== "+t)

H("A. coaxial base relation")
r,ri,t,Qp,eps,sig=sp.symbols('r r_i t Qp eps sigma',positive=True)
dV=sp.integrate(Qp/(2*sp.pi*eps*r),(r,ri,ri+t)); print("dV =",sp.simplify(dV))
x=sp.symbols('x',positive=True)
print("E(r_in)/(V/t):",sp.series(x/sp.log(1+x),x,0,3))
print("E(r_out)/(V/t):",sp.series(x/((1+x)*sp.log(1+x)),x,0,3))
print("planar limit dV(Qp=2 pi r_i sigma):",sp.limit(dV.subs(Qp,2*sp.pi*ri*sig),ri,sp.oo))

H("B. item 1")
b,d=sp.symbols('b delta',positive=True)
for p in (0.463,0.373):
    L=-math.log(1-p); uL=(0.0005/math.sqrt(3))/(1-p)
    print(f"p={p} L={L:.4f} alpha ratio={1-p:.3f} u(L)={uL:.2e}")
    for bb in (5,10,20,40):
        dd=L/(bb+L); print(f"   b={bb}: delta={100*dd:.4g}%  back-substitution 1-exp(-b d/(1-d))={1-math.exp(-bb*dd/(1-dd)):.4f}")
for tau in (0.02,0.1,0.5):
    closed=1-math.erf(1/(2*tau))+2*tau/math.sqrt(math.pi)*(1-math.exp(-1/(4*tau**2)))
    # numeric: charge uniform on [0,1], Gaussian kernel, fraction ending outside [0,1]
    inside=lambda z:0.5*(math.erf((1-z)/(2*tau))+math.erf(z/(2*tau)))
    num=1-simpson(inside,0,1)
    print(f"escaped fraction tau={tau}: closed={closed:.8f} numeric={num:.8f} 2tau/sqrt(pi)={2*tau/math.sqrt(math.pi):.8f}")

H("C. item 2 : radial polarization, V_FB, short circuit")
P0,r1,r2,r3,eF,eB,eI,Q1,Q2,y=sp.symbols('P0 r1 r2 r3 eF eB eI Qt1 Qt2 y',positive=True)
rhob=-sp.diff(r*P0,r)/r; print("rho_b =",rhob)
total=sp.integrate(rhob*2*sp.pi*r,(r,r1,r2)) + (-P0)*2*sp.pi*r1 + (+P0)*2*sp.pi*r2
print("total bound charge per length =",sp.simplify(total))
# flat band: channel free charge 0; V_G = -int E dr
Ef1=(Q1/(2*sp.pi*r)-P0)/eF; Eg=(Q1+Q2)/(2*sp.pi*r*eB)
Vfb=-(sp.integrate(Ef1,(r,r1,r2))+sp.integrate(Eg,(r,r2,r3)))
print("V_FB(const|P|) =",sp.expand(sp.simplify(Vfb)))
res=sp.simplify(Vfb.subs({Q2:0,Q1:2*sp.pi*r1*P0,r3:r2}).subs(r2,r1*(1+y))/(P0*r1*y/eF))
print("residual MW fraction (full comp. at r1, no GBL) =",res,"series",sp.series(res,y,0,3))
# leverage ratios
bb,e1,xx=sp.symbols('b e1 x',positive=True)
R1=1; R2=1+xx; R3=1+xx+bb*xx
lev1=(R1*(sp.log(R2/R1)/e1+sp.log(R3/R2)))/(xx/e1+bb*xx)
lev2=(R2*sp.log(R3/R2))/(bb*xx)
s1=sp.series(lev1,xx,0,2).removeO(); s2=sp.series(lev2,xx,0,2).removeO()
claim1=1-xx*(bb**2*e1+2*bb*e1+1)/(2*(bb*e1+1))
print("lev r1 series - report =",sp.simplify(s1-claim1)," ; lev r2 series =",sp.simplify(s2))
print("(lev2-lev1)/x =",sp.factor(sp.simplify((s2-s1)/xx)))

print("\n-- short circuit (V_G=0), full compensation at r1, no GBL --")
def sc(y_,w_,epsF=25.0,epsI=3.9):
    # r1=1, IL from 1-w to 1, FE 1..1+y, P0=1; q=Q'/(2 pi)
    qt1=1.0
    SI=(-math.log(1-w_)/epsI) if w_>0 else 0.0
    SF=math.log(1+y_)/epsF
    # 0 = qch*SI + (qch+qt1)*SF - y/epsF
    qch=(y_/epsF-qt1*SF)/(SI+SF)
    E=lambda rr: ((qch+qt1)/rr-1.0)/epsF
    return qch,E
print("exact no-IL: E eF/P0 = t_F/(r ln(1+y)) - 1 ; series at r=r1(1+u y):")
u=sp.symbols('u')
print("  ",sp.series(y/(sp.log(1+y)*(1+u*y))-1,y,0,2))
for y_,w_ in ((0.2,0.0),(0.2,0.05),(0.2,0.2),(0.2,0.6),(0.02,0.2)):
    qch,E=sc(y_,w_)
    V=(-(simpson(lambda rr:qch/rr/3.9,1-w_,1)) if w_>0 else 0.0)-simpson(E,1,1+y_)
    print(f" y={y_} w={w_}: E eF/P0 at r1={E(1)*25:+.4f} at r2={E(1+y_)*25:+.4f} | report -(r-r1)/r1: r1=+0.0000 r2={-y_:+.4f} | V_G residual={V:.1e}")
for y_ in (0.2,0.02):
    for ratio in (0.0,0.25,1.0):  # t_IL/t_F held fixed (same physical stack ratio)
        qch,E=sc(y_,ratio*y_)
        f=(y_/25)/(y_/25+ratio*y_/3.9)
        print(f" t_IL/t_F={ratio} y={y_}: E eF/P0(r1)={E(1)*25:+.5f}  first-order (y/2)*f={y_/2*f:+.5f}  (f={f:.3f})")
Dflat=lambda rr:(1.0/rr-1.0)
print("report expression equals Q_ch=0 (flat band, D=P0 r1/r) field: at r2,y=0.2:",round(Dflat(1.2),4),"-> V_G =",round(-simpson(Dflat,1,1.2),5),"* P0 r1/eF (nonzero)")

print("\n-- switching boundary-field ratio, random grid --")
import random; random.seed(7); mn=9e9; mx=-9e9
for _ in range(5000):
    R=random.uniform(0.3,30); ts=[random.uniform(0.05,3) for i in range(3)]; es=[random.uniform(1,40) for i in range(3)]
    rr=[R]
    for tt in ts: rr.append(rr[-1]+tt)
    S=sum(math.log(rr[i+1]/rr[i])/es[i] for i in range(3)); Sp=sum(ts[i]/es[i] for i in range(3))
    mn=min(mn,Sp/(R*S)); mx=max(mx,Sp/(rr[3]*S))
print("min channel ratio",mn," max gate ratio",mx)

H("D. item 3")
r0,tT,tN,tB,eT,eN,eBl,V=sp.symbols('r0 tT tN tB eT eN eB V',positive=True)
S=sp.log((r0+tT)/r0)/eT+sp.log((r0+tT+tN)/(r0+tT))/eN+sp.log((r0+tT+tN+tB)/(r0+tT+tN))/eBl
g=(eT*(tT/eT+tN/eN+tB/eBl))/(r0*eT*S)
z=sp.symbols('z',positive=True)
ser=sp.series(sp.expand_log(g.subs(r0,1/z),force=True),z,0,2).removeO(); c1=sp.simplify(ser.coeff(z,1))
print("g0 =",sp.simplify(ser.subs(z,0)),"\nc1 =",c1)
mn=9e9; badmono=0
fg=sp.lambdify((r0,tT,tN,tB,eT,eN,eBl),g,"math"); fc=sp.lambdify((tT,tN,tB,eT,eN,eBl),c1,"math")
for _ in range(3000):
    a=[random.uniform(0.05,3) for i in range(3)]+[random.uniform(1,30) for i in range(3)]
    mn=min(mn,fc(*a)); R=random.uniform(0.5,20)
    dl=lambda R_:R_*(math.log(fg(R_*1.0001,*a))-math.log(fg(R_*0.9999,*a)))/(R_*0.0002)
    if not abs(dl(R*1.5))<abs(dl(R)): badmono+=1
print("min c1 on grid",mn," ; |dln g/dln r0| non-monotone cases",badmono)
th,rho,h,phi,Lc,s=sp.symbols('theta rho h phi Lc s')
zpt=s*sp.cos(th)-rho*sp.cos(phi)*sp.sin(th)
ssol=sp.solve(sp.Eq(zpt,h),s)[0]; print("s(phi) =",ssol," skew =",sp.simplify(ssol.subs(phi,0)-ssol.subs(phi,sp.pi)))
print("d thc/d rho =",sp.simplify(sp.diff(sp.atan(Lc/(2*rho)),rho)))
sk=2*rho*sp.tan(th); print("skew partials:",sp.diff(sk,rho),",",sp.simplify(sp.diff(sk,th)))
C=2*sp.pi/S; fC=sp.lambdify((r0,tT,tN,tB,eT,eN,eBl),C,"math")
a=(1,1,1,3.9,7.5,3.9)
for R in (10,100,1000):
    dC=(fC(R*1.0001,*a)-fC(R*0.9999,*a))/(R*0.0002); print(f"R={R}: dlnC/dlnr0={R*dC/fC(R,*a):.4f}")

H("E. item 4")
T=1/10e9; s_=5; td=T/(2*s_); print("T",T,"t_delay",td)
for BW in (1e9,0.1e9): print(" BW",BW,"N*=",1/(BW*T),"1/(BW td)=",1/(BW*td))
print("fixed-constant Eq12 plateau ratio",math.log(1000)/math.log(100))
f7=lambda N:N**2*math.log(2*N*s_)/s_
K={N:f7(N)/math.log(2*s_*N) for N in (10,100)}; print("continuity constants",K," ratio",f7(100)/f7(10))
print("figure reading Fig.9 absolute (approx): 0.1GHz/1GHz =", [round(a_/b_,1) for a_,b_ in ((6.6e-3,1.8e-4),(6.6e-3,2.1e-4),(1.0e-2,2.0e-4))])
print("figure reading Fig.9 period plateau ratio =",round(1.665/1.365,3))
lu=lambda a_,b_:math.log(b_/a_)/math.log(1e-6/1e-10); print("F5 fractions",lu(1e-10,1e-9),lu(1e-9,1e-6),lu(1e-10,2e-10))
for xq in (0.1,0.5,1): print("D10",xq,round(math.log(1+xq)/xq,3))
rt,rg=sp.symbols('r_t r_g',positive=True); Qs=sp.symbols('Qs',real=True)
# signed charge Qs per length at r_t, metal channel at flat band (no channel charge)
Vg=-sp.integrate(Qs/(2*sp.pi*eps*r),(r,rt,rg)); print("D11 independent: dV_FB =",Vg," ; for electrons Qs=-1:",Vg.subs(Qs,-1),"(positive)")

H("F. item 5")
print("Eq1 integral",1.15e19*0.2*math.sqrt(2*math.pi))
print("R 0.82->0.85 fixed total",(0.15-0.18)/0.18,"fixed nDTL",((0.15/0.85)-(0.18/0.82))/(0.18/0.82))
print("Table3 tau",4856.7/3575.4-1,3716.1/3575.4-1,"dVth",0.18/0.27-1,0.2/0.27-1,[round(v/(1-R),3) for v,R in ((0.27,0.82),(0.2,0.84),(0.18,0.85))])
print("Fig.9 approx read: R one-shot",round(2.22/(2.22+0.46),3)," reprogram final",round(2.40/(2.40+0.37),3)," if STL refilled to 1st-program 0.45:",round(2.40/(2.40+0.45),3))
def pois(rin,rt_,rc,rb,eT_,eC,eB_,nt):
    A=sp.symbols('A'); rho_=-q*nt
    Vtot=A*sp.log(rt_/rin)/eT_ + (A*sp.log(rc/rt_)+rho_*((rc**2-rt_**2)/2-rt_**2*sp.log(rc/rt_))/2)/eC + (A+rho_*(rc**2-rt_**2)/2)*sp.log(rb/rc)/eB_
    return float(sp.solve(Vtot,A)[0]),rho_   # A = D*r in TOX
for rin in (28e-9,20e-9):
    A,rho_=pois(rin,33e-9,39e-9,47e-9,3.9*e0,7.5*e0,3.9*e0,1e25)
    E=lambda rr,ee:(A+(rho_*(rr**2-(33e-9)**2)/2 if rr>33e-9 else 0))/(rr*ee)
    r0z=math.sqrt((33e-9)**2-2*A/rho_)
    print(f"inner electrode r={rin*1e9:.0f} nm: E(TOX r=28)={A/(28e-9*3.9*e0)/1e8:.3f} E(TOX r=33)={A/(33e-9*3.9*e0)/1e8:.3f} MV/cm; CTL edges {E(33.0000001e-9,7.5*e0)/1e8:.3f}/{(A+rho_*(39e-9**2-33e-9**2)/2)/(39e-9*7.5*e0)/1e8:.3f}; zero at {r0z*1e9:.2f} nm")
    Qin=abs(2*math.pi*A); Qtot=abs(math.pi*rho_*(39e-9**2-33e-9**2)); print("   channel-side induced fraction",round(Qin/Qtot,3))
# planar comparison: grounded plates, sheet at CTL centre, same areal charge rho*t_CTL
Cch=5e-9/(3.9*e0)+3e-9/(7.5*e0); Cg=3e-9/(7.5*e0)+8e-9/(3.9*e0); s_s=q*1e25*6e-9
Epl=s_s*Cg/(Cch+Cg)/(3.9*e0); A,rho_=pois(28e-9,33e-9,39e-9,47e-9,3.9*e0,7.5*e0,3.9*e0,1e25)
print("planar TOX",Epl/1e8,"ratios",abs(A/(28e-9*3.9*e0))/Epl,abs(A/(33e-9*3.9*e0))/Epl)
# source Eq.6 constant as read from rendered PDF, vs own solution with inner electrode at r_f and eps_TOX from r_f to r_TOX
eT_,eC,eB_,nt=3.9*e0,7.5*e0,3.9*e0,1e25; rf,rT,rC,rB=20e-9,33e-9,39e-9,47e-9
alpha=(eT_/eB_)*math.log(rB/rC)+math.log(rT/rf)+(eT_/eC)*math.log(rC/rT)
Csrc=q*nt*eT_/(2*eC**2*alpha)*(rT**2*math.log(rC/rT)-0.5*(rC**2-rT**2)*(1+2*(eC/eB_)*math.log(rB/rC)))-q*nt*rT**2/(2*eC)
A,rho_=pois(rf,rT,rC,rB,eT_,eC,eB_,nt); Cown=-(A-rho_*rT**2/2)/eC
print("source Eq6 C =",Csrc," own C(inner r_f=20nm) =",Cown," rel diff",(Csrc-Cown)/Cown)
A28,_=pois(28e-9,rT,rC,rB,eT_,eC,eB_,nt); C28=-(A28-rho_*rT**2/2)/eC
print("own C(inner 28nm) =",C28," rel diff vs r_f=20:",(C28-Cown)/Cown)
for rr in (33e-9,36e-9,39e-9): print(f"  F at r={rr*1e9:.0f}: source-C {(-Csrc/rr-q*nt*rr/(2*eC))/1e8:+.3f}  28nm {(-C28/rr-q*nt*rr/(2*eC))/1e8:+.3f} MV/cm")
# Eq.8 as printed at t=0
ni=[3.0,2.0,1.0]; print("Eq8 printed at t=0:",sum(ni)-sum(n*math.exp(0) for n in ni),"(physical:",sum(ni),")")
for er in (7.5,4.0):
    dphi=math.sqrt(q*1e8/(math.pi*er*e0)); print(f"PF lowering er={er}: {dphi:.3f} eV factor {math.exp(dphi/(kB*298.15/q)):.2e}")
Cng=2*math.pi*e0*3.9*22e-9/math.log(47/39); Vc=math.pi*(39**2-33**2)*22*1e-21
print("C_NG",Cng,"electrons",0.27*Cng/q,0.18*Cng/q,"dn",0.27*Cng/q/Vc,"deep",3.5e19*Vc,"shallow",0.6e19*Vc,"flux",33/36)
kT=kB*298.15/q; print("e(1.8)/e(0.84)",math.exp(-(1.8-0.84)/kT),"STL +-sigma",math.exp(-0.4/kT),"per 0.1eV",math.exp(-0.1/kT))
