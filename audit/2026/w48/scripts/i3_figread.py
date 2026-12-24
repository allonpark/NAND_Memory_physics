"""Item 3: vector/pixel readings of Figs. 4, 5, 6, 8, 9. usage: python -I i3_figread.py paper.pdf out.json [fig4.png]"""
import sys, json, re, warnings
warnings.filterwarnings("ignore")
import fitz, numpy as np
sys.stdout.reconfigure(encoding="utf-8")
d = fitz.open(sys.argv[1]); out = {}
BLACK=(.32,.32,.32); RED=(.94,.25,.25); BLUE=(.1,.44,.88); GREEN=(.22,.68,.42); PUR=(.69,.47,.87); OR=(.98,.4,0)
def near(c, k): return c is not None and len(c)==3 and max(abs(a-b) for a,b in zip(c,k))<.02
def num(t):
    t=t.replace("\u2212","-").replace("\u2013","-")
    return float(t) if re.fullmatch(r"-?\d+(\.\d+)?",t) else None
def words(p): return [((w[0]+w[2])/2,(w[1]+w[3])/2,w[4],w[2]) for w in p.get_text("words")]
def blacklines(p):
    L=[]
    for q in p.get_drawings():
        if q["color"] and max(q["color"])<.02:
            for it in q["items"]:
                if it[0]=="l": L.append((it[1].x,it[1].y,it[2].x,it[2].y))
    return L
def axfit(p, box, xl, yl, logy=False):
    """box = frame (x0,y0,x1,y1); xl/yl = {value: approx label centre}; snap to tick lines"""
    L=blacklines(p); x0,y0,x1,y1=box
    xs=[];ys=[]
    for v,c in xl.items():
        t=[l[0] for l in L if abs(l[0]-l[2])<.1 and .8<abs(l[1]-l[3])<6 and abs(l[0]-c)<1.5 and abs(max(l[1],l[3])-y1)<1]
        if t: xs.append((v,min(t,key=lambda a:abs(a-c))))
    for v,c in yl.items():
        t=[l[1] for l in L if abs(l[1]-l[3])<.1 and .8<abs(l[0]-l[2])<6 and abs(l[1]-c)<2.5 and abs(min(l[0],l[2])-x0)<1]
        if t: ys.append((v,min(t,key=lambda a:abs(a-c))))
    a=np.polyfit([q[1] for q in xs],[q[0] for q in xs],1); b=np.polyfit([q[1] for q in ys],[q[0] for q in ys],1)
    rx=max(abs(np.polyval(a,q[1])-q[0]) for q in xs); ry=max(abs(np.polyval(b,q[1])-q[0]) for q in ys)
    return (lambda x:float(np.polyval(a,x))),(lambda y:float(np.polyval(b,y))),(len(xs),len(ys),round(rx,4),round(ry,4))
def frame(p, cx, cy):
    """smallest frame whose left/bottom black lines enclose the point"""
    L=blacklines(p)
    v=[l for l in L if abs(l[0]-l[2])<.1 and abs(l[1]-l[3])>60 and min(l[1],l[3])<cy<max(l[1],l[3])]
    xs=sorted({round(l[0],1) for l in v}); lx=max(x for x in xs if x<cx); rx=min(x for x in xs if x>cx)
    m=[l for l in v if abs(l[0]-lx)<.2][0]
    return lx,min(m[1],m[3]),rx,max(m[1],m[3])
def labels(p, fr):
    x0,y0,x1,y1=fr; xl={};yl={}
    for x,y,t,r in words(p):
        v=num(t)
        if v is None: continue
        if y1<y<y1+14 and x0-3<=x<=x1+3: xl[v]=x
        if x0-22<x<x0 and y0-3<=y<=y1+3 and r<x0+1: yl[v]=y
    return xl,yl
def inside(r,fr): return r.x0>=fr[0]-1 and r.x1<=fr[2]+3 and r.y0>=fr[1]-3 and r.y1<=fr[3]+3

