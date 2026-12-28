# W51 report-level (head/synthesis) checks. Not published as page text. Run: venv_sympy python -I synth_checks.py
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
D = dt.date; lo, hi, srch, wr = D(2026, 12, 14), D(2026, 12, 20), D(2026, 12, 25), D(2026, 12, 28)
on = [D(2026, 12, 16), D(2026, 12, 18), D(2026, 12, 16), D(2026, 12, 16), D(2026, 12, 18)]
kst = [(dt.datetime(2026, 12, 16, 20, 49) + dt.timedelta(hours=9)).date(), (dt.datetime(2026, 12, 16, 8, 46) + dt.timedelta(hours=9)).date()]
print("[1]", lo, hi, ck("window", lo.isocalendar()[:2] == hi.isocalendar()[:2] == (2026, 51) and lo.weekday() == 0 and hi.weekday() == 6 and all(lo <= d <= hi for d in on + kst)),
      "; items 3, 4 in KST:", *kst, "; item 2 Crossref record before window start (days):", (lo - D(2026, 12, 7)).days, "; search, writing after end:", (srch - hi).days, (wr - hi).days,
      ck("days", kst == [D(2026, 12, 17), D(2026, 12, 16)] and (lo - D(2026, 12, 7)).days == 7 and (srch - hi).days == 5 and (wr - hi).days == 8))

# [2] coaxial weight shared by items 1 and 2
r, x, a, b, rg, rc, eps, Q, Th, rho, V, t = sp.symbols("r x a b r_g r_c epsilon Q Theta rho V t", positive=True)
w = lambda z: sp.log(rg / z) / eps
print("[2] w from the integral:", ck("w", zero(sp.integrate(1 / (eps * x), (x, r, rg)) - w(r))), "; w(r_g) =", w(rg))
Er = Q / (Th * eps * x); dV = sp.integrate(Er, (x, rc, rg)); C = sp.simplify(Q / dV)
print("[2] C' = Theta/w(r_c):", ck("C", zero(C - Th / w(rc))), "; full ring 2 pi/w(r_c):", ck("C2", zero(C.subs(Th, 2 * sp.pi) - 2 * sp.pi / w(rc))), "; sheet at r: Q w(r)/(2 pi):", ck("sheet", zero(sp.integrate(Q / (2 * sp.pi * eps * x), (x, r, rg)) - Q * w(r) / (2 * sp.pi))))
lay = sp.integrate(rho * x * sp.log(b / x) / eps, (x, a, b))
print("[2] one layer, gate at b, item 1 formula:", ck("layer", zero(lay - rho / eps * ((b**2 - a**2) / 4 - a**2 / 2 * sp.log(b / a)))))
cr = sp.log(R(3, 2)) / sp.log(1 + R(1, 2) / R(4, 5)); print("[2] radius x0.8, films fixed, t/R 0.5: C' x", round(float(cr), 4), ", shift at channel x", round(float(1 / cr), 4), ck("0.835", near(cr, .8351, .0001) and near(1 / cr, 1.197, .001)))
A, B = R("43.03"), R("51.03"); M = (A + B) / 2      # nm: 33 + 1.67 + 1.69 + 1.67 + 5 ; + 8
f = lambda p, q: sp.N(sp.Integral(x * sp.log(B / x), (x, p, q)))
vol, wt = float((B**2 - M**2) / (B**2 - A**2)), float(f(M, B) / f(A, B)); print("[2] outer half of the 8 nm layer: volume", round(vol, 4), "weight", round(wt, 4), "(same as i1_checks [5])", ck("half", near(vol, .521, .001) and near(wt, .257, .001) and A == R("33") + R("1.67") + R("1.69") + R("1.67") + 5))
u = un.convert_to((un.coulomb / un.meter) / (un.farad / un.meter), un.volt); print("[2] unit of Q'/eps:", u, ck("unit", u == un.volt))

# [3] unknowns in one observable
h, k, W1, W2, vT, eta, rr, y, xs, P1, P2, P3, N, Dn, Sl, t1, t2, tau = sp.symbols("h k W1 W2 v_T eta r_ y x_ P1 P2 P3 N D S t1 t2 tau", positive=True)
rk = lambda e, v: sp.Matrix(e).jacobian(v).rank()
win = vT / eta * (sp.log(vT / (k * h)) - 1); wAND = sp.simplify(sp.expand_log((win - vT / eta * sp.log(1 + rr)) - (win - vT / eta * sp.log(2)), force=True))
res = {"item 1": (rk([h + k * W1], [h, k]), rk([h + k * W1, h + k * W2], [h, k])), "item 3": (rk([sp.log(y / xs)], [y, xs]), rk([sp.log(y / xs), sp.log((1 - xs) / xs)], [y, xs])),
       "item 4": (rk([P1 - N, P2 - N, P3 - N], [P1, P2, P3, N]), 4), "item 5": (rk([Dn + Sl * sp.exp(-t1 / tau)], [Dn, Sl]), rk([Dn + Sl * sp.exp(-t1 / tau), Dn + Sl * sp.exp(-t2 / tau)], [Dn, Sl]))}
