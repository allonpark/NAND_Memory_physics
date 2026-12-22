# Vector-geometry readout of figures in the arXiv v1 PDF (positions taken from PDF drawing objects,
# not from a raster). Usage: python -I i3_figread.py <pdf>
import sys, math, warnings, statistics as st
warnings.filterwarnings('ignore')
import fitz
d=fitz.open(sys.argv[1])
col=lambda x: None if x is None else tuple(round(v,2) for v in x)
def dr(pg,r):
    R=fitz.Rect(*r)
    return [(col(g.get('color')),col(g.get('fill')),g['rect'],g['items']) for g in d[pg-1].get_drawings() if R.contains(g['rect'])]
def lin(a,A,b,B): return lambda x: A+(x-a)*(B-A)/(b-a)
def ctr(b): return ((b.x0+b.x1)/2,(b.y0+b.y1)/2)
def poly(items):
    o=[]
    for it in items:
        if it[0]=='l':
            for p in (it[1],it[2]):
                if not o or (abs(o[-1][0]-p.x)+abs(o[-1][1]-p.y))>1e-6: o.append((p.x,p.y))
    return o
def at(P,x0):
    P=sorted(P)
    for (a,b),(c,e) in zip(P,P[1:]):
        if a<=x0<=c and c>a: return b+(x0-a)*(e-b)/(c-a)

print('== Fig. 2 (p.6), y: bitflips per row')
D=dr(6,(80,285,480,480))
box=[b for c,f,b,i in D if f==(1,1,1) and b.width>300][0]
H=sorted({round(b.y0,2) for c,f,b,i in D if c==(.15,.15,.15) and b.height==0 and b.width>250})
V=sorted({round(b.x0,2) for c,f,b,i in D if c==(.15,.15,.15) and b.width==0 and b.height>100})
S=sorted({round(b.x0,2) for c,f,b,i in D if c==(0,0,0) and b.width==0 and b.height>100})
print('h lines',H,'\nv lines',V,'\nsubarray lines',S)
gy=[y for y in H]           # top frame, 8000,6000,4000,2000,0
fy=lin(H[-1],0,H[-2],2000); fx=lin(V[0],0,V[1],500)
print('check 8000 ->',[round(fy(y)) for y in H],'x ->',[round(fx(x)) for x in V],'boundaries ->',[round(fx(x)) for x in S])
blue=[ctr(b) for c,f,b,i in D if f==(0,.2,.75) and 6.5<b.width<7.3]
green=[ctr(b) for c,f,b,i in D if f==(0,.55,0) and 5.5<b.width<6.2]
bd=[fx(x) for x in S]
edges=[0,768,1536,2304,3072,3841]
for lab,P in (('ColumnDisturb',blue),('Retention',green)):
    for a,b in zip(edges,edges[1:]):
        v=[fy(y) for x,y in P if a+60<=fx(x)<b-60 and fy(y)<4000]
        if v: print(f'{lab:14s} rows {a:4d}-{b:4d} (inner): n={len(v)} median={st.median(v):.0f} min={min(v):.0f} max={max(v):.0f}')
    v=[(round(fx(x)),round(fy(y))) for x,y in P if 730<fx(x)<800 or 1500<fx(x)<1580]
    if lab=='ColumnDisturb': print(' near boundaries sample',sorted(v)[::6][:24])
for c,f,b,i in D:
    if f==(1,.55,0) and 7.3<b.width<7.7: print('RowHammer square', round(fx(ctr(b)[0])), round(fy(ctr(b)[1])))
for c,f,b,i in D:
    if c==(0,0,0) and f==(.6,0,.8) and 9<b.width<10: print('RowPress triangle bbox', round(fy(b.y1)),'..',round(fy(b.y0)),'centroid (1/3 height)', round(fy(b.y1-(b.y1-b.y0)/3)))

