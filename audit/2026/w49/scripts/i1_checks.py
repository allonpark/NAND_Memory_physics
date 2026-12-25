"""Checks for W49 item 1 (arXiv 2612.07765 v1). Inputs: printed values in the paper, and i1_figread_out.json (vector reading)."""
import json, os, sympy as sp
H = os.path.dirname(os.path.abspath(__file__)); F = json.load(open(os.path.join(H, 'i1_figread_out.json')))
q = 1.602176634e-19; kB = 8.617333262e-5
import math
fail = []
def ck(name, val, ref, tol):
    ok = abs(val-ref) <= tol; fail.extend([] if ok else [name]); print(f"  [{'ok' if ok else 'FAIL'}] {name}: {val:.4g} vs source {ref} (tol {tol})")
E1 = {int(k): [tuple(x) for x in v] for k, v in F['1c_ERS'].items()}; P1 = {int(k): [tuple(x) for x in v] for k, v in F['1c_PGM'].items()}
def at(d, T, lt): return [v for x, v in d[T] if abs(x-lt) < .05][0]
print('C1 memory window and shares (Fig. 1c)')
l = at(E1,473,0)-at(E1,473,5); g = at(P1,473,5)-at(P1,473,0)
ck('ERS loss 473K V', l, .88, .005); ck('PGM shift mV', g*1e3, 35, 1.5)
ck('MW 1 s', at(E1,473,0)-at(P1,473,0), 7.45, .01); ck('MW 1e5 s', at(E1,473,5)-at(P1,473,5), 6.53, .01)
l3 = at(E1,473,0)-at(E1,473,3); ck('loss after 1e3 s', l-l3, .73, .005)
print(f"  loss inside label range (<=1e3 s) {l3*1e3:.0f} mV = {100*l3/l:.1f}% of total; MW change {100*((at(E1,473,5)-at(P1,473,5))/(at(E1,473,0)-at(P1,473,0))-1):.1f}%")
print(f"  300 K ERS loss at 1e5 s: {1e3*(at(E1,300,0)-at(E1,300,5)):.1f} mV")
print('  ERS loss mV at 1e3,1e4,1e5:', {T: [round(1e3*(at(E1,T,0)-at(E1,T,k))) for k in (3,4,5)] for T in E1})
print('C2 combined-model errors re-derived from Fig. 5(a)')
def errs(st, Ts):
    r = {}
    for t in ('1e4','1e5'):
        rec = F['5a'][f'{st}_{t}']
        for T in Ts:
            m = rec['model'][str(T)][:3]; r[(t,T)] = [1e3*(x-rec['tcad'][str(T)]) for x in m]
    return r
V = (300,350,390,430,473); Bl = (410,450)
mae = lambda r: sum(abs(x) for v in r.values() for x in v)/sum(len(v) for v in r.values())
R = {(s,n): errs(s, Ts) for s in ('ERS','PGM') for n, Ts in (('val',V),('blind',Bl))}
for k, ref in ((('ERS','val'),5.8),(('PGM','val'),4.5),(('ERS','blind'),7.1),(('PGM','blind'),6.8)): ck(f'MAE {k}', mae(R[k]), ref, .5)
for k, r in R.items(): print('  ', k, {a: round(sum(b)/3,1) for a, b in r.items()})
print('C3 PGM: shift itself against model error; no-change baseline')
P0 = at(P1,300,0)
for n, Ts in (('val',V),('blind',Bl)):
    s = {}
    for t in ('1e4','1e5'):
        for T in Ts:
            rec = F['5a'][f'PGM_{t}']; s[(t,T)] = (round(1e3*(rec['tcad'][str(T)]+.717),1), round(1e3*(sum(rec['model'][str(T)][:3])/3+.717),1))
    nb = sum(abs(a) for a, b in s.values())/len(s)
    print(f'  {n}: (TCAD shift, model shift) mV, initial -0.717 V:', s); print(f'     no-change MAE {nb:.1f} mV; model MAE {mae(R[("PGM",n)]):.1f} mV')
print('   1-s PGM Vth at all T:', {T: at(P1,T,0) for T in P1})
Lb = {(t,T): 1e3*(6.7335-F['5a'][f'ERS_{t}']['tcad'][str(T)]) for t in ('1e4','1e5') for T in Bl}
print('   ERS blind loss (from about 6.7335 V) mV:', {k: round(v) for k, v in Lb.items()}, ' error/loss %:', {k: round(100*abs(sum(R[("ERS","blind")][k])/3)/v,1) for k, v in Lb.items()})
print('C4 I-V stage alone, Fig. 4(c)')
for k, ref in (('ERS_val',1.9),('PGM_val',4.6),('ERS_blind',1.6),('PGM_blind',6.7)):
    v = [x[2] for x in F['4c'][k]]; ck('MAE '+k, sum(map(abs,v))/len(v), ref, .15); print(f'     mean signed {sum(v)/len(v):.1f} mV')
