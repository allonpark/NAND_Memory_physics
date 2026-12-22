# Checks for item 3. Inputs: numbers printed in the source (text, figure labels) or figure readings
# listed in i3_figread_out.txt. SymPy with units; no data are created here.
import sympy as sp
from sympy.physics.units import convert_to, volt, ampere, second, coulomb, farad, meter, ohm, kelvin
from sympy.physics.units import elementary_charge, boltzmann_constant
print('sympy', sp.__version__)
R=sp.Rational; ns=R(1,10**9)*second; us=R(1,10**6)*second; fF=R(1,10**15)*farad; uV=R(1,10**6)*volt
def n(x,u): return float(convert_to(x,u)/u)
base=[ampere,second,meter,volt]
q=R(1602176634,10**28); kB=R(1380649,10**29)

print('\nC1 stress time (count x (tRAS+tRP)) and aggressor-ON time')
for lab,N,on,pre in (('RowHammer/ColumnDisturb',8*10**7,36*ns,14*ns),('RowPress',56800,R(702,10)*us,14*ns)):
    print(f'  {lab}: total {n(N*(on+pre),second):.4f} s, ON {n(N*on,second):.4f} s, ON fraction {float(on/(on+pre)):.5f}')
print('  hold ratios: 70.2/7.8 =',R(702,78),' 70.2/7.2 =',float(R(702,72)))

print('\nC2 I_CD/I_RT from Fig. 3g readings (log10 I, relative)')
for vg,a,b in ((-.225,2.42,1.84),(-.2,2.73,1.78),(-.175,3.09,1.72),(-.1,4.32,1.55)): print(f'  VG={vg}: {10**(a-b):.1f}')
print('  measured CD marker (3.07) over RT fit (1.78): %.1f'%10**(3.07-1.78))

print('  marker at -0.199 V: 3.07 vs own fit there 2.75: %.1fx ; next markers -0.173 (3.11 vs 3.11) %.1fx, -0.148 (3.64 vs 3.56) %.1fx ; fit-over-RT at -0.2: 8.9'%(10**(3.07-2.75),10**(3.11-3.11),10**(3.64-3.56)))
print('\nC3 thermionic limit SS >= ln(10) kT/q')
for T in (300,R(35815,100)): print(f'  T={float(T)} K: {float(sp.log(10)*kB*T/q*1000):.2f} mV/dec')
for lab,s in (('Fig. 3g, 15.3 dec/V',R(153,10)),('Fig. 1e, 14.9 dec/V (0.15-0.25 V)',R(149,10)),('Fig. 1e, 13.97 dec/V (6 points, 0.15-0.40 V)',R(1397,100)),('Fig. 5d TCAD, 12.25 dec/V',R(1225,100))):
    ss=1/s; T=ss*q/(sp.log(10)*kB); print(f'  {lab}: SS={float(ss*1000):.1f} mV/dec -> T_max={float(T):.0f} K = {float(T)-273.15:.0f} C')

print('\nC4 Fig. 3c: cycles per 0.1 V, plotted vs total-shift vs net-of-reference')
for x,N,t,r in ((100,2138.3,.609,.580),(165,193.9,1.000,.480),(170,48.9,2.423,.460),(180,13.0,7.661,.470),(195,2187.1,.490,.441)):
    print(f'  {x} nm: plotted {N}e3 ; 0.1V/total {100/t:.1f}e3 ; 0.1V/(total-ref) {100/(t-r):.1f}e3')
T3c=((100,2138.3,.609,.580),(120,2074.9,.614,.561),(140,2322.8,.569,.510),(145,1924.5,.550,.490),(155,1392.5,.550,.480),(160,745.7,.630,.500),(165,193.9,1.000,.480),(170,48.9,2.423,.460),(175,18.0,5.810,.460),(180,13.0,7.661,.470),(185,48.9,2.423,.450),(190,330.8,.740,.450),(195,2187.1,.490,.441),(200,2659.7,.480,.441),(205,2659.7,.480,.441),(210,2730.7,.470,.450),(215,2659.7,.480,.450))
print('  net-of-reference / plotted, and change of (total-ref) that would give exact agreement:')
for x,N,t,r in T3c: print(f'   {x} nm: ratio {100/(t-r)/N:.2f} ; total-ref {t-r:.3f} uV ; needed change {100/N-(t-r):+.3f} uV')
print('  span: plotted cycles %.0fx ; total shift %.1fx'%(2730.7/13.0,7.661/.470))

