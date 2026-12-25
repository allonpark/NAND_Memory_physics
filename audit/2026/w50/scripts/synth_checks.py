# W50 report-level (head/synthesis) checks. Not published as page text. Run: venv_sympy python -I synth_checks.py
# Recomputes relations and numbers quoted by head/tail, and checks the joined page mechanically.
# No uncertainty propagation: the synthesis adds no measured input. Units: sympy.physics.units.
import datetime as dt, html as htmlmod, os, re, sys
from html.parser import HTMLParser
import sympy as sp, mpmath as mp
from sympy.physics import units as un
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__)); R = sp.Rational
print("sympy", sp.__version__)
fail, openitems = [], []
def ck(name, ok):
    if not ok: fail.append(name)
    return "ok" if ok else "FAILED"
def near(a, b, tol): return abs(float(a) - b) <= tol

# [1] window
D = dt.date; lo, hi, srch = D(2026, 12, 7), D(2026, 12, 13), D(2026, 12, 25)
on = [D(2026, 12, 11), D(2026, 12, 8), D(2026, 12, 11), D(2026, 12, 12), D(2026, 12, 7)]; kst3 = D(2026, 12, 12)
print("[1]", lo, hi, ck("window", lo.isocalendar()[:2] == hi.isocalendar()[:2] == (2026, 50) and lo.weekday() == 0 and hi.weekday() == 6 and all(lo <= d <= hi for d in on + [kst3]) and on[4] == lo),
      "; item 1 Crossref record before window start (days):", (lo - D(2026, 11, 30)).days, "; item 3 journal version after window end:", (D(2026, 12, 15) - hi).days, "; search after end:", (srch - hi).days,
      ck("days", (lo - D(2026, 11, 30)).days == 7 and (D(2026, 12, 15) - hi).days == 2 and (srch - hi).days == 12))

# [2] curvature function shared by items 1, 2, 4, 5
r, r0, t, u, Q, eps, V, sig, T, ec = sp.symbols("r r_0 t u Q epsilon V sigma T_ch epsilon_ch", positive=True)
g = sp.log(1 + u) / u
z0 = lambda e: sp.simplify(sp.expand_log(sp.simplify(e), force=True)) == 0
Qp = V * 2 * sp.pi * eps / sp.log((r0 + t) / r0)
inner = Qp / (2 * sp.pi * eps * r0) / (V / t)
shift = sp.integrate(sig * r0 / (eps * r), (r, r0, r0 + t)) / (sig * t / eps)
Cl = 2 * sp.pi * eps / sp.log((r0 + t) / r0); lam2 = ec * sp.pi * (r0**2 - (r0 - T)**2) / Cl
print("[2] item 1 inner/mean field = 1/g:", ck("i1 1/g", z0(inner.subs(t, u * r0) - 1 / g)), "; items 2, 4 sheet shift = g:", ck("shift g", z0(shift.subs(t, u * r0) - g)),
      "; item 5 lambda^2 = (ec T t/eps)(1-T/2R) g(t/R):", ck("lam g", z0((lam2 / (ec * T * t / eps * (1 - T / (2 * r0)))).subs(t, u * r0) - g)), "; series", sp.series(g, u, 0, 2))
