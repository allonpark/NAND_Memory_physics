# Checks for W49 item 2. usage: python i2_checks.py i2_figread_out.json
import sys, json, math
import sympy as sp
D=json.load(open(sys.argv[1]))
lg=math.log10
def S(p): return sorted((float(a),float(b)) for a,b in p)
def interp(s,n):
    x=lg(n)
    for (a,u),(b,v) in zip(s,s[1:]):
        if a<=n<=b: return u if a==b else u+(v-u)*(x-lg(a))/(lg(b)-lg(a))
    return None
def mw(L,H):
    L,H=S(L),S(H); r=[]
    for n,l in L:
        h=interp(H,n)
        if h is not None: r.append((n,h-l,l,h))
    return r
def cross(m,frac,m0):
    c=[]
    for a,b in zip(m,m[1:]):
        if (a[1]-frac*m0)*(b[1]-frac*m0)<0:
            t=(a[1]-frac*m0)/(a[1]-b[1]); c.append(10**(lg(a[0])+t*(lg(b[0])-lg(a[0]))))
    return c
def halves(p): n=len(p)//2; return p[n:],p[:n]   # Fig. 8a: H drawn first, then L
sets={}
for k,(L,H) in {'1us':halves(D['fig8a']['1us_raw']),'1ms':halves(D['fig8a']['1ms_raw']),'10ms':halves(D['fig8a']['10ms_raw'])}.items(): sets['Fig8 '+k]=(L,H)
for f,a in (('fig3a',''),('fig7a','')): sets[f]=(D[f]['L'],D[f]['H'])
for f,ps in (('fig5a',('BR','UR')),('fig9a',('4V','3.5V')),('fig10a',('TW','Bulk')),('figSI3a',('BR','UR')),('figSI4',('PN','NP')),('figSI5a',('50ns','500ns'))):
    for p in ps: sets[f+' '+p]=(D[f][p+'_L'],D[f][p+'_H'])