print("[3] ranks (one observation, with the second; item 4: rank, unknowns):", res, ck("ranks", res == {"item 1": (1, 2), "item 3": (1, 2), "item 4": (3, 4), "item 5": (1, 2)}))
print("[3] item 2: AND window =", wAND, "; feedback coefficient k in it:", k in wAND.free_symbols, ck("i2 window", k not in wAND.free_symbols and zero(wAND - vT / eta * sp.log(2 / (1 + rr)))))
print("[3] item 1: equal oxide charge in both states, k = 0: difference", sp.simplify((h + 0 * W1) - h), "; item 4: common function cancels:", sp.simplify((P1 + h) - (N + h) - (P1 - N)))

# [4], [5] limits and ratios (inputs = values printed in the items)
kq = 1.380649e-23 / 1.602176634e-19; ln2 = sp.log(2); sens = lambda q: (sp.sqrt(R(q)) - 1) / (sp.sqrt(R(q)) + 1); wei = lambda s: 2 ** (-1 / R(s))
yr = 365.25 * 86400
MT = lambda V, Bc: 1.7e-6 * sp.exp((R(Bc) / (R(V) + 1)) ** R("1.9"))      # Eq. 1 of item 5 at 25 C (dT = 0), s
m6 = float(MT("6", "57")) / yr; shape = float(sp.log(sp.log(1 / (1 - sp.Float("1e-6", 30)))) / sp.log(25 / m6))
print("[4] item 4 bound: P >= 0 and P - N = -s  =>  N = P + s >= s ;", ck("bound", sp.solve(sp.Eq(P1 - N, -h), N) == [P1 + h]))
rat = {"i1 channel/in place": (R("13.1218") / R("4.8558"), 2.70), "i2 ln2 vT (mV)": (1e3 * kq * 300 * ln2, 17.92), "i3 k 1.89": (sens("1.89"), .158), "i3 k 2.22": (sens("2.22"), .197), "i5 2^-1/b .7": (wei("0.7"), .371), "i5 1.3": (wei("1.3"), .587), "i5 3.6": (wei("3.6"), .825),
       "i1 63 krad": (2000 * R(1, 10) ** R(3, 2), 63.2), "i1 200": (2000 * R(1, 10), 200), "i1 431": (2000 * R(1, 10) ** R(2, 3), 430.9), "i1 1.8 Mrad": (R("0.9") * 2, 1.8), "i1 200/80": (R(200, 80), 2.5), "i3 -9.1 %": (100 * (R("0.20") / R("0.22") - 1), -9.09), "i4 263": (416 - 153, 263), "i4 107": (153 - 46, 107),
       "i3 9.09*0.158": (R("9.09") * sens("1.89"), 1.44), "i3 9.09*.197": (R("9.09") * sens("2.22"), 1.79), "i4 HfOx": (R("23.9") / 6, 3.98), "i4 AlOx": (R("12.5") / 6, 2.08), "i4 NbOx": (R("31.6") / R("7.8"), 4.05), "i4 decade": (sp.log(R(3, 2), 10), .176), "i4 stress h": (R(9 * 1500, 3600), 3.75), "i4 swap 1.39": (R(1903, 1369), 1.39), "i4 9.0": (R(416, 46), 9.04),
       "i5 MTTF 6 V (y)": (m6, 1.2e10), "i5 B+1 %": (MT("6", "57.57") / MT("6", "57"), 2.79), "i5 shape": (shape, .699), "i5 per point": (100 ** R(1, 5), 2.512), "i5 h": (R(200000, 60), 3333), "i5 110": (25 * yr / 3600 / 2000, 110), "i5 3.7e10": (8.5e9 * yr / 3600 / 2000, 3.73e10), "i5 80": (R(2570, 32), 80.3), "i5 0/231": (100 * (1 - R(5, 100) ** R(1, 231)), 1.29), "i5 V 2000 h": (57 / sp.log(2000 * 3600 / 1.7e-6) ** (1 / R("1.9")) - 1, 8.67)}
