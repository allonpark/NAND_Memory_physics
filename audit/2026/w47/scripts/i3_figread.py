# Figure readings for item 3 from the raster images embedded in the source PDF (arXiv v1).
# usage: python -I i3_figread.py <paper.pdf>. Axis ticks calibrated in pixels. Readings are approximate, not raw data.
import sys, numpy as np, pymupdf
d=pymupdf.open(sys.argv[1])
def img(n,k):
    x=d[n-1].get_images(full=True)[k]; px=pymupdf.Pixmap(d,x[0])
    if px.colorspace.n!=3: px=pymupdf.Pixmap(pymupdf.csRGB,px)
    a=np.frombuffer(px.samples,np.uint8).reshape(px.height,px.width,px.n)[:,:,:3].astype(float)
    if x[1]:
        m=pymupdf.Pixmap(d,x[1]); A=np.frombuffer(m.samples,np.uint8).reshape(m.height,m.width,m.n)[:,:,:1]/255; a=a*A+255*(1-A)
    return a
def near(a,c,t): return (np.abs(a-np.array(c)).sum(2)<t)
def lin(p0,v0,p1,v1): return lambda p: v0+(p-p0)*(v1-v0)/(p1-p0)

print('== Fig 2g: P,U,N,D transients (mA), time us')
a=img(9,4); X=lin(124,0,403,.08); Y=lin(63.5,5,265,-5)
sat=a.max(2)-a.min(2); pur=(a[:,:,2]>a[:,:,1]+18)&(sat>18); grn=(a[:,:,1]>a[:,:,0]+18)&(sat>18)

T=[];P=[];U=[];N=[];D=[]
for i in range(17):
    c=124+i*(403-124)/16
    rows=[]
    for m,(hi,lo) in ((pur,(P,U)),(grn,(D,N))):
        ys=[]
        for cc in (int(round(c))-2,int(round(c))+2):
            y=np.where(m[45:284,cc])[0]+45
            if len(y): ys.append((y.min()+1.,y.max()-1.))
        hi.append(Y(np.mean([v[0] for v in ys]))); lo.append(Y(np.mean([v[1] for v in ys])))
    T.append(i*5.)
for l,v in (('P',P),('U',U),('D',D),('N',N)): print(' ',l,[round(float(q),2) for q in v])
T=np.array(T);P,U,N,D=map(np.array,(P,U,N,D))
tr=np.trapezoid
print('  charge pC: P %.0f U %.0f P-U %.0f | N %.0f D %.0f N-D %.0f ; (P-U)/P %.2f (N-D)/N %.2f'%(tr(P,T),tr(U,T),tr(P-U,T),tr(N,T),tr(D,T),tr(N-D,T),tr(P-U,T)/tr(P,T),tr(N-D,T)/tr(N,T)))

print('== Fig 2h/2i: I (mA) and V (V) vs ns; energy')
for k,lab,Yi,Yv,sgn in ((5,'2h',lin(73.5,6,194.5,2),None,1),(6,'2i',lin(70,0,231,-6),None,-1)):
    a=img(9,k); X=lin(117,0,346.5,90)
    r=[y for y in range(44,284) if (a[y,405:409].mean(1)<140).all()]
    g=[];s=[]
    for v in r:
        if s and v>s[-1]+1: g.append(np.mean(s)); s=[]
        s.append(v)
    g.append(np.mean(s)); g=[float(v) for v in g[1:]]; print(' ',lab,'right ticks px',g)
    Yv=lin(g[0],8 if sgn>0 else 0,g[-1],0 if sgn>0 else -8)
    sat=a.max(2)-a.min(2); col=sat>25; blk=(a.max(2)<150)&(sat<25); ar=[y for y in range(45,283) if (a[y,300:400].max(1)<45).sum()>20]
    for y in ar: blk[y-4:y+5]=False   # remove dotted arrow
    print('  arrow rows removed',ar)
    I=[];V=[];t=[]; yp=g[0] if sgn<0 else g[-1]; gap=0
    for c in range(121,408):
        y=np.where(col[45:283,c])[0]+45; z=np.where(blk[48:281,c])[0]+48; z=z[abs(z-yp)<7+1.6*gap]; gap=0 if len(z) else gap+1   # follow the dashed line
        if len(y):
            t.append(X(c)); I.append(Yi(y.mean())); V.append(Yv(z.mean()) if len(z) else np.nan)
            if len(z): yp=z.mean()
    t,I,V=map(np.array,(t,I,V)); ok=~np.isnan(V); V=np.interp(t,t[ok],V[ok])
    pk=np.argmax(abs(V)); half=abs(V)>abs(V[pk])/2; on=t[half]
    print('  V peak %.2f V, I peak %.2f mA; |V|>half from %.0f to %.0f ns (record ends %.0f ns)'%(V[pk],I[np.argmax(abs(I))],on.min(),on.max(),t.max()))
    ii=abs(I)>abs(I).max()/2; print('  |I| above half: %.0f-%.0f ns'%(t[ii].min(),t[ii].max()))
    E=tr(V*I,t); print('  integral V*I = %.0f pJ over record ; charge %.0f pC ; area for 16 pJ/um2 = %.0f um2'%(E,tr(I,t),E/16))

