"""Item 2: approximate pixel readings of raster figures embedded in the PDF. usage: python -I i2_figread.py <pdf> <outdir for images>"""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pymupdf
pdf=pymupdf.open(sys.argv[1]); cache={}
def img(x):
    if x not in cache:
        p=pymupdf.Pixmap(pdf,x)
        if p.n>3: p=pymupdf.Pixmap(pymupdf.csRGB,p)
        cache[x]=np.frombuffer(p.samples,np.uint8).reshape(p.h,p.w,p.n)[:,:,:3].astype(int)
    return cache[x]
def mask(a,c):
    """soft colour membership 0..1 (saturation gated by hue)"""
    R,G,B=a[:,:,0]/255.,a[:,:,1]/255.,a[:,:,2]/255.
    mx=a.max(2)/255.; mn=a.min(2)/255.; sat=mx-mn
    f=np.where(sat>0.02,(G-B)/np.maximum(sat,1e-6),0)          # >0 toward yellow, <0 toward magenta
    ok={'blue':(B==mx)&(G<R+0.35)&(R<0.8*mx+0.2),'orange':(R==mx)&(f>0.28),'red':(R==mx)&(f<0.18)&(f>-0.2),
        'pink':(R==mx)&(f<-0.1),'green':(G==mx)&(sat>0.05)}[c]
    return np.where(ok,sat,0)
T=[1,4,7,10,40,70,100,400,700,1000,1500,2000,2500,3000,3600]
# panel: xref, x(10^1), x(10^3), y(v1),v1, y(v2),v2, half marker px, y-range
PAN={'7d':(78,1003.5,1242.5,672.0,0.1,878.5,-0.1,5,(575,975)),'8d':(83,1009.5,1248.5,669.5,0.1,875.5,-0.1,5,(575,975)),
'10a':(95,207,378,40.0,1.0,193.0,0.0,4,(14,312)),'10b':(95,661,832,40.0,1.0,193.0,0.0,4,(14,312)),
'10c':(95,207,378,458.0,0.2,655.0,-0.2,4,(414,702)),'10d':(95,661,832,458.0,0.2,655.0,-0.2,4,(414,702)),
'10f':(95,658,831,856.0,0.2,1055.0,-0.2,4,(810,1102))}
def read(pan,c,seed):
    """seed: rough value (mV) read by eye for each time, search window +-win mV; returns sub-pixel ring centre"""
    x,xa,xb,y1,v1,y2,v2,h,(lo,hi)=PAN[pan]; m=mask(img(x),c); out={}
    k=(v2-v1)/(y2-y1)*1e3; ang=np.linspace(0,2*np.pi,32,endpoint=False)
    def bil(y,xx):
        y0=np.floor(y).astype(int);x0=np.floor(xx).astype(int);fy=y-y0;fx=xx-x0
        return (m[y0,x0]*(1-fy)*(1-fx)+m[y0+1,x0]*fy*(1-fx)+m[y0,x0+1]*(1-fy)*fx+m[y0+1,x0+1]*fy*fx)
    for t,sd in seed.items():
        xc=xa+(np.log10(t)-1)*(xb-xa)/2; ys=y1+(sd-v1*1e3)/k; best=(-9,None)
        for yc in np.arange(max(lo+h+1,ys-7),min(hi-h-1,ys+7),0.25):
            for dx in (-1,-.5,0,.5,1):
                s=bil(yc+h*np.sin(ang),xc+dx+h*np.cos(ang)).mean()-bil(yc+h*.35*np.sin(ang),xc+dx+h*.35*np.cos(ang)).mean()
                if s>best[0]: best=(s,yc)
        if best[1] is not None: out[t]=(round(v1*1e3+(best[1]-y1)*k,1),round(float(best[0]),2))
    return out
