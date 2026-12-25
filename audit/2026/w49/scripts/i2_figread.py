# Vector-marker reading of the endurance panels (marker centres vs axis ticks in the PDF).
# usage: python -I i2_figread.py <paper.pdf> <out.json>
import sys, json, math, warnings
warnings.filterwarnings("ignore")
import fitz
d = fitz.open(sys.argv[1])
BLUE=(0,0,1); RED=(1,0,0); MAG=(1,0,1); ORG=(1,.5,0); DBL=(0,0,.71); GRN=(.17,.63,.17)
# page, x-ticks (pt->log10N), y-ticks (pt->V), box, series {name:(colour, size range, style)}
def cal(p0,v0,p1,v1): return lambda p: v0+(p-p0)*(v1-v0)/(p1-p0)
P = {
 'fig3a': (7,cal(231.51,0,264.53,1),cal(188.14,0,164.62,.5),(229,79,399,196),{'L':(RED,4.7),'H':(BLUE,4.7)}),
 'fig5a': (10,cal(232.47,0,268.87,2),cal(241.31,0,216.44,.5),(230,150,399,266),{'BR_L':(RED,4.2),'BR_H':(BLUE,4.2),'UR_L':(ORG,2.5),'UR_H':(MAG,2.5)}),
 'fig7a': (12,cal(226.35,0,297.83,2),cal(426.65,.5,400.87,1),(224,342,408,468),{'L':(RED,4.6),'H':(BLUE,4.6)}),
 'fig8a': (14,cal(231.89,0,266.82,2),cal(197.86,0,174.21,.5),(229,99,392,210),{'1us':(DBL,3.7),'1ms':(GRN,3.7),'10ms':(RED,3.7)}),
 'fig9a': (16,cal(225.63,0,278.39,2),cal(190.35,0,156.85,.5),(222,78,409,205),{'4V_L':(ORG,4.7),'4V_H':(MAG,4.7),'3.5V_L':(RED,2.8),'3.5V_H':(BLUE,2.8)}),
 'fig10a':(18,cal(227.09,0,268.4,2),cal(220.28,0,192.59,.5),(224,102,422,238),{'TW_L':(RED,5.0),'TW_H':(BLUE,5.0),'Bulk_L':(RED,3.0),'Bulk_H':(BLUE,3.0)}),
 'figSI3a':(29,cal(264.83,2,306.05,4),cal(278.86,.5,251.69,1),(230,205,392,315),{'BR_L':(RED,2.4),'BR_H':(BLUE,2.4),'UR_L':(ORG,4.0),'UR_H':(MAG,4.0)}),
 'figSI4': (30,cal(199.22,0,289.35,2),cal(425.5,.5,396.29,1),(196,319,428,490),{'PN_L':(RED,6.3),'PN_H':(BLUE,6.3),'NP_L':(ORG,4.0),'NP_H':(MAG,4.0)}),
 'figSI5a':(31,cal(257.3,2,293.64,4),cal(405.02,0,380.39,.5),(219,300,389,416),{'50ns_L':(RED,2.5),'50ns_H':(BLUE,2.5),'500ns_L':(ORG,4.2),'500ns_H':(MAG,4.2)}),
}
def near(a,b): return a is not None and all(abs(x-y)<.02 for x,y in zip(a,b))
out={}
for k,(pn,fx,fy,(x0,y0,x1,y1),ser) in P.items():
    dr=d[pn-1].get_drawings(); out[k]={}
    for s,(c,w) in ser.items():
        pts=[]
        for g in dr:
            r=g['rect']
            if abs(r.width-w)>.15 or abs(r.height-w)>.15: continue
            if not(near(g['fill'],c) or near(g['color'],c)): continue
            cx,cy=(r.x0+r.x1)/2,(r.y0+r.y1)/2
            if x0<cx<x1 and y0<cy<y1:
                q=(round(10**fx(cx),3),round(fy(cy),4))
                if not any(abs(math.log10(q[0]/z[0]))<1e-3 and abs(q[1]-z[1])<1e-3 for z in pts): pts.append(q)
        out[k][s]=pts
