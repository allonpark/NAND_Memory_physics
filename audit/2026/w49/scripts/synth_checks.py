# W49 report-level (head/synthesis) checks. Not published as page text. Run: venv_sympy python -I synth_checks.py
# Recomputes relations and numbers quoted by head/tail, and checks the joined page mechanically.
# No uncertainty propagation: the synthesis adds no measured input. Units: sympy.physics.units.
import datetime as dt, html as htmlmod, os, re, sys
from html.parser import HTMLParser
from statistics import NormalDist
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

# [1] window
D = dt.date; lo, hi, srch = D(2026, 11, 30), D(2026, 12, 6), D(2026, 12, 25)
utc = [D(2026, 12, 4), D(2026, 12, 1), D(2026, 12, 1), D(2026, 12, 4)]; kst = [D(2026, 12, 5), D(2026, 12, 2)]
i5 = [D(2026, 8, 19), D(2026, 8, 20), D(2026, 8, 31), D(2026, 9, 1)]
print("[1]", lo, hi, ck("window", lo.isocalendar()[:2] == hi.isocalendar()[:2] == (2026, 49) and lo.weekday() == 0 and hi.weekday() == 6
      and all(lo <= d <= hi for d in utc + kst) and all(d < lo for d in i5)),
      "; item 5 before window start (days, weeks):", (lo - i5[-1]).days, round((lo - i5[-1]).days / 7, 1), "; search days after end:", (srch - hi).days, ck("days", (srch - hi).days == 19 and (lo - i5[-1]).days == 90))

# [2] curvature function
r, r0, t, u, Q, eps, Ro = sp.symbols("r r_0 t u Q epsilon R_o", positive=True)
g = sp.log(1 + u) / u
m1 = sp.simplify(sp.integrate(r0 / r, (r, r0, r0 + t)) / t); m2 = sp.simplify(sp.integrate(r / r0, (r, r0, r0 + t)) / t)
ok = sp.simplify(sp.expand_log(m1.subs(t, u * r0) - g, force=True)) == 0 and sp.simplify(m2.subs(t, u * r0) - (1 + u / 2)) == 0
print("[2] <r0/r> = ln(1+u)/u and <r/r0> = 1+u/2:", ck("means", ok), "; series", sp.series(g, u, 0, 2))
# sheet charge at r0, gate at r0+t: coax/planar; V/t at fixed inner field; one-layer EOT ratio -> all g
sig, Ec = sp.symbols("sigma E_c", positive=True)
c1 = sp.integrate(sig * r0 / (eps * r), (r, r0, r0 + t)) / (sig * t / eps); c3 = sp.integrate(Ec * r0 / r, (r, r0, r0 + t)) / (t * Ec)
print("[2] items 1/2 (sheet charge) and item 3 (V/t) give the same function:", ck("same g", all(sp.simplify(sp.expand_log(c.subs(t, u * r0) - g, force=True)) == 0 for c in (c1, c3))))
sA = u / ((1 + u) * sp.log(1 + u)) - 1; sB = u / sp.log(1 + u) - (1 + u)
gA = sp.log(1 + t / r0) * r0 / t; gB = sp.log(Ro / (Ro - t)) * (Ro - t) / t       # r0 fixed ; outer radius Ro fixed
dA = (t * sp.diff(sp.log(gA), t)).subs(t, u * r0); dB = (t * sp.diff(sp.log(gB), t)).subs(t, Ro * u / (1 + u))
pts = (R(1, 10), R(1, 2), sp.Integer(1))
print("[2] slope formulas:", ck("slopes", all(abs(sp.N((dA - sA).subs({u: q, r0: 1}), 30)) < 1e-20 and abs(sp.N((dB - sB).subs({u: q, Ro: 1}), 30)) < 1e-20 for q in pts)),
      "; limits slope/u:", sp.limit(sA / u, u, 0), sp.limit(sB / u, u, 0), ck("limits", sp.limit(sA / u, u, 0) == sp.limit(sB / u, u, 0) == -R(1, 2)))
nA, nB = [float(sA.subs(u, q)) for q in pts], [float(sB.subs(u, q)) for q in pts]
print("[2] u=0.1,0.5,1: r0 fixed", [round(v, 3) for v in nA], "outer fixed", [round(v, 3) for v in nB], "; as alpha", [round(3 - v, 2) for v in nA], [round(3 - v, 2) for v in nB],
      ck("slope numbers", all(near(a, b, .0006) for a, b in zip(nA + nB, (-.046, -.178, -.279, -.051, -.267, -.557))) and [round(3 - v, 2) for v in nA + nB] == [3.05, 3.18, 3.28, 3.05, 3.27, 3.56]))