print('C1 same-data test: max |dV| (V) over points with equal cycle count')
def same(a,b):
    a,b=S(a),S(b); m=[(abs(u-v)) for n,u in a for k,v in b if abs(lg(n/k))<2e-3]
    m=[min(abs(u-v) for k,v in b if abs(lg(n/k))<2e-3) for n,u in a if any(abs(lg(n/k))<2e-3 for k,v in b)]
    return len(m),len(a),len(b),round(max(m),4) if m else None, round(sorted(m)[len(m)//2],4) if m else None
def pr(n,x,y): print('  ',n,'L',same(x[0],y[0]),'H',same(x[1],y[1]),'(matched, n1, n2, max, median)')
pr('Fig7a vs Fig3a',sets['fig7a'],sets['fig3a'])
pr('Fig10a Bulk vs Fig7a',sets['fig10a Bulk'],sets['fig7a'])
pr('Fig10a TW vs Fig8a 1us',sets['fig10a TW'],sets['Fig8 1us'])
pr('FigSI5a 50ns vs Fig8a 1us',sets['figSI5a 50ns'],sets['Fig8 1us'])
pr('FigSI3a BR vs FigSI5a 500ns',sets['figSI3a BR'],sets['figSI5a 500ns'])
pr('Fig10a Bulk vs Fig3a',sets['fig10a Bulk'],sets['fig3a'])
print('C2 window and endurance at 50 % of the initial window')
N={}
for k,(L,H) in sets.items():
    m=mw(L,H); m0=m[0][1]; e=[x[1] for x in m if x[0]<=10.01]; med=sorted(e)[len(e)//2]
    c=cross(m,.5,m0); c2=cross(m,.5,med); N[k]=(c[0] if c else None)
    lo,hi=min(m0,med),max(m0,med)
    print(f"  {k:16s} MW0 {m0:.2f} (median N<=10: {med:.2f}) L0 {m[0][2]:.2f} H0 {m[0][3]:.2f} | first/last 50% crossing {['%.2g'%z for z in (c[:1]+c[-1:])]} | with median MW0 {['%.2g'%z for z in (c2[:1]+c2[-1:])]} | last N {m[-1][0]:.2g}, MW/MW0 {m[-1][1]/m0:.2f}")
r=lambda a,b:N[a]/N[b]
print('  ratios: Fig8 1us/10ms %.2g, 1us/1ms %.2g, 1ms/10ms %.2g; Fig5 BR/UR %.2g; SI3 BR/UR %.2g; Fig10 TW/Bulk %.2g; Fig8 10ms(TW)/Bulk(1us) %.2g; SI5 50/500ns %.2g; Fig9 4V/3.5V %.2g; Fig3/Fig7a %.2g'%(r('Fig8 1us','Fig8 10ms'),r('Fig8 1us','Fig8 1ms'),r('Fig8 1ms','Fig8 10ms'),r('fig5a BR','fig5a UR'),r('figSI3a BR','figSI3a UR'),r('fig10a TW','fig10a Bulk'),r('Fig8 10ms','fig10a Bulk'),r('figSI5a 50ns','figSI5a 500ns'),r('fig9a 4V','fig9a 3.5V'),r('fig3a','fig7a')))
print('  local exponent d lnN50/d ln tD: 1us-1ms %.2f, 1ms-10ms %.2f, 1us-10ms %.2f'%(-lg(r('Fig8 1us','Fig8 1ms'))/3,-lg(r('Fig8 1ms','Fig8 10ms'))/1,-lg(r('Fig8 1us','Fig8 10ms'))/4))
print('C3 elapsed cycling time at N50 = 2 N50 (tD + 0.1 us)')
for k,t in (('1us',1e-6),('1ms',1e-3),('10ms',1e-2)): print('  ',k,'%.3g s'%(2*N['Fig8 '+k]*(t+1e-7)))
print('C4 Fig. 8a LVT: cycle count needed for the same LVT; ratio to 10 ms')
def first(s,v):
    for a,b in zip(s,s[1:]):
        if a[1]<v<=b[1]: return 10**(lg(a[0])+(v-a[1])/(b[1]-a[1])*(lg(b[0])-lg(a[0])))
Ls={k:S(sets['Fig8 '+k][0]) for k in ('1us','1ms','10ms')}
def smooth(s): # running max to suppress reading-to-reading scatter
    o=[];m=-9
    for n,v in s: m=max(m,v); o.append((n,m))
    return o
for v in (.3,.4,.5,.6,.7,.8,.9,1.0,1.1):
    q={k:first(smooth(s),v) for k,s in Ls.items()}
    print('   LVT %.1f V: '%v+', '.join('%s %.2g'%(k,q[k]) for k in q)+' | 1us/10ms %.2g, 1ms/10ms %.2g'%(q['1us']/q['10ms'],q['1ms']/q['10ms']))
print('   LVT at N=10,100,1000,3000,1e4,1e5: ',{k:[round(interp(s,n),2) for n in (10,100,1000,3000,1e4,1e5)] for k,s in Ls.items()})
print('C5 linearity in log10 N (least squares)')
def fit(p):
    n=len(p); x=[a for a,_ in p]; y=[b for _,b in p]; mx=sum(x)/n; my=sum(y)/n
    sxx=sum((a-mx)**2 for a in x); sxy=sum((a-mx)*(b-my) for a,b in p); syy=sum((b-my)**2 for b in y)
    return sxy/sxx, sxy**2/sxx/syy, n
s=Ls['1us']
for lo,hi in ((1e2,1.01e9),(1e2,1e5),(1e5,1.01e9)):
    a=fit([(lg(n),v) for n,v in s if lo<=n<=hi]); print('   1us LVT vs log10N %.0e-%.0e: %.0f mV/decade, R2 %.3f, n %d'%(lo,hi,a[0]*1e3,a[1],a[2]))
idx=[(i,v) for i,(n,v) in enumerate(s) if 1e2<=n]; a=fit(idx); print('   1us LVT vs reading index: %.1f mV/reading, R2 %.3f'%(a[0]*1e3,a[1]))
cnt=[sum(1 for n,_ in s if 10**d<=n*1.0005<10**(d+1)) for d in range(0,9)]; print('   readings per decade',cnt)
for k in ('10ms','1ms'):
    a=fit([(lg(n),v) for n,v in Ls[k] if 1e2<=n<=1e4]); b=fit([(lg(n),v) for n,v in Ls[k] if 1e4<=n<=1.01e5]); print('   %s slope 1e2-1e4 %.0f, 1e4-1e5 %.0f mV/decade'%(k,a[0]*1e3,b[0]*1e3))
print('C6 swing (2e-8 to 1e-7 A) at matched LVT, Fig. 8b,d,f; colour key -> decade')
key={0.439:0,0.478:1,0.522:2,0.569:3,0.62:4,0.671:5,0.722:6,0.769:7,0.812:8,0.851:9}
for k in ('8_10ms_L','8_1ms_L','8_1us_L','9_4V_L','9_3.5V_L','5_BR_L','5_UR_L','5_UR_H','5_BR_H'):
    print('  ',k,[('1e%s'%key.get(c,'?'),v,q,i) for c,v,q,i in D['iv'][k]])
def swat(k,v):
    p=sorted((b,q) for c,b,q,i in D['iv'][k] if b is not None)
    for (a,u),(b,w) in zip(p,p[1:]):
        if a<=v<=b: return round(u+(w-u)*(v-a)/(b-a))
for v in (.3,.6,.9,1.1): print('   LVT %.1f V -> swing 10ms/1ms/1us:'%v,swat('8_10ms_L',v),swat('8_1ms_L',v),swat('8_1us_L',v))
print('C7 Fig. 9: V at N=1, 1e4, 1e5, 1e6')
for k in ('4V','3.5V'):
    L,H=map(S,sets['fig9a '+k]); print('  ',k,[(round(interp(L,n),2),round(interp(H,n),2),round((interp(H,n)-interp(L,n)),2)) for n in (1,1e4,1e5,1e6)])
L,H=map(S,sets['fig9a 3.5V']); print('   3.5V shift to 1e4: L %+.2f, H %+.2f'%(interp(L,1e4)-L[0][1],interp(H,1e4)-H[0][1]))
print('C8 SI-5: H at 1e4,1e5,1e6,1e7,1e8 and L')
for k in ('50ns','500ns'):
    L,H=map(S,sets['figSI5a '+k]); print('  ',k,'H',[round(interp(H,n),2) for n in (3,1e4,1e5,1e6,1e7,1e8)],'L',[round(interp(L,n),2) for n in (3,1e4,1e5,1e6,1e7,1e8)])
print('C9 sweep limit: highest VT values'); 
for k in ('fig3a','fig7a','figSI4 PN','figSI4 NP','Fig8 1ms','Fig8 10ms'): print('  ',k,'H max %.2f'%max(v for _,v in sets[k][1]),'L max %.2f'%max(v for _,v in sets[k][0]),'points within 0.05 V of 2 V or above:',sum(v>1.95 for _,v in sets[k][1]),sum(v>1.95 for _,v in sets[k][0]))
print('C10 Fig. 4 dashed level %.2e A'%D['fig4_dash_A'])
k_q=1.380649e-23*300/1.602176634e-19; ss0=math.log(10)*k_q*1e3
print('C11 ideal swing at 300 K %.1f mV/dec; m = SS/ideal for 160,220,140,235: '%ss0,[round(x/ss0,2) for x in (160,220,140,235)])
print('C12 unscreened field in SiO2 from Ps=2.5 uC/cm2 (planar, eps_r 3.9): %.2f MV/cm'%(2.5e-2/(8.8541878188e-12*3.9)/1e8))
r,ri,ro,Q,e,t,sg,u,n,a,b=sp.symbols('r r_i r_o Q epsilon t sigma u n a b',positive=True)
print('C13 coaxial:',sp.simplify(sp.integrate(Q/(2*sp.pi*e*r),(r,ri,ro))-Q*sp.log(ro/ri)/(2*sp.pi*e)),'; shift for sheet charge at r_i, ratio to planar =',sp.simplify((sg*ri*sp.log(1+u)/e)/(sg*ri*u/e)),', u=t/r_i, limit u->0:',sp.limit(sp.log(1+u)/u,u,0))
V=a+b*sp.log(n,10); K=sp.symbols('K',positive=True); j=sp.symbols('j')
print('C14 V=a+b log10 N read at N_j=10^(j/K): V_j =',sp.simplify(sp.expand_log(V.subs(n,10**(j/K)),force=True)),'(linear in reading index j)')
print('C15 effective cycles per block implied by iso-LVT mapping, LVT 0.5 -> 1.1 V')
q=lambda k,v:first(smooth(Ls[k]),v)
dN=q('10ms',1.1)-q('10ms',.5); a1,b1=q('1us',.5),q('1us',1.1); blocks=sum(1 for n,_ in Ls['1us'] if a1<n<=b1)
print('   10 ms cycles %.2g; 1 us blocks %d (%.2g to %.2g); per block %.2g equivalent cycles; nominal/equivalent %.2g'%(dN,blocks,a1,b1,dN/blocks,(b1-a1)/dN))
print('C16 LVT shift from the first point, Fig. 8')
for k,s in Ls.items(): print('  ',k,'L0 %.2f'%s[0][1],{n:round(interp(s,n)-s[0][1],2) for n in (100,1000,3000,1e4,1e5)})