def S(txt): return dict(zip(T,[float(v) for v in txt.split()])) 
SEED={('7d','red'):S('0 4 6 8 15 18 23 38 46 51 58 62 65 68 73'),('7d','orange'):S('1 4 5 7 10 11 13 17 20 23 26 28 30 31 34'),('7d','blue'):S('0 0 1 1 0 1 1 1 2 1 1 1 1 2 3'),
('8d','red'):S('68 66 63 61 53 47 44 19 4 -8 -25 -37 -47 -58 -69'),('8d','orange'):S('34 32 32 31 28 26 25 17 13 10 5 2 0 -3 -5'),('8d','blue'):S('5 4 5 5 4 4 3 2 1 1 1 1 0 0 0'),
('10a','red'):S('20 35 40 45 75 90 105 167 213 270 385 500 520 645 828'),('10a','orange'):S('20 33 36 40 55 65 75 100 118 138 163 200 245 280 370'),
('10b','red'):S('600 520 480 445 390 320 280 150 87 43 3 -27 -46 -66 -87'),('10b','orange'):S('255 210 190 180 138 118 107 40 15 0 -25 -35 -45 -48 -52'),('10b','blue'):S('35 28 25 20 14 8 4 -5 -12 -15 -20 -22 -22 -22 -22'),
('10d','red'):{100:280,400:152,700:88,1000:44,1500:3,2000:-27,2500:-46,3000:-68,3600:-86},('10d','green'):S('67 65 63 61 51 46 42 18 3 -8 -26 -37 -49 -60 -70'),
('10f','pink'):{700:198,1000:112,1500:36,2000:-3,2500:-30,3000:-48,3600:-63},('10f','green'):S('70 67 65 63 55 49 45 20 3 -7 -24 -35 -48 -58 -68')}
if __name__=="__main__":
    print("value mV (ring score; below about 0.35 = marker overlapped, value follows the rough seed)")
    for (pan,c),sd in SEED.items():
        r=read(pan,c,sd); print(f"Fig.{pan} {c:6s}", '  '.join(f"{t}s:{v[0]}({v[1]})" for t,v in r.items()))
    # Fig. 6b/6d: horizontal position at fixed current; first (violet) curve vs final (red) curve
    a=img(74)
    def cross(x0,x1,xA,vA,xB,vB,yT,lt,yB,lb,I,kind):
        y=yT+(lt-np.log10(I))*(yB-yT)/(lt-lb); y=int(round(y)); row=a[y,x0+6:x1-6]
        R,G,B=row[:,0],row[:,1],row[:,2]
        sel={'red':(R>225)&(G<70)&(B<70),'any':(row.max(1)-row.min(1)>90)}[kind]
        xs=np.where(sel)[0]+x0+6
        return None if len(xs)==0 else [round(float(vA+(v-xA)*(vB-vA)/(xB-xA)),3) for v in (xs.min(),xs.max())]
    for I in (5e-9,1e-8,1.5e-8,2e-8,3e-8):
        print('I=%.1e'%I,'6b all',cross(694,1099,844.5,-1,1074.5,1,140.5,-7,248.5,-8,I,'any'),'6b red',cross(694,1099,844.5,-1,1074.5,1,140.5,-7,248.5,-8,I,'red'),
        '6d all',cross(691,1093,840.5,-1,1068.5,1,577.5,-7,684.5,-8,I,'any'),'6d red',cross(691,1093,840.5,-1,1068.5,1,577.5,-7,684.5,-8,I,'red'))
    # Fig. 4: gate voltage at fixed drain current (blue curves; red right-axis ticks give 1e-6 at row 94, 1e-12 at row 430)
    a=img(53); m=(a[:,:,2]>150)&(a[:,:,0]<110)&(a[:,:,1]<110)
    for name,xl,xr,x0,k in (('a SiO2',170,680,542.5,119.5),('b HfOx/AlOx',1035,1545,1287.5,118.75)):
        o=[]
        for lg in (-11,-10,-9,-8):
            y=int(round(94+(-6-lg)*56.0)); xs=np.where(m[y,xl:xr])[0]+xl; o.append((lg,round(float((xs.mean()-x0)/k),3)))
        print('Fig.4'+name,'Vg at log10 I_D:',o)
    # Fig. 5b: simulated end of the flat (field-saturated) part: x ticks and curve heights
    a=img(63); d=a.max(2)<120; H,W=d.shape
    fx=[x for x in range(W) if d[:480,x].sum()>200]; fy=[y for y in range(480) if d[y,:].sum()>400]; print('Fig.5 frames x',fx,'y',fy)