us = sp.nsolve(sA + R(71, 1000), u, .15); print("[2] slope -0.071 (r0 fixed) at u =", round(float(us), 3), ck("u*", near(us, .161, .0006)), "; outer radius fixed at the same u:", round(float(sB.subs(u, us)), 3))
print("[2] g(1/4,1/2,1)", [round(float(g.subs(u, q)), 3) for q in (R(1, 4), R(1, 2), 1)], ck("g", all(near(g.subs(u, q), w, .0006) for q, w in ((R(1, 4), .893), (R(1, 2), .811), (1, .693)))))
u4 = R("18.03") / 33; rat4 = R("11.67") / R("14.82")
print("[2] item 4 stack: sum", R("51.03") - 33, "u", round(float(u4), 3), "g", round(float(g.subs(u, u4)), 3), "layer-resolved", round(float(rat4), 3), ck("stack", near(u4, .546, .001) and near(g.subs(u, u4), .798, .001) and near(rat4, .787, .001) and R("51.03") - 33 == R("18.03")))
V = un.convert_to((un.coulomb / un.meter) / (un.farad / un.meter), un.volt); print("[2] unit of Q'/eps:", V, ck("unit", V == un.volt))

# [3] blind spots
a, b, e, s, beta, sg, rm, x, P, q = sp.symbols("a b e s beta sigma_t RMSE x P q", positive=True)
print("[3] item 1: common error e:", sp.simplify((a + e) - (b + e) - (a - b)), "; item 2: rank", sp.Matrix([e * (P + q)]).jacobian([P, q]).rank(), "for 2 unknowns")
lsl = lambda f: sp.simplify(t * sp.diff(sp.log(f), t))
print("[3] item 3: slopes", lsl(t**(-2 * s)), lsl(t**(-1 / beta)), ck("beta", sp.simplify(lsl(t**(-2 * s)) - lsl(t**(-1 / beta)).subs(beta, 1 / (2 * s))) == 0), "; beta for alpha 3.45, 3.071:", [round(1 / (al - 3), 1) for al in (3.45, 3.071)])
R2 = 1 - rm**2 / sg**2
print("[3] item 4: dR2/dsigma =", sp.diff(R2, sg), "; limit", sp.limit(R2, sg, sp.oo), "; R2 at sigma 3.21, RMSE 0.1015:", round(float(R2.subs({rm: .1015, sg: 3.21})), 4), ck("R2", near(R2.subs({rm: .1015, sg: 3.21}), .999, .0002)))
cap = 1 - sp.exp(-x); sens = sp.simplify(x * sp.diff(sp.log(cap), x))
print("[3] item 5: dlnP/dlnCR", ck("sens", sp.simplify(sens - x / (sp.exp(x) - 1)) == 0), "limit", sp.limit(x / (sp.exp(x) - 1), x, sp.oo), "; CR x2 at x=3:", round(float(sp.log(cap.subs(x, 6) / cap.subs(x, 3))), 3), ck("cr2", near(sp.log(cap.subs(x, 6) / cap.subs(x, 3)), .049, .0005)))

# [4] ratios (inputs = values printed in the items)
nd = NormalDist()
def emax(n, m=60000):
    # E[max] of n normals = integral over quantiles of the maximum
    return sum(nd.inv_cdf(((k + .5) / m) ** (1 / n)) for k in range(m)) / m
rat = {"6.8/14.2": (R("6.8") / R("14.2"), .479), "1us/10ms": (R("1.9e8") / R("6.4e4"), 2969), "decades": (sp.log(R("1.9e8") / R("6.4e4"), 10), 3.47), "BR/UR": (R("6.8e7") / R("1.6e2"), 4.25e5),
       "Fig.9": (R("2.3e4") / R("1.6e3"), 14.4), "PV5": (R("2.76") - R("2.50"), .26), "widening": (R("0.307") / R("0.19"), 1.616), "e^0.4": (sp.exp(R("0.4")), 1.492), "e^-0.4 (largest P that allows an error of 1.49 on the high side)": (sp.exp(-R("0.4")), .6703), "rarest": (R(1, 131072), 7.63e-6),
       "cells": (16384 * 8, 131072), "16 KB bits": (16 * 1024 * 8, 131072), "RMSE/width .26": (R("0.1015") / R("0.26"), .390), "RMSE/width .20": (R("0.1015") / R("0.20"), .5075),
       "yr/1e5 s": (sp.log(R("365.25") * 86400 / 10**5, 10), 2.50), "0.25/0.106": (R("0.25") / R("0.106"), 2.36), "0.23/0.106": (R("0.23") / R("0.106"), 2.17),
       "SS 435/116": (R(435, 116), 3.75), "labels to constraints, decades": (sp.log(R(10**5, 10**3), 10), 2)}