print("[2] g(1/2), 1/g(1/2):", round(float(g.subs(u, R(1, 2))), 4), round(float(1 / g.subs(u, R(1, 2))), 4), ck("g half", near(g.subs(u, R(1, 2)), .811, .0005) and near(1 / g.subs(u, R(1, 2)), 1.233, .001)))
fE = lambda Ro: 1 / (Ro * sp.log(1 + R(1, 2) / Ro)); fl = lambda Ro: sp.sqrt((1 - R(1, 5) / (2 * Ro)) * Ro * sp.log(1 + R(1, 2) / Ro))
eE, el = float(fE(R(4, 5)) / fE(1)), float(fl(R(4, 5)) / fl(1))
print("[2] radius x0.8, films fixed: field x", round(eE, 4), ", lambda x", round(el, 4), ck("item 5 numbers", near(eE, 1.044, .0006) and near(el, .965, .0006)))
print("[2] unit of Q'/eps:", un.convert_to((un.coulomb / un.meter) / (un.farad / un.meter), un.volt), ck("unit", un.convert_to((un.coulomb / un.meter) / (un.farad / un.meter), un.volt) == un.volt))
y = sp.symbols("y"); I = sp.symbols("I", positive=True); rw = sp.Function("r_w")(y)
print("[2] wire: J = I/(pi r^2), d(J r^2)/dy =", sp.simplify(sp.diff(I / (sp.pi * rw**2) * rw**2, y)))

# [3] blind spots
p, C, q1, q2, q3, F, G, k, s2, vg, mu = sp.symbols("p C q1 q2 q3 F G k s2 v mu", positive=True)
print("[3] item 1 rank", sp.Matrix([p * (1 - C)]).jacobian([p, C]).rank(), "of 2; item 2 rank", sp.Matrix([q1 + q2 + q3]).jacobian([q1, q2, q3]).rank(), "of 3; item 5 rank", sp.Matrix([F - G]).jacobian([F, G]).rank(), "of 2")
lnI = k * (vg - mu) + s2 / 2 * k**2      # Gaussian spread of shifts on exp(k v): exact
xx = sp.symbols("x", real=True); sd = sp.sqrt(s2)
conv = sp.integrate(sp.exp(k * (vg - mu - xx)) * sp.exp(-xx**2 / (2 * s2)) / sp.sqrt(2 * sp.pi * s2), (xx, -sp.oo, sp.oo))
print("[3] item 4: ln I for an exponential curve", ck("conv", sp.simplify(sp.expand_log(sp.log(conv), force=True) - lnI) == 0), "; d(slope)/d(spread) =", sp.diff(lnI, vg, s2), ck("SS", sp.diff(lnI, vg, s2) == 0))
gf = [float((Fv + R(1, 2)) / Fv) for Fv in (R(1, 10), 5)]; print("[3] item 5: G/F for net -0.5 at F = 0.1, 5:", gf, ck("G/F", near(gf[0], 6, 1e-9) and near(gf[1], 1.1, 1e-9)))
Lz = 2.45e-8; Vm = float(2 * sp.sqrt(Lz * (950**2 - 300**2))); print("[3] item 3: V_m = 2 sqrt(Lz(Tm^2-Ta^2)) =", round(Vm, 4), "V, no length, radius or neck in it", ck("Kohl", near(Vm, .282, .001)))

# [4] ratios (inputs = values printed in the items)
tan = lambda d: sp.tan(sp.pi * R(str(d)) / 180)
rat = {"C' = 1-0.26*0.10": (1 - R("0.26") * R("0.10"), .974), "s^(beta-1), s 0.26, beta 1/2": (R("0.26") ** R(-1, 2), 1.961), "units for 50 fails at 100 DPPM": (50 / R(100, 10**6), 500000), "missed": (R(93, 163), .5706), "163-70": (163 - 70, 93),
       "i3 33 nm": (R("7.2") / R("3.5"), 2.057), "i3 58.5 nm": (R("4.8") / R("1.3"), 3.692), "i3 38 %": (1 - R("0.81") / R("1.3"), .377), "i3 J def": (R("5.589e13") / R("7.148e12"), 7.82), "i3 350 %": (R("1.47") / R("0.53"), 2.77),
       "1.11 % of 1.8 V": (R("0.0111") * R("1.8"), .01998), "drive .3": (R("0.02") / R("0.3"), .0667), "drive .5": (R("0.02") / R("0.5"), .04), "drive 1": (R("0.02"), .02), "slope": (tan(4) / tan(0.7), 5.723), "centre": (R("2.5") * tan(4) / (R("14.5") * tan(0.7)), .9868),
       "i4 75C": (R("4.35") / R("1.0122") ** R("8.2"), 3.94), "i4 125C": (R("4.11") / R("1.0302") ** R("9.7"), 3.08), "i2 1/4.1 field": (R("5") * R(2, 3) / R("0.136"), 24.5), "i2 108/500": (R(108, 500), .216), "i2 V at r=2": (R("3.33") / R("0.0571"), 58.3)}
