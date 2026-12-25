"""Vector-coordinate reading of Figs. 1(c), 3(a), 3(b), 4(c), 5(a). usage: python -I i1_figread.py <pdf> <out.json>
Figures are vector graphics: marker centres and polyline vertices are read from the PDF drawing operators."""
import sys, json, warnings
warnings.filterwarnings('ignore')
import pymupdf
d = pymupdf.open(sys.argv[1]); out = {}
def D(pg, box):
    r = []
    for g in d[pg-1].get_drawings():
        q = g['rect']
        if q.x0 >= box[0] and q.x1 <= box[2] and q.y0 >= box[1] and q.y1 <= box[3]: r.append(g)
    return r
col = lambda g: tuple(round(v, 2) for v in g['color']) if g.get('color') else None
kinds = lambda g: ''.join(i[0] for i in g['items'])
def verts(g):
    v = []
    for it in g['items']:
        if it[0] == 'l':
            if not v: v.append((it[1].x, it[1].y))
            v.append((it[2].x, it[2].y))
    return v
def lin(p1, v1, p2, v2): return lambda p: v1+(p-p1)*(v2-v1)/(p2-p1)
# Fig 1(c)
T = {(0.12,0.25,0.75):300,(0.11,0.62,0.62):350,(0.17,0.63,0.17):390,(1.0,0.5,0.05):430,(0.84,0.15,0.16):473}
fe = lin(290.71, 6.6, 333.25, 5.8); fp = lin(356.25, -0.6, 366.89, -0.8)
for st, box, f in (('ERS',(94,277,296,339),fe),('PGM',(94,350.5,296,373),fp)):
    out['1c_'+st] = {}
    for g in D(2, box):
        if kinds(g) == 'c'*8 and col(g) in T:
            q = g['rect']; x = (q.x0+q.x1)/2; y = (q.y0+q.y1)/2
            out['1c_'+st].setdefault(T[col(g)], []).append((round((x-100.51)/37.33, 2), round(f(y), 4)))
# Fig 3(a,b): TCAD circles
def prof(box, f):
    pts = sorted(((g['rect'].x0+g['rect'].x1)/2, (g['rect'].y0+g['rect'].y1)/2, i) for i, g in enumerate(D(4, box)) if kinds(g) == 'c'*8)
    seq = [((g['rect'].x0+g['rect'].x1)/2, (g['rect'].y0+g['rect'].y1)/2) for g in D(4, box) if kinds(g) == 'c'*8]
    runs, cur = [], []
    for p in seq:
        if cur and p[0] < cur[-1][0]: runs.append(cur); cur = []
        cur.append(p)
    runs.append(cur)
    return [[(round(20+(x-113.25)*10/59.745, 3), round(f(y), 4)) for x, y in r] for r in runs if len(r) > 15]
out['3a'] = prof((95,117,299,201), lin(196.94, 0, 122.98, 4))
out['3b'] = prof((95,206,299,286), lin(276.52, 3.0, 218.28, 4.0))
# Fig 4(c)
f4 = lin(418.60, 0, 389.37, 10); out['4c'] = {}
for t, x0, x1 in (('1e4',365,454),('1e5',469,558)):
    for g in D(5, (x0,386,x1,452)):
        k = kinds(g); q = g['rect']; c = col(g)
        if c not in ((1.0,0,0),(0,0,1.0)): continue
        st = 'ERS' if c[0] == 1 else 'PGM'; x = (q.x0+q.x1)/2
        TT = round(300+(x-(369.83 if t == '1e4' else 473.75))*100/45.63)
        if len(k) == 10:   # five-point star: centre = top + R, height = R(1+cos36)
            y = q.y0+(q.y1-q.y0)/1.80902; tag = 'blind'
        else: y = (q.y0+q.y1)/2; tag = 'val'
        out['4c'].setdefault(f'{st}_{tag}', []).append((t, TT, round(f4(y), 2)))
# Fig 5(a): TCAD markers (black) and model polylines (3 seeds)
fe5 = lin(116.41, 6.6, 170.28, 5.8); fp5 = lin(182.88, -0.6, 196.35, -0.8); out['5a'] = {}
for t, x0, x1, xr in (('1e4',365,455,370.20),('1e5',470,560,474.93)):
    for st, y0, y1, f in (('ERS',99,174,fe5),('PGM',178.5,204,fp5)):
        rec = out['5a'].setdefault(f'{st}_{t}', {'tcad': {}, 'model': {}})
        for g in D(6, (x0,y0,x1,y1)):
            q = g['rect']; k = kinds(g); c = col(g)
            TT = lambda x: round(300+(x-xr)*100/45.98)
            if c == (0.13,0.13,0.13) and k in ('c'*8, 'rere') or (c == (0.13,0.13,0.13) and 3.9 < q.width < 4.1 and 3.9 < q.height < 4.1):
                rec['tcad'][TT((q.x0+q.x1)/2)] = round(f((q.y0+q.y1)/2), 4)
            elif c in ((1.0,0,0),(0,0,1.0)) and q.width > 60:
                for x, y in verts(g): rec['model'].setdefault(TT(x), []).append(round(f(y), 4))
            elif c in ((1.0,0,0),(0,0,1.0)) and len(k) == 10:
                rec['model'].setdefault(TT((q.x0+q.x1)/2), []).append(round(f(q.y0+(q.y1-q.y0)/1.80902), 4))
json.dump(out, open(sys.argv[2], 'w'), indent=0)
for k, v in out.items():
    print('##', k)
    if isinstance(v, dict):
        for a, b in v.items(): print('  ', a, b)
    else:
        for r in v: print('  ', len(r), r)