print("[4]", {k: float("%.4g" % float(v)) for k, (v, _) in rat.items()}, ck("ratios", all(near(v, w, .006 * abs(w)) for v, w in rat.values())))
em = emax(32), emax(131072); print("[4] expected maximum, 32 and 131072:", [round(v, 2) for v in em], ck("emax", near(em[0], 2.07, .01) and near(em[1], 4.44, .02)))

# joined page
rd = lambda n: open(os.path.join(HERE, n), encoding="utf-8").read()
head, tail = rd("report_head.html"), rd("report_tail.html"); items = {k: rd(f"i{k}.html") for k in range(1, 6)}
page = head + "".join(items.values()) + tail
def plain(z):
    z = re.sub(r"<sub>(.*?)</sub>", r"_\1", z, flags=re.S); z = re.sub(r"<sup>(.*?)</sup>", r"^\1", z, flags=re.S)
    return re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", " ", z)).replace("\u00a0", " "))
# [5] looked up with all white space removed
quoted = {
 1: ["7.1 mV", "6.8 mV", "410 and 450 K", "10^3 s", "10^5 s", "14.2 mV", "about +7 mV", "about −2.5 mV", "at most 1.8 %", "1481.1 mV", "26 nm gate", "two-dimensional planar", "2.5 decades", "three training runs", "8-page", "mean interface charge", "W48 item 3", "W47 item 2", "Lateral charge migration", "left–right asymmetry", "high-V_th state", "300–473 K", "submitted to the IEEE", "frozen", "upper (gate-side) interface", "no-change", "four TCAD conditions", "language and code editing", "wrong trap depth", "opposite sign", "bound charge"],
 2: ["1.6×10^2", "6.8×10^7", "1.9×10^8", "6.4×10^4", "about 4×10^5", "3.5 decades", "approximately four orders", "3.0×10^3", "8.0×10^3", "is 1.5 at 0.3 V", "about 100 ms", "14 times shorter", "−3.5 V", "0.3 mV", "Fig. 7 says it is the measurement of Fig. 3", "bulk in Fig. 10", "more than threefold", "relatively small", "32-page", "no plateau", "sweep limit", "V_T of about 2 V", "300 K", "28 nm bulk", "idle control", "PUND", "W47 item 2", "W48 item 5", "log-spaced", "grammar and wording", "fewer effective cycles", "SI-", "bound|polarization charge"],
 3: ["32 literature data sets|Thirty-two literature data sets", "within 0.006", "2.34–3.37", "PMMA 2.857", "4.332", "3.071", "2.2", "14", "−0.05, −0.18 and −0.28", "3.05, 3.18 and 3.28", "thinner films weaker|thinner films become|weaker thin films", "Weakest-link", "E ∝ t^−1/2", "10 nm to 3 mm", "404", "22 PDF pages", "simple cubic", "W47 item 5", "large ellipse", "μC/mm^2", "Eq. 18", "three points", "four points", "8.7", "E ∼ h^−α", "Inter-WL|inter-WL", "films below 1 μm", "to appear in Physical Review Materials"],
 4: ["106 mV", "1.8–5.8 %", "0.12–0.19 V", "0.307–0.609 V", "0.21 V", "0.26 V", "32 waveforms", "131,072", "0.1015", "0.999", "0.20–0.26 V", "core-filler radius", "51.03", "33 nm", "11.67 nm", "14.82 nm", "1.27 times", "2.2–2.4σ", "2.1σ", "4.4σ", "0.1st percentile", "18-page", "Under Review", "W46 item 1", "W47 item 1", "W48 item 3", "double verify", "deposited inwards", "six variables", "seven structural variables", "CSL", "nearly half", "volts fit", "BE-SONOS", "each has|nearly the same error", "Retention, read or program disturb and P/E cycling are not computed", "coordinate|cylindrically symmetric", "roughly reproduces"],
 5: ["4%", "×1500", "16 KB", "factor of 1.49", "W/V_0 = 10", "0.049 V_0", "7.6×10^−6", "1 + L/(2a)", "about 13 weeks", "2026-08-19", "2026-09-01", "accepted-manuscript", "calibrated TCAD", "W46 item 1", "W48 item 3", "slope 1|slope is 1", "one bit per cell", "HTML page", "161002", "capture depth", "erase error", "Blocking-layer|blocking layer", "reverses", "DT without CR", "Injection-limited", "The abstract does not say whether the paper's cell is cylindrical", "calibration conditions"],
}
sqz = lambda z: re.sub(r"\s+", "", z)
pi = {k: sqz(plain(v)) for k, v in items.items()}
missing = [(k, z) for k, qs in quoted.items() for z in qs if not any(sqz(w) in pi[k] for w in z.split("|"))]
print("[5] quoted strings:", sum(map(len, quoted.values())), "missing:", missing); ck("quoted", not missing)
# archive references: only those already cited by the same item
for k, refs in {1: ["W48 item 3", "W47 item 2"], 2: ["W47 item 2", "W48 item 5"], 3: ["W47 item 5"], 4: ["W46 item 1", "W47 item 1", "W48 item 3"], 5: ["W46 item 1", "W48 item 3"]}.items():
    for z in refs: ck(f"archive {k} {z}", sqz(z) in pi[k])