print('\n== Fig. 3c (p.7)')
D=dr(7,(82,300,190,412))
x=lin(102.05,0,170.3,250); top=lin(322.6,3,337.9,2); bot=lin(358.1,1,403.9,-1)
sel=lambda F:[ctr(b) for c,f,b,i in D if f==F and 1.5<b.width<2 and 1.5<b.height<2]
G,O,B=(sorted(sel(F)) for F in ((.56,.93,.56),(1,.75,.2),(.2,.75,.9)))
print(' pos(nm)  N[1e3]  dV_trap(uV) dV_ref(uV)  0.1V/dV_trap[1e3]  0.1V/(dV_trap-dV_ref)[1e3]')
for g,o,b in zip(G,O,B):
    N=10**top(g[1]); t=10**bot(o[1]); r=10**bot(b[1])
    print(f'{x(g[0]):7.0f} {N:8.1f} {t:9.3f} {r:9.3f} {100/t:12.1f} {100/(t-r) if t>r else float("nan"):12.1f}')

print('\n== Fig. 3g (p.7)  decade = 4.75 pt; relative log10 I')
D=dr(7,(452,190,546,270)); vx=lin(485.05,0,510.7,1); ly=lin(249.05,1,201.5,11)
cur={c:[(vx(a),ly(b)) for a,b in poly(i)] for c,f,bb,i in D if c in((1,0,0),(0,0,1)) and bb.width>20}
mk={c:sorted((vx(ctr(b)[0]),ly(ctr(b)[1])) for cc,f,b,i in D if cc==c and f==(1,1,1) and b.width<1 and b.x0>459 and not(b.x0<463.5 and b.y0<211)) for c in((1,0,0),(0,0,1))}
for c,n in (((1,0,0),'CD-like'),((0,0,1),'retention-like')):
    m=[a for a,_ in mk[c]]; gap=max(zip(m,m[1:]),key=lambda t:t[1]-t[0])
    print(n,'markers',len(m),'largest gap in measured markers VG = %.3f .. %.3f V'%gap,'fit curve range %.2f..%.2f'%(min(a for a,_ in cur[c]),max(a for a,_ in cur[c])))
    print('   marker nearest -0.2:',[(round(a,3),round(b,2)) for a,b in mk[c] if abs(a+.2)<.04],'curve minimum',min((round(b,2),round(a,3)) for a,b in cur[c]))
for vg in (-.5,-.4,-.3,-.25,-.225,-.2,-.187,-.175,-.15,-.1,0):
    a=at(cur[(1,0,0)],vg); b=at(cur[(0,0,1)],vg)
    if a and b: print(f'  VG={vg:6.3f}: fit CD {a:.2f}, fit RT {b:.2f}, ratio {10**(a-b):.2f}')
mr=[b for a,b in mk[(1,0,0)] if abs(a+.2)<.012]
if mr: print('  measured CD marker at -0.2 / fitted RT = %.1f'%10**(mr[0]-at(cur[(0,0,1)],-.2)))
a=[p for p in mk[(1,0,0)] if -.16<p[0]<.16]; b=[p for p in mk[(0,0,1)] if .37<p[0]<.66]
def fit(P):
    n=len(P);mx=sum(p[0] for p in P)/n;my=sum(p[1] for p in P)/n
    s=sum((p[0]-mx)*(p[1]-my) for p in P)/sum((p[0]-mx)**2 for p in P); return s,my-s*mx
sa,ia=fit(a); sb,ib=fit(b)
print('  slopes: CD %.1f dec/V (%.0f mV/dec), RT %.1f dec/V (%.0f mV/dec); VG shift at log I=6: %.3f V'%(sa,1000/sa,sb,1000/sb,(6-ib)/sb-(6-ia)/sa))

print('\n== Fig. 1e (p.5)  decade = 4.49 pt')
D=dr(5,(450,335,560,425)); vx=lin(455.55,-1,541.6,3); 
M=sorted({(round(vx(ctr(b)[0]),3),round((402.1-ctr(b)[1])/4.492,2)) for c,f,b,i in D if c and c[0]>.8 and c[1]<.3 and .5<b.width<2.5 and .5<b.height<2.5})
print(' red markers',len(M),M[:3],M[-8:])
Q=[p for p in M if .12<p[0]<.42]
if len(Q)>2:
    m,_=fit(Q); print(' measured slope %.2f dec/V = %.0f mV/dec (n=%d)'%(m,1000/m,len(Q)))
