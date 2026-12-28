# W52 report-level (head/synthesis) checks. Not published as page text. Run: venv_sympy python -I synth_checks.py
# Recomputes relations and numbers quoted by head/tail, and checks the joined page mechanically.
# No uncertainty propagation: the synthesis adds no measured input. Units: sympy.physics.units.
import datetime as dt, html as htmlmod, os, re, sys
from html.parser import HTMLParser
import sympy as sp
from sympy.physics import units as un
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__)); R = sp.Rational
print("sympy", sp.__version__)
fail, openitems = [], []
def ck(name, ok):
    if not ok: fail.append(name)
    return "ok" if ok else "FAILED"
def near(a, b, tol): return abs(float(a) - b) <= tol
def zero(e): return sp.simplify(sp.expand_log(sp.simplify(e), force=True)) == 0

# [1] window
D = dt.date; lo, hi, srch, wr = D(2026, 12, 21), D(2026, 12, 27), D(2026, 12, 28), D(2026, 12, 29)
on = [D(2026, 12, 22), D(2026, 12, 21), D(2026, 12, 22), D(2026, 12, 22), D(2026, 12, 24)]
kst = [(dt.datetime(2026, 12, d, h, m) + dt.timedelta(hours=9)).date() for d, h, m in ((22, 21, 6), (22, 17, 47), (24, 11, 3))]
print("[1]", lo, hi, ck("window", lo.isocalendar()[:2] == hi.isocalendar()[:2] == (2026, 52) and lo.weekday() == 0 and hi.weekday() == 6 and all(lo <= d <= hi for d in on + kst)),
      "; items 3, 4, 5 in KST:", *kst, "; search, synthesis after end (days):", (srch - hi).days, (wr - hi).days, ck("days", kst == [D(2026, 12, 23), D(2026, 12, 23), D(2026, 12, 24)] and (srch - hi).days == 1 and (wr - hi).days == 2))

# [2] log-mean radius
r, x, a, b, eps, Q, V, P, k = sp.symbols("r x a b epsilon Q V P k", positive=True)
rlm = (b - a) / sp.log(b / a); t = b - a
dV = sp.integrate(Q / (2 * sp.pi * eps * x), (x, a, b)); Cc = Q / dV
print("[2] C' = 2 pi eps r_lm/t:", ck("C", zero(Cc - 2 * sp.pi * eps * rlm / t)), "; E(r) = (V/t)(r_lm/r):", ck("E", zero(Cc * V / (2 * sp.pi * eps * r) - V / t * rlm / r)))
Qp = sp.solve(sp.Eq(sp.integrate(Q / (2 * sp.pi * eps * x) - P / eps, (x, a, b)), 0), Q)[0]
print("[2] shorted layer, uniform radial P: Q' = 2 pi P r_lm:", ck("P", zero(Qp - 2 * sp.pi * P * rlm)), "; planar limit r_lm/r_in:", sp.limit((k - 1) / sp.log(k), k, 1), ck("limit", sp.limit((k - 1) / sp.log(k), k, 1) == 1))
g = lambda q: (float((R(q) - 1) / sp.log(R(q))), float((R(q) - 1) / sp.log(R(q)) / R(q)))
print("[2] r_lm/r_in, r_lm/r_out at 4/3 and 3/2:", [tuple(round(v, 4) for v in g(q)) for q in ("4/3", "3/2")], ck("g", near(g("4/3")[0], 1.159, .0006) and near(g("4/3")[1], .869, .0006) and near(g("3/2")[0], 1.233, .0006) and near(g("3/2")[1], .822, .0006)))
lay = [("1.67", "3.9"), ("1.69", "7.5"), ("1.67", "3.9"), ("5", "7.5"), ("8", "3.9")]; r0 = R(33); inv = eot = R(0)      # borrowed by item 2; nm
for th, e in lay: inv += sp.log((r0 + R(th)) / r0) * R("3.9") / R(e); eot += R(th) * R("3.9") / R(e); r0 += R(th)
C1, C2 = 1 / inv, 1 / sp.log(R(25) / R("17.5")); rb, rf = R("7.5") / sp.log(R(25) / R("17.5")), eot / inv
cx, pl = float(C2 / C1), float(eot / R("7.5")); print("[2] item 2 borrowed: C2/C1 coaxial", round(cx, 3), "planar", round(pl, 3), "ratio", round(cx / pl, 4), "; log-mean radii back", round(float(rb), 2), "front (effective)", round(float(rf), 2), "ratio", round(float(rb / rf), 4),
      ck("i2 C", near(cx, .99, .005) and near(pl, 1.98, .006) and near(cx / pl, .50, .003) and near(cx / pl, float(rb / rf), 1e-9) and near(rb, 21.0, .05) and near(rf, 41.9, .05)))
