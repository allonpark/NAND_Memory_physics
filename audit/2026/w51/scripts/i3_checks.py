# Checks for item 3. Run: venv python -I i3_checks.py i3_figread_out.json
import sys, json, itertools
import sympy as sp
sys.stdout.reconfigure(encoding='utf-8')
R = sp.Rational
print('sympy', sp.__version__)
y, x = sp.symbols('y x', positive=True)      # y = N site occupancy, x = Sc fraction in Sc_x Al_(1-x) N_y
q = y/x
r = (q.subs({y:1, x:R(22,100)})/q.subs({y:1, x:R(20,100)}))
print('C1 N/Sc 0.20 ->', q.subs({y:1,x:R(1,5)}), '; 0.22 ->', float(q.subs({y:1,x:R(22,100)})), '; change %', float((r-1)*100))
print('   Sc fraction for -10 % / +10 % at y=1:', float(R(1,5)/R(9,10)), float(R(1,5)/R(11,10)))
print('   occupancy for the same -9.09 % at x=0.20:', float(r), ' ; for -10 %: 0.9')
print('   peaks: B-A =', round(407.5-403.1,2), 'eV ; elemental Sc (text) 406-402 =', 4, 'eV ; EDS lines 395-392 =', 3, 'eV')
# C2 one ratio, two unknowns
m = sp.symbols('m', positive=True)
J1 = sp.Matrix([sp.log(q)]).jacobian([y, x]); 
J2 = sp.Matrix([sp.log(q), sp.log((1-x)/x)]).jacobian([y, x])
print('C2 rank with N/Sc only:', J1.rank(), ' of 2 ; with Al/Sc added:', J2.rank(), ' det', sp.simplify(J2.det()))
Rn, Ra = sp.symbols('R_N R_A', positive=True)
xs = 1/(1+Ra); ys = Rn*xs
print('   x = 1/(1+R_A); y = R_N/(1+R_A); dln y/dln R_N =', sp.simplify(sp.diff(sp.log(ys),Rn)*Rn), '; dln y/dln R_A =', sp.simplify(sp.diff(sp.log(ys),Ra)*Ra), '=> at x=0.2:', -R(4,5))
g = sp.sqrt(1+R(4,5)**2)
print('   u(y)/y = sqrt(u_N^2+0.64 u_A^2); equal u: factor', float(g), '; u per ratio to see 10 % at 3 sigma: one region vs exact reference', float(R(10,3)/g), '% ; difference of two regions', float(R(10,3)/g/sp.sqrt(2)), '%')
# C3 overlap: linear superposition with fixed line shapes
nA,nB,sA,sB,n,s = sp.symbols('n_A n_B s_A s_B n s', positive=True)
A = n*nA+s*sA; B = n*nB+s*sB
fA, fB = n*nA/A, n*nB/B
S = sp.simplify(sp.diff(sp.log(A/B), n)*n - (fA-fB)); S2 = sp.simplify(sp.diff(sp.log(A/B), s)*s + (fA-fB))
print('C3 dln(A/B)/dln n - (f_A-f_B) =', S, '; dln(A/B)/dln s + (f_A-f_B) =', S2)
o, k = sp.symbols('o k', positive=True)       # o = f_B odds, k = (n_A/n_B)/(s_A/s_B)
D = k*o/(1+k*o) - o/(1+o)
oc = [v for v in sp.solve(sp.together(sp.diff(D,o)), o) if v.subs(k,4) > 0]
Dm = sp.simplify(D.subs(o, oc[0])); target = (sp.sqrt(k)-1)/(sp.sqrt(k)+1)
print('   maximum at odds', oc, '; f_A-f_B max - target =', sp.simplify(Dm-target), '; k for 0.5:', sp.solve(target-R(1,2), k))
d = json.load(open(sys.argv[1]))
def at(name, e):
    X, Y = d[name]
    for i in range(len(X)-1):
        if X[i] <= e <= X[i+1]: return Y[i]+(Y[i+1]-Y[i])*(e-X[i])/(X[i+1]-X[i])
    raise ValueError(e)
def win(name, e, w):                      # mean height in e +- w
    if w == 0: return at(name, e)
    return sum(at(name, e-w+2*w*i/20) for i in range(21))/21
smax = lambda kk: abs(kk**.5-1)/(kk**.5+1)
EA, EB = 403.1, 407.5
import math
print('C4 heights above pre-edge, Fig. 1 references (reading, px)')
for w in (0, .5, 1.0):
    rn = win('AlN',EA,w)/win('AlN',EB,w)
    for ref in ('Sc','Sc2O3'):
        rs = win(ref,EA,w)/win(ref,EB,w); kk = rn/rs; sm = smax(kk)
        need = abs(math.log(.9))/sm
        print(f'   window +-{w}: AlN A/B {rn:.2f}, {ref} A/B {rs:.2f}, k {kk:.2f}, max sensitivity {sm:.3f}; 9.09 % N/Sc -> at most {100*(1-math.exp(-sm*abs(math.log(1/1.1)))):.1f} % in A/B; -10 % in A/B needs N/Sc down by at least {100*(1-math.exp(-need)):.0f} %')
print('   energy-scale test: each reference shifted independently by -1..+1 eV (0.25 eV steps)')
sh = [i*.25 for i in range(-4,5)]
for ref in ('Sc','Sc2O3'):
    v = []
    for a,b in itertools.product(sh, sh):
        kk = (at('AlN',EA-a)/at('AlN',EB-a))/(at(ref,EA-b)/at(ref,EB-b)); v.append((smax(kk),kk,a,b))
    lo, hi = min(v), max(v)
    print(f'   {ref}: max sensitivity {lo[0]:.3f} .. {hi[0]:.3f} (k {min(t[1] for t in v):.2f} .. {max(t[1] for t in v):.2f}); largest at shifts AlN {hi[2]}, {ref} {hi[3]}; there -10 % needs N/Sc down by at least {100*(1-math.exp(-abs(math.log(.9))/hi[0])):.0f} % and 9.09 % gives at most {100*(1-math.exp(-hi[0]*math.log(1.1))):.1f} %')
# C5 projection
ph, yl = sp.symbols('phi y_l', positive=True)
print('C5 projected occupancy', sp.expand(1-ph*(1-yl)), '; phi for 10 % deficit with y_l=0:', sp.solve(1-ph-R(9,10), ph), '; with y_l=1/2:', sp.solve(1-ph/2-R(9,10), ph))
# C6 coaxial background
Q, e, rr, a, b = sp.symbols('Q e r r_in r_out', positive=True)
print('C6', sp.simplify(sp.integrate(Q/(2*sp.pi*e*rr), (rr,a,b)) - Q*sp.log(b/a)/(2*sp.pi*e)))