bad = [n for n, (v, z) in rat.items() if not near(v, z, .012 * abs(z))]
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
 1: ["2 Mrad(Si)", "about 200 krad(Si)", "about 80 krad(Si)", "1.8 Mrad", "63 krad", "431 krad", "ratio of the two values is 2.5", "2.5 is inferred back from this ratio", "4.9 V at 2 Mrad, 0.49 V at 200 krad", "factor of 2.7 (13 V at 2 Mrad)", "product of yield and trapping probability of 0.1", "borrowed to see orders of magnitude only", "excludes charge created in the nitride", "52% of the volume but only about 26%", "3.9 for oxide and 7.5 for nitride", "single reading of the online-date meta tag", "2027-05-05", "are not independent confirmations", "mentions no measurement", "amount and position of fixed oxide charge are the same in both states", "leakage current rather than V_th shift", "an input of the model, not an outcome", "never programmed", "no verify", "split-plot", "repeated measures", "slope against stored charge (loss) and an intercept (fixed charge)", "oxide between WLs", "peripheral circuits", "explained quantitatively by the field of the stored charge", "deterministic calculations", "W48 item 3", "W49 item 4", "W50 item 5", "own translation", "electron–hole pairs throughout the oxide"],
 2: ["accepted 2026-12-06", "2026-12-07 (UTC)", "accepted-manuscript tag", "contains no number at all", "retention, endurance or disturb", "17.9 mV/η", "at 300 K", "0.99 of its feedback-free value when the current is 1%", "0.90 at 10% and 0.50 at 50%", "only add current into the same well", "is not bound by ln 2", "0.835", "t/R = 0.5", "6σ", "impact ionization", "Band-to-band generation at the select gate", "Trap charging during the sweep", "N-type region", "unsplit WLs", "body reset", "circumferential field", "many carriers of both types", "Seoul", "24SP04", "W50 item 5", "W49 item 4", "W49 item 5", "saturating", "no separate body terminal"],
 3: ["All three PDF pages (two of text, one of references)", "from 0.20 to only 0.22", "about 9 %", "at most 1.5–1.9 %", "0.16 and 0.20", "0.37", "±1 eV", "−3.4 %", "The endurance gain itself is not disputed", "plausible", "406 eV", "407.0 eV", "Sc_0.2Al_0.8N", "397–412 eV", "assumes linear mixing, fixed line shapes", "static Sc distribution does not explain it", "about 0.02 in Sc fraction", "lamella", "blind to composition", "20:49 UTC = 2026-12-17 05:49 KST", "393, 1134–1138, 2026", "W48 item 5", "W49 item 2", "Al signal", "coordination, strain", "beam", "The comment gives no errors"],
 4: ["39-page PDF", "+153 (HfO_x), +416 (AlO_x) and +46 mV (NbO_x)", "−255 mV", "from 225 to 1000 mV", "3.5", "4.1", "3.2", "4.2", "11.4 against 7.0 mV", "3.2 against 3.5 mV", "4.1 mV at 225, 4.2 mV at 1000 mV", "416 − 153 = 263 and 153 − 46 = 107", "269 and 115 mV", "5.8, 5.8 and 7.9 mV", "6.0, 6.0 and 7.8 mV", "23.9, 12.5 and 31.6 mV", "two to four times larger", "0.18 of the 8.2 decades", "216 (RT), 528 (80 °C) and 1037 mV (120 °C)", "set no upper bound", "positive term is not below zero", "elucidates", "AlO_x > HfO_x > NbO_x", "only the AlO_x stack is shifted positively", "at 120 °C all three are negative", "1.39 : 1.08 : 1", "9.0 : 3.3 : 1", "two to three times less", "3.75 h", "48 h it is compared with is an estimate", "within 3 mV", "no single monotonic process", "leaves A, τ and β free for each stack", "W/L 40/20 μm", "V_G +3 V", "under-predicts the negative shift", "adds at 90° and does not depend on gate voltage", "ten times longer", "roles swapped", "unstressed", "code repository", "W48 item 2", "W48 item 3", "device count"],
 5: ["62-page PDF", "pp. 1–47", "HTTP 403", "supplementary files", "raising B by 1 % multiplies the MTTF by 2.8", "1.2×10^10 years", "≈ 1 ppm at 25 years", "about 0.70", "shape of 1.3", "32 years for a 20 % criterion and about 3200 years for 25 % at 1 MHz", "2.5-fold", "2×10^5 min", "3333 h", "about 2×10^3 h", "2570 years at 100 kHz", "factor of 80", "would be 10", "no correlation", "has not been measured", "not reported", "10.2", "1327", "106–186", "below 1.3 % at 95 % confidence", "roughly 8.7 V", "0.37", "0.59", "0.82", "8.5×10^9 years", "about 25", "emission time exceeds the rest", "100–650 V class", "field plate", "never been measured", "in A and B only, to 128", "conversion actually used is UNKNOWN", "100 V products of one manufacturer", "W48 item 1", "W48 item 2", "W50 item 4", "AI tools for literature exploration, screening proposals, drafting", "100t_1", "Package fatigue", "3.7×10^10", "lower confidence bound"],
}
sqz = lambda z: re.sub(r"\s+", "", z)
pi = {n: sqz(plain(v)).lower() for n, v in items.items()}
missing = [(n, z) for n, qs in quoted.items() for z in qs if sqz(z).lower() not in pi[n]]
print("[6] quoted strings:", sum(map(len, quoted.values())), "missing:", missing); ck("quoted", not missing)
pt = plain(tail); en = set(re.findall(r"(W(?:4\d|50) item \d) \(cited by item (\d)\)", pt)); ko = set(re.findall(r"(W(?:4\d|50) item \d) ?\(항목 (\d)[이가] 인용\)", pt))
print("[6] archive references:", sorted(en), ck("archive", en == ko and all(sqz(c).lower() in pi[int(n)] for c, n in en) and len(re.findall(r"W(?:4\d|50) item \d", pt)) == len(re.findall(r"cited by item \d\)", pt)) + len(re.findall(r"[이가] 인용\)", pt)) and not re.search(r"W(?:4\d|50) item", plain(head))))
# [6b] conditions that must stand in the same paragraph, cell or heading as the claim
rules = [("i1 states", r"cannot give the programmed state|더 클 수 없|shifts do not differ|이동의 차이가 0|do not hold together|함께 성립하지 않음|cannot make the programmed", [r"same in both|equal in both|두 상태에서 같"]),
         ("i1 dose limit", r"4\.9 V", [r"borrowed|빌린", r"trapped where|생긴 자리"]),
         ("i1 2.5", r"\b2\.5 between 200|줄어든 비 2\.5|비는 2\.5|two values is 2\.5", [r"inferred|역산|거꾸로"]),
         ("i1 outer half", r"52 ?%", [r"borrowed|빌린"]),
         ("i2 window", r"17\.9 mV|18 mV|ln 2", [r"300 K|v_T", r"only add|merely add|only adds|더하기만|더한다|더하는|additive|덧셈"]),
         ("i3 1.5–1.9", r"1\.5–1\.9", [r"mix|혼합|섞인", r"reference|기준"]),
         ("i3 0.16", r"0\.16(?:[–, ]| or| 또는)", [r"mix|혼합", r"reference|기준"]),
         ("i4 range", r"225(?:–| to )1000|225 mV|225에서", [r"room temperature|실온|\bRT\b", r"refit|재맞춤|다시 맞춘"]),
         ("i4 components", r"153/\+416|\+153, \+416", [r"room temperature|실온|\bRT\b", r"1000 s"]),
         ("i3 signal", r"10 % signal change", [r"mix", r"reference"]),
         ("i4 fit level", r"3\.0–4\.2|225, 400|3–4 mV", [r"room temperature|실온", r"free for each stack|적층마다"]),
         ("i4 bounds", r"216 ?[(,/]", [r"1000 s", r"not below zero|0보다 작지|non-negative|P ≥ 0|below zero|lower bound|하한"]),
         ("i5 B", r"(?:2\.8|2\.8배|2\.8-fold)(?!\d)", [r"6 V", r"\bB\b|constant|상수"]),
         ("i5 point", r"2\.5배|2\.5-fold|factor of 2\.5 (?:in life|per)|multiplies life by 2\.5", [r"logarithmic|로그", r"criterion|기준"]),
         ("i5 shape", r"0\.70\b", [r"6 V", r"25 °C"]),
         ("i5 addition", r"0\.37\b.*0\.59", [r"independent|독립", r"shape|형상"])]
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
forbid = [r"[wW]5\d-[sS]\d", r"\bS\d", r"sources\.yaml", r"\.md\b", r"\.py\b", r"[A-Z]:\\", r"/Users/", r"scratchpad", r"quarantine", r"Claude", r"Opus", r"GPT", r"Codex", r"Gemini", r"Copilot", r"pdftotext", r"PyMuPDF", r"\bPASS\b", r"WebFetch", "¦", r" // ", r"@@", r"gh\.park", r"10\.21203/", r"Efacec", r"EPC\d", r"Synopsys", r"Sentaurus", r"2026-W50", r"2026-W52", r"2026-12-29", r"(?:등급|[Gg]rades?)\s*[:=]?\s*(?![ABCD]\b)[A-Z]\b", r"(?:등급|[Gg]rades?)\s*[:=]\s*I"]
for nm, part in [("head+tail", head + tail)] + [(f"i{n}", v) for n, v in items.items()]:
    hh = {f_: len(re.findall(f_, plain(part))) for f_ in forbid if re.search(f_, plain(part))}; print("[9]", nm, hh)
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