print('== Fig 2f: charge difference (uC/cm2) first/last')
a=img(9,7); Y=lin(84,200,245,-200); X=lin(117,0,312.5,4)
for lab,c in (('high V',(123,31,128)),('mid V',(158,134,202)),('low V',(168,192,222))):
    m=near(a,c,45); m[:43]=0; m[:, :117]=0; m[:,411:]=0

    for s,b in (('+',slice(43,164)),('-',slice(165,285))):
        q=np.zeros_like(m); q[b]=m[b]; cs=np.where(q.any(0))[0]
        f=lambda c:Y(np.where(q[:,c])[0].mean())
        c3=int(round(117+(312.5-117)*3/4)); m3=f(c3) if q[:,c3].any() else float('nan')
        print('  %s %s: first %.0f, at 1e3 %.0f, last %.0f at %.1e cycles'%(lab,s,f(cs[:4]) if 0 else np.mean([f(i) for i in cs[1:4]]),m3,np.mean([f(i) for i in cs[-4:-1]]),10**X(cs[-2])))

print('== Fig 3l: ON/OFF from colour bar; V rows 0.5 V')
a=img(12,11); bar=a[36:212,322]; bv=lin(62.7,3,205.5,0)   # colour-bar ticks 3 and 0 (px)
rowV=lambda v:41+(19-v)*(140-41)/4
for f,c in (('1 kHz',100),('10 kHz',215),('50 kHz',275),('100 kHz',302)):
    o=[]
    for v in np.arange(19,12.4,-.5):
        p=a[int(round(rowV(v)))+3,c-3:c+4].mean(0)
        if p.min()>240: continue
        o.append((float(v),round(float(10**bv(36+np.argmin(np.abs(bar-p).sum(1)))),1)))
    print(' ',f,o)

print('== Fig 3i/3j medians at 5 V (box median lines)')
for k,lab,y3,y0 in ((1,'3i rectification',72,210),(0,'3j ON/OFF',59,188)):
    a=img(12,k); Y=lin(y3,3,y0,0)
    for s,c0 in (('28% Sc',(130,163,223)),('32% Sc',(240,170,110))):
        m=near(a,c0,60); m[:60]&=True
        L=m[:, :].copy(); L[:34]=0; L[213:]=0
        cs=np.where(L.sum(0)>4)[0]; grp=np.split(cs,np.where(np.diff(cs)>6)[0]+1)
        for g in grp:
            if len(g)<12: continue
            c=slice(int(g.mean())-5,int(g.mean())+6); ys=np.where(L[:,c].any(1))[0]; t,b=ys.min(),ys.max()
            dark=a[t+2:b-1,c].sum(2).mean(1); med=t+2+int(np.argmin(dark)) if len(dark) else (t+b)/2
            print('  %s %s x=%d: Q3 %.3g median %.3g Q1 %.3g'%(lab,s,g.mean(),10**Y(t-1),10**Y(med),10**Y(b+1)))

print('== Fig 4b rectification, low tail (marker centres)')
a=img(16,0); Y=lin(40+126.5,2,40+343.5,0)
def blobs(m,mn=8):
    lab=np.zeros(m.shape,int); n=0; out=[]
    for y,x in zip(*np.where(m)):
        if lab[y,x]: continue
        n+=1; st=[(y,x)]; lab[y,x]=n; pts=[]
        while st:
            q=st.pop(); pts.append(q)
            for dy in (-1,0,1):
                for dx in (-1,0,1):
                    v=(q[0]+dy,q[1]+dx)
                    if 0<=v[0]<m.shape[0] and 0<=v[1]<m.shape[1] and m[v] and not lab[v]: lab[v]=n; st.append(v)
        if len(pts)>=mn: out.append((np.mean([p[0] for p in pts]),np.mean([p[1] for p in pts]),len(pts)))
    return out
red=(a[:,:,0]-a[:,:,1]>70); red[:,:1030]=0; red[:270]=0; red[412:]=0
low=sorted(10**Y(b[0]) for b in blobs(red) if b[2]<120); print('  RR markers below about 7:',[round(float(v),2) for v in low if v<7])
bk=[y for y in range(385,405) if a[y,1062:1080].max()<120]; print('  lower whisker RR %.2f'%10**Y(np.mean(bk)))