cited = set(re.findall(r"W4\d item \d \(cited by item \d\)", plain(tail))); print("[5] archive references in the synthesis:", sorted(cited))
ck("archive", all(sqz(c.split(" (")[0]) in pi[int(c[-2])] for c in cited) and len(re.findall(r"W4\d item \d", plain(tail))) == 2 * len(re.findall(r"W4\d item \d \(cited by item \d\)", plain(tail))))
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
if hs != [str(k) for k in range(1, 7)]: openitems.append(f"supplementary-table headings are {hs}, expected 1-6 in order")
refs = {k: sorted(set(re.findall(r"(?:Supplementary Table|보충 표) (\d)", plain(v)))) for k, v in items.items()}; print("[8] references inside items", refs)
openitems += [f"item {k} refers to table {v}, expected ['{k}']" for k, v in refs.items() if v != [str(k)]]
# [9] forbidden strings and grade letters
forbid = [r"[wW]4\d-[sS]\d", r"\bS\d", r"sources\.yaml", r"\.md\b", r"\.py\b", r"[A-Z]:\\", r"/Users/", r"scratchpad", r"quarantine", r"Claude", r"Opus", r"GPT", r"Codex", r"pdftotext", r"PyMuPDF", r"\bPASS\b", r"WebFetch",
          r"aec1ea", r"aec415", r"_\{", r"\^\{", "¦", r" // ", r"@@", r"gh\.park", r"2026-W48", r"2026-W50", r"</?content>", r"(?:등급|[Gg]rades?)\s*[:=]?\s*(?![ABCD]\b)[A-Z]\b"]
for nm, part in [("head+tail", head + tail)] + [(f"i{k}", v) for k, v in items.items()]:
    h = {f: len(re.findall(f, plain(part))) for f in forbid if re.search(f, plain(part))}; print("[9]", nm, h)
    if nm == "head+tail": ck("forbidden", not h)
    elif h: openitems.append(f"{nm}: {h}")
# [9b] review status and version wording
ht = plain(head + tail)
print("[9b] status KO/EN", ht.count("독립 검수 대기"), len(re.findall(r"[Ii]ndependent review pending", ht)), ck("status", ht.count("독립 검수 대기") >= 5 and len(re.findall(r"[Ii]ndependent review pending", ht)) >= 5 and not re.search(r"검수 1차|re-check|first independent review", ht)))
# [10] DOI links
dois = sorted(set(re.findall(r'href="https://doi\.org/([^"]+)"', tail.split('id="sources"')[-1])))
print("[10]", len(dois), dois, ck("doi", len(dois) == 5 and all(sum(d in v for v in items.values()) >= 1 for d in dois)))
print("OPEN (item files, for the editor):", openitems if openitems else "none")
print("FAILED:", fail if fail else "none")
sys.exit(1 if fail else 0)
