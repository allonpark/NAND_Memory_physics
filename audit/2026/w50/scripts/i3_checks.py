"""Checks for W50 item 3 (arXiv:2612.18761 v1). Pure Python + sympy/mpmath. No network, no input files."""
import math, sympy as sp
def P(*a,**k): print(*a,**k)

# ---------- source inputs (Table I and captions) ----------
lam=40e-9; kb=315.; rhob=2.33e-8; ks=0.55; kc=398.
cw,xw,cc,xc=130.,19.3e3,390.,8.94e3
q=6.4e-19; om=1.7e-29; B=78e9; beta=3.4e-3; aws=1.4e-5; Ta=300.; Lz=2.45e-8
rmin=0.018; alpha=1.5

# ---------- C1 Table/Eq consistency ----------
P('C1 rho_b from WF 2.45e-8*300/315 =',Lz*300/315)
P('   neck 0.018*32, 0.018*80 nm =',0.018*32,0.018*80)

# ---------- C2 size effect, Eqs (3)-(5), summed in closed form over j ----------
def kred(a,eps,n=400,m=400,printed=False):
    """a=r*R0/lambda. sum_j j e^{j-1} exp(-j z) = e^{-z}/(1-eps e^{-z})^2. midpoint in t and x=sin(p)."""
    s=0.
    for i in range(m):
        t=(i+.5)*(math.pi/2)/m; st=math.sin(t); w=math.cos(t)**2*st
        si=0.
        for k in range(n):
            u=(k+.5)/n; x=u**2 if a<0.2 else u           # denser near x=0 for thin wires
            jac=2*u if a<0.2 else 1.
            g=math.exp(-a*x/st); si+=math.sqrt(1-x*x)*jac*g/(1-eps*g)**2
        s+=w*si/n
    s*=(math.pi/2)/m
    # printed prefactor is (1-eps^2); Dingle-type prefactor (1-eps)^2 gives k>0 and k(0)=0
    return 1-12/math.pi*((1-eps**2) if printed else (1-eps)**2)*s
for eps in (.9,.45):
    for r in (1.,rmin):
        k=kred(r*32/40,eps); P(f'C2 eps={eps} r={r}: k={315*k:.2f} W/mK, rho={rhob/k:.3e} ohm m, rho/rho_b={1/k:.2f}')
for r in (1.,rmin): P(f'   printed prefactor 1-eps^2, eps=.9, r={r}: k/k_b = {kred(r*.8,.9,printed=True):.3f}')
e_=sp.Symbol('e');P('   r->0 limit, S=(pi/12)/(1-e)^2: printed',sp.simplify(1-(1-e_**2)/(1-e_)**2),'; with (1-e)^2:',sp.simplify(1-(1-e_)**2/(1-e_)**2))
P('C2b which radius gives the source neck values 27.89 W/mK, 2.63e-7 ohm m, ratio 6.2?')
for r in (.006,.007,.008,.018):
    k9=kred(r*.8,.9,800,800); P(f'   r={r}: k={315*k9:.2f}, rho={rhob/k9:.3e}, rho(.45)/rho(.9)={k9/kred(r*.8,.45,800,800):.2f}; source fits B1 {189.48*math.atan(12.27*r):.1f}, B2 {4.27e-8/math.atan(22.18*r):.3e}')
P('   0.007*32 nm =',.007*32,'nm; J_m of Eq 23 at r=0.018, V=0.94:',.94/(500e-9*rhob/kred(rmin*.8,.9,800,800)))
r9=1/kred(rmin*.8,.9); r45=1/kred(rmin*.8,.45); P('   rho(0.018) ratio eps .45/.9 =',r45/r9,'(source 6.2)')

# ---------- C3 slit profile: what is conserved? ----------
d,a,L,y=sp.symbols('d alpha L y',positive=True)
s=sp.sqrt(1+4*d/(a*L)); y1=L/(2*s); R=1+d+(a*L-sp.sqrt(a*L*(4*d+a*L)))/2
wall=1+d+a*L/2-(4*d/L+a)*y
I1=sp.simplify(2*(R*y1+sp.integrate(wall,(y,y1,L/2)))-L)
I2=2*(R**2*y1+sp.integrate(sp.expand(wall**2),(y,y1,L/2)))
P('C3 integral r dy - L =',I1, '; at slit bottom r =',sp.simplify(wall.subs(y,L/2)))
for R0 in (32,80):
    v=I2.subs({d:.982,a:1.5,L:sp.Rational(500,R0)}).evalf()/(500/R0)
    P(f'   R0={R0}: mean r^2 at d=0.982 = {float(v):.4f} (1 if volume conserved)')