print("[4]", {a: float("%.4g" % float(v)) for a, (v, _) in rat.items()}, ck("ratios", all(near(v, w, .006 * abs(w)) for v, w in rat.values())))
pv = float(mp.erfc(mp.sqrt(mp.mpf("15.84") / 2))); print("[4] chi2(1) upper tail at 15.84:", "%.2g" % pv, ck("LR p", near(pv, 6.9e-5, .1e-5)))
def cp(a, n, lev=.95):      # exact binomial interval -> reduction interval for a after, n-a before, equal exposure
    f = lambda x, tgt, up: mp.nsum(lambda j: mp.binomial(n, int(j)) * x**int(j) * (1 - x)**(n - int(j)), [0, a] if up else [a, n]) - tgt
    lo_ = mp.findroot(lambda x: f(x, (1 - lev) / 2, False), (0.05, 0.3), solver="anderson"); hi_ = mp.findroot(lambda x: f(x, (1 - lev) / 2, True), (0.2, 0.5), solver="anderson")
    return 1 - hi_ / (1 - hi_), 1 - lo_ / (1 - lo_)
ci = [float(v) for v in cp(13, 63)]; print("[4] 50 -> 13: exact 95 % interval of the reduction", [round(v, 3) for v in ci], ck("CI", near(ci[0], .514, .002) and near(ci[1], .870, .002)))

# joined page
rd = lambda n: open(os.path.join(HERE, n), encoding="utf-8").read()
head, tail = rd("report_head.html"), rd("report_tail.html"); items = {n: rd(f"i{n}.html") for n in range(1, 6)}
page = head + "".join(items.values()) + tail
def plain(z):
    z = re.sub(r"<sub>(.*?)</sub>", r"_\1", z, flags=re.S); z = re.sub(r"<sup>(.*?)</sup>", r"^\1", z, flags=re.S)
    return re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", " ", z)).replace("\u00a0", " "))
