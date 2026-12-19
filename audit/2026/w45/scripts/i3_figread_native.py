"""Item 3, review round 1: Fig. 7 re-read on the image embedded in the publisher PDF
at its native resolution (approximate pixel positions; NOT digitized data).

Why: page 10 of the PDF carries Fig. 7 as one embedded raster (1985 x 1703 px,
about 300 dpi). Rendering the page at 700-900 dpi only interpolates that raster,
so reading the embedded image itself is the most direct reading available.

What it does (system Python with PyMuPDF, numpy, Pillow; run with -I):
  1. extract the embedded image of page 10 (xref found by page.get_images());
  2. y axis of each panel: rows of the major tick marks just left of the left
     frame line (the axis scale), and the centre row of the grey dashed line;
  3. ring markers (olive LVT, orange HVT): at the column of the ring apex the
     top-most and bottom-most marker pixels in a band; centre = midpoint;
     ring outer diameter is printed as a sanity check (35-37 px expected);
  4. drawn extrapolation lines in Fig. 7d: mean row of line pixels in a column;
  5. Fig. 7c: overlapping markers, only the vertical extent of the FST LVT
     cluster is printed (individual markers are not separable by this method).
Voltages are referenced to the major tick labelled 0 (V = (y_tick0 - y)/px_per_V).

usage: python -I i3_figread_native.py <publisher_pdf>
"""
import sys
import numpy as np
import pymupdf as fitz

sys.stdout.reconfigure(encoding="utf-8")


def get_image(pdf):
    doc = fitz.open(pdf)
    page = doc[9]
    imgs = page.get_images()
    assert len(imgs) == 1, imgs
    xref = imgs[0][0]
    pix = fitz.Pixmap(doc, xref)
    if pix.n - pix.alpha != 3:
        pix = fitz.Pixmap(fitz.csRGB, pix)
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3].astype(int)
    print(f"page 10 embedded image xref {xref}: {pix.width} x {pix.height} px; placed on "
          f"{page.get_image_rects(xref)[0]} (pt) -> {pix.width / page.get_image_rects(xref)[0].width * 72:.0f} dpi")
    return a


def masks(a):
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    return {
        "black": (R < 90) & (G < 90) & (B < 90),
        "grey": (abs(R - G) < 15) & (abs(G - B) < 15) & (R > 90) & (R < 175),
        "olive": (abs(R - G) < 40) & (R > 80) & (R < 175) & (B < 70),
        "orange": (R > 220) & (G > 130) & (G < 200) & (B < 140) & (B > 40),
    }


def groups(rows):
    out = []
    for r in rows:
        if out and r - out[-1][-1] <= 1:
            out[-1].append(r)
        else:
            out.append([r])
    return [(g[0] + g[-1]) / 2 for g in out]


def axis(m, x0, x1, y0, y1, label):
    blk = m["black"][y0:y1, x0:x1]
    cs = blk.sum(0)[:150]
    fx = int(np.where(cs > 0.8 * cs.max())[0].min())
    # major ticks are about 6 px long, ending at the frame line (minor ticks ~2 px)
    rows = [y for y in range(blk.shape[0]) if blk[y, fx - 7:fx].sum() >= 5]
    ticks = [t + y0 for t in groups(rows)]
    gr = m["grey"][y0:y1, x0 + fx + 5:x1].sum(1)
    sel = np.where(gr > 0.25 * gr.max())[0] if gr.max() > 0 else []
    # dashed line = the grey group that is not a frame edge (frame rows are long black lines)
    dash = None
    gg = []
    for r in sel:
        if gg and r - gg[-1][-1] <= 1:
            gg[-1].append(r)
        else:
            gg.append([r])
    for g in gg:
        w = gr[g]
        if len(g) >= 3:
            dash = float(np.sum(np.array(g) * w) / np.sum(w)) + y0
    print(f"[{label}] left frame col {fx + x0}; major-tick/frame centre rows {ticks}; dashed-line centre row {dash}")
    return ticks, dash


def rings(m, colour, y_t0, ppv, ymin, ymax, xs, label):
    mk = m[colour]
    out = []
    for x in xs:
        best = None
        for xx in range(x - 10, x + 11):
            ys = np.where(mk[ymin:ymax, xx])[0]
            if len(ys) and (best is None or ys.min() < best[1]):
                best = (xx, ys.min())
        xx = best[0]
        ys = np.where(mk[ymin:ymax, xx])[0] + ymin
        top = ys.min()
        ys = ys[ys < top + 40]
        runs = groups_runs(ys)
        bot = runs[1][-1] if len(runs) >= 2 else runs[0][-1]
        c = 0.5 * (top + bot)
        out.append((y_t0 - c) / ppv)
        print(f"  [{label} {colour}] x~{x} apex {xx}: top {top} bottom {bot} diam {bot - top} -> {(y_t0 - c) / ppv:+.3f} V")
    return out


def groups_runs(ys):
    runs = []
    for y in ys:
        if runs and y - runs[-1][-1] <= 1:
            runs[-1].append(y)
        else:
            runs.append([y])
    return runs