print('\nC5 electrons per cycle, C_SN=10 fF')
C=10*fF; print('  e/C_SN = %.2f uV ; 0.1 V = %.0f e'%(float(q/(10*R(1,10**15))*10**6),float(R(1,10)*10*R(1,10**15)/q)))
for lab,v in (('Fig3c peak',7.661),('4a EM+CC+SAMD d0',3.37),('4a EM+CC+SAMD d1',1.75),('4a CC+SAMD d0',.46),('4a CC+SAMD d1',.39),('4a SAMD d0',.012),('4c 7.8us',111.2),('6b PWL 70.2us',930),('6b NWL 70.2us',315)):
    print(f'  {lab}: {v} uV = {v*1e-6*10e-15/1.602176634e-19:.4f} e')

print('\nC6 linear accumulation: N x dV at the DIMM counts, and cycles to 1 V (not physical past ~1 V)')
for lab,v,N in (('EM+CC+SAMD d0',3.37,8e7),('EM+CC+SAMD d1',1.75,8e7),('CC+SAMD d0',.46,8e7),('CC+SAMD d1',.39,8e7),('SAMD d0',.012,8e7),('RowPress PWL 70.2us',930,5.68e4),('RowPress NWL 70.2us',315,5.68e4)):
    print(f'  {lab}: N*dV = {N*v*1e-6:.2f} V ; cycles to 1 V = {1/(v*1e-6):.3g} ; fraction of N = {1/(v*1e-6)/N:.3g}')

print('\nC7 implied dV at measured median HCfirst (Fig. 5a) with tail shifts (Fig. 4a)')
print('  0->1: %.3f V ; 1->0: %.3f V ; HC ratio %.2f ; shift ratio %.2f'%(.716e5*3.37e-6,1.327e5*1.75e-6,1.327/.716,3.37/1.75))
print('  low whisker 0->1 0.344e5 x Fig3c peak 7.66 uV = %.3f V'%(.344e5*7.661e-6))
print('  CC+SAMD cycles for the same dV: 0->1 %.2g, 1->0 %.2g'%(.716e5*3.37/.46,1.327e5*1.75/.39))

print('\nC8 ColumnDisturb plateaus (Fig. 2 medians)')
cd=(136,850,1579,930,133); rt=(18,18,22,23,25)
print('  neighbour/aggressor: %.2f, %.2f ; retention-subtracted %.2f, %.2f'%(850/1579,930/1579,(850-18)/(1579-22),(930-23)/(1579-22)))
print('  far subarrays / retention: %.1f, %.1f ; far/aggressor %.3f, %.3f'%(136/18,133/25,136/1579,133/1579))
print('  row profile 2nd/1st, 3rd/1st: RowHammer %.2f, %.2f ; RowPress %.2f, %.2f'%(3849/8126,1676/8126,5987/8196,3674/8196))
print('  RowHammer 3rd neighbour / CD plateau: %.2f'%(1676/1579))

print('\nC9 RowPress hold: mean net current I=C dV/t')
for lab,v,t in (('7.8us PWL',R(1112,10),R(78,10)),('70.2us PWL',930,R(702,10)),('70.2us NWL',315,R(702,10))):
    print(f'  {lab}: {n(C*v*uV/(t*us),ampere) if False else float(10*R(1,10**15)*v*R(1,10**6)/(t*R(1,10**6)))*1e12:.4f} pA')
print('  dV ratio 930/111.2 = %.2f for time ratio 9.0'%(930/111.2))
print('  PWL/NWL: 36 ns %.2f ; 70.2 us %.2f'%(.65/3.10,930/315))
print('  leakage needed for 0.1 V in 4 s on 10 fF: %.3f fA'%(10*.1/4))