def geom(R0,Lw,dd=1-rmin):
    LL=Lw/R0; de=dd+.5*(alpha*LL-math.sqrt(alpha*LL*(4*dd+alpha*LL)))
    ya=LL/(2*math.sqrt(1+4*dd/(alpha*LL)))
    return LL,1+de,ya
LL,rb,ya=geom(32e-9,500e-9); P(f'   Lw/R0={LL:.3f}, base radius={rb:.4f}, slit half width={LL/2-ya:.3f} (x R0)')

# ---------- C4 Eq (10): electric field integral ----------
Ls,R0s,lams,V=sp.symbols('Lw R0 lambda V',positive=True)
P('C4 integral of printed E over wire / V =',sp.simplify((V/Ls)*1*R0s/V),' (uniform or not: dphi/dy integrates to 1)')
P('   R0/Lw =',32/500,'; printed field too small by Lw/R0 =',500/32)
P('   Fig 5(c) red base line read 0.82e5 V/m; dV/Lw =',.8/500e-9,' ratio =',.8/500e-9/.82e5,'; (Lw/R0)*(lambda/R0) =',500/32*40/32)

# ---------- C5 Eq (23) vs Eq (7)+(10) in the source's own uniform-J picture ----------
def prof(R0,Lw,eps=.9,dd=1-rmin,cache={}):
    key=(R0,Lw,eps,dd)
    if key not in cache:
        LL,rb,ya=geom(R0,Lw,dd); kB=kred(rb*R0/lam,eps); kN=kred((1-dd)*R0/lam,eps)
        cache[key]=(LL,rb,ya,kB,kN)
    return cache[key]
def meanR(p):
    LL,rb,ya,kB,kN=p; h=LL/2-ya
    return (1/kB*LL+(1/kN-1/kB)*h)/LL
p=prof(32e-9,500e-9); mR=meanR(p); RB=1/p[3]; RN=1/p[4]
P(f'C5 R_base={RB:.3f} R_neck={RN:.3f} mean R={mR:.3f}; J(Eq23)={.94/(500e-9*rhob*RN):.3e}; J=V/int(rho dy)={.94/(500e-9*rhob*mR):.3e}; ratio={RN/mR:.2f}')
RNs=2.63e-7/rhob; mRs=RB*.82/.62
P(f'   with source neck value R={RNs:.2f} and mean R from Fig 5(c) base lines (0.82/0.62): mean R={mRs:.3f}; J(Eq23)={.94/(500e-9*rhob*RNs):.3e}; J=V/int(rho dy)={.94/(500e-9*rhob*mRs):.3e}; ratio={RNs/mRs:.2f}')
p8=prof(80e-9,500e-9); P(f'   R0=80 nm: ratio R_neck/meanR = {1/p8[4]/meanR(p8):.2f}')
P(f'   area ratio (base/neck) = {(p[1]/rmin)**2:.0f}')

# ---------- C6 electromigration and thermal stress ----------
def GB(V): return V*q*32e-9/(om*500e-9)/1e9
pl=lambda V: GB(V)*(.62/.82-1)          # Eq (12) at y=Lw with R(Lw)/mean R from Fig 5(c)
P(f'C6 G*B at 0.8 V = {GB(.8):.3f} GPa; plateau sigma(Lw) = {pl(.8):.3f} GPa (Fig 5d read -0.47); sigma(Lw/2) = half by symmetry')
for Tm,V,src in ((950,.94,2.67),(500,.72,1.07)):
    th=-3*aws*B*(Tm-Ta)/1e9
    P(f'   Tm={Tm}: thermal {th:.3f}; total with plateau {th+pl(V):.2f}, with neck midpoint {th+pl(V)/2:.2f}; source -{src}')