# [5] looked up with all white space removed
quoted = {
 1: ["74%", "0.90 to 0.974", "51–87%", "from 50 to 13", "500,000 units", "100 DPPM", "about twofold for β = 1/2 and s = 0.26", "p·(1 − C)", "factor of 1.23", "does not even contain the word \"NAND\"", "2026-11-30 (UTC)", "accepted-manuscript tag", "program pulse stress techniques", "program pulse stress alleviating techniques", "23SP06", "halving both step and width", "rises by 0.38 V_0", "cannot be removed by pulse shape", "cannot be obtained from these radial forms", "competing risks", "whether it is measured or predicted", "WL resistance or contact defects", "UNKNOWN", "2×2", "W49 item 3", "sum of screen and post-screen fails is equal in both arms"],
 2: ["136 nm", "below 1 V, 1.2 and 11.1 V", "about 210, 9 and 2", "0.003", "0.0053", "0.29", "58 V", "11 V", "15 cycles", "27.3, 29.0 and 27.9 V", "68 points", "65 pulses", "10^6", "108 were measured", "500 devices", "between 3 and 5", "between 2 and 3", "over-erase", "non-polar", "PUND", "11 pages", "CC BY 4.0", "300–400 K", "C_1 remains a linear dielectric", "matched film voltage", "about 210 as read", "W49 item 2", "W48 item 4", "publisher's page refused access", "10^4 and 50 μs in one row", "ratios 1–5", "measurement conditions appear to differ", "practically equal", "2.4 pF estimated from readings of Fig. 2d", "upper-bound capacitance of 12.9 pF", "returned HTTP 403 and was not retried"],
 3: ["7.13×10^12", "0.94 V", "32 nm", "500 nm", "above 0.66 V", "about 460 K at 0.8 V", "0.007, not 0.018", "2.1 times", "3.7 times", "0.24–0.27 V", "0.26 times", "0.53 times", "7.8 times", "not \"around 60 %\"", "38 %", "350 %", "factor of 2.8", "7.82×10^12", "about ten times", "about 20 times lower", "15-page", "2026-12-15", "aecea6", "Kohlrausch", "d(J r²)/dy = 0", "conductivity is negative", "about the 1.3 power of length", "W48 item 1", "assumes diffusive|assume diffusive", "polycrystalline", "32–80 nm", "contact section assumed equal to the wire", "(R_0/L_w)ΔV", "contact section assumed equal to the wire, diffusive transport; a diagnostic, not a prediction", "calls it \"expected\""],
 4: ["177", "+0.18 to −2.35 V", "0.75 (0.70–0.80)", "0.89 (0.84–0.95)", "0.99", "0.82", "46 devices", "All five conditions", "0.67 of life", "quartiles 0.50–0.76", "0.33", "0.88", "93 of 163", "70 of 163", "20 of the 70", "1.2 %", "3.0 %", "4.3 to 3.9", "4.1 to 3.1", "4.0–4.5", "7×10^−5", "30 mA", "1 nA–1 mA", "early drift", "17-page", "21-page", "charge pumping", "order-of-magnitude", "0.826 against 0.823", "AI tools", "noise level", "campaign, and read-out spacing|campaign and read-out spacing", "W48 item 2", "W49 item 2", "W47 item 4", "an even clearer contrast", "missed alarms", "supplement", "conditional medians", "3–4 of 6 devices per condition at 400 V", "depends on the regression specification", "in the 600 V devices"],
 5: ["1.11%", "1.8 V", "20 mV", "0 to 4°", "5 to 4 nm", "factor of 5.7", "0.987", "15 stacks", "0.7°", "G/F = 6", "G/F = 1.1", "about 7, 4 or 2%", "overdrive of 0.3, 0.5 or 1.0 V", "lowers λ by 3.5%", "by 4.4%", "20% smaller R", "HTTP 403", "first day of this week's window", "not independent confirmations", "232104", "3-stack", "non-tapered 4 nm", "static hold", "matched V_th", "fixed body charge", "W48 item 2", "W49 item 1", "W49 item 4", "increases the subthreshold swing", "offset the taper loss rather than removed it", "mentions no measurement and no calibration", "accumulated size"],
}
sqz = lambda z: re.sub(r"\s+", "", z)
pi = {n: sqz(plain(v)) for n, v in items.items()}
missing = [(n, z) for n, qs in quoted.items() for z in qs if not any(sqz(w) in pi[n] for w in z.split("|"))]
print("[5] quoted strings:", sum(map(len, quoted.values())), "missing:", missing); ck("quoted", not missing)
cited = set(re.findall(r"W4\d item \d \(cited by item \d\)", plain(tail))); print("[5] archive references in the synthesis:", sorted(cited))
ck("archive", all(sqz(c.split(" (")[0]) in pi[int(c[-2])] for c in cited) and len(re.findall(r"W4\d item \d", plain(tail))) == 2 * len(re.findall(r"W4\d item \d \(cited by item \d\)", plain(tail))))
# [5b] conditions that must stand next to a claim: every paragraph, cell or heading matching the claim must also match all conditions
CS, DF, DG = r"contact section|접점 단면", r"diffusive|확산 수송", r"diagnostic|진단"
rules = [("item 3 length trend", r"hardly depends? on length|length trend (?:of item 3 )?changes sign|길이에 거의 무관|길이 경향(?:은|의).{0,90}부호가 바뀌|부호가 바뀜|falls from 100 to 500 nm|100에서 500 nm로 갈 때", [CS, DF, DG]),
         ("item 2, 58 V and linear C_1", r"\b58 V|remains? linear|hard to place on a C|선형으로 남는 C|does not fit a linear|선형 C_1과 맞지|does not fit the remanent|잔류전하가 맞지", [r"neutral|중성", r"estimate|추정"]),
         ("item 4, 4.0–4.5 as a result", r"4\.0–4\.5(?:배| times) (?:적은|faster|fewer)|4\.0–4\.5 times fewer|\"4\.0–4\.5\"", [r"conditional median|조건부 중앙값"]),
         ("item 4, p value", r"p ≈ 7×10", [r"specification|명세"])]