# ---- Fig. 6 (page 8) ----
p=d[7]
centres={"a":(265,150),"b":(410,150),"c":(265,290),"d":(410,290),"e":(265,430),"f":(410,430),"g":(265,560),"h":(410,560)}
out["fig6"]={}
for k,(cx,cy) in centres.items():
    fr=frame(p,cx,cy); xl,yl=labels(p,fr); fx,fy,res=axfit(p,fr,xl,yl)
    exp=[];pred=[];cur=None;curves={}
    for q in p.get_drawings():
        r=q["rect"]
        if not inside(r,fr): continue
        n=len(q["items"]); w,h=r.width,r.height
        if near(q["color"],BLACK) and n==1 and 3.5<w<5.5 and 3.5<h<5.5: exp.append((fx((r.x0+r.x1)/2),fy((r.y0+r.y1)/2)))
        if near(q["color"],OR) and n==1 and 2.5<w<4 and 2.5<h<4: pred.append((fx((r.x0+r.x1)/2),fy((r.y0+r.y1)/2)))
        if near(q["color"],BLACK) and n>60:
            P=[(it[1].x,it[1].y) for it in q["items"] if it[0]=="l"]+[(q["items"][-1][2].x,q["items"][-1][2].y)] if q["items"][-1][0]=="l" else [(it[1].x,it[1].y) for it in q["items"]]
            cur=[(fx(a),fy(b)) for a,b in P]
        for nm,c in (("manual",BLUE),("conv",RED)):
            if near(q["color"],c): curves.setdefault(nm,[]).extend((fx(pt.x),fy(pt.y)) for it in q["items"] for pt in it[1:] if hasattr(pt,"x"))
    leg=[e for e in exp if e[1]>0 and False]
    exp=[e for e in exp]  # legend marker removed below
    top=fy(fr[1]); exp=[e for e in exp if not (e[1]>.92*top)]
    out["fig6"][k]={"fit":res,"exp":[(round(a,3),round(b,3)) for a,b in exp],"pred":[(round(a,2),round(b,2)) for a,b in pred],"curve":[(round(a,3),round(b,3)) for a,b in cur]}
    for nm in curves: out["fig6"][k][nm]=[(round(a,2),round(b,2)) for a,b in curves[nm]][:4000]
    print("6"+k,res,"\n  exp",out["fig6"][k]["exp"],"\n  pred",out["fig6"][k]["pred"])

# ---- Fig. 8 (page 9) ----
p=d[8]; out["fig8"]={}
for k,(cx,cy) in {"kappa":(250,430),"beta":(410,430),"invDc":(250,600),"lambda":(410,600)}.items():
    fr=frame(p,cx,cy); xl,yl=labels(p,fr)
    if k=="invDc": yl={np.log10(v):y for v,y in yl.items()}
    dec={}
    for x,y,t,r in words(p):   # 10^n labels are merged as '10−4' or '100','101'
        m=re.fullmatch(r"10([\u2212-]?\d)",t)
        if m and fr[3]<y<fr[3]+14 and fr[0]-3<x<fr[2]+3: dec[float(m[1].replace("\u2212","-"))]=x-1.3
    fx,fy,res=axfit(p,fr,dec,yl)
    f=(lambda y:10**fy(y)) if k=="invDc" else fy
    pts={"partial":[],"full":[]}; bars={"partial":[],"full":[]}
    for q in p.get_drawings():
        r=q["rect"]
        if not (r.x0>=fr[0]-1 and r.x1<=fr[2]+1 and r.y0>=fr[1]-1 and r.y1<=fr[3]+40): continue
        n=len(q["items"])
        nm="partial" if near(q["color"],RED) else "full" if near(q["color"],BLACK) else None
        if nm and n==4 and r.width>3: pts[nm].append((10**fx((r.x0+r.x1)/2),f((r.y0+r.y1)/2)))
        if nm and n==1 and r.height<.05 and 1.5<r.width<2.5: bars[nm].append((10**fx((r.x0+r.x1)/2),f(r.y0)))
    out["fig8"][k]={"fit":res,"axis_lo":f(fr[3])}
    for nm in pts:
        o=[]
        for a,b in sorted(pts[nm]):
            bb=sorted(v for u,v in bars[nm] if abs(np.log10(u/a))<.1); o.append((round(a,6),round(b,4),[round(v,4) for v in bb]))
        out["fig8"][k][nm]=o
    print("8",k,res,"axis low",round(f(fr[3]),3),"\n  partial",out["fig8"][k]["partial"],"\n  full",out["fig8"][k]["full"])