P(f'   plateau at 0.8 V without the extra R0/Lw: {pl(.8)*500/32:.1f} GPa')
P('   Fig 5(f) most compressive 1.47 vs 0.53: ratio',1.47/.53,', increase %',(1.47/.53-1)*100)

# ---------- C7 fits, Sec IV-V arithmetic ----------
P('C7 B3,B4,B5 at 500 nm:',.00025*500**1.3266,4.30054e12+5.66097e9*500,-2.8728+.00041*500)
J=lambda R:9.40232e13/R**.74385
P('   B9 J at 32,33,58.5,77 nm:',*(f'{J(x):.2e}' for x in (32,33,58.5,77)))
P('   model/exp: 33 nm end',J(33)/3.5e12,' 58.5 nm end',J(58.5)/1.3e12,' (source ranges 7.2/3.5, 4.8/1.3 =',7.2/3.5,4.8/1.3,')')
P('   B7 at 1000 nm:',2.3155e12+2.56102e9*1000,'; ratio 4-4.5 to 1.25-1.6:',4/1.6,4.5/1.25)
P('   1 - 0.81/1.3 =',1-.81/1.3,'; 1.3/0.81 =',1.3/.81)
P('   eps .45, T 500: source J 8.1e11 at 0.67 V -> 0.66 V gives',8.1e11*.66/.67,', divided by the factor',8.1e11*.66/.67/(1+beta*200),'; source 7.82e12, ratio',7.82e12/(8.1e11*.66/.67))
P('   total stress there: thermal -0.655, EM at .67 V = 1.49-.655 =',1.49-.655,'; at .66 V expect',.655+.835*.66/.67,'; source 1.07')
P('   factor implied by 4.98/7.13 and 1.38/0.94:',1.38/.94/(4.98/7.13),'-> T =',300+(1.38/.94/(4.98/7.13)-1)/beta)
P('   factor 1+beta*(950-300) =',1+beta*650,', (500 K) =',1+beta*200)