print('== Fig 4c histograms (5 V)')
a=img(16,0); y0,y80=530+367.5,530+79.5; ten=lin(100+117.5,-12,100+444.5,-9)
bar=(a.max(2)-a.min(2)>25)|((a.max(2)<200))
edges=np.array([133,149,166,199-16.5,199,215.5,232,247.8,264.3,281,297.5,314,331,348,365,382,399,416])+100
edge=np.arange(-8,14)*16.65+100+199.3
H=[]
for e in edge:
    c=int(round(e+8)); col=a[560:896,c]; t=np.where((col.max(1)-col.min(1)>25)|(col.max(1)<170))[0]
    H.append((round(float(ten(e)),2),round(float((y0-(560+t.min()))/(y0-y80)*80),1) if len(t) else 0))
print('  (log10 left edge, count):',H)

print('== Fig 4d extremes at 5 V')
Y=lin(530+39.5,-9,530+308.5,-12)
for lab,m in (('ON',(a[:,:,2]>a[:,:,0]+60)),('OFF',(a[:,:,0]>a[:,:,2]+60))):
    m=m.copy(); m[:552]=0; m[895:]=0; m[:,:770]=0; m[:,1186:]=0
    b=sorted(Y(v[0]) for v in blobs(m,8) if v[2]<110); print('  %s isolated markers %d ; lowest %s ; highest %s'%(lab,len(b),['%.2e'%10**v for v in b[:4]],['%.2e'%10**v for v in b[-4:]]))

print('== Fig 5a eight levels (A) at the marker times')
a=img(18,0); X=lin(149.5,0,493.5,1000); Y=lin(105,-8,352.5,-10)
C=[('blue',(31,119,180)),('orange',(255,127,14)),('green',(44,160,44)),('red',(214,39,40)),('purple',(148,103,189)),('brown',(140,86,75)),('pink',(227,119,194)),('grey',(127,127,127))]
S={}
for lab,c in C:
    m=near(a,c,60); m[:82]=0; m[377:]=0; m[:,:152]=0; m[:,509:]=0; S[lab]=[]
    for i in range(25):
        x=164+i*(493.5-164)/24; y=np.where(m[:,int(round(x))-1:int(round(x))+2].any(1))[0]
        S[lab].append(10**Y(np.median(y)) if len(y) else np.nan)
    v=np.array(S[lab]); print('  %-6s first %.2e last %.2e min %.2e max %.2e geo-mean %.2e last/first %.2f'%(lab,v[0],v[-1],np.nanmin(v),np.nanmax(v),np.exp(np.nanmean(np.log(v))),v[-1]/v[0]))
o=[l for l,_ in C]; print('  ratio of neighbouring geo-means:',[round(float(np.exp(np.nanmean(np.log(S[o[i+1]]))-np.nanmean(np.log(S[o[i]])))),2) for i in range(7)])
print('  min(upper over time)/max(lower over time):',[round(float(np.nanmin(S[o[i+1]])/np.nanmax(S[o[i]])),2) for i in range(7)])
print('  smallest same-time ratio:',[round(float(np.nanmin(np.array(S[o[i+1]])/np.array(S[o[i]]))),2) for i in range(7)])

print('== Fig 5b two extreme states')
X=lin(650+52.5,0,650+357.5,8); Y=lin(60+44.5,-9,60+293.5,-12)
bl=(a[:,:,2]>200)&(a[:,:,0]<80)&(a[:,:,1]<80); og=(a[:,:,0]>230)&(abs(a[:,:,1]-165)<30)&(a[:,:,2]<60); gr=near(a,(0,176,80),60)
for lab,m in (('LRS',bl),('HRS',og),('star',gr)):
    m=m.copy(); m[:84]=0; m[377:]=0; m[:,:704]=0; m[:,1062:]=0
    print('  ',lab,[('%.1e s'%10**X(b[1]),'%.2e A'%10**Y(b[0]),b[2]) for b in sorted(blobs(m,12),key=lambda q:q[1])])
bk=(a.max(2)<110)
for lab,y1,y2 in (('LRS line',120,200),('HRS line',335,356)):
    e=[]
    for c in (range(895,1040)):
        z=np.where(bk[y1:y2,c])[0]
        if len(z): e.append((c,y1+z.max() if lab[0]=='L' else y1+z.mean()))
    print('  ',lab,'start %.1e s %.2e A ; end %.1e s %.2e A'%(10**X(e[0][0]),10**Y(e[0][1]),10**X(e[-1][0]),10**Y(e[-1][1])))

