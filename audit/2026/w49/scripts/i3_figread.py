# Fig. 3 marker read-out: usage  python -I i3_figread.py <embedded_figure.png>
import sys, numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(int)
H,W,_=a.shape; print("size",W,H)
g=a.sum(2)
colm=np.median(g[60:1390],axis=0); rowm=np.median(g[:,440:1740],axis=1)
print("grid/frame cols",[(i,int(colm[i])) for i in range(380,1800) if colm[i]<735])
print("grid/frame rows",[(i,int(rowm[i])) for i in range(20,1440) if rowm[i]<735])
def comps(m):
    pts=set(zip(*map(lambda v:v.tolist(),np.nonzero(m)))); out=[]
    while pts:
        st=[pts.pop()]; c=[st[0]]
        while st:
            y,x=st.pop()
            for dy in (-1,0,1):
                for dx in (-1,0,1):
                    q=(y+dy,x+dx)
                    if q in pts: pts.remove(q); st.append(q); c.append(q)
        out.append(np.array(c))
    return out
cols={"blue":(44,99,178),"orange":(198,83,33),"gold":(223,171,44),"sky":(95,178,232),"dkred":(137,34,43),
      "purple":(112,48,128),"lime":(114,205,33),"teal":(75,181,150),"dkteal":(30,75,78),"plum":(68,14,76),"pink":(236,90,160),"olive":(75,75,10),"green":(119,163,52)}
for n,c in cols.items():
    m=(np.abs(a-np.array(c)).sum(2)<60); m[1420:]=False; m[:,:400]=False
    for q in sorted(comps(m),key=lambda q:q[:,1].mean()):
        if len(q)>150:
            y0,x0=q.min(0); y1,x1=q.max(0)
            print(n,"cx %.1f cy %.1f area %d w %d h %d"%(q[:,1].mean(),q[:,0].mean(),len(q),x1-x0+1,y1-y0+1))
