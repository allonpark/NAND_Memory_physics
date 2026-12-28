"""Item 3 checks (SymPy). Inputs: printed table values; map peaks printed on the color bars; track radius from i3_figread_out.txt."""
import sympy as sp, sys
sys.stdout.reconfigure(encoding="utf-8"); print("sympy",sp.__version__); print("labels = check numbers of the supplementary table of item 3; C9 is in the figure-reading output; aux = not in the table")
R=sp.Rational; q=1.602176634e-19
T={'channel':((32,33),(32,33),(23,24)),'sub1.5':((17,18),(100,None),(21,22)),'sub20':((27,28),(200,None),(86,87)),'top':((16,17),(70,80),(8,9)),'diag':((270,280),(290,300),(310,320))}  # 1e-3 pC/um
m=lambda b:R(b[0]+b[1],2)
print("C1 Table III from midpoints; C2 range from bracket ends")
for k,(g,b,f) in T.items():
    hi,lo=(g,f) if m(g)>m(f) else (f,g)
    print("  ",k,"GAA" if hi is g else "FinFET","higher by",round(float(m(hi)/m(lo)-1)*100,1),"% ; range",round((hi[0]/lo[1]-1)*100,1),"-",round((hi[1]/lo[0]-1)*100,1),"%")
print("C3 GAA-BDI/GAA: sub1.5 >",round(100/17.5,1)," sub20 >",round(200/27.5,1)," top",round(75/16.5,2),"range",round(70/17,2),"-",round(80/16,2)," diag",round(295/275,3),"; FinFET/GAA-BDI diag",round(315/295,3),"range",round(310/300,3),"-",round(320/290,3))
print("aux lowest threshold over five strikes, midpoints: GAA 0.0165 (top), GAA-BDI 0.0325 (channel), FinFET 0.0085 (top); ratios to FinFET",round(16.5/8.5,2),round(32.5/8.5,2))
print("C4 thin pillar 0.11-0.12: vs GAA",round(115/27.5,2),"range",round(110/28,2),"-",round(120/27,2),"; vs FinFET",round(115/86.5,2),"range",round(110/87,2),"-",round(120/86,2),"; channel-strike GAA/FinFET",round(32.5/23.5,2),"range",round(32/24,2),"-",round(33/23,2),"; width ratios",round(13/6,2),round(17/6,2))
print("C5 rise of threshold 1.5->20 nm: GAA",27.5-17.5,"FinFET",86.5-21.5,"(1e-3 pC/um); ratio",round(65/10,1),"range",round(64/11,1),"-",round(66/9,1),"; factors",round(27.5/17.5,2),round(86.5/21.5,2),"; 1/W resistor predicts slope ratio",round(13/6,2))
print("C6 top strike silicon path: fin 50 nm, sheets",3*6,"nm, ratio",round(50/18,2),"; LET ratio 1.94, range",round(16/9,2),"-",round(17/8,2),"; GAA/GAA-BDI share",round(16.5/75,2),"range",round(16/80,2),"-",round(17/70,2))
print("aux diagonal width: (13+17)/(6+6) =",30/12,"; LET ratio FinFET/GAA",round(315/275,3))
# Gaussian track
L,w,r,x,W=sp.symbols('L w r x W',positive=True)
N=L/(sp.pi*w**2)*sp.exp(-r**2/w**2); print("C7 integral of N over the plane =",sp.simplify(sp.integrate(N*2*sp.pi*r,(r,0,sp.oo))),"; fraction inside |x|<W/2 =",sp.simplify(sp.integrate(sp.exp(-x**2/w**2)/(sp.sqrt(sp.pi)*w),(x,-W/2,W/2))))
per=1e-12/q*1e4   # pairs/cm per pC/um
print("   1 pC/um =",f"{per:.3e}","pairs/cm")
at=5.0e22
for nm,p,l in (('channel GAA',3.763e22,.0325),('channel FinFET',3.454e22,.0235),('sub1.5 GAA',1.040e22,.0175),('sub1.5 FinFET',2.589e22,.0215),('sub20 GAA',2.008e22,.0275),('sub20 FinFET',7.447e22,.0865),('sub20 GAA thin',1.844e22,.115),('top GAA',1.057e22,.0165),('top FinFET',1.499e22,.0085),('diag GAA',3.281e23,.275),('diag FinFET',1.666e23,.315)):
    print("C10" if nm.startswith("diag") else "aux",nm,f"peak {p:.3e}; peak/LET {p/l:.2e}; if plotted at flip LET w = {(per*l/(3.141592653589793*p))**.5*1e7:.2f} nm; peak/atoms {p/at:.2f}; peak/valence electrons {p/(4*at):.2f}")