for nm, part in [("head", head), ("tail", tail)] + [(f"i{n}", v) for n, v in items.items()]:
    for blk in re.findall(r"<(?:h2|p)[\s>].*?</(?:h2|p)>", part, flags=re.S):
        z = re.sub(r"\s+([,.;_)])", r"\1", plain(blk))
        for lab, cl, need in rules:
            if re.search(cl, z):
                miss = [c for c in need if not re.search(c, z)]
                print("[5b]", nm, lab, "ok" if not miss else ("MISSING", miss, z[:90]))
                if miss: fail.append("condition " + nm + " " + lab)
# [6] pairing
for nm, part in [("page", page), ("head", head), ("tail", tail)]:
    tg = re.findall(r'<p(?: class="[^"]*")? lang="(ko|en)"', part); npp = len(re.findall(r"<p[\s>]", part))
    print("[6]", nm, len(tg) // 2, "pairs; p without lang:", npp - len(tg), ck("pairs " + nm, tg == ["ko", "en"] * (len(tg) // 2)))
# numbers of every Korean-English pair (all files); a digit in Korean may be a number word in English
num = lambda z: re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d{3})", "", plain(z)))
WORD = {"0": "zero|vanish\\w*|no", "1": "one|first|single|once|unit", "2": "two|second|twice|double|factor of two|twofold|half", "3": "three|third|threefold|triples?|tripled", "4": "four|fourth", "5": "five|fifth",
        "6": "six", "7": "seven", "8": "eight", "9": "nine|ninefold", "10": "ten|tenfold", "11": "eleven", "32": "thirty-two"}
npair = ndiff = 0; unresolved = []
for ko, en in re.findall(r'<p(?: class="[^"]*")? lang="ko">(.*?)</p>\s*<p(?: class="[^"]*")? lang="en">(.*?)</p>', page, flags=re.S):
    npair += 1; a, b = num(ko), num(en)
    if sorted(a) == sorted(b): continue
    ndiff += 1
    lack = {n: a.count(n) - b.count(n) for n in set(a) if a.count(n) > b.count(n)}; extra = {n: b.count(n) - a.count(n) for n in set(b) if b.count(n) > a.count(n)}
    left = {n: c for n, c in lack.items() if n not in WORD or len(re.findall(r"\b(?:" + WORD[n] + r")\b", plain(en), flags=re.I)) < c}
    if left or extra: unresolved.append((plain(ko)[:60], "ko only", left, "en only", extra))
print("[6] numbers:", npair, "pairs compared,", ndiff, "with different tokens,", len(unresolved), "not explained by an English number word"); [print("[6]   ", z) for z in unresolved]
# [7] nesting, ids, contents, cells
class Ps(HTMLParser):
    def __init__(z): super().__init__(); z.st, z.err = [], []
    def handle_starttag(z, tag, at):
        if tag not in ("meta", "link", "br", "hr", "img"): z.st.append(tag)
    def handle_endtag(z, tag):
        if z.st and z.st[-1] == tag: z.st.pop()
        else: z.err.append((tag, z.st[-2:], z.getpos()))
