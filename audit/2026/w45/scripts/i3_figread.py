"""Approximate pixel reading of rendered figure crops for item 3.

NOT digitized data and not a substitute for the authors' numbers. Purpose: check
statements of the text against what the published figures plot (sign of the
low-Vt state vs the plotted 0 V line in Fig. 7b/7d; positions of the
constant-current crossings in Fig. 6c). Inputs are PNG renders of the publisher
PDF made with PyMuPDF (untrusted data; only pixel colours are read).

Sub-commands
  col  <png> <olive|orange> <y0> <px_per_V> <ymin> <ymax> x1,x2,...
       Ring markers: at each given column (marker centre chosen by eye on the
       700 dpi render) take marker-coloured pixels inside the row band; the
       midpoint of the top-most and bottom-most pixel is the ring centre.
       Printed for x-5, x, x+5 px (sensitivity). V = (y0 - y)/px_per_V, y0 =
       centre row of the grey dashed 0 V line, px_per_V from tick/frame rows.
  line <png> <olive|orange> <y0> <px_per_V> <ymin> <ymax> x1,x2,...
       Thin fitted line in a marker-free region: median row of coloured pixels.
  blobs <png> <blue|green|red> <x_at_V0> <px_per_V> <ymin> <ymax> <min_area>
       Filled markers: 4-connected components of the colour mask inside the
       row band; prints centroid (x as volts, y in px) and pixel area.
"""
import sys
from collections import deque
import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

COL = {
    "olive": lambda R, G, B: (abs(R - G) < 40) & (R > 80) & (R < 175) & (B < 70),
    "orange": lambda R, G, B: (R > 220) & (G > 130) & (G < 200) & (B < 140) & (B > 40),
    "blue": lambda R, G, B: (B > 180) & (R < 90) & (G < 120),
    "green": lambda R, G, B: (G > 140) & (R < 80) & (B > 80) & (B < 190),
    "red": lambda R, G, B: (R > 190) & (G < 110) & (B < 110),
}


def load(path, colour):
    a = np.asarray(Image.open(path).convert("RGB")).astype(int)
    return COL[colour](a[..., 0], a[..., 1], a[..., 2])


def name(path):
    return path.replace(chr(92), "/").split("/")[-1]


def col_or_line(mode, path, colour, y0, ppv, ymin, ymax, xs):
    mask = load(path, colour)
    print(f"[{mode}] file={name(path)} colour={colour} y0={y0} px_per_V={ppv} band=[{ymin},{ymax}]")
    for x in xs:
        out = []
        for dx in (-5, 0, 5):
            ys = np.where(mask[ymin:ymax, x + dx])[0] + ymin
            if len(ys) == 0:
                out.append("   n/a ")
                continue
            yc = 0.5 * (ys.min() + ys.max()) if mode == "col" else float(np.median(ys))
            out.append(f"{(y0 - yc) / ppv:+.3f}")
        print(f"  x={x:5d}  V(x-5, x, x+5) = {', '.join(out)}")


def blobs(path, colour, x0, ppv, ymin, ymax, min_area):
    mask = load(path, colour)
    mask[:ymin, :] = False
    mask[ymax:, :] = False
    seen = np.zeros_like(mask)
    H, W = mask.shape
    res = []
    for y in range(ymin, ymax):
        for x in np.where(mask[y] & ~seen[y])[0]:
            q = deque([(y, x)])
            seen[y, x] = True
            pts = []
            while q:
                cy, cx = q.popleft()
                pts.append((cy, cx))
                for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                    if 0 <= ny < H and 0 <= nx < W and mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        q.append((ny, nx))
            if len(pts) >= min_area:
                p = np.array(pts)
                res.append((p[:, 1].mean(), p[:, 0].mean(), len(pts)))
    print(f"[blobs] file={name(path)} colour={colour} x_at_0V={x0} px_per_V={ppv} band=[{ymin},{ymax}]")
    for cx, cy, n in sorted(res):
        print(f"  centre x={cx:7.1f}px ({(cx - x0) / ppv:+.3f} V)  y={cy:6.1f}px  area={n}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd in ("col", "line"):
        p, c = sys.argv[2], sys.argv[3]
        y0, ppv = float(sys.argv[4]), float(sys.argv[5])
        ymin, ymax = int(sys.argv[6]), int(sys.argv[7])
        xs = [int(v) for v in sys.argv[8].split(",")]
        col_or_line(cmd, p, c, y0, ppv, ymin, ymax, xs)
    elif cmd == "blobs":
        p, c = sys.argv[2], sys.argv[3]
        blobs(p, c, float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]))
    else:
        raise SystemExit(__doc__)