# ---- Fig. 5 (page 7) ----
p=d[6]; out["fig5"]={}
cols={"pre":BLACK,"1":RED,"2":BLUE,"5":GREEN,"10":PUR}
for k,(cx,cy) in {"a":(230,170),"c":(430,170),"b":(230,335),"d":(430,335)}.items():
    fr=frame(p,cx,cy); xl,yl0=labels(p,fr); yl={}
    for x,y,t,r in words(p):
        m=re.fullmatch(r"10[\u2212-](\d)",t)
        if m and fr[0]-22<x<fr[0] and fr[1]-3<y<fr[3]+3: yl[-float(m[1])]=y+1
    fx,fy,res=axfit(p,fr,xl,yl)
    o={"fit":res}
    for nm,c in cols.items():
        e=[];s=[]
        for q in p.get_drawings():
            if not near(q["color"],c) or not inside(q["rect"],fr): continue
            P=[(fx(pt.x),10**fy(pt.y)) for it in q["items"] for pt in it[1:] if hasattr(pt,"x")]
            if len(q["items"])>150: e+=P
            elif not (len(q["items"])==1 and q["rect"].height<.01 and q["rect"].x1<fr[0]+30): s+=P
        for tag,P in (("exp",e),("sim",s)):
            if P:
                m=max(P,key=lambda a:a[1]); near_top=[a[0] for a in P if a[1]>.99*m[1]]
                R=[a for a in P if a[0]>m[0]+2]; v0=min(P,key=lambda a:abs(a[0]-0))
                o[nm+"_"+tag]={"Vpk":round(m[0],2),"Ipk":m[1],"flat":[round(min(near_top),2),round(max(near_top),2)],"I_at0":v0[1]}
    out["fig5"][k]=o; print("5"+k,res); [print("  ",a,{x:(float('%.4g'%y) if isinstance(y,float) else y) for x,y in b.items()}) for a,b in o.items() if a!="fit"]

# ---- Fig. 9 (page 11): peak markers ----
p=d[10]; fr=frame(p,300,560); yl={}; xl={}
for x,y,t,r in words(p):
    v=num(t)
    if v is not None and fr[3]<y<fr[3]+14 and fr[0]-3<x<fr[2]+3: xl[v]=x
    if x<fr[0] and abs(y-549.5)<1: yl[5.0]=y+1
    if x<fr[0] and abs(y-496.9)<1: yl[10.0]=y+1
    if x<fr[0] and t=="0" and abs(y-601.9)<1: yl[0.0]=y+1
fx,fy,res=axfit(p,fr,xl,yl); m={"exp":[],"sim":[]}
for q in p.get_drawings():
    r=q["rect"]
    if q["color"] and near(q["color"],(.78,0,0)) and q["fill"] and inside(r,fr) and 2<r.width<6 and 2<r.height<6:
        m["sim" if min(q["fill"])>.9 else "exp"].append((round(fx((r.x0+r.x1)/2),2),round(fy((r.y0+r.y1)/2),2)))
for k in m: m[k]=sorted(set(m[k]),key=lambda a:a[1])
out["fig9"]={"fit":res,**m}; print("9",res,"\n  exp (Vg, nA)",m["exp"],"\n  sim",m["sim"])
json.dump(out,open(sys.argv[2],"w"),indent=0)
