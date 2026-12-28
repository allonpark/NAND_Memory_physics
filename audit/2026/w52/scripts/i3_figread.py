"""Read the deposited-charge color maps (Figs 9, 10, 14) and fit log10 N = a - (y-y0)^2/(w^2 ln10) on the front pillar face.
usage: python -I i3_figread.py PDF. Raster images taken from the PDF. Color -> value by hue, calibrated on the legend bar of the same panel.
Length scale: vertical distance from the epi/pillar junction to the track centre = 20 nm (stated depth), Fig 10 and 14."""
import sys,io,colorsys,warnings; warnings.filterwarnings('ignore')
import pymupdf, numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
d=pymupdf.open(sys.argv[1])
def img(p,size):
    for x in d[p].get_images():
        if (x[2],x[3])==size: return np.asarray(Image.open(io.BytesIO(d.extract_image(x[0])['image'])).convert('RGB')).astype(float)
f10=img(5,(1067,1219)); f14=img(6,(1046,1071)); f9=img(5,(1064,1212))
hue=lambda c: colorsys.rgb_to_hsv(*(c/255))[0]*360
def leg(a,x0,x1,ya,yb):
    best=None
    for x in range(x0,x1):
        s=a[ya:yb,x]; ok=(s.max(1)-s.min(1)>170)&(s.min(1)<40)
        h=np.array([hue(c) if o else np.nan for c,o in zip(s,ok)])
        red=np.where(h<40)[0]
        if len(red)==0: continue
        i=red[0]; j=i
        while j+1<len(h) and not np.isnan(h[j+1]) and h[j+1]>=h[max(j-1,i)]-2 and h[j+1]<245: j+=1
        if best is None or j-i>best[2]-best[1]: best=(x,i,j,h[i:j+1])
    x,i,j,h=best; return x,i+ya,j+ya,np.maximum.accumulate(h)
def run(name,a,peak,L,x,ya,yb,yepi):
    lx,l0,l1,h=leg(a,*L); frac=np.linspace(0,1,len(h)); dec=np.log10(peak)+30
    ys,ls=[],[]
    for y in range(ya,yb):
        c=a[y,x]
        if c.max()-c.min()<150 or c.min()>40: continue
        q=hue(c)
        if q>225 : continue
        ys.append(y); ls.append(np.log10(peak)-dec*np.interp(q,h,frac))
    ys=np.array(ys,float); ls=np.array(ls); p=np.polyfit(ys,ls,2); y0=-p[1]/2/p[0]; w=np.sqrt(-1/(p[0]*np.log(10)))
    s=(y0-yepi)/20 if yepi else None
    print(f"{name}: legend x{lx} rows {l0}-{l1}; n={len(ys)} rows {ys.min():.0f}-{ys.max():.0f}; centre {y0:.1f}; w={w:.2f} px; rms {np.std(ls-np.polyval(p,ys)):.1f} decades; edge value 1e{ls[0]:.0f}"+(f"; {s:.2f} px/nm -> w={w/s:.2f} nm; visible half-height {(ys.max()-ys.min())/2/s:.1f} nm" if s else ""))
for nm,a,pk,L,xs,ya,yb,ye in (
 ('Fig10 GAA',f10,2.008e22,(130,175,420,640),(334,337,340),325,376,280+197/5),
 ('Fig10 FinFET',f10,7.447e22,(650,700,420,640),(935,937,939),308,352,270+139/5),
 ('Fig14 GAA thin',f14,1.844e22,(150,200,370,560),(320,322,324),298,340,270+93/5),
 ('Fig14 FinFET',f14,7.447e22,(640,700,370,560),(853,855,857),280,322,270+2/5)):
    for x in xs: run(f"{nm} x={x}",a,pk,L,x,ya,yb,ye)
