# Approximate pixel readings of embedded figure images (item 2). Usage: python -I i2_figread.py <paper.pdf>
# Axis calibration: tick/grid pixel positions found on the native embedded images. Not digitized source data.
import sys, io, numpy as np
import pymupdf as f
from PIL import Image
d=f.open(sys.argv[1])
def im(pg,k):
    q=f.Pixmap(d,d[pg-1].get_images(full=True)[k][0])
    if q.n!=3 or q.alpha: q=f.Pixmap(f.csRGB,q)
    return np.frombuffer(q.samples,np.uint8).reshape(q.height,q.stride)[:,:q.width*3].reshape(q.height,q.width,3).astype(int)
def lin(p,p0,v0,p1,v1): return v0+(p-p0)*(v1-v0)/(p1-p0)
def near(a,c,t=60): return np.abs(a-np.array(c)).sum(2)<t
def blobs(m,minpx=12):
    from collections import deque
    m=m.copy();out=[]
    for y,x in zip(*np.nonzero(m)):
        if not m[y,x]: continue
        q=deque([(y,x)]);m[y,x]=False;pts=[]
        while q:
            a,b=q.popleft();pts.append((a,b))
            for da in(-1,0,1):
                for db in(-1,0,1):
                    u,v=a+da,b+db
                    if 0<=u<m.shape[0] and 0<=v<m.shape[1] and m[u,v]: m[u,v]=False;q.append((u,v))
        if len(pts)>=minpx: p=np.array(pts);out.append((p[:,1].mean(),p[:,0].mean(),len(pts)))
    return sorted(out)
def erode(m,n):
    r=m.copy()
    for dy in range(-n,n+1):
        for dx in range(-n,n+1): r&=np.roll(np.roll(m,dy,0),dx,1)
    return r

print('--- Fig 3a: 4 K current loop, switching charge and energy')
a=im(5,0); A=a[32:302,106:460]
m=near(A,(0,0,255),110)
ys0=189.3
V=[];Iu=[];Il=[]
for c in range(m.shape[1]):
    r=np.nonzero(m[:,c])[0]
    if len(r)==0: continue
    v=lin(c+106,168,-2,383,2); V.append(v)
    Iu.append(lin(r.min()+32,69,10,ys0,0)); Il.append(lin(r.max()+32,69,10,ys0,0))
V=np.array(V);Iu=np.array(Iu);Il=np.array(Il)
hw=0.15 # half line width in uA removed below
pos=(V>0.1)&(V<2.95); neg=(V<-0.1)&(V>-2.95)
def integ(v,i): return float(np.sum((i[1:]+i[:-1])/2*np.diff(v)))
rate=12.0/1e-3 # V/s: triangle +-3 V, 1 kHz (0->3->-3->0 = 12 V per 1 ms)
Ip=np.clip(Iu[pos]-hw,0,None); In=np.clip(-(Il[neg]+hw),0,None)
Qp=integ(V[pos],Ip)*1e-6/rate; Qn=integ(V[neg],In)*1e-6/rate
Ep=integ(V[pos],Ip*V[pos])*1e-6/rate; En=integ(V[neg],-In*V[neg])*1e-6/rate
print('peak I+ %.1f uA; Q+ = %.2f nC, Q- = %.2f nC; E+ = %.2f nJ, E- = %.2f nJ'%(Iu.max(),Qp*1e9,Qn*1e9,Ep*1e9,En*1e9))
print('Q/A (50x50 um2 = 2.5e-5 cm2): +%.1f / -%.1f uC/cm2'%(Qp/2.5e-5*1e6,Qn/2.5e-5*1e6))

print('--- Fig 3b: 4 K loop')
B=a[32:302,752:1192]; m=near(B,(0,0,255),110)
r=np.nonzero(m[:, int(913-752)])[0]+32
print('Pr at 0 V: %.1f / %.1f'%(lin(r.min()+2,92,10,241,-10),lin(r.max()-2,92,10,241,-10)))

print('--- Fig 5a: 300 K loops after two wake-up temperatures')
a5=im(8,0); 
for n,c in(('WU300',(255,0,0)),('WU4',(128,0,128))):
    m=near(a5,c,150); col=m[:,215:232]  # near 0 V
    r=np.nonzero(col.sum(1)>8)[0]; r=r[(r>55)&(r<243)]
    up=r[r<130];dn=r[r>160]
    print(n,'Pr+ %.1f Pr- %.1f'%(lin(up.mean(),78,20,218,-20),lin(dn.mean(),78,20,218,-20)))

