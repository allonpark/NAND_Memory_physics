# -*- coding: utf-8 -*-
# W44 재검수 독립 검산 (writer 코드 미사용)
import math,random,sys,sympy as sp
sys.stdout.reconfigure(encoding="utf-8")
q=1.602176634e-19; e0=8.8541878128e-12
def solve(layers,rho_layer):
    # layers: [(r_in,r_out,eps_r,rho)]; V(inner)=V(outer)=0 ; D*r = A + sum charge
    def integ(A):
        V=0; acc=A
        for a,b,er,rho in layers:
            e=er*e0
            V+=(acc*math.log(b/a)+rho*((b*b-a*a)/2-a*a*math.log(b/a))/2)/e
            acc+=rho*(b*b-a*a)/2
        return V
    A=-integ(0)/(integ(1)-integ(0))
    return A
n=1e25; rho=-q*n; nm=1e-9
cases={"A":[(28,33,3.9,0),(33,39,7.5,rho),(39,47,3.9,0)],
       "B":[(20,33,3.9,0),(33,39,7.5,rho),(39,47,3.9,0)],
       "C":[(20,28,11.7,0),(28,33,3.9,0),(33,39,7.5,rho),(39,47,3.9,0)]}
for k,L in cases.items():
    L=[(a*nm,b*nm,e,r) for a,b,e,r in L]; A=solve(L,rho)
    Q=rho*((39*nm)**2-(33*nm)**2)/2
    E=lambda D_r,r,er: D_r/(r*er*e0)/1e8
    z=math.sqrt((33*nm)**2-2*A/rho)/nm
    print(k,"TOX28/33 %.4f %.4f"%(E(A,28*nm,3.9),E(A,33*nm,3.9)),"CTL33/39 %.4f %.4f"%(E(A,33*nm,7.5),E(A+Q,39*nm,7.5)),
          "BOX39/47 %.4f %.4f"%(E(A+Q,39*nm,3.9),E(A+Q,47*nm,3.9)),"zero %.2f"%z,"image %.1f%%"%(100*abs(A/Q)))
# planar sheet at CTL centre, case B (13 nm oxide-equivalent)
s=q*n*6*nm; Cin=13*nm/(3.9*e0)+3*nm/(7.5*e0); Cg=3*nm/(7.5*e0)+8*nm/(3.9*e0); Ep=s*Cg/(Cin+Cg)/(3.9*e0)/1e8
print("planar B",Ep,"ratios at r=20(inner edge) & 33:",)
LB=[(a*nm,b*nm,e,r) for a,b,e,r in cases["B"]]; A=solve(LB,rho)
for r in (20,28,33): v=abs(A/(r*nm*3.9*e0))/1e8; print("  r=%d E=%.3f ratio=%.3f"%(r,v,v/Ep))
# source Eq.6 C vs own solution, random sets
random.seed(11); worst=0
for _ in range(20):
    rf=random.uniform(5,30)*nm; rT=rf+random.uniform(2,20)*nm; rC=rT+random.uniform(2,10)*nm; rB=rC+random.uniform(2,12)*nm
    eT,eC,eB=[random.uniform(2,20) for i in range(3)]
    al=(eT/eB)*math.log(rB/rC)+math.log(rT/rf)+(eT/eC)*math.log(rC/rT)
    C=q*n*(eT*e0)/(2*(eC*e0)**2*al)*(rT**2*math.log(rC/rT)-0.5*(rC**2-rT**2)*(1+2*(eC/eB)*math.log(rB/rC)))-q*n*rT**2/(2*eC*e0)
    A=solve([(rf,rT,eT,0),(rT,rC,eC,rho),(rC,rB,eB,0)],rho); own=-(A-rho*rT**2/2)/(eC*e0)
    worst=max(worst,abs(C/own-1))
print("Eq6 C max rel diff",worst)
# Fig.9 pixel measurement -> values (600 dpi: y(0)=row 1593, y(3e19)=row 428)
v=lambda row:(1593-row)/(1593-428)*3e19
st1,st2,st3,sto=v(1417),v(1475),v(1449.5),v(1414.5); d3,do=v(665),v(732.5)
print("Fig9 STL %.3g %.3g %.3g one-shot %.3g DTL final %.4g one %.4g"%(st1,st2,st3,sto,d3,do))
print("R re %.3f one %.3f refilled %.3f drop %.3f"%(d3/(d3+st3),do/(do+sto),d3/(d3+st1),st2/st1-1))
# item 1 temperature decomposition
T,k,Ea,G0,A0=sp.symbols('T k Ea G0 A0',positive=True); B=sp.Function('B')(T); E=sp.Function('E')(T)
M=G0*sp.exp(-Ea/(k*T))*A0*sp.exp(-B/E)
print("dlnM/dT - claim =",sp.simplify(sp.diff(sp.log(M),T,)-(Ea/(k*T**2)-sp.diff(B,T)/E+B*sp.diff(E,T)/E**2)) if False else sp.simplify(sp.diff(-Ea/(k*T)-B/E,T)-(Ea/(k*T**2)-sp.diff(B,T)/E+B*sp.diff(E,T)/E**2)))
# item 2 mean field with IL
y=0.01; eF,eI=25.0,3.9
for ratio in (0.0,0.25,1.0):
    w=ratio*y; SI=-math.log(1-w)/eI if w else 0; SF=math.log(1+y)/eF
    qch=(y/eF-SF)/(SI+SF); mean=((qch+1)*math.log(1+y)-y)/y
    f=(y/eF)/(y/eF+w/eI)
    print("t_I/t_F",ratio,"mean E eF/P0 %.6f  claim -(y/2)(1-f) %.6f"%(mean,-(y/2)*(1-f)))
