"""Item 3: pixel readings of raster Fig. 4. usage: python -I i3_figread4.py fig4.png out.json"""
import sys, json, warnings
warnings.filterwarnings("ignore")
import fitz, numpy as np
sys.stdout.reconfigure(encoding="utf-8")
pm=fitz.Pixmap(sys.argv[1]); a=np.frombuffer(pm.samples,np.uint8).reshape(pm.h,pm.w,pm.n)[:,:,:3].astype(int)
dark=a.max(2)<90
def runs(v,off=0,thr=1):
    idx=np.where(v)[0]
    if len(idx)==0: return []
    g=np.split(idx,np.where(np.diff(idx)>1)[0]+1); return [(float(x.mean())+off,len(x)) for x in g if len(x)>=thr]
# frames: (xleft,xright,ytop,ybottom) found from long dark runs
F={}
for k,(x0,x1,y0,y1) in {"a":(90,550,0,375),"b":(680,1140,0,375),"c":(90,550,475,850),"d":(680,1140,475,850)}.items():
    s=dark[y0:y1,x0:x1]
    cols=[c for c,n in runs(s.sum(0)>300,x0)]; rows=[c for c,n in runs(s.sum(1)>350,y0)]
    L,R,T,B=cols[0],cols[-1],rows[0],rows[-1]
    # major ticks: inside-pointing, longer; sample dark pixels 7 px inside
    tx=runs(dark[int(B)-7,int(L)+6:int(R)-6],int(L)+6); ty=runs(dark[int(T)+6:int(B)-6,int(L)+7],int(T)+6)
    F[k]=(L,R,T,B); print(k,F[k],"xt",[t[0] for t in tx],"yt",[t[0] for t in ty])
# axis constants from the tick rows/columns printed above and the tick labels
AX={"a":dict(x=(100,493),y={-5:77,-13:364}),"b":dict(x=(690,1081),y={-5:57,-13:365}),"c":dict(x=(100,493),y={-5:532,-13:840}),"d":dict(x=(690,1130),y={-5:532,-13:840})}
COL={"pre":(80,80,80),"k1":(240,64,64),"k2":(26,111,223),"k5":(55,173,107),"k10":(177,119,222),"k60":(204,153,0),"pred":(255,102,0)}
def row(k,logI):
    y=AX[k]["y"]; s=(y[-13]-y[-5])/8; return y[-5]+(-5-logI)*s
def V(k,px): x=AX[k]["x"]; return -40+(px-x[0])*40/(x[1]-x[0])
def clusters(k,col,logI,xmax=None):
    r=int(round(row(k,logI))); L,R,_,_=F[k]; R=min(R,xmax or 1e9)
    m=np.zeros(a.shape[1],bool)
    m=(np.abs(a[r]-np.array(COL[col])).max(1)<45)
    m[:int(L)+3]=False; m[int(R):]=False
    return [(round(V(k,c),2),n) for c,n in runs(m)]
out={}
xm={"a":380,"b":970,"c":383,"d":978}
for k,cs in {"a":["pre","k10","k60","pred"],"b":["pre","k2","k5"],"c":["pre","k2","k5","k10"],"d":["pre","k2","k5","k10"]}.items():
    for c in cs:
        for lg in (-10,-9.5,-9,-8.5,-8,-7.5,-7,-6.5,-6,-5.5,-5):
            q=clusters(k,c,lg,xm[k]); out[f"{k}|{c}|{lg}"]=q; print(k,c,lg,q)
json.dump(out,open(sys.argv[2],"w"),indent=0)
