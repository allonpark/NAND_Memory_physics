"""Item 4 symbolic and arithmetic checks (SymPy). Inputs: printed values, or values read from vector figures (i4_*_out.txt)."""
import sympy as sp, sys
sys.stdout.reconfigure(encoding="utf-8"); print("sympy",sp.__version__)
t,A,tau,b,B,tn,n,c,Q,e,r,ri,ro=sp.symbols('t A tau beta B tau_n n c Q epsilon r r_i r_o',positive=True)
h=sp.Function('h')(t); P1,P2=sp.Function('P1')(t),sp.Function('P2')(t); N=sp.Function('N')(t)
print("C1 invariance (P+h)-(N+h)-(P-N) =",sp.simplify((P1+h)-(N+h)-(P1-N)),"; (P1-N)-(P2-N) =",sp.simplify((P1-N)-(P2-N)))
f=B*(t/tn)**n; print("C2 B->B c^n, tau_n->c tau_n leaves N unchanged:",sp.simplify(sp.powsimp(sp.expand_power_base(f.subs({B:B*c**n,tn:c*tn},simultaneous=True)/f,force=True))))
u=sp.symbols('u',positive=True); print("C3 SE for u=(t/tau)^beta<<1: A*(",sp.series(1-sp.exp(-u),u,0,3),") -> power law with exponent beta")
print("C4 printed: P-N at RT 1000 s",{k:v-255 for k,v in dict(HfOx=153,AlOx=416,NbOx=46).items()},"measured (Fig SI-7) HfOx -101, AlOx 169, NbOx -216; differences 416-153 =",416-153,", 153-46 =",153-46,"measured 269, 115")
print("C5 lower bound of a negative term if P>=0 (NbOx stack): 216, 528, 1037 mV")
k=8.617333262e-5
def Ea(a,b,T1,T2): return float(k*sp.log(sp.Rational(b,a))/(1/T1-1/T2))
for nm,v in(('published N',(254,663,2376)),('alternative N of equal or better fit',(225,530,1050)),('published P, HfOx',(153,341,1484)),('published P, NbOx',(46,153,1369)),('published P, AlOx',(416,571,1903))):
    print("C6 apparent energy",nm,v,"RT(298.15 K assumed)-80C",round(Ea(v[0],v[1],298.15,353.15),2),"eV; 80-120C",round(Ea(v[1],v[2],353.15,393.15),2),"eV; ratio 120C/RT",round(v[2]/v[0],1))
q=1.602176634e-19
for nm,C in(('on-off 8.5 pF',8.5e-12),('total 32 pF',32e-12)):
    c0=C/(1600e-8); print("C7",nm,f"C/A={c0*1e6:.2f} uF/cm2;",{m:f"{m*1e-3*c0/q:.1e} cm-2" for m in(416,1050,1903,2376)})
print("C8 time: 1-2.5/8 =",1-2.5/8,"; 1-1.6/51 =",round(1-1.6/51,3),"; 1-0.8/48 =",round(1-.8/48,3),"; 1-1510/10148 =",round(1-1510/10148,3),"; stress only 9 x 1500 s =",9*1500/3600,"h; edges 214/1007 =",round(214/1007,3))
print("C9 holdout window: log10(1500/1000) =",round(float(sp.log(1.5,10)),3),"decade of",round(float(sp.log(1500/1e-5,10)),2),"decades")
print("C10 pooled RMSE HfOx: fit",round((( 2.6**2+4.2**2+9.1**2)/3)**.5,1),"holdout",round(((1.6**2+11.0**2+39.9**2)/3)**.5,1))
print("C11 ln[1/(2 pi f tau0)], tau0 1 ns:",{f:round(float(sp.log(1/(2*sp.pi*f*sp.Float('1e-9')))),2) for f in(10,20000,100000)})
om=2*sp.pi*1e5; print("C12 quadrature 9.13 uS ->",round(float(9.13e-6/om*1e12),1),"pF; 5.20 uS ->",round(float(5.20e-6/om*1e12),1),"pF")
S_,qq,lam,be=sp.symbols('S q lambda beta_t'); print("C13 units N_OT: (C/V/s)/(C*cm*cm^2/s) = V^-1 cm^-3 (consistent with cm^-3 eV^-1)")
E1=Q/(2*sp.pi*e*r); print("C14 coaxial: Delta V =",sp.simplify(sp.integrate(E1,(r,ri,ro))))
print("C15 I at Vth criterion: 30 uA * L/W =",30*20/40,"uA; Vth0 0.49-0.66 V")