u = un.convert_to((un.coulomb / un.meter) / (un.farad / un.meter), un.volt); print("[2] unit of Q'/eps:", u, ck("unit", u == un.volt))

# [3] unknowns in one observable
s, rL, rV, W, qc, cp, PR, sg, E0, f1, f2, iB, AB, X1, X2 = sp.symbols("s r_L r_V W q c P_R sigma E0 f1 f2 iB AB X1 X2", positive=True)
rk = lambda e, v: sp.Matrix(e).jacobian(v).rank()
Rr = s * rL + (1 - s) * rV; tt = lambda X: X**2 * iB + X * AB
res = {"item 1": (rk([Rr], [s, rL, rV]), rk([Rr, 1 - s, rV], [s, rL, rV])), "item 2": (rk([s * W], [s, W]), rk([s * W, W], [s, W])), "item 3": (rk([sp.log(qc * cp)], [qc, cp]), rk([sp.log(qc * cp), qc], [qc, cp])),
       "item 4": (rk([PR + sg * E0 / (8 * f1)], [PR, sg]), rk([PR + sg * E0 / (8 * f1), PR + sg * E0 / (8 * f2)], [PR, sg])), "item 5": (rk([tt(X1)], [iB, AB]), rk([tt(X1), tt(X2)], [iB, AB]))}
print("[3] ranks (one observation, with the second):", res, ck("ranks", res == {"item 1": (1, 3), "item 2": (1, 2), "item 3": (1, 2), "item 4": (1, 2), "item 5": (1, 2)}))
print("[3] item 5: t = X^2/B + X A/B solves dX/dt = B/(A + 2X):", ck("DG", zero(sp.diff(tt(x), x) - (AB / iB + 2 * x) * iB)), "; item 4: half the leakage charge of a triangular half cycle:", ck("8f", zero(sp.integrate(sg * E0 * 4 * f1 * x, (x, 0, 1 / (4 * f1))) - sg * E0 / (8 * f1))))

# [4], [5] limits and ratios (inputs = values printed in the items)
gf, gb, al, fl = sp.symbols("g_f g_b alpha f", positive=True); st = gf / (gf + al * gb)
print("[4] s g_tot = g_f:", ck("ident", zero(st * (gf + al * gb) - gf)), "; s at alpha g_b = g_f:", sp.simplify(st.subs(gb, gf / al)), ck("half", sp.simplify(st.subs(gb, gf / al)) == R(1, 2)), "; linear diffusion closure (1 - f) + f =", sp.simplify((1 - fl) + fl))
nl = lambda sh, v="0": (R("0.211") - (1 - R(sh)) * R(v)) / R(sh); td = -sp.log(R("0.9")); yr = R("365.25") * 86400
pct = lambda p, q: 100 * (R(p) / R(q) - 1); h = "0.0325 0.0235 0.0215 0.0175 0.0865 0.0275 0.0165 0.0085 0.315 0.275".split()
def share(d, w=1.15):      # range of the point-summed Gaussian on a square grid, all offsets
    def one(o): return d / (w * float(sp.sqrt(sp.pi))) * sum(float(sp.exp(-((j + o) * d / w) ** 2)) for j in range(-8, 9))
    v = [one(i / 20) for i in range(21)]; return min(v) ** 2, max(v) ** 2