print('C5 error budget, speed, setup cost')
print('  ', -11.6-5.2-2.8, 'mV;', f'{2036/1.11e-3:.2e} {1762/.78e-3:.2e}; numerical/PINO {410/1.11e-3:.1e} {391/.78e-3:.1e}; TCAD/numerical {2036/410:.1f} {1762/391:.1f}')
setup = 10+1.5+5/60; tc = (2036+1762)/2; nu = (410+391)/2
print(f'   setup {setup:.1f} h (one training run), {setup+3:.1f} h (three); break-even runs vs TCAD {setup*3600/tc:.0f}, vs numerical {setup*3600/nu:.0f}')
print(f'   7 T x 2 states = 14 trajectories with one read each: TCAD {14*tc/3600:.1f} h, numerical {14*nu/3600:.1f} h')
print('C6 lower bound of trap density from the bounded occupancy (Fig. 3c, seed 0)')
fD, fA, N = sp.symbols('f_D f_A N', nonnegative=True)
Q = N*((1-fD)-fA); print('   max of (1-fD)-fA on [0,1]^2 =', Q.subs({fD:0,fA:0})/N, ' => qNit >= 27.7 uC/cm2')
Nm = 27.7e-6/q; print(f'   Nit >= {Nm:.2e} cm^-2 per type = {Nm*1e-14:.2f} per nm2; 1.7 uC/cm2 = {1.7e-6/q:.2e}; 3.0 = {3e-6/q:.2e} cm^-2; 3.0/27.7 = {3/27.7:.2f}')
print('C7 IFtop charge at 1e5 s (Fig. 3a): gate average and edges')
def avg(p, a=None, b=None):
    s = w = 0
    for (x0,y0),(x1,y1) in zip(p, p[1:]):
        if a is not None and (x0 < a-1e-3 or x1 > b+1e-3): continue
        s += (y0+y1)/2*(x1-x0); w += x1-x0
    return s/w, w
Ts = (300,350,390,430,473); A = {T: F['3a'][i] for i, T in enumerate(Ts)}
m = {T: avg(A[T])[0] for T in Ts}; print('   mean uC/cm2', {T: round(v,2) for T, v in m.items()}); ck('mean 473K', m[473], 3.0, .05)
d = [(x, y-z) for (x,y),(_,z) in zip(A[473], A[300])]
tot, w = avg(d); L, wl = avg(d, 18.001, 20.751); Rr, wr = avg(d, 41.25, 44.0); C, wc = avg(d, 25.876, 36.126)
print(f'   473K-300K: mean {tot:.2f}; outer {wl:.2f} nm left {L:.2f}, right {Rr:.2f}, centre {C:.2f}; outer share {100*(L*wl+Rr*wr)/(tot*w):.0f}% of added charge on {100*(wl+wr)/w:.0f}% of gate')
print('   edge values 473K', A[473][0], A[473][-1], ' 300K', A[300][0], A[300][-1], ' P bottom 473K', F['3b'][4][0], F['3b'][4][-1])
loss5 = {T: 1e3*(at(E1,T,0)-at(E1,T,5)) for T in Ts}
print('   loss at 1e5 s vs added mean charge (ref 300 K):', {T: (round(m[T]-m[300],2), round(loss5[T]), round(loss5[T]/(m[T]-m[300])) if T > 300 else None) for T in Ts}, 'mV per uC/cm2')
print('C8 apparent activation energy at equal ERS loss, log-log interpolation of Fig. 1(c)')
def tlev(T, lv):
    p = [(x, 1e3*(at(E1,T,0)-v)) for x, v in E1[T]]
    for (x0,a),(x1,b) in zip(p, p[1:]):
        if a > 0 and a < lv <= b: return x0+(x1-x0)*(math.log(lv)-math.log(a))/(math.log(b)-math.log(a))
for lv in (45, 50, 200, 290):
    t = {T: tlev(T, lv) for T in Ts}; t = {T: v for T, v in t.items() if v}
    k = sorted(t); print(f'   {lv} mV: log10 t', {T: round(v,2) for T, v in t.items()}, 'Ea eV', {f'{a}-{b}': round(kB*math.log(10)*(t[a]-t[b])/(1/a-1/b),2) for a, b in zip(k, k[1:])})
print('   loss per decade 1e3-1e4, 1e4-1e5:', {T: (round(1e3*(at(E1,T,3)-at(E1,T,4))), round(1e3*(at(E1,T,4)-at(E1,T,5)))) for T in (390,430,473)})
print('C9 time range and top-layer field')
print(f'   HZOtop field 0.41 -> 0.10 MV/cm: -{100*(1-.10/.41):.0f}%; HZObottom 0.40 -> 0.52: +{100*(.52/.40-1):.0f}%')
print('   label content: ERS loss at <=1e3 s, 300 K:', round(1e3*(at(E1,300,0)-at(E1,300,3)),1), 'mV; PGM 300 K:', round(1e3*(at(P1,300,3)-at(P1,300,0)),1), 'mV')
print('   473 K, 1e5 s: error/loss', round(100*18.3/882,1), '% (mean of runs)')
print(f'   1e5 s = {1e5/3600:.1f} h; to 1 yr {math.log10(3.156e7/1e5):.1f} decades, to 10 yr {math.log10(3.156e8/1e5):.1f}')
print('C10 coaxial vs planar threshold shift of a sheet charge (background)')
r, a, t, s, e, x = sp.symbols('r a t sigma epsilon x', positive=True)
dV = sp.integrate(s*a/(e*r), (r, a, a+t)); ratio = sp.simplify((dV/(s*t/e)).subs(t, x*a)); print('   ratio =', sp.simplify(sp.expand_log(ratio)), {v: round(float(ratio.subs(x, v)),3) for v in (sp.Rational(1,4), sp.Rational(1,2), 1)}, ' limit x->0:', sp.limit(ratio, x, 0))
Pp = sp.symbols('P', positive=True); print('   bound volume charge of constant radial P:', sp.simplify(-sp.diff(r*Pp, r)/r))
print('FAILED:', fail or 'none')
