# Pixel reading of bitmap Figs. 7 and 8 (images extracted unchanged from the PDF). Run: python -I i4_figread.py <render_dir>
import sys, json
import numpy as np
from PIL import Image
R=sys.argv[1]
A=np.array(Image.open(R+'/s4_img_p27.png').convert('RGB')).astype(int)
B=np.array(Image.open(R+'/s4_img_p29.png').convert('RGB')).astype(int)
# axis calibration: tick pixel centres -> values (two outer ticks), frame box
def cal(px,val):
    k=(val[1]-val[0])/(px[1]-px[0]); return lambda p:val[0]+k*(p-px[0]), lambda v:px[0]+(v-val[0])/k
AX={'7a':(A,(165.64,324.34),(-2,2),(115.,280.),(.5,-.5),(86,403,32,362)),
'7b':(A,(613,772),(-2,2),(56,339),(3,-3),(533,851,32,362)),
'7c':(A,(967.97,1294.13),(-4,4),(36,358),(4,-4),(963,1299,32,362)),
'7d':(A,(171.39,318.52),(-250,250),(547,745),(.25,-.5),(98,392,480,811)),
'7e':(A,(613,772),(-250,250),(522,770),(30,-30),(533,851,480,811)),
'8b':(B,(616,811),(-1,1),(61,343),(.1,-.1),(547,879,33,371)),
'8c':(B,(141.54,354),(-10,10),(507,814.53),(1,-1),(88,407,491,830)),
'8d':(B,(597,818),(-10,10),(520,801.65),(10,-10),(541,873,491,830))}
# only the solid curves are read; dashed curves are left out because neighbouring colours overlap
T={1.23:(255,10,10),123:(55,206,55),1230:(112,98,207)}
Z={15:(255,192,203),100:(70,108,226),1060:(98,160,162)}
N={60:(255,10,10),305:(55,206,55),3000:(112,98,207)}
S={505:(255,192,203),1000:(70,108,226),3000:(98,160,162)}
INSET={'7a':(225,400,200,360),'7d':(225,392,664,811)}
def mask(ax,c,tol):
    im,_,_,_,_,(x0,x1,y0,y1)=AX[ax]
    m=np.zeros(im.shape[:2],bool); s=im[y0+3:y1-2,x0+3:x1-2]
    m[y0+3:y1-2,x0+3:x1-2]=(np.abs(s-np.array(c)).max(2)<tol)
    if ax in INSET: a,b,c0,d=INSET[ax]; m[c0:d,a:b]=False
    return m
def clusters(v,gap):
    v=np.sort(v); cut=np.where(np.diff(v)>gap)[0]+1; return np.split(v,cut) if len(v) else []
def cross(m,pos,axis,w):
    """crossings of a curve with column (axis=0) or row (axis=1) at pos, local line fit within +-w px; two outermost clusters"""
    ys,xs=np.where(m); u,v=(xs,ys) if axis==0 else (ys,xs)
    k=np.abs(u-pos)<=w; u,v=u[k],v[k]
    if len(v)<4: return None
    mid=(v.min()+v.max())/2; out=[]
    for s in (v<mid,v>=mid):
        uu,vv=u[s]-pos,v[s]
        if len(vv)<3: out.append(None); continue
        q=np.unique(uu); p=np.array([np.mean(vv[uu==a]) for a in q])
        out.append(float(np.polyval(np.polyfit(q,p,1),0)) if len(q)>3 else float(p.mean()))
    return out
res={}
def loop(ax,cols,tol=24,wx=3,wy=3):
    im,xp,xv,yp,yv,_=AX[ax]; X,Xi=cal(xp,xv); Y,Yi=cal(yp,yv); print('Fig',ax); res[ax]={}
    for f,c in cols.items():
        m=mask(ax,c,tol); a=cross(m,Xi(0),0,wx); b=cross(m,Yi(0),1,wy)
        g=lambda r,F:None if r is None else [None if t is None else round(F(t),4) for t in r]
        a,b=g(a,Y),g(b,X); res[ax][f]={'P_at_E0':a,'E_at_P0':b}; print(f'  {f:>7} Hz  P(E=0) {a}   E(P=0) {b}')
loop('7b',T); loop('7c',T); loop('7e',Z); loop('8b',N); loop('8d',S)
def peak(ax,cols,tol=20):
    im,xp,xv,yp,yv,_=AX[ax]; X,_=cal(xp,xv); Y,_=cal(yp,yv); print('Fig',ax,'extreme current'); res[ax]={}
    for f,c in cols.items():
        ys,xs=np.where(mask(ax,c,tol)); 
        t=ys<=ys.min()+1; b=ys>=ys.max()-1
        r=[round(X(xs[t].mean()),3),round(Y(ys.min()+1),3),round(X(xs[b].mean()),3),round(Y(ys.max()-1),3)]
        res[ax][f]=r; print(f'  {f:>7} Hz  max at x={r[0]} I={r[1]};  min at x={r[2]} I={r[3]}')
peak('7a',{k:T[k] for k in (123,1230)}); peak('7d',{k:Z[k] for k in (100,1060)}); peak('8c',S)
# spike decay of the 1.23 Hz Sawyer-Tower loop: upper red branch, E from 1.3 to 3.4 kV/cm
im,xp,xv,yp,yv,_=AX['7c']; X,Xi=cal(xp,xv); Y,Yi=cal(yp,yv); m=mask('7c',T[1.23],60); d=[]
for E in (1.4,1.6,1.8,2.0,2.2,2.4,2.6,2.8,3.0,3.2):
    c=int(round(Xi(E))); ys=np.where(m[:,c-1:c+2])[0]; ys=ys[ys<Yi(.25)]
    d.append((E,round(float(Y(np.median(ys))),3)))
res['7c_decay']=d; print('7c 1.23 Hz decay',d)
# polarization at the +Emax tip (right-most pixels) and highest point of the loop
for ax,cols in (('7b',T),('7e',Z),('8b',N)):
    im,xp,xv,yp,yv,_=AX[ax]; X,_=cal(xp,xv); Y,_=cal(yp,yv)
    for f,c in cols.items():
        ys,xs=np.where(mask(ax,c,24)); r=(round(float(X(xs.max()-1)),3),round(float(Y(ys[xs>=xs.max()-1].mean())),4)); t=ys<=ys.min()+1
        h=(round(float(X(xs[t].mean())),3),round(float(Y(ys.min()+1)),4)); res[ax][f]['tip']=r; res[ax][f]['top']=h
        print(ax,f,'Hz tip (E,P)',r,' highest point (E,P)',h)
# current of the diode circuit at V=+6 V, two branches
im,xp,xv,yp,yv,_=AX['8c']; X,Xi=cal(xp,xv); Y,Yi=cal(yp,yv); res['8c_6V']={}
for f,c in S.items():
    ys,xs=np.where(mask('8c',c,20)); k=np.abs(xs-Xi(6))<=16; v=np.array([Y(q) for q in ys[k]]); mid=(v.max()+v.min())/2
    r=(round(float(np.median(v[v>mid])),3),round(float(np.median(v[v<=mid])),3)); res['8c_6V'][f]=r; print('8c',f,'Hz I(+6 V) up/down branch, uA',r)
json.dump(res,open(sys.argv[2],'w'),indent=1)