g2 = share(2.0)
rat = {"i1 s=1": (nl(1), .211), "i1 s=1/2": (nl("1/2"), .422), "i1 s=1/4": (nl("1/4"), .844), "i1 vertical +10 %": (nl("1/2", "-0.1"), .522), "i1 decades 1 y": (sp.log(yr / 100, 10), 5.5), "i1 decades 10 y": (sp.log(10 * yr / 100, 10), 6.5),
       "i3 channel": (pct(h[0], h[1]), 38.3), "i3 1.5 nm": (pct(h[2], h[3]), 22.9), "i3 20 nm": (pct(h[4], h[5]), 214.5), "i3 top": (pct(h[6], h[7]), 94.1), "i3 diagonal": (pct(h[8], h[9]), 14.5), "i3 top ratio": (R(h[6]) / R(h[7]), 1.94), "i3 thinned": (R("0.115") / R(h[5]), 4.18), "i3 maps": (R("8.61") / R("1.60"), 5.4), "i3 valence": (R("3.28") / 2, 1.64), "i3 2 nm min": (g2[0], .85), "i3 2 nm max": (g2[1], 1.16),
       "i3 BDI top": (R("0.075") / R(h[6]), 4.5), "i4 10 % (t_d/tau)": (td, .105), "i4 tau/t_d": (1 / td, 9.5), "i5 De": (2800 * 78, 2.2e5), "i5 thinning 5 nm": (100 * (1 - R("145.2") / R("148.6")), 2.3), "i5 thinning 0.625 nm": (100 * (1 - R("141.5") / R("148.6")), 4.8)}
bad = [n for n, (v, z) in rat.items() if not near(v, z, .013 * abs(z))]
print("[4][5]", {n: float("%.4g" % float(v)) for n, (v, _) in rat.items()}, "off:", bad, ck("ratios", not bad))

# joined page
rd = lambda n: open(os.path.join(HERE, n), encoding="utf-8").read()
head, tail = rd("report_head.html"), rd("report_tail.html"); items = {n: rd(f"i{n}.html") for n in range(1, 6)}
page = "\n".join([head.rstrip(), *[v.rstrip() for v in items.values()], tail])
def plain(z):
    z = re.sub(r"<sub>(.*?)</sub>", r"_\1", z, flags=re.S); z = re.sub(r"<sup>(.*?)</sup>", r"^\1", z, flags=re.S)
    return re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", " ", z)).replace("\u00a0", " "))
