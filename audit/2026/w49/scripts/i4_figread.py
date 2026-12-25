# Approximate pixel readings of rasters embedded in the source PDF (Figs. 1a, 3f, 4d, 5a, 5c).
# usage: python -I i4_figread.py <pdf>
import sys, io, warnings
warnings.filterwarnings("ignore")
import pymupdf, numpy as np
from PIL import Image
d=pymupdf.open(sys.argv[1])
def im(pg,k): return np.array(Image.open(io.BytesIO(d.extract_image(d[pg-1].get_images()[k][0])["image"])).convert("RGB")).astype(int)
def runs(v):
    v=list(v); out=[]; s=p=v[0]
    for x in v[1:]:
        if x!=p+1: out.append((s,p)); s=x
        p=x
    out.append((s,p)); return out
print("== Fig.1(a): drawn heights, column x=135")
a=im(14,1); col=a[:,135]; prev=None; st=0; seg=[]
for y,c in enumerate(col):
    t=tuple(int(q)//40 for q in c)
    if t!=prev:
        if prev is not None and y-st>2: seg.append((st,y-1,tuple(int(q) for q in a[(st+y-1)//2,135])))
        prev=t; st=y
print(seg)
print("== Fig.3(f): SHAP min/max")
a=im(16,0); H,W,_=a.shape
teal=(abs(a-np.array([180,232,232])).sum(2)<45); blu=(abs(a-np.array([155,187,245])).sum(2)<45)
sub=slice(620,W)
rows=[y for y in range(300,H) if teal[y,sub].sum()>20 and blu[y,sub].sum()>20]
names=["To1","To3","Tsi","Tn2","Tn1","To2"]
# axis ticks: labels -0.4 and 0.4 centred at 699.5 and 875.5 px, 0 at 787.5 px (read from ticks)
x0=787.5; sc=(875.5-699.5)/0.8
for n,(y1,y2) in zip(names,[r for r in runs(rows) if r[1]-r[0]>8]):
    y=(y1+y2)//2; L=np.where(teal[y,sub])[0].min()+620; R=np.where(blu[y,sub])[0].max()+620
    print(n,"min %.2f max %.2f span %.2f"%((L-x0)/sc,(R-x0)/sc,(R-L)/sc))
print("== Fig.4(d): ideal (blue) and noisy (red) histogram")
a=im(17,0)
# frame of panel (d) in embedded px: x of ticks 1.25 / 2.75, y of 10^0 / 10^3
def tick(px): return px/5
X=lambda x:1.25+(x-(60+424/5))/((1376-424)/5)*1.5
Y=lambda y:10**(3*((755+808/5)-y)/((808-153)/5))
b=(a[:,:,2]>150)&(a[:,:,0]<120)&(a[:,:,1]<140); r=(a[:,:,0]>200)&(a[:,:,1]<120)&(a[:,:,2]<120)
def hist(m):
    out=[]
    for k in range(70):
        xc=1.30+0.02*k+0.01; x=int(round((xc-1.25)/1.5*(952/5)+60+424/5))
        ys=[y for y in range(764,917) if m[y,x]]
        if ys: out.append((round(xc,2),float(Y(np.mean([y for y in ys if y-min(ys)<4])))))
    return out
hb=[h for h in hist(b)]; hr=hist(r)
xs=np.array([h[0] for h in hb]); ns=np.array([h[1] for h in hb])
ok=xs<2.25; xs,ns=xs[ok],ns[ok]
print("blue bins",[(x,round(n)) for x,n in hb][:12],"... peak at",xs[ns.argmax()],round(ns.max()))
print("red low bins",[(x,round(n)) for x,n in hr if x<1.62])
low=sum(n for x,n in hr if x<1.5); print("red counts below 1.50 V ~ %.0f of 16384 = %.1f%%"%(low,100*low/16384))
print("== Fig.5(a),(c): x where curves meet the bottom axis (count about 5)")
a=im(18,0)
for nm,xl,xr,xt0,xt1,ybot in (("a",87,302,None,None,None),("c",695,912,None,None,None)):
    blue=(a[:,:,2]>170)&(a[:,:,0]<130)&(a[:,:,1]<130)
    # axis calibration from crop: ticks -4 and 6
    if nm=="a": x4,x6=80+148/6,80+1293/6; yb=240+1112/6
    else: x4,x6=690+137/6,690+1281/6; yb=240+1125/6
    f=lambda x:-4+(x-x4)/(x6-x4)*10
    y=int(yb)-1
    cols=[x for x in range(xl,xr) if blue[y-1:y+1,x].any()]
    print(nm,"y",y,[ "%.2f"%f((p+q)/2) for p,q in runs(cols)])
    if nm=="a":
        # erased state: half-width at counts of 48 (10% of peak 480)
        ya=240+(660+ (1015-660)*0.32)/6
        c=[x for x in range(xl,140) if blue[int(round(ya)),x]]
        print("  erased state edges at count ~48:",["%.2f"%f((p+q)/2) for p,q in runs(c)])
