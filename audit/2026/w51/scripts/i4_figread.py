"""Item 4: read vector figures (Supplementary Figs 4,5,7,8 of the source PDF). Usage: python -I i4_figread.py PDF OUT.json"""
import sys, json, warnings
warnings.filterwarnings("ignore")
import fitz
sys.stdout.reconfigure(encoding="utf-8")
d = fitz.open(sys.argv[1]); out = {}
def col(c): return tuple(round(x,2) for x in (c or ()))
def ctr(g): r=g['rect']; return ((r.x0+r.x1)/2,(r.y0+r.y1)/2)
def frames(p,wmin,hmin,wmax=230,hmax=160):
    f=[g['rect'] for g in p.get_drawings() if g['type']=='s' and g['items'][0][0]=='re' and wmin<g['rect'].width<wmax and hmin<g['rect'].height<hmax]
    return sorted(f,key=lambda r:(round(r.y0/8),r.x0))
def pts(g):
    P=[]
    for it in g['items']:
        for q in it[1:]:
            if isinstance(q,fitz.Point):P.append((q.x,q.y))
    return P
def nodes(g):
    P=[]
    for it in g['items']:
        if not P:P.append((it[1].x,it[1].y))
        P.append((it[-1].x,it[-1].y))
    return P
# ---- SI Fig 7 (page 36)
p=d[35]; fr=frames(p,120,130); print("SI7 frames",[[round(v,1) for v in r] for r in fr])
ylim=[(-800,400),(-1250,250),(-1500,250)]+[(-3000,2500)]*3
C={(0.07,0.46,0.43):'RT',(0.14,0.43,0.67):'80',(0.7,0.29,0.14):'120'}
names=['AH','H','NH']
import math
# x ticks: 1E-5 at the left frame edge; decade spacing from tick label centres
lab=[w for w in p.get_text('words') if w[4] in('1E-5','1E-3','1E-1','1E1','1E3') and 285<w[1]<300]
c=sorted((w[0]+w[2])/2 for w in lab)[:5]; dec=(c[4]-c[0])/8; print("decade spacing pt",dec,"1E-5 label centre - frame",c[0]-fr[0].x0)
for k,r in enumerate(fr):
    lo,hi=ylim[k]
    X=lambda x:-5+(x-r.x0)/dec; Y=lambda y:hi-(y-r.y0)/r.height*(hi-lo)
    for g in p.get_drawings():
        cc=col(g['color'])
        x,y=ctr(g)
        if not(r.x0-3<x<r.x1+3 and r.y0-3<y<r.y1+3):continue
        if g['type']=='fs' and cc in C and g['rect'].width<3:
            kind='fit' if col(g['fill'])==cc else 'hold'
            out.setdefault(f"SI7_{'abcdef'[k]}_{names[k%3]}_{C[cc]}_{kind}",[]).append((X(x),Y(y)))
        if g['type']=='s' and cc in C and len(g['items'])>100:
            out[f"SI7_{'abcdef'[k]}_{names[k%3]}_{C[cc]}_line"]=[(X(a),Y(b)) for a,b in nodes(g)][::10]+[(X(a),Y(b)) for a,b in nodes(g)][-1:]
        # dashed / dotted outlines (filled polygons): read value near t=1000 s and at end
        fc=col(g['fill'])
        if k>2 and g['type']=='f' and fc in C and g['rect'].width>100:
            P=[(X(a),Y(b)) for a,b in pts(g)]
            s='P' if sum(q[1] for q in P)>0 else 'N'
            out[f"SI7_{'abcdef'[k]}_{names[k%3]}_{C[fc]}_{s}"]=sorted(P)
# ---- SI Fig 8 (page 37)
p=d[36]; fr=frames(p,130,135); print("SI8 frames",len(fr))
vt=[w for w in p.get_text('words') if w[4] in('-1.0','-0.5','0.0','0.5','1.0')]
for k,r in enumerate(fr):
    row=[w for w in vt if r.y1<w[1]<r.y1+14 and r.x0-15<(w[0]+w[2])/2<r.x1+15]
    m={w[4]:(w[0]+w[2])/2 for w in row}
    s=(m['1.0']-m['0.0']); x0=m['0.0']
    if k==0: print("1.0 and 0.0 label centres",m, "frame",r)
    X=lambda x:-1+(x-r.x0)/s; Y=lambda y:100-(y-r.y0)/r.height*110
    L=[]
    for g in p.get_drawings():
        if g['type']=='s' and len(g['items'])==19 and r.x0<g['rect'].x0<r.x1 and r.y0-2<g['rect'].y0<r.y1:
            L.append((col(g['color']),g['width'],[(X(a),Y(b)) for a,b in nodes(g)]))
    out["SI8_"+"abcdefghi"[k]]=L; print("abcdefghi"[k],len(L),"VG range",round(L[0][2][0][0],3),round(L[0][2][-1][0],3))