# [6] looked up with all white space removed
quoted = {
 1: ["21.1%", "85 °C", "100 s", "TCAD calibrated to measured data", "Accepted Manuscript, not the Version of Record", "Accepted Manuscript online 22 December 2026", "extends|Beyond an SSDM 2026 report", "42% if half of it is, and 84% if a quarter is", "suppression needed at s = 0.5 is 52%", "both structures start from the same V_th", "equal dimensions for all cells, a uniformly filled spacer, no vertical loss", "does not depend on f", "the authors name the reduction of the lateral field as the cause", "5.5 decades remain from 100 s to one year and 6.5 to ten years", "s < 0.211", "only \"channel hole\"", "It does not say that a convex structure was fabricated", "whether the conventional structure received the same all-WL program and single erase", "what the calibration data are", "Interference does not degrade", "shifts coincide once plotted against initial V_th", "split-plot", "W49 item 1", "W51 item 1", "W50 item 5", "t/a = 1/3", "lateral transport {on, off}", "The abstract does not mention erased cells"],
 2: ["more than 100%", "over 100%", "poly-Si channel simulations", "single-gate and fixed back-gate voltage references", "validated experimentally on fabricated IGZO-channel", "the abstract gives no read time or speed", "whether the device is planar or cylindrical coaxial", "It is not in|is not in the abstract; it is our reading of the names", "V_TH is extracted at constant current", "steady state", "s · g_tot = g_f", "g_f·W for small W, without αg_b", "the back gate must also raise the value of g_f", "HTML page instead of a PDF", "print date of the issue is 2026-12-31", "7.5 nm", "inner channel radius 25 nm, channel thickness 8 nm", "The outer channel radius of 33 nm is not a printed value but the sum 25 + 8", "oxides of 1.67, 1.67 and 8 nm; nitrides of 1.69 and 5 nm", "back conduction alone does not reduce sensitivity", "no control corresponding to α", "W51 item 2", "W49 item 4", "W51 item 1", "24SP05", "Retention, endurance, disturb and noise are not mentioned"],
 3: ["9-page PDF", "pages 2–8", "38.3 %", "22.9 %", "214.5 %", "94.1 %", "14.5 %", "4.2-fold (3.9–4.4)", "13/17 nm to 6 nm", "about 1.1–1.2 nm", "1–2 nm spacing", "no convergence data|shows no convergence data", "3.28×10^23", "2.0×10^23", "5.4-fold", "It does not mean that the threshold table is wrong", "−15 % to +16 %", "w 1.15 nm", "GAA is 1.9 times harder", "fC/μm", "fF/μm²", "drops the anti-punch-through doping", "Node capacitance is not reported", "No resistance is reported", "five chosen lines", "within a few ps", "any comparison with measured upsets", "BDI raises the threshold LET more than fourfold for substrate and top strikes", "leaves the channel strike unchanged", "not cylinders", "two matching points are not a proof", "smaller sensitive volume", "position is UNKNOWN", "20 nm depth only", "W51 item 1", "W50 item 5", "2026-12-23 06:06 KST"],
 4: ["47-page PDF", "39 pages of article and references, 8 of supplementary notes", "one sample each", "1.23 Hz to 1.23 kHz", "about ±1 kV/cm", "a textbook leaky dielectric", "about ten times the longest delay", "0.105τ", "one kind of trap", "first-order kinetics", "falls by 10 % only when", "1.06 kHz", "leaves the range at 1.06 kHz", "possible|too little amplitude", "n of 0.3 or less and 0.5 or more", "not a general criterion", "σE_max/(8f)", "about +3 V", "1.35 and 2.3 times", "tilted band through the origin", "no cause|The source gives no cause", "at a radius ratio of 1.5, dividing by the inner area reads 1.23 times too high and by the outer area 0.82 times", "shorted cylindrical ferroelectric layer", "non-polar film of equal capacitance", "A charge-trap cell has no polarization reversal", "listed there as absent", "a direct measure of switched charge", "W50 item 2", "W49 item 2", "W49 item 1", "AI tool was used for proofreading", "12-23 02:47 KST"],
 5: ["38-page PDF (27 pages of article, 11 of supplement)", "101 oxide thicknesses", "wet 800–1200 °C, dry 900–1200 °C", "20 and 14 nm rms", "With nothing fitted to LOCOS", "20.4", "14.6", "113.4 nm thick, against 79.9 nm at a straight edge", "10 nm inside both edges", "5 nm grid", "no grid comparison at 0.25 h is reported", "5.5 %", "from 5 to 0.625 nm", "from 2.3 % to 4.8 %", "1000 °C, 0.25 h", "44–50 nm", "15.4 nm under the film is the value used to obtain the permeability ratio", "a factor of 2.8", "a factor of 1.6", "2.8×10^3", "2.2×10^5", "1/78 of the time", "same rate constants", "0.13 (convex) and 0.66 μm (concave), with flat thicknesses of 350–555 nm", "assumed shear modulus", "Eleven convex points", "thicker at 800 °C than at 900 °C", "kinetics independent of stress", "α = 2.27", "nitride does not oxidize", "generative AI tool was used for drafting and for code development", "Code, input archive and cited originals not opened", "No data measure the pressure itself", "W49 item 1", "W51 items 1 and 2", "2026-12-24", "four-fold thickness variation around a hole, no size effect"],
}
quoted = {n: [z.split("|")[-1] for z in v] for n, v in quoted.items()}
sqz = lambda z: re.sub(r"\s+", "", z)
pi = {n: sqz(plain(v)).lower() for n, v in items.items()}
missing = [(n, z) for n, qs in quoted.items() for z in qs if sqz(z).lower() not in pi[n]]
print("[6] quoted strings:", sum(map(len, quoted.values())), "missing:", missing); ck("quoted", not missing)
pt = plain(tail); en = set(re.findall(r"(W(?:4\d|5[01]) item \d) \(cited by item (\d)\)", pt)); ko = set(re.findall(r"(W(?:4\d|5[01]) item \d) ?\(항목 (\d)[이가] 인용\)", pt))
print("[6] archive references:", sorted(en), ck("archive", en == ko and all(sqz(c).lower() in pi[int(n)] or (c[:3], n) == ("W51", "5") and "w51items1and2" in pi[5] for c, n in en) and len(re.findall(r"W(?:4\d|5[01]) item \d", pt)) == len(re.findall(r"cited by item \d\)", pt)) + len(re.findall(r"[이가] 인용\)", pt)) and not re.search(r"W(?:4\d|5[01]) item", plain(head))))
# [6b] conditions that must stand in the same paragraph, cell or heading as the claim
rules = [("i1 21.1", r"21\.1", [r"TCAD|모사|simulat|초록|abstract", r"85 °C|of item 1|항목 1의 21|even complete|완전한 억제"]),
         ("i1 suppression", r"42 ?%|0\.42\b", [r"half|절반|1/2", r"unchanged|그대로|s = 1"]),
         ("i1 diffusion", r"[Ll]inear diffusion|선형 확산", [r"vertical|수직|closure", r"uniform|고르게|closure"]),
         ("i2 100 %", r"(?:more than|> ?|초과|넘게).{0,4}100 ?%|100 ?% ?(?:초과|넘게)|over 100%", [r"poly-Si", r"abstract|초록|simulat|모사"]),
         ("i2 scale", r"same stored charge reads|같은 저장 전하가 더|reduces the apparent|겉보기 이동이 줄", [r"constant-current|정전류", r"uniform|고른"]),
         ("i3 radius", r"1\.1–1\.2", [r"read back|되읽|figure|그림|color map|색 지도"]),
         ("i3 5.4", r"5\.4(?:-fold|배)", [r"not stated|적혀 있지"]),
         ("i3 grid", r"−15 %", [r"UNKNOWN", r"1\.15"]),
         ("i4 ten times", r"10 times the longest|지연의 약 10배", [r"one kind|한 종류", r"first-order|1차"]),
         ("i4 n", r"n ≤ 0\.3", [r"four samples|시료 네"]),
         ("i5 corner", r"113\.4", [r"5 nm|grid|격자"]),
         ("i5 De", r"2\.2×10\^5", [r"same rate|같은 속도|78"]),
         ("coax", r"0\.99\b", [r"borrowed|빌린", r"planar|평판"])]