def line(m, colour, y_t0, ppv, ymin, ymax, xs, label):
    for x in xs:
        ys = np.where(m[colour][ymin:ymax, x])[0] + ymin
        print(f"  [{label} {colour} line] x={x}: rows {ys.min()}-{ys.max()} -> {(y_t0 - ys.mean()) / ppv:+.3f} V")


if __name__ == "__main__":
    a = get_image(sys.argv[1])
    m = masks(a)
    # ---- Fig. 7d FST panel (image rows ~1280-1600, cols 1150-1985)
    t, d = axis(m, 1150, 1985, 1280, 1600, "7d FST")
    ppv = (t[-1] - t[0]) / 4.0        # frame top = 3 V, frame bottom = -1 V, ticks every 1 V
    y0 = t[-2]                         # tick labelled 0
    print(f"  7d FST: {ppv:.2f} px/V, tick-0 row {y0}, dashed line {(y0 - d) / ppv:+.3f} V relative to tick 0")
    xs = [1232, 1285, 1308, 1365, 1388, 1446, 1470, 1527, 1550, 1610, 1633]
    print("  marker times: 1, 5, 10, 50, 100, 500, 1e3, 5e3, 1e4, 5e4, 1e5 s (x-axis decade ticks every ~81 px from 10^0 at col 1227)")
    rings(m, "olive", y0, ppv, 1440, 1560, xs, "7d FST LVT")
    rings(m, "orange", y0, ppv, 1330, 1440, xs, "7d FST HVT")
    line(m, "olive", y0, ppv, 1495, 1530, [1660, 1900, 1917, 1940], "7d FST LVT")
    line(m, "orange", y0, ppv, 1330, 1420, [1850, 1900, 1917, 1940], "7d FST HVT")
    # ---- Fig. 7d REF panel
    t, d = axis(m, 1150, 1985, 960, 1290, "7d REF")
    ppv_r = (t[3] - t[0]) / 3.0        # detected rows are the ticks at 2, 1, 0, -1 V
    y0r = t[2]
    print(f"  7d REF: tick rows {t}; {ppv_r:.2f} px/V, tick-0 row {y0r}, dashed line {(y0r - d) / ppv_r:+.3f} V relative to tick 0")
    xs_r = [1225, 1280, 1305, 1361, 1388, 1441, 1465, 1524, 1549, 1605, 1629]
    rings(m, "olive", y0r, ppv_r, 1170, 1240, xs_r, "7d REF LVT")
    rings(m, "orange", y0r, ppv_r, 1060, 1150, xs_r, "7d REF HVT")
    line(m, "olive", y0r, ppv_r, 1180, 1250, [1917], "7d REF LVT")
    line(m, "orange", y0r, ppv_r, 1050, 1120, [1917], "7d REF HVT")
    # ---- Fig. 7b FST panel
    t, d = axis(m, 1150, 1985, 400, 740, "7b FST")
    ppv_b = (t[3] - t[1]) / 2.0        # ticks 2 V and 0 V
    y0b = t[3]
    print(f"  7b FST: {ppv_b:.2f} px/V, tick-0 row {y0b}, dashed line {(y0b - d) / ppv_b:+.3f} V relative to tick 0")
    xb = [1220, 1313, 1405, 1483, 1575, 1662, 1750, 1837, 1928]
    print("  marker cycles: 10^0 ... 10^8")
    # the olive 'LVT above 0 V' text lies above the markers for x < ~1560, so a tight band is used there
    rings(m, "olive", y0b, ppv_b, 638, 700, xb[:7], "7b FST LVT")
    rings(m, "olive", y0b, ppv_b, 600, 700, xb[7:], "7b FST LVT")
    rings(m, "orange", y0b, ppv_b, 480, 580, xb, "7b FST HVT")
    # ---- Fig. 7c (no dashed line in this panel): frame top = 2.5 V tick, frame bottom = -1.0 V tick
    blk = m["black"]
    hr = [y for y in range(990, 1600) if blk[y, 180:500].sum() > 300]
    fr = groups(hr)
    ppv_c = (fr[-1] - fr[0]) / 3.5
    y0c = fr[0] + 2.5 * ppv_c
    print(f"[7c] frame rows {fr}; {ppv_c:.1f} px/V, 0 V row {y0c:.1f} (cross-check: 0 V tick seen at rows 1414-1420 in the ASCII map)")
    ol = m["olive"] | ((abs(a[..., 0] - a[..., 1]) < 45) & (a[..., 0] > 70) & (a[..., 0] < 190) & (a[..., 2] < 110) & (a[..., 1] > 70))
    for name, xa, xb2 in (("FST pristine LVT cluster", 610, 686), ("FST after 1e7 LVT cluster", 800, 876)):
        ys = np.where(ol[1360:1450, xa:xb2].any(1))[0] + 1360
        print(f"  [7c {name}] marker pixels span rows {ys.min()}-{ys.max()} -> "
              f"{(y0c - ys.min()) / ppv_c:+.3f} to {(y0c - ys.max()) / ppv_c:+.3f} V (outer edges; marker height ~0.21 V)")