print('== Supporting Fig. 1: LRS/HRS median marker current')
a=img(33,0); X=lin(253,0,852.5,9); Y=lin(169,-8,467,-12)
bl=(a[:,:,2]>a[:,:,0]+40); rd=(a[:,:,0]>a[:,:,2]+40)
for v in (2,2.5,3,4.5,5,6,7):
    c=int(round(253+v*(852.5-253)/9)); r=[]
    for m in (bl,rd):
        z=np.where(m[97:612,c-1:c+2].any(1))[0]+97; r.append((10**Y(z.max()-5),10**Y((z.min()+z.max())/2),10**Y(z.min()+5)))
    print('  %.1f V: LRS mid %.1e (%.1e-%.1e) HRS mid %.1e (%.1e-%.1e) ratio of mids %.0f'%(v,r[0][1],r[0][0],r[0][2],r[1][1],r[1][0],r[1][2],r[0][1]/r[1][1]))

print('== Fig 1i: EDS line profile across the via (mean of channel over the layer band, background removed)')
a=img(6,0)[560:]
for lab,x0,x1,ch in (('Hf',1045,1298,0),('Sc',784,1037,2)):
    s=a[60:225,x0:x1,ch]; r=s[:, list(range(0,45))+list(range(-45,0))].mean(1) if lab!='Ti' else s.mean(1)
    k=50+int(np.argmax(r[50:100])); band=s[k-3:k+4].mean(0); bg=s[k+30:k+60].mean(0); q=(band-bg.mean())
    f=q[:40].mean()/2+q[-40:].mean()/2
    wide=s[k-14:k+15].sum(0)-29*bg.mean(); fw=wide[:40].mean()/2+wide[-40:].mean()/2
    print('  %s summed over 29 rows:'%lab,[round(float(v.mean()/fw),2) for v in np.array_split(wide,12)])
    print('  %s layer row %d ; in 12 bins across the map, relative to flanks:'%(lab,k+620),[round(float(v.mean()/f),2) for v in np.array_split(q,12)])

print('== Fig 1f/1g: line pitch of the 128 x 128 array (pixel counts read by eye on the embedded image)')
for bar in (29,31): print('  array edge 159 px, 200 um bar %d px -> %.0f um, /128 = %.1f um'%(bar,159/bar*200,159/bar*200/128))
print('  Fig 1g row spacing 17.8 px, 10 um bar 22.5 px -> %.1f um'%(17.8/22.5*10))

print('== Supporting Fig. 1: end points of the drawn HRS (red) fit line')
a=img(33,0); X=lin(253,0,852.5,9); Y=lin(169,-8,467,-12)
rd=(abs(a[:,:,0]-190)<25)&(abs(a[:,:,1]-50)<30)&(abs(a[:,:,2]-50)<30)
for c in (270,275,545,551):
    z=np.where(rd[97:612,c])[0]+97; print('  %.2f V: rows %s -> %.2e A'%(X(c),(int(z.min()),int(z.max())) if len(z) else None,10**Y(np.median(z)) if len(z) else 0))

print('== Fig 5b: LRS current in the last data columns')
a=img(18,0); X=lin(650+52.5,0,650+357.5,8); Y=lin(60+44.5,-9,60+293.5,-12)
bl=(a[:,:,2]>200)&(a[:,:,0]<80)&(a[:,:,1]<80); cs=np.where(bl[84:300].any(0))[0]; c=cs.max()-4; z=np.where(bl[84:300,c])[0]+84
print('  %.1e s: %.2e A'%(10**X(c),10**Y(z.mean())))

print('== Fig 2c: slow PUND charge difference (uC/cm2) against voltage')
a=img(9,2); m=(a[:,:,0]>220)&(a[:,:,2]<120)
def tk(v):
    g=[];s=[]
    for q in v:
        if s and q>s[-1]+1: g.append(float(np.mean(s))); s=[]
        s.append(q)
    return g+[float(np.mean(s))]
ys=tk([y for y in range(40,290) if a[y,118:122].mean(1).max()<130]); xs=tk([x for x in range(114,414) if a[281:284,x].mean(1).max()<130]); print('  ticks px y',ys,'x',xs)
Y=lin(ys[0],800,ys[-1],-800); X=lin(xs[0],5,xs[-1],10)
for v in (5.7,5.9,7,8,9):
    c=int(round(xs[0]+(v-5)/5*(xs[-1]-xs[0]))); z=np.where(m[45:284,c])[0]+45; mid=Y(0)*0+(ys[0]+ys[-1])/2
    u=z[z<mid]; l=z[z>mid]; print('  %.1f V: P-U %.0f, N-D %.0f (marker centre, +-15)'%(v,Y(u.mean()) if len(u) else np.nan,Y(l.mean()) if len(l) else np.nan))