cnt = 0
for nm, part in [("head", head), ("tail", tail)] + [(f"i{n}", v) for n, v in items.items()]:
    rows = [m for m in re.findall(r"<tr>.*?</tr>", part, flags=re.S)]
    for blk in re.findall(r"<h2.*?</h2>|<p[\s>].*?</p>", re.sub(r"<table.*?</table>", "", part, flags=re.S), flags=re.S) + rows:
        z = re.sub(r"\s+([,.;_)])", r"\1", plain(blk))
        for lab, cl, need in rules:
            if re.search(cl, z):
                miss = [c for c in need if not re.search(c, z)]; cnt += 1
                if miss:
                    print("[6b]", nm, lab, "MISSING", miss, "|", z[:110])
                    if nm in ("head", "tail"): fail.append("condition " + nm + " " + lab)
                    elif blk.startswith("<h2"): openitems.append(f"{nm} title: {lab} without {miss}")
print("[6b] claim occurrences examined:", cnt)

# [7] pairing and numbers of every Korean-English pair
for nm, part in [("page", page), ("head", head), ("tail", tail)]:
    tg = re.findall(r'<p(?: class="[^"]*")? lang="(ko|en)"', part); npp = len(re.findall(r"<p[\s>]", part))
    print("[7]", nm, len(tg) // 2, "pairs; p without lang:", npp - len(tg), ck("pairs " + nm, tg == ["ko", "en"] * (len(tg) // 2) and (nm == "page" or npp == len(tg))))
num = lambda z: re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d{3})", "", plain(z)))
WORD = {"0": "zero|no", "1": "one|first|single|once|unit", "2": "two|second|twice|double", "3": "three|third", "4": "four|fourth", "5": "five|fifth", "6": "six", "7": "seven", "8": "eight", "9": "nine", "10": "ten|tenth|tenfold"}
npair = 0; unres = {"head": [], "tail": [], "items": []}
for nm, part in [("head", head), ("tail", tail), ("items", "".join(items.values()))]:
    for ko_, en_ in re.findall(r'<p(?: class="[^"]*")? lang="ko">(.*?)</p>\s*<p(?: class="[^"]*")? lang="en">(.*?)</p>', part, flags=re.S):
        npair += 1; p_, q_ = num(ko_), num(en_)
        lack = {n: p_.count(n) - q_.count(n) for n in set(p_) if p_.count(n) > q_.count(n)}; extra = {n: q_.count(n) - p_.count(n) for n in set(q_) if q_.count(n) > p_.count(n)}
        left = {n: c for n, c in lack.items() if n not in WORD or len(re.findall(r"\b(?:" + WORD[n] + r")\b", plain(en_), flags=re.I)) < c}
        if left or extra: unres[nm].append((plain(ko_)[:50], "ko only", left, "en only", extra))
