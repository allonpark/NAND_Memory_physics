# Raster reading of figure panels. usage: python -I i2_figread.py <paper.pdf> <supporting.docx> <out.json>
# Figures are embedded bitmaps; axis ticks and marker/line centres are located in pixels (+-1 px).
import sys, io, json, zipfile, warnings
warnings.filterwarnings("ignore")
import numpy as np, fitz
from PIL import Image
d=fitz.open(sys.argv[1]); z=zipfile.ZipFile(sys.argv[2])
def flat(im):
    im=im.convert('RGBA'); b=Image.new('RGBA',im.size,'white'); b.alpha_composite(im); return np.array(b.convert('RGB')).astype(int)
def pdfimg(p):
    q=fitz.Pixmap(d,d[p-1].get_images()[0][0]); q=fitz.Pixmap(fitz.csRGB,q) if q.n>3 else q
    return flat(Image.open(io.BytesIO(q.tobytes('png'))))
def si(n): return flat(Image.open(io.BytesIO(z.read(f'word/media/image{n}.png'))))
def runs(m,o=0):
    r=[];s=None
    for i,v in enumerate(list(m)+[False]):
        if v and s is None: s=i
        if not v and s is not None: r.append((s+i-1)/2+o); s=None
    return r
lin=lambda p,p0,v0,p1,v1: v0+(p-p0)*(v1-v0)/(p1-p0)
A=pdfimg(4); C=pdfimg(5); out={}
# Fig. 2h,i markers (orange spheres): blobs
def blobs(X,y0,y1,x0,x1):
    S=X[y0:y1,x0:x1]; m=(S[...,0]>200)&(S[...,2]<90)&(S[...,1]>90)&(S[...,1]<190); seen=np.zeros_like(m); o=[]
    for y,x in zip(*np.where(m)):
        if seen[y,x]: continue
        st=[(y,x)]; seen[y,x]=1; P=[]
        while st:
            a,b=st.pop(); P.append((a,b))
            for c,e in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                if 0<=c<m.shape[0] and 0<=e<m.shape[1] and m[c,e] and not seen[c,e]: seen[c,e]=1; st.append((c,e))
        if len(P)>60:
            P=np.array(P); o.append(((P[:,1].min()+P[:,1].max())/2+x0,(P[:,0].min()+P[:,0].max())/2+y0))
    return o
for n,x0,x1,xa,xb in (('2h',750,1250,779,1101),('2i',1410,1908,1437,None)):
    pts=[]
    for x,y in blobs(A,1200 if n=='2h' else 1140,1535,x0,x1):
        if n=='2i' and x>1700 and y<1200: continue   # legend marker
        f=10**lin(x,xa,-1,xa+322,2); pts.append((float('%.2g'%f),round(float(lin(y,1133,.5,1538,0)),4)))
    out[n]=sorted(pts)
# Fig. 2g squares
S=A[1140:1530,100:590]; ys,xs=np.where(abs(S-75).max(-1)<25); g=[]
for c,a in ((134,840),(204,1400),(292,2100),(557,4200)):
    k=abs(xs+100-c)<12; X=(xs[k].min()+xs[k].max())/2+100; Y=(ys[k].min()+ys[k].max())/2+1140
    g.append((round(lin(X,153,1000,532,4000)),round(float(lin(Y,1191,.3,1422,.1)),4)))
out['2g']=g
# Fig. 2d upper branches at 0 V and 60 V (order 1,2,3,5)
def col(x): return [y for y in runs(A[600:830,x].sum(-1)<640,600)]
q=lambda y: round(lin(y,589,.8,950,-.8),4)
out['2d_0V']=[q(y) for y in col(344)[:4]]; out['2d_60V']=[q(y) for y in col(559)[:4]]
# Fig. 3d-f ON/OFF levels (10 ms, 1 ms, 500 us, 50 us)
for n,c,y7,y11 in (('2',(155,275,395,515),649.5,968.5),('3',(838,957,1076,1195),649.5,968.5),('5',(1520,1638,1757,1876),650.5,970)):
    r=[]
    for x in c:
        v=C[655:990,x]; L=runs(abs(v-np.median(v,axis=0)).max(-1)>70,655); on=[y for y in L if y<922 and not 785<y<815][:1]; off=L[-1]
        r.append(tuple(float('%.3g'%10**lin(y,y7,-7,y11,-11)) for y in (on[0],off)))
    out['3_onoff_r'+n]=r
# Fig. 3g-i bar tops (px, located as colour steps); 300,320,340,360,400,300 K; 0 V at 1513.4
V=lambda y: round(lin(y,1151.5,30,1453,5),1)
def top(cx):
    v=C[1118:1514,cx-12:cx-8].mean(1); base=v[-14:-6].mean(0); k=len(v)-12
    while k>0 and abs(v[k]-base).max()<12: k-=1
    return V(k+1118+.5)
for n,cs in (('2',(130,213,296,379,461,544)),('3',(806,889,971,1054,1136,1219)),('5',(1485,1567,1650,1733,1815,1897))): out['3_MW_r'+n]=[top(c) for c in cs]
# Fig. SI-17d bars
X=si(17)   # 36 px = 0.004 on this axis
cx=[470+v/4 for v in (340,424,508,592,676,760,842,926,1008,1092,1176,1260,1344,1426,1512)]
P=[];N=[]
for c in cx:
    v=X[:,int(c)]; blue=[i for i in range(490,600) if v[i][2]>v[i][0]+30 and v[i][2]>150]; gr=[i for i in range(560,690) if v[i][0]>v[i][2]+50 and v[i][0]>150]
    P.append(blue[-1]-blue[0]+1); N.append(gr[-1]-gr[0]+1)
out['SI17_alpha']=tuple([round(p/36*.004,4) for p in w] for w in (P,N))
json.dump(out,open(sys.argv[3],'w'),indent=1)
for k,v in out.items(): print(k,v)