band=[b for c,f,b,i in D if f and b.width>8 and b.height>40]; print(' shaded band VG',[(round(vx(b.x0),2),round(vx(b.x1),2)) for b in band])

print('\n== Fig. 5a, 5b box plots (p.13)')
y=lin(149.0,0,98.75,2.0)
for n,q in (('0->1',(140.35,133.2,131.0,128.3,121.0)),('1->0',(131.3,119.5,115.65,111.35,99.85))):
    print(n,'HCfirst (1e5) low whisker,Q1,median,Q3,high whisker =',[round(y(v),3) for v in q])
y=lin(148.8,0,77.6,4000)
for n,q in (('0->1',(125.4,122.9,119.85,117.8,110.25)),('1->0',(119.0,113.25,107.55,102.9,93.75))):
    print(n,'bitflips low whisker,Q1,median,Q3,high whisker =',[round(y(v)) for v in q])
for c,f,b,i in dr(13,(455,70,545,150)):
    if f in((.85,.32,.09),(0,.44,.74)) and len(i)>40:
        X=lin(464.25,500,533.95,3000); Y=lin(148.8,0,86.5,4)
        P=sorted({(round(X(p[0])),round(Y(p[1]),2)) for p in poly(i)}); 
        lev={}
        for a,b2 in P: lev[a]=max(lev.get(a,0),b2)
        print('histogram',f,{k:v for k,v in lev.items() if v>0.2})

print('\n== Fig. 5c (p.13)')
D=dr(13,(75,170,315,322))
sq=[(f,ctr(b)) for c,f,b,i in D if f and 4<b.width<7 and 4<b.height<7 and f[0]!=f[1]]
hl=sorted({round(b.y0,2) for c,f,b,i in D if b.height==0 and b.width>150})
print('markers, uV (10 at y=188.7, 1 at 242.25):',[('0->1' if f[0]>.5 else '1->0',round(10**(1-(c0[1]-188.7)/53.55),3)) for f,c0 in sq])

print('\n== Fig. 5d (p.13)')
D=dr(13,(315,185,540,325)); vx=lin(351.85,-1,539.05,2)
C=[poly(i) for c,f,b,i in D if c==(.94,.51,.16) and b.width>150]
ticks=sorted({round(b.y0,2) for c,f,b,i in D if c==(0,0,0) and b.height==0 and 2.5<b.width<3.5 and b.x0<356}); print('major ticks',ticks)
for n,P in zip(('VSN=0','VSN=delta'),C):
    m=max(P,key=lambda p:p[1]); print(n,'|I| minimum (sign change) at VG = %.3f V'%vx(m[0]),' neighbours',[(round(vx(a),3),round(b,1)) for a,b in P if abs(vx(a)-vx(m[0]))<.09])
for n,P in zip(('VSN=0','VSN=delta'),C):
    Q=[(vx(a),(313.1-b)/10.636) for a,b in P if .04<vx(a)<.19]; m,_=fit(Q); print(n,'subthreshold slope 0.05..0.185 V: %.2f dec/V = %.0f mV/dec'%(m,1000/m))
ins=[poly(i) for c,f,b,i in dr(13,(455,240,540,300)) if c==(1,.5,0) and b.width>50]
pass

print('\n== Fig. 6b (p.14)')
D=dr(14,(305,470,545,640))
L=sorted({round(b.y0,2) for c,f,b,i in D if c==(.85,.1,.1) and b.height==0 and b.width>100}); R=sorted({round(b.y0,2) for c,f,b,i in D if c==(0,.2,.85) and b.height==0 and b.width<3})
print('left grid',L,'right ticks',R)
yl=lin(615.25,0,482.25,5); yr=lin(R[-1],0,R[-2],200)
print('PWL 36 ns %.2f uV, NWL 36 ns %.2f uV, PWL 70.2 us %.0f uV, NWL 70.2 us %.0f uV'%(yl(598.0),yl(532.8),yr(520.15),yr(583.0)))