print("[7] numbers:", npair, "pairs compared; unexplained: head", len(unres["head"]), "tail", len(unres["tail"]), "items", len(unres["items"]))
for z in unres["head"] + unres["tail"]: print("[7]   ", z)
# [8] nesting, ids, contents, cells, supplementary tables
class Ps(HTMLParser):
    def __init__(z): super().__init__(); z.st, z.err = [], []
    def handle_starttag(z, tag, at):
        if tag not in ("meta", "link", "br", "hr", "img"): z.st.append(tag)
    def handle_endtag(z, tag):
        if z.st and z.st[-1] == tag: z.st.pop()
        else: z.err.append((tag, z.st[-2:], z.getpos()))
p = Ps(); p.feed(page); ids = re.findall(r'\bid="([^"]+)"', page); toc = re.findall(r'<a href="#([^"]+)"', head.split("</aside>")[0]); dup = sorted({i for i in ids if ids.count(i) > 1})
print("[8] nesting", p.err[:5], p.st, "; duplicate ids", dup, "; contents", len(toc), ck("structure", not p.err and not p.st and not dup and [i for i in ids if i in toc] == toc and len(toc) == 14))
badt = [(n, cc) for n, tb in enumerate(re.findall(r"<table.*?</table>", page, flags=re.S)) if len(cc := {len(re.findall(r"<t[dh][\s>]", z)) for z in re.findall(r"<tr>(.*?)</tr>", tb, flags=re.S)}) != 1]
print("[8] tables with uneven rows:", badt); ck("cells", not [1 for n, _ in badt if n == 0]) ; openitems += [f"table {b}" for b in badt]
print("[8] bare '<' in head+tail:", ck("bare lt", not re.search(r"<(?![/!a-zA-Z])", head + tail)), "; macro remains:", ck("macro", not re.search(r"\{\{|\|\||[_^]\{", head + tail)))
hs = re.findall(r"<h[23][^>]*>\s*(?:<[^>]+>)*Supplementary Table (\d+)", page); refs = {n: sorted(set(re.findall(r"(?:Supplementary Table|보충 표) (\d)", plain(v)))) for n, v in items.items()}
print("[8] supplementary headings", hs, "; references inside items", refs)
if hs != [str(n) for n in range(1, 7)]: openitems.append(f"supplementary headings {hs}")
openitems += [f"item {n} refers to table {v}" for n, v in refs.items() if v != [str(n)]]
# [9] forbidden strings, dates and status
forbid = [r"[wW]5\d-[sS]\d", r"\bS\d", r"sources\.yaml", r"\.md\b", r"\.py\b", r"[A-Z]:\\", r"/Users/", r"scratchpad", r"quarantine", r"Claude", r"Opus", r"GPT", r"Codex", r"Gemini", r"Copilot", r"pdftotext", r"PyMuPDF", r"\bPASS\b", r"WebFetch", "¦", r" // ", r"@@", r"gh\.park", r"10\.21203/", r"Efacec", r"EPC\d", r"Synopsys", r"Sentaurus", r"2026-W5[01]", r"2026-12-3\d", r"ViennaPS", r"(?:등급|[Gg]rades?)\s*[:=]?\s*(?![ABCD]\b)[A-Z]\b", r"(?:등급|[Gg]rades?)\s*[:=]\s*I"]
for nm, part in [("head+tail", head + tail)] + [(f"i{n}", v) for n, v in items.items()]:
    zz = plain(part).replace("@@PAGES@@", ""); hh = {f_: len(re.findall(f_, zz)) for f_ in forbid if re.search(f_, zz)}; print("[9]", nm, hh)
    if nm == "head+tail": ck("forbidden", not hh)
    elif hh: openitems.append(f"{nm}: {hh}")