a=[3.763e22/.0325,3.454e22/.0235,1.040e22/.0175,2.589e22/.0215,2.008e22/.0275,7.447e22/.0865,1.844e22/.115,1.057e22/.0165,1.499e22/.0085,3.281e23/.275,1.666e23/.315]
print("C11 peak/LET max/min =",round(max(a)/min(a),1),"; without thin pillar",round(max(a)/min(a[:6]+a[7:]),1),"; thin-pillar vs FinFET sub20",round((7.447e22/.0865)/(1.844e22/.115),1))
print("aux w=1.15 nm: peak per pC/um",f"{per/(3.14159265*(1.15e-7)**2):.2e}","cm^-3; at 0.275:",f"{.275*per/(3.14159265*(1.15e-7)**2):.2e}; w needed to keep peak below 5e22 at 0.275 pC/um: {(per*.275/(3.14159265*5e22))**.5*1e7:.1f} nm")
for ww in (1.15,3,5,10,20):
    f6,f13=[float(sp.erf(sp.Float(z)/2/ww)) for z in (6,13)]; print(f"C8 w={ww} nm: fraction inside 6 nm {f6:.3f}, 13 nm {f13:.3f}, ratio {f13/f6:.2f}")
print("C13 sampled Gaussian (square grid h, point values x h^2) relative sum, worst offsets, w=1.15 nm")
for h in (1.0,1.5,2.0):
    S=lambda o:sum(float(sp.exp(-((i*h+o)/1.15)**2)) for i in range(-15,16))*h/(1.15*float(sp.sqrt(sp.pi)))
    print("   h",h,"nm: on node",round(S(0)**2,3),"mid cell",round(S(h/2)**2,3))
C=3.8e-31
for n in (1e20,1e21,1e22): print(f"C12 Auger C=3.8e-31 cm6/s (textbook, not source): n={n:.0e} -> 1/(C n^2) = {1/(C*n*n)*1e12:.3g} ps")
e0=8.8541878188e-12; c=e0/(0.56e-9/3.5+2e-9/20); print("C14 planar series capacitance 0.56 nm k3.5 + 2 nm k20 =",round(c*1e3,2),"fF/um^2; vs 34.52:",round((c*1e3/34.52-1)*100,1),"%; EOT(3.9) =",round(.56*3.9/3.5+2*3.9/20,2),"nm")
k=per*3.6e-6/(2.33e3); print("C15 1 pC/um (3.6 eV per pair, 2.33 g/cm3) =",round(k,1),"MeV cm2/mg;",{l:round(l*k,1) for l in(.0085,.0165,.0235,.0325,.1,.2,.315)})
print("aux height 3*6+3*10 =",48,"; LG1 12.8+2*2 =",16.8,"; gated perimeter N/P GAA",3*2*(13+6),3*2*(17+6),"fin",2*50+6,"nm")
Qp,ei,ri,ro=sp.symbols('Q epsilon r_i r_o',positive=True); print("C16 coaxial Delta V =",sp.integrate(Qp/(2*sp.pi*ei*r),(r,ri,ro)))