print('--- Fig 6a: retention markers'); a6=im(8,1)
for n,c in(('2V',(0,0,255)),('3V',(128,0,128))):
    m=near(a6,c,90)[:, :330]; m[:, :97]=False; m[118:160]=False
    b=blobs(erode(m,1),6)
    b=[q for q in b]
    m2=erode(m,2); b=blobs(m2,1)
    print(n,[(round(10**lin(x,192,3,305.5,5)),float(round(lin(y,48,20,229,-20),1))) for x,y,s in b])

print('--- Fig 6b: C-V'); m=near(a6,(0,0,255),120)[:,456:694]
r=np.nonzero(near(a6,(255,0,0),120)[:,560:590]); yy=r[0]
u=yy[yy<100].mean();l=yy[yy>=100].mean()
print('C at 0 V markers: %.2f / %.2f fF/um2'%(lin(u,34,33,245,28),lin(l,34,33,245,28)))
r=np.nonzero(m[18:260].any(1))[0]+18; print('C max/min %.2f / %.2f'%(lin(r.min()+1,34,33,245,28),lin(r.max()-1,34,33,245,28)))

print('--- Fig 7a: endurance markers'); a7=im(9,0)
for n,c in(('4K',(0,0,255)),('300K',(255,0,0))):
    m=near(a7,c,120); q=np.zeros_like(m); q[19:284,84:349]=m[19:284,84:349]; q[118:180,90:235]=False
    b=blobs(erode(q,2),1)
    print(n,[('%.1e'%10**lin(x,117.5,0,338,9),float(round(lin(y,62,20,240,-20),1))) for x,y,s in b])

print('--- Fig 4c: leakage at +2.8 V'); a4=im(7,0)
sub=a4[368:586,365:374]
for T,c in((300,(208,0,32)),(250,(176,0,72)),(200,(144,0,104))):
    y=np.nonzero(near(sub,c,45).any(1))[0]+368
    if len(y): print(T,'K: topmost pixel J = %.2f pA/um2'%lin(y.min()+1,425,5,539.5,-5))

print('--- Fig 8b: error-probability bar tops (0% and 100% frame lines at rows found below)')
pg=d[10]; q=pg.get_pixmap(dpi=250,clip=pg.get_image_rects(pg.get_images(full=True)[0][0])[0])  # embedded image is stored rotated; use the page rendering
a8=np.frombuffer(q.samples,np.uint8).reshape(q.height,q.stride)[:,:q.width*3].reshape(q.height,q.width,3).astype(int)
def panel(ytop,ybot,vtop,vbot):
    xs={'4x4':(578,632),'4x8':(731,785),'4x16':(884,938),'8x8':(1037,1091)}  # left bar edges, 4 K / 300 K
    dk=(a8.max(2)<110)
    rows=[y for y in range(ytop,ybot) if dk[y,560:1165].mean()>0.75]
    y1=np.mean([r for r in rows if r<ytop+20]); y0=np.mean([r for r in rows if r>ybot-20])
    for k,pair in xs.items():
        out=[]
        for x in pair:
            col=a8[:,x+8:x+18].mean(1); ys=list(range(int(y1)+4,int(y0)-3)); cl=[]
            for y in ys:
                r_,g_,b_=col[y]; cl.append('w' if min(r_,g_,b_)>225 else ('L' if min(r_,g_,b_)>110 else 'D'))
            seg=[];s=0
            for n in range(1,len(cl)+1):
                if n==len(cl) or cl[n]!=cl[s]:
                    if n-s>=5: seg.append((cl[s],round(float(lin(ys[s],y0,vbot,y1,vtop)),1),round(float(lin(ys[n-1],y0,vbot,y1,vtop)),1)))
                    s=n
            out.append(seg)
        print(k,'4K',out[0],'| 300K',out[1])
print('error probability (%): segments (w=white, L=wake-up colour, D=fatigued colour; from top to bottom)'); panel(128,528,100,0)
print('linearity (%)'); panel(648,1058,101,90)
print('R2 (%)'); panel(1180,1588,101,90)