# ---- SI Fig 4 b,c (page 33)
p=d[32]
fr=[g['rect'] for g in p.get_drawings() if g['type']=='s' and g['items'][0][0]=='re' and g['rect'].width>120]
print("SI4 frames",[[round(v,1) for v in r] for r in fr])
fr=sorted(fr,key=lambda r:(round(r.y0/20),r.x0))
for nm,r in zip(('NH','H'),fr[:2]):
    X=lambda x:-1+(x-r.x0)/r.width*4; Y=lambda y:40-(y-r.y0)/r.height*40
    for g in p.get_drawings():
        x,y=ctr(g)
        if not(r.x0-1<x<r.x1+1 and r.y0-1<y<r.y1+1) or g['rect'].width<100: continue
        if col(g['color'])==(0.68,0.29,0.16): out[f"SI4b_{nm}_100k"]=[(X(a),Y(b)) for a,b in nodes(g)]
        if col(g['fill'])==(0.14,0.42,0.52): out[f"SI4b_{nm}_10"]=sorted((X(a),Y(b)) for a,b in pts(g))
r=fr[2]
X=lambda x:1+(x-r.x0)/r.width*4; Y=lambda y:34-(y-r.y0)/r.height*4
out['SI4c']=[];
for g in p.get_drawings():
    x,y=ctr(g)
    if r.x0-3<x<r.x1+3 and r.y0-3<y<r.y1+3:
        if g['type']=='fs' and col(g['fill'])==(1,1,1) and 2<g['rect'].width<3.6: out['SI4c'].append((X(x),Y(y)))
        if g['type']=='s' and len(g['items'])==12: out['SI4c_fit']=[(X(a),Y(b)) for a,b in nodes(g)]
out['SI4c'].sort()
# ---- SI Fig 5 b,c,d (page 34)
p=d[33]; fr=[g['rect'] for g in p.get_drawings() if g['type']=='s' and g['items'][0][0]=='re' and g['rect'].width>120]
fr=sorted(fr,key=lambda r:(round(r.y0/20),r.x0)); print("SI5 frames",[[round(v,1) for v in r] for r in fr])
for nm,r in zip(('un','pl'),fr[:2]):
    X=lambda x:2+(x-r.x0)/r.width*16; Y=lambda y:2-(y-r.y0)/r.height*2
    for g in p.get_drawings():
        x,y=ctr(g)
        if not(r.x0-3<x<r.x1+3 and r.y0-3<y<r.y1+3) or g['rect'].width<100: continue
        if g['type']=='s' and len(g['items'])>1000: out[f'SI5b_{nm}_rise']=[(X(a),Y(b)) for a,b in nodes(g)]
        if col(g['fill'])==(0.14,0.42,0.52): out[f'SI5b_{nm}_fall']=sorted((X(a),Y(b)) for a,b in pts(g))
r=fr[2]; X=lambda x:-0.4+(x-r.x0)/r.width*0.8; Y=lambda y:2-(y-r.y0)/r.height*2
for g in p.get_drawings():
    x,y=ctr(g)
    if r.x0-3<x<r.x1+3 and r.y0-3<y<r.y1+3 and g['rect'].width>100:
        if g['type']=='s' and len(g['items'])==23: out['SI5c_pl']=[(X(a),Y(b)) for a,b in nodes(g)]
        if g['type']=='f' and col(g['fill'])==(0.68,0.29,0.16): out['SI5c_un']=sorted((X(a),Y(b)) for a,b in pts(g))
r=fr[3]; X=lambda x:-0.4+(x-r.x0)/r.width*0.4; Y=lambda y:15-(y-r.y0)/r.height*15
out['SI5d_un']=[];out['SI5d_pl']=[]
for g in p.get_drawings():
    x,y=ctr(g)
    if r.x0-3<x<r.x1+3 and r.y0-3<y<r.y1+3 and g['type']=='fs' and g['rect'].width<4:
        (out['SI5d_un'] if col(g['fill'])==(1,1,1) else out['SI5d_pl']).append((X(x),Y(y)))
for k in ('SI5d_un','SI5d_pl'):out[k].sort()
json.dump(out,open(sys.argv[2],'w'))
for k in sorted(out):
    if k.startswith('SI7') and ('fit' in k or 'hold' in k) and k[4] in 'abc':
        print(k,len(out[k]),[(round(10**a,5 if a<0 else 0),round(b,1)) for a,b in sorted(out[k])])
for k in ('SI4c','SI4c_fit','SI5d_un','SI5d_pl','SI5c_pl'): print(k,len(out[k]),[(round(a,3),round(b,2)) for a,b in out[k]])
print(sorted(out)[-30:])