# Fig. 8a draws L and H in one colour: split by drawing order/level
for s in ('1us','1ms','10ms'):
    out['fig8a'][s+'_raw']=out['fig8a'].pop(s)
# Fig. 4: level of the dashed line against the printed current ticks (panel a: 1e-6 at 181.17, 1e-7 at 200.19)
r=[g['rect'] for g in d[7].get_drawings() if g['rect'].width>90 and 194<g['rect'].y0<194.3][0]
out['fig4_dash_A']=10**(-6-((r.y0+r.y1)/2-181.17)/(200.19-181.17))
# transfer curves: V at 2e-8 and 1e-7 A (last upward crossing) and local swing between them
IV={ # page, V ticks, (y at 1e-6, y at 1e-7), box
 '8_10ms_L':(14,(245.73,270.68),(255.43,284.47),(233,243,296,352)),
 '8_1ms_L': (14,(245.72,270.66),(364.73,393.75),(233,352.5,296,461)),
 '8_1us_L': (14,(245.82,270.76),(473.86,502.87),(233,462,296,570)),
 '8_10ms_H':(14,(310.34,335.27),(255.43,284.48),(297,243,361,352)),
 '8_1ms_H': (14,(310.25,335.18),(364.74,393.77),(297,352.5,361,461)),
 '8_1us_H': (14,(310.21,335.16),(473.86,502.87),(297,462,361,570)),
 '9_4V_L':  (16,(237.27,260.89),(259.72,311.13),(225,239,297,363)),
 '9_3.5V_L':(16,(237.19,260.85),(386.64,438.06),(225,365.5,297,490)),
 '9_4V_H':  (16,(312.76,336.40),(259.63,311.05),(300,239,372,363)),
 '9_3.5V_H':(16,(312.59,336.24),(386.27,437.69),(300,365.5,372,490)),
 '5_BR_L':  (10,(240.64,264.05),(310.53,357.23),(229,291,295,405)),
 '5_BR_H':  (10,(310.01,333.43),(310.49,357.14),(299,291,365,405)),
 '5_UR_L':  (10,(240.48,263.90),(424.40,471.10),(229,405.3,295,518.5)),
 '5_UR_H':  (10,(309.95,333.34),(424.40,471.10),(299,405.3,365,518.5)),
}
def cross(pts,lv):
    v=None
    for (a,ia),(b,ib) in zip(pts,pts[1:]):
        if ia<lv<=ib: v=a+(lv-ia)*(b-a)/(ib-ia)
    return v
out['iv']={}
for k,(pn,(v0,v1),(y6,y7),(x0,y0,x1,y1)) in IV.items():
    rows=[]
    for g in d[pn-1].get_drawings():
        c=g['color']; r=g['rect']
        if not c or max(c)-min(c)<.15 or c[1]>.6 or not .35<c[0]<.95 or len(g['items'])<200: continue
        if r.x0<x0 or r.x1>x1 or r.y0<y0 or r.y1>y1: continue
        pts=[]
        for it in g['items']:
            if it[0]=='l':
                for q in it[1:3]: pts.append(((q.x-v0)/(v1-v0), -6-(q.y-y6)/(y7-y6)))
        pts=sorted(set(pts)); a,b=cross(pts,math.log10(2e-8)),cross(pts,-7)
        top=max(i for _,i in pts)
        rows.append((round(c[0],3),None if b is None else round(b,3),None if a is None or b is None else round((b-a)/math.log10(5)*1e3),round(10**top*1e6,2)))
    out['iv'][k]=sorted(set(rows))
json.dump(out,open(sys.argv[2],'w'))
for k,v in out.items():
    if isinstance(v,dict) and k!='iv':
        for s,p in v.items(): print(k,s,len(p),p[:4],p[-3:])
print('fig4 dashed A',out['fig4_dash_A'])
for k,v in out['iv'].items(): print(k,'(colour key, V at 1e-7 A, swing 2e-8..1e-7 mV/dec, max I uA)',v)