ht = plain(head + tail); nk, ne = ht.count("독립 검수 대기"), len(re.findall(r"independent review pending", ht))
print("[9] status KO/EN", nk, ne, "; PDF KO/EN", ht.count("PDF 미확인"), ht.count("PDF not checked"), "; issued dates", sorted(set(re.findall(r"issued (\d{4}-\d\d-\d\d)", ht))),
      ck("status", nk >= 5 and ne >= 5 and ht.count("PDF 미확인") >= 3 and ht.count("PDF not checked") >= 3 and set(re.findall(r"issued (\d{4}-\d\d-\d\d)", ht)) == {"2026-12-28"}))
# [10] DOI links, and DOI strings as a raw-text linter would cut them (blank, quote or tag ends a DOI)
dois = sorted(set(re.findall(r'href="https://doi\.org/([^"]+)"', tail.split('id="sources"')[-1])))
print("[10]", len(dois), dois, ck("doi", len(dois) == 5 and all(sum(d in v for v in items.values()) >= 1 for d in dois)))
for nm, part in [("head+tail", head + tail)] + [(f"i{n}", v) for n, v in items.items()]:
    cut = sorted({d.rstrip(".,;:") for d in re.findall(r"10\.\d{4,9}/[^\s<>\"']+", part)}); odd = [d for d in cut if not re.fullmatch(r"10\.\d{4,9}/[A-Za-z0-9._;/:\-]+", d)]
    print("[10]", nm, cut, "odd:", odd)
    if odd: (fail if nm == "head+tail" else openitems).append(f"{nm} DOI followed by text without a blank: {odd}")
print("OPEN (item files, for the editor):", *(openitems or ["none"]), sep="\n   ")
print("FAILED:", fail if fail else "none")
sys.exit(1 if fail else 0)