print('\nC10 single-lump wordline coupling: R(CC+CW)V\' + V = R CC dVa/dt')
t,tr,Rw,Cc,Cw,A=sp.symbols('t t_r R C_C C_W A',positive=True)
V=sp.Function('V'); tau=Rw*(Cc+Cw)
sol=sp.dsolve(sp.Eq(tau*V(t).diff(t)+V(t),Rw*Cc*A/tr),V(t),ics={V(0):0}).rhs
pk=sp.simplify(sol.subs(t,tr)); print('  peak at end of ramp =',pk)
num={Rw:1000,Cc:515e-15,tr:1.25e-9,A:2.7}
print('  RC_C = %.3f ns ; C_W=0: peak %.2f V'%(.515,float(pk.subs(num).subs(Cw,0))))
f=sp.lambdify(Cw,pk.subs(num)); lo,hi=1e-16,1e-10
for _ in range(200):
    m=(lo*hi)**.5
    if f(m)>0.3: lo=m
    else: hi=m
tt=1000*(515e-15+lo)
print('  C_W for a 0.3 V peak: %.2f pF ; tau %.2f ns ; decay to 5%% after %.1f ns'%(lo*1e12,tt*1e9,3*tt*1e9))

print('\nC11 Fig. 4a / Fig. 6b')
print('  CC+SAMD share of full: d0 %.3f, d1 %.3f ; SAMD/full d0 %.4f'%(.46/3.37,.39/1.75,.012/3.37))
print('  data-1 double-sided 1.75 uV vs single-sided NWL 3.10 uV: ratio %.2f'%(1.75/3.10))
print('  Fig. 5c data-0 self-limiting 0.46->0.12: %.1fx ; data-1 0.39->0.38: %.2fx'%(.46/.12,.39/.38))
print('  Fig. 5d sign change at -0.190 V vs VBBW -0.200 V: margin %.0f mV ; shift with delta %.2f V'%(10,.18))

print('\nC12 coaxial background (not from the source)')
r,ri,ro,Q,e=sp.symbols("r r_in r_out Q' epsilon",positive=True)
dV=sp.integrate(Q/(2*sp.pi*e*r),(r,ri,ro)); print('  dV =',sp.simplify(dV))
assert sp.simplify(sp.expand_log(dV-Q/(2*sp.pi*e)*sp.log(ro/ri)))==0
x=sp.symbols('x',positive=True)
g=x/sp.log(1+x); print('  C\'_coax/C\'_planar(area at r_in) = x/ln(1+x), x=t/r_in; series',sp.series(g,x,0,3))
h=sp.log(1+x)-x/(1+x); assert sp.simplify(sp.diff(h,x)-x/(1+x)**2)==0 and h.subs(x,0)==0
print('  d/dx ln-criterion ok; d/dx[x-ln(1+x)] = ',sp.simplify(sp.diff(x-sp.log(1+x),x)),' > 0, so ratio > 1')
print('  E(r_in)/(V/t) = x/ln(1+x) , E(r_out)/(V/t) = x/((1+x)ln(1+x)); x=0.5:',float(g.subs(x,.5)),float((g/(1+x)).subs(x,.5)))

print('\nC13 SAMD magnitude needed for ColumnDisturb, and exposure ratio')
print('  0.24 V over 8e7 cycles = %.4f uV/cycle (Fig. 4a axis floor 0.01 uV) ; leakage over 4 s = %.2f fA'%(.24/8e7*1e6,10*.24/4))
print('  bitline-rail exposure RowPress/RowHammer timing = %.3f'%(3.98736/2.88))
print('  far-subarray excess over retention: %d, %d bitflips/row'%(136-18,133-25))
print('  activation-count ratio RowHammer/RowPress = %.0f'%(8e7/5.68e4))
print('  VG shift between curves 0.540 V vs source-bias step 0.5 V: excess %.0f mV'%40)