p = Ps(); p.feed(page); ids = re.findall(r'\bid="([^"]+)"', page); toc = re.findall(r'<a href="#([^"]+)"', head.split("</aside>")[0])
dup = sorted({i for i in ids if ids.count(i) > 1})
print("[7] nesting", p.err[:5], p.st, "; duplicate ids", dup, "; contents", len(toc), ck("structure", not p.err and not p.st and not dup and [i for i in ids if i in toc] == toc))
bad = []
for n, tb in enumerate(re.findall(r"<table.*?</table>", page, flags=re.S)):
    cc = {len(re.findall(r"<t[dh][\s>]", w)) for w in re.findall(r"<tr>(.*?)</tr>", tb, flags=re.S)}
    if len(cc) != 1: bad.append((n, cc))
print("[7] tables with uneven rows:", bad); ck("cells", not bad)
print("[7] bare '<' in head+tail:", len(re.findall(r"<(?![/!a-zA-Z])", head + tail)), ck("bare lt", not re.search(r"<(?![/!a-zA-Z])", head + tail)))
# [8] supplementary tables (items are not edited here; a wrong item number is an open point for the editor)
hs = re.findall(r"<h[23][^>]*>\s*(?:<[^>]+>)*Supplementary Table (\d+)", page); print("[8] headings", hs)
if hs != [str(n) for n in range(1, 7)]: openitems.append(f"supplementary-table headings are {hs}, expected 1-6 in order")
refs = {n: sorted(set(re.findall(r"(?:Supplementary Table|보충 표) (\d)", plain(v)))) for n, v in items.items()}; print("[8] references inside items", refs)
openitems += [f"item {n} refers to table {v}, expected ['{n}']" for n, v in refs.items() if v != [str(n)]]
# [9] forbidden strings and grade letters
forbid = [r"[wW]5\d-[sS]\d", r"[wW]4\d-[sS]\d", r"\bS\d", r"sources\.yaml", r"\.md\b", r"\.py\b", r"[A-Z]:\\", r"/Users/", r"scratchpad", r"quarantine", r"Claude", r"Opus", r"GPT", r"Codex", r"Gemini", r"Copilot", r"pdftotext", r"PyMuPDF", r"\bPASS\b", r"WebFetch",
          r"_\{", r"\^\{", "¦", r" // ", r"@@", r"gh\.park", r"2026-W49", r"2026-W51", r"</?content>", r"(?:등급|[Gg]rades?)\s*[:=]?\s*(?![ABCD]\b)[A-Z]\b"]
for nm, part in [("head+tail", head + tail)] + [(f"i{n}", v) for n, v in items.items()]:
    h = {f: len(re.findall(f, plain(part))) for f in forbid if re.search(f, plain(part))}; print("[9]", nm, h)
    if nm == "head+tail": ck("forbidden", not h)
    elif h: openitems.append(f"{nm}: {h}")
# [9b] review status and version wording
ht = plain(head + tail)
nk, ne = ht.count("독립 검수 대기"), len(re.findall(r"[Ii]ndependent review pending|independent review is pending|have their independent review pending", ht))
print("[9b] status KO/EN", nk, ne, "; PDF KO/EN", ht.count("PDF 미확인"), ht.count("PDF not checked"), ck("status", nk >= 5 and ne >= 5 and ht.count("PDF 미확인") >= 2 and ht.count("PDF not checked") >= 2 and not re.search(r"검수 1차|re-check|first independent review|재확인 ", ht)))
# [10] DOI links
dois = sorted(set(re.findall(r'href="https://doi\.org/([^"]+)"', tail.split('id="sources"')[-1])))
print("[10]", len(dois), dois, ck("doi", len(dois) == 5 and all(sum(d in v for v in items.values()) >= 1 for d in dois)))
print("OPEN (item files, for the editor):", openitems if openitems else "none")
print("FAILED:", fail if fail else "none")
sys.exit(1 if fail else 0)