# ---------- finite-volume solver ----------
def solve(R0,Lw,V,mode,eps=.9,ds=300e-9,dc=20e-9,n=1200,nc=500,selfc=False,clamp=False,noloss=False,srcneck=False):
    """mode 'A': Eqs (14)-(21) as printed.  'B': same uniform-J picture, SI-consistent scaling and flux continuity.
    'C': as B plus wire cross-section r^2 (current, conduction, heat loss) and local k(r). Contacts: same section as r=1 wire (assumption)."""
    LL,rb,ya,kB,kN=prof(R0,Lw,eps); h=LL/2-ya
    if srcneck: kN=kred(.007*R0/lam,eps)
    if mode=='C' :
        # local reduced conductivity by interpolation table in ln r
        key=(R0,eps)
        if key not in TAB: TAB[key]=[(math.log(rmin)+i*(math.log(1.2)-math.log(rmin))/40) for i in range(41)]; TABV[key]=[kred(math.exp(z)*R0/lam,eps,200,200) for z in TAB[key]]
    def K(yy):
        t=min(1.,abs(yy-LL/2)/h)
        if mode!='C': return kN+(kB-kN)*t, 1/kN+(1/kB-1/kN)*t, 1.
        r=rmin+(rb-rmin)*t; z=(math.log(r)-TAB[(R0,eps)][0])/(TAB[(R0,eps)][1]-TAB[(R0,eps)][0]); i=min(39,int(z)); f=z-i
        k=TABV[(R0,eps)][i]*(1-f)+TABV[(R0,eps)][i+1]*f
        return k,1/k,r*r
    # mesh: contact, wire (graded to centre), contact
    half=[ (LL/2)*((math.exp(7*(i/(n//2)))-1)/(math.exp(7)-1)) for i in range(n//2+1)]
    ye=[LL/2-v for v in reversed(half)]+[LL/2+v for v in half[1:]]
    cl=0. if clamp else 4*LL
    ce=[] if clamp else [-cl+cl*i/nc for i in range(nc)]
    edges=ce+ye+([] if clamp else [LL+cl*(i+1)/nc for i in range(nc)])
    N=len(edges)-1; c=[(edges[i]+edges[i+1])/2 for i in range(N)]; w=[edges[i+1]-edges[i] for i in range(N)]
    wire=[0<x<LL for x in c]; k=[];g=[];Rr=[];Ar=[]
    fac=(cw*xw)/(cc*xc) if mode=='A' else 1.   # Eq (19)-(20): flux continuity uses diffusivities; scale contact rows
    for i in range(N):
        if wire[i]:
            kk,rr,A=K(c[i]); k.append(kb*kk*A); g.append(0 if noloss else ks*R0/ds*A); Rr.append(rr); Ar.append(A)
        else: k.append(kc*fac); g.append(0 if noloss else ks*R0*R0/(dc*ds)*fac); Rr.append(0.);Ar.append(1.)
    T=[Ta]*N
    for it in range(200 if selfc else 1):
        tf=[(1+beta*(T[i]-Ta)) if selfc else 1. for i in range(N)]
        dF=sum(Rr[i]*tf[i]/Ar[i]*w[i] for i in range(N) if wire[i])
        amp=V*V/(rhob*dF*dF)
        if mode=='A': amp*=R0**3/(lam*Lw**2)
        a=[0.]*N;b=[0.]*N;cu=[0.]*N;rhs=[0.]*N
        for i in range(N):
            if i>0: a[i]=-1/(w[i-1]/2/k[i-1]+w[i]/2/k[i])
            if i<N-1: cu[i]=-1/(w[i+1]/2/k[i+1]+w[i]/2/k[i])
            b[i]=-(a[i]+cu[i])+g[i]*w[i]
            if i in (0,N-1): b[i]+=k[i]/(w[i]/2)
            qh=amp*Rr[i]/Ar[i]*w[i]
            if selfc: rhs[i]=qh*tf[i]
            else: b[i]-=qh*beta; rhs[i]=qh
        for i in range(1,N):
            m=a[i]/b[i-1]; b[i]-=m*cu[i-1]; rhs[i]-=m*rhs[i-1]
            if b[i]<=0: return 1e9,None      # linear operator lost positivity: thermal runaway
        X=[0.]*N; X[-1]=rhs[-1]/b[-1]
        for i in range(N-2,-1,-1): X[i]=(rhs[i]-cu[i]*X[i+1])/b[i]
        new=[Ta+.5*(X[i]+T[i]-Ta) if selfc else Ta+X[i] for i in range(N)]
        err=max(abs(new[i]-T[i]) for i in range(N)); T=new
        if selfc and err<1e-4: break
    Imean=V/(R0*rhob*dF)     # J at r=1 section (mode C) or uniform J (A,B)
    return max(T),Imean
TAB={};TABV={}
def crit(R0,Lw,mode,Tm=950.,**kw):
    lo,hi=1e-3,10.
    for _ in range(38):
        m=math.sqrt(lo*hi)
        if solve(R0,Lw,m,mode,**kw)[0]>Tm: hi=m
        else: lo=m
    V=math.sqrt(lo*hi); return V,solve(R0,Lw,V,mode,**kw)[1]
if __name__=='__main__':
    # C8 closed-form solution of Eqs (14)-(21) for a wire without neck (constant K,R), then the solver
    def ana(V,R0,Lw,heat=1.,b=beta):
        LL=Lw/R0;K0=kred(R0/lam,.9);A=heat*V*V/rhob*R0**3/(lam*Lw**2)/(K0*(LL/K0)**2)
        k=kb*K0;g=ks*R0/300e-9;gc=ks*R0*R0/(20e-9*300e-9);m=math.sqrt(gc/kc)
        H=(cw*xw)/(cc*xc)*kc*m/math.tanh(m*4*LL); z=(g-A*b)/k; w=math.sqrt(abs(z))*LL/2; q_=2*w/LL; pp=A/k/z
        if z>0: co,sl=math.cosh(w),q_*math.sinh(w)
        else: co,sl=math.cos(w),-q_*math.sin(w)
        den=k*sl+H*co
        if den<=0 or (z<0 and w>math.pi/2): return None
        C=H*pp/den; return Ta+pp-C,Ta+pp-C*co
    P('C8 no neck, 0.8 V, 32/500 nm, Eqs as printed (peak, junction):',ana(.8,32e-9,500e-9),' None = no steady solution; Fig 5a read 460, 440')
    P('   same without beta:',ana(.8,32e-9,500e-9,b=0.))
    P('   at 0.4 V:',ana(.4,32e-9,500e-9),' largest V with a steady solution:',end=' ')
    lo,hi=.1,2.
    for _ in range(50):
        m=(lo+hi)/2
        if ana(m,32e-9,500e-9): lo=m
        else: hi=m
    P(round(lo,4))
    lo,hi=.01,.6
    for _ in range(50):
        m=(lo+hi)/2; u=ana(.8,32e-9,500e-9,heat=m)
        if u and u[0]<460: lo=m
        else: hi=m
    P('   heat multiplier that would give 460 K:',round(lo,3),ana(.8,32e-9,500e-9,heat=lo))
    for R0,Lw,src in ((32,100,.00025*100**1.3266),(32,300,.00025*300**1.3266),(32,500,.94),(32,600,.00025*600**1.3266),(80,300,.0000748*300**1.2892),(80,500,.0000748*500**1.2892)):
        v,_=crit(R0*1e-9,Lw*1e-9,'A',srcneck=True); P(f'   with neck, as printed R0={R0} Lw={Lw}: Vcrit={v:.3f} V; source {src:.3f}')
    v1=crit(32e-9,500e-9,'A',srcneck=True,n=600,nc=250)[0]; P('   half mesh 32/500:',round(v1,4))
    P('C9 Kohlrausch bound, ends at 300 K, no lateral loss: V=2 sqrt(Lz(Tm^2-Ta^2)) =',2*math.sqrt(Lz*(950**2-300**2)))
    P('   healing length wire sqrt(k R0 ds/ks) nm:',1e9*math.sqrt(287.7*32e-9*300e-9/ks))
    for mode in 'BC':
        for nl in (True,False):
            v,_=crit(32e-9,500e-9,mode,selfc=True,clamp=True,noloss=nl); P(f'   solver {mode}, ends clamped, substrate loss {not nl}: {v:.3f} V')
    P('C10 variants: Vcrit and current density J at the r=1 section (B: uniform J)')
    for mode in 'BC':
        for R0 in (32,80):
            for Lw in (100,300,500,600):
                if R0==80 and Lw in(100,600): continue
                v,j=crit(R0*1e-9,Lw*1e-9,mode,selfc=True); ex=f', J_neck={j/rmin**2:.2e}' if mode=='C' else ''
                P(f'   {mode} R0={R0} Lw={Lw}: V={v:.3f} V, J={j:.2e} A/m2{ex}')
    P('C11 neck radius/mean free path (R0=32) =',.018*32/40)
    P('   half mesh C 32/500:',crit(32e-9,500e-9,'C',selfc=True,n=600,nc=250))
    P('C12 coaxial check:',sp.integrate(sp.Symbol('Q')/(2*sp.pi*sp.Symbol('e')*y),(y,1,sp.Symbol('b',positive=True))))
    P('C13 peak T allowed by the bound at 0.94 V, 0.8 V:',math.sqrt(300**2+.94**2/(4*Lz)),math.sqrt(300**2+.8**2/(4*Lz)))
    G_,R_=sp.symbols('G R',positive=True); P('   Eq (12) for constant R: sigma =',sp.simplify(G_/(R_*L)*(-R_*y+R_*y)))
    P('   steady-state junction factor (c*rho)_c/(c*rho)_w kept in Eqs (19)-(20):',cc*xc/(cw*xw))
    P('   J at 500 vs 100 nm, R0=32: source B4',(4.30054+5.66097e-3*500)/(4.30054+5.66097e-3*100),' B:',2.63/9.93,' C:',5.54/10.5)
    P('   source Fig 6(b) read 4.56e12 at 100 nm, 7.13e12 at 500 nm: ratio',7.13/4.56)
    P('   Q0 printed / expected = R0^3/(lambda Lw^2) =',32**3/(40*500**2),'= (R0/Lw)^2*(R0/lambda) =',(32/500)**2*.8)
    P('   full mesh, more digits: A',crit(32e-9,500e-9,'A',srcneck=True)[0],' C',crit(32e-9,500e-9,'C',selfc=True)[0])
