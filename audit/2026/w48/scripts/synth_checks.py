# W48 report-level (head/synthesis) checks. Not published as page text. Run: venv_sympy python -I synth_checks.py
# Recomputes relations and numbers quoted by head/tail, and checks the joined page mechanically.
# No uncertainty propagation: the synthesis adds no measured input. Units: sympy.physics.units.
import datetime as dt, html as htmlmod, os, re, sys
from html.parser import HTMLParser
import sympy as sp
from sympy.physics import units as u
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__)); R = sp.Rational
print("sympy", sp.__version__)
fail = []
def ck(name, ok):
    if not ok: fail.append(name)
    return "ok" if ok else "FAILED"
def near(a, b, tol): return abs(float(a) - b) <= tol

# [1] window
lo, hi = dt.date(2026, 11, 23), dt.date(2026, 11, 29)
utc = {1: (11, 23), 2: (11, 26), 3: (11, 26), 4: (11, 25), 5: (11, 23)}; kst1 = dt.date(2026, 11, 24)
srch, iss = dt.date(2026, 12, 25), dt.date(2026, 12, 25)
print("[1]", lo, hi, ck("window", lo.isocalendar()[:2] == hi.isocalendar()[:2] == (2026, 48) and lo.weekday() == 0 and hi.weekday() == 6
      and all(lo <= dt.date(2026, *d) <= hi for d in utc.values()) and lo <= kst1 <= hi), "; search days after end:", (srch - hi).days, ck("days", (srch - hi).days == 26), "; issue date", iss)

# [2] line charge lam at radius rs, gate at R outside, channel field held: dV = lam ln(R/rs)/(2 pi eps)
lam, eps, r, r0, t, x, uu, s1, s2 = sp.symbols("lambda epsilon r r_0 t x u sigma_1 sigma_2", positive=True)
rs, RR = sp.symbols("r_s R_g", positive=True)
ant = lam * sp.log(r) / (2 * sp.pi * eps)
assert sp.simplify(sp.diff(ant, r) - lam / (2 * sp.pi * eps * r)) == 0
dV = lambda l, a: l * sp.log(r0 * (1 + x) / a) / (2 * sp.pi * eps)          # R = r0(1+x)
rk = r0 * (1 + uu * x)
sol = sp.solve(sp.Eq(dV(2 * sp.pi * r0 * s1, r0) - dV(2 * sp.pi * rk * s2, rk), 0), s2)[0]   # opposite signs, net zero
form = s1 * sp.log(1 + x) / ((1 + uu * x) * sp.log((1 + x) / (1 + uu * x)))
print("[2] zero net shift: sigma_2/sigma_1 closed form", ck("cancel", sp.simplify(sp.expand_log(sol - form, force=True)) == 0),
      "; planar limit", sp.simplify(sp.limit(form / s1, x, 0)), ck("cancel limit", sp.simplify(sp.limit(form / s1, x, 0) - 1 / (1 - uu)) == 0))
rat_a = [float((form / s1).subs({uu: R(1, 2), x: q})) for q in (R(1, 4), R(1, 2), 1)]
rat_l = [a * (1 + float(q) / 2) for a, q in zip(rat_a, (.25, .5, 1))]
keep = [1 / l for l in rat_l]
print("[2] u=1/2, x=1/4,1/2,1: per area", [round(v, 3) for v in rat_a], "; per length", [round(v, 3) for v in rat_l], "; shift kept when all charge moves from r0 to mid-depth", [round(v, 3) for v in keep],
      ck("cancel numbers", all(near(a, b, .0055) for a, b in zip(rat_a + rat_l + keep, (1.88, 1.78, 1.61, 2.12, 2.22, 2.41, .47, .45, .415)))))
V = u.convert_to((u.coulomb / u.meter) / (u.farad / u.meter), u.volt); print("[2] unit of lambda/eps:", V, ck("unit", V == u.volt))
# items 2 and 3 use reciprocal forms of the same relation
c2 = sp.log(1 + x) / x; c3 = x / sp.log(1 + x)
print("[2] item 2 (shift at equal sigma) and item 3 (sigma at equal shift) are reciprocal:", ck("recip", sp.simplify(c2 * c3 - 1) == 0),
      [(round(float(c2.subs(x, q)), 3), round(float(c3.subs(x, q)), 3)) for q in (R(1, 4), R(1, 2), 1)])

# [3] what the observables cannot see: zero derivatives
P, N, a, kg, D, beta, lc, Np, q, Ne, C, j, X, tau, vD, De, G0, ka, bc = sp.symbols("P N a kappa D beta lambda_c N_p q N_eff C j X tau v_D D_s G_0 kappa_a b", positive=True)
Not, Nit = (1 - lc) * kg * D**beta + Np, lc * kg * D**beta - Np
print("[3] item 2: d(P-N) for equal addition a =", sp.simplify((P + a) - (N + a) - (P - N)), "; item 3: d(sum)/d(lambda_c), d(sum)/dN_p =", sp.simplify(sp.diff(Not + Nit, lc)), sp.simplify(sp.diff(Not + Nit, Np)),
      ck("blind", sp.simplify(sp.diff(Not + Nit, lc)) == 0 and sp.simplify(sp.diff(Not + Nit, Np)) == 0))
# item 1: with x=X/j, t=tau/j^2, G=G0 j, v=vD j every term of both equations carries the same power of j
S, c = sp.Function("S")(X, tau), sp.Function("c")(X, tau)
dx = lambda f: j * sp.diff(f, X); dtm = lambda f: j**2 * sp.diff(f, tau)
e1 = dtm(S) - dx(ka / (1 + bc * c) * (dx(S) + G0 * j)); e2 = dtm(c) - dx(De * (dx(c) - vD * j * c))
free = [sp.simplify(sp.diff(sp.expand(sp.simplify(e / j**2)), j)) for e in (e1, e2)]
print("[3] item 1: j left in the scaled equations:", free, ck("scaling", free == [0, 0]), "-> t_nuc ~ 1/j^2 for any Cu mobility")
W = q * Ne / C
print("[3] item 4: rank of d(window)/d(N_eff, C) =", sp.Matrix([W]).jacobian([Ne, C]).rank(), "for 2 unknowns; item 5: g*f0 =", R(1, 5) * R(3, 5), ck("item5", R(1, 5) * R(3, 5) == R(12, 100)))

# [4] size ratios (inputs = values printed in the items)
rat = {"nucleation/failure wide 1/15.7": (R("9.16") / 144, .0636), "narrow 1/805": (R("0.328") / 264, .00124),
       "reference/overshoot charge, 1/2.9 and 1/2.0": (1 / R("2.9"), .345), "same, low": (1 / R("2.0"), .5), "residue 1/9.8": (1 / R("9.8"), .102), "residue 1/5.1": (1 / R("5.1"), .196),
       "GS peak 5.1/2.4": (R("5.1") / R("2.4"), 2.125), "GS peak 5.8/1.6": (R("5.8") / R("1.6"), 3.625), "10.9/3.24": (R("10.9") / R("3.24"), 3.36), "11.3/1.8": (R("11.3") / R("1.8"), 6.28),
       "16.7 ms/100 ns": (sp.log(R("16.7e-3") / R("100e-9"), 10), 5.22), "40 ms/100 ns": (sp.log(R("40e-3") / R("100e-9"), 10), 5.60), "55 ms/100 ns": (sp.log(R("55e-3") / R("100e-9"), 10), 5.74), "60/10 krad": (6, 6),
       "hidden share 69/142": (R(69, 142), .486), "1 - 14 % -> 2.4/0.14": (R("2.4") / R("0.14"), 17.1), "4.96/4.60": (R("4.96") / R("4.60"), 1.078), "3.09/2.87": (R("3.09") / R("2.87"), 1.077)}
print("[4]", {k: round(float(v), 4) for k, (v, _) in rat.items()}, ck("ratios", all(near(v, w, max(.006 * abs(w), .0005)) for v, w in rat.values())))
print("[4] T extrapolation: 1/T span fitted (300-250 C) and extrapolated (250-150 C), 1/K:", [round(float(1 / (R(p) + R("273.15")) - 1 / (R(w) + R("273.15"))) * 1e4, 2) for p, w in ((250, 300), (150, 250))])
span = (1 / 423.15 - 1 / 523.15) / (1 / 523.15 - 1 / 573.15); print("[4] ratio of spans", round(span, 2), ck("span", near(span, 2.71, .01)))

# joined page
rd = lambda n: open(os.path.join(HERE, n), encoding="utf-8").read()
head, tail = rd("report_head.html"), rd("report_tail.html"); items = {k: rd(f"i{k}.html") for k in range(1, 6)}
page = head + "".join(items.values()) + tail
def plain(s):
    s = re.sub(r"<sub>(.*?)</sub>", r"_\1", s, flags=re.S); s = re.sub(r"<sup>(.*?)</sup>", r"^\1", s, flags=re.S)
    return re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", " ", s)).replace("\u00a0", " "))
# [5] looked up with all white space removed
quoted = {
 1: ["1.15- to 1.20-fold", "2.33-fold", "2.24–2.36", "2.006–2.047", "70.1 %", "936 A/cm", "0.6 times the line mean", "0.26 and 0.34 times", "ten-area mean of 64", "Fig. 10(b)", "56 μm", "40 μm", "2.18", "1.07", "1.57", "0.60 and 0.58", "1.35", "1.04",
     "310 °C", "460 °C", "16 for wide and 805 for narrow", "4.9–8.1", "about 1.8 times longer", "28 times longer", "0.68, 0.78 and 0.73 eV", "2007 dissertation", "five wide and six narrow", "21-page", "AI coding agent", "run the simulations", "should not be used as a quantitative predictor",
     "W47 item 3", "W47 item 4", "2.1–2.3", "first resistance step", "finite-rate precipitation", "Occasional bamboo grains", "about 400 μm", "200 in the temperature study", "same side of the solvus", "accounts for the solvus", "uniform-line recalculation", "not values reported by the authors", "250–300 °C and 4–6 MA/cm^2", "9.16/0.328", "144 h/9.16 h", "264 h/0.328 h", "censored"],
 2: ["−188.9", "+73", "−69", "100 ns", "17–40 ms", "38–55 ms", "5.2–5.7 decades", "about a third to a half", "2.0–2.9", "5.1–9.8", "−24 to −34 mV", "1.1 V", "0.90–0.76 V", "2.0 V", "10.9", "11.3", "3.24", "1.8", "−28 %", "157 mV per decade", "about 800 s", "1540 s", "at least 49 %", "69 mV", "142 mV",
     "reports no control held at the same temperature", "15-page", "Figs. 3–11 were rendered", "unstressed control device", "0.893, 0.811, 0.693", "828.1", "600 mV", "W45 item 5", "W46 item 5", "W47 item 4", "W47 item 5", "85 °C only", "about −20 / −50 / −88", "about −6 mV", "matched −3.11 V", "0.91", "1.35–1.53", "stress matched by measurement", "minimize recovery", "peroxide", "2T0C", "hydrogen"],
 3: ["−14 %", "−20 to −23 %", "−21 % and −29 %", "60 krad", "about −17 V", "about −28 V", "4.60 × 10^−9", "4.96 × 10^−9", "0.70 μm", "0.75 μm", "about 8 %", "λ_c = 0.45 to 1", "0.89", "2–3.6 times", "5.1 V", "5.8 V", "2.4 V", "1.6 V", "well reproduced", "3.08–3.10", "2.87", "Figs. 6e and 6f", "1.0, 1.0, 0.8 and 0.4 V", "0.60, 0.46, 0.35 and 0.31 V",
     "32.4", "32.9", "35.4", "25 % and 39 %", "116 days", "208 days", "16-page", "sum κ_g D^β", "W45 item 4", "W45 item 5", "W46 item 2", "−5 %", "−9 %", "six times the highest fitted dose", "charge pumping", "3.1 times", "2.3–2.5 V", "150 times", "about 0.82, 0.89 and 0.95", "λ_c ≈ 0.4–0.5", "two independent power laws", "could not be confirmed", "no extracted N_ot or N_it point at 10 krad", "in Fig. 4d"],
 4: ["1 V", "503", "2026-11-25", "consistent with", "no endurance count", "much longer than the PPF decay time", "gateless 1T-DRAM", "ten-year values from the extrapolation line", "0.31 eV", "1.4×10^5", "cannot exceed 2", "6.7 times", "PPX-C", "W47 item 5", "W46 item 4", "accepted-manuscript", "CC BY-NC-ND 4.0", "lower bounds only", "the reverse of the NAND criterion", "5.0%", "deposition run", "paired-pulse facilitation", "C_gt", "DPP-DTT", "mobile ions"],
 5: ["403", "no number at all", "charged defects", "does not identify them as oxygen vacancies", "no resolvable change", "δ_min", "g·f_0", "12%", "9.2%", "not confirmed on the publisher's page", "129(21), 212902", "W47 item 2", "W45 item 3", "fluorine-treated", "+0.233 and −0.178", "saturates", "unstressed arm", "reference films", "no systematic phase transformation", "Leakage and imprint are not mentioned", "W47 item 3", "2026-11-23", "higher-field pulses"],
}
sqz = lambda s: re.sub(r"\s+", "", s)
pi = {k: sqz(plain(v)) for k, v in items.items()}
missing = [(k, z) for k, qs in quoted.items() for z in qs if not any(sqz(w) in pi[k] for w in z.split("|"))]
print("[5] quoted strings:", sum(map(len, quoted.values())), "missing:", missing); ck("quoted", not missing)
# [6] pairing
for nm, part in [("page", page), ("head", head), ("tail", tail)]:
    tg = re.findall(r'<p(?: class="[^"]*")? lang="(ko|en)"', part); npp = len(re.findall(r"<p[\s>]", part))
    print("[6]", nm, len(tg) // 2, "pairs; p without lang:", npp - len(tg), ck("pairs " + nm, tg == ["ko", "en"] * (len(tg) // 2)))
num = lambda s: sorted(re.findall(r"\d+(?:\.\d+)?", plain(s)))
for ko, en in re.findall(r'<p(?: class="[^"]*")? lang="ko">(.*?)</p>\s*<p(?: class="[^"]*")? lang="en">(.*?)</p>', head + tail, flags=re.S):
    if num(ko) != num(en): print("[6] number difference:", plain(ko)[:46], "| ko only", [n for n in sorted(set(num(ko))) if num(ko).count(n) > num(en).count(n)], "| en only", [n for n in sorted(set(num(en))) if num(en).count(n) > num(ko).count(n)])
# [7] nesting, ids, contents, cells
class Ps(HTMLParser):
    def __init__(s): super().__init__(); s.st, s.err = [], []
    def handle_starttag(s, tag, at):
        if tag not in ("meta", "link", "br", "hr", "img"): s.st.append(tag)
    def handle_endtag(s, tag):
        if s.st and s.st[-1] == tag: s.st.pop()
        else: s.err.append((tag, s.st[-2:], s.getpos()))
p = Ps(); p.feed(page); ids = re.findall(r'\bid="([^"]+)"', page); toc = re.findall(r'<a href="#([^"]+)"', head.split("</aside>")[0])
dup = sorted({i for i in ids if ids.count(i) > 1})
print("[7] nesting", p.err[:5], p.st, "; duplicate ids", dup, "; contents", len(toc), ck("structure", not p.err and not p.st and not dup and [i for i in ids if i in toc] == toc))
bad = []
for n, tb in enumerate(re.findall(r"<table.*?</table>", page, flags=re.S)):
    cc = {len(re.findall(r"<t[dh][\s>]", w)) for w in re.findall(r"<tr>(.*?)</tr>", tb, flags=re.S)}
    if len(cc) != 1: bad.append((n, cc))
print("[7] tables with uneven rows:", bad); ck("cells", not bad)
# [8] supplementary tables
hs = re.findall(r"<h[23][^>]*>\s*(?:<[^>]+>)*Supplementary Table (\d+)", page); print("[8]", hs, ck("supp", hs == [str(k) for k in range(1, 7)]))
refs = {k: sorted(set(re.findall(r"Supplementary Table (\d)", plain(v)))) for k, v in items.items()}; print("[8] references inside items", refs, ck("supp refs", all(v == [str(k)] for k, v in refs.items())))
# [9] forbidden strings and grade letters
forbid = [r"[wW]4\d-[sS]\d", r"\bS\d", r"sources\.yaml", r"\.md\b", r"\.py\b", r"[A-Z]:\\", r"/Users/", r"scratchpad", r"quarantine", r"Claude", r"Opus", r"GPT", r"Codex", r"pdftotext", r"PyMuPDF", r"\bPASS\b", r"WebFetch",
          r"aec1ea", r"aisy", r"geometric component", r"_\{", r"\^\{", "¦", r" // ", r"@@", r"gh\.park", r"2026-W47", r"2026-W49", r"</?content>", r"(?:등급|[Gg]rades?)\s*[:=]?\s*(?![ABCD]\b)[A-Z]\b"]
for nm, part in [("head+tail", head + tail)] + [(f"i{k}", v) for k, v in items.items()]:
    h = {f: len(re.findall(f, plain(part))) for f in forbid if re.search(f, plain(part))}; h.update({"</content>": 1} if "</content>" in part or "</invoke>" in part else {}); print("[9]", nm, h); ck("forbidden " + nm, not h)
# [9b] dates, review status, conditional wording (round 1 fixes)
ht = plain(head + tail); allp = plain(page)
print("[9b] status KO/EN", ht.count("독립 검수 1차 FAIL(2026-12-25), 지적 반영 후 재확인 대기"), len(re.findall(r"[Ff]irst independent review FAIL \(2026-12-25\); findings addressed, re-check pending", ht)),
      ck("status", ht.count("독립 검수 1차 FAIL(2026-12-25), 지적 반영 후 재확인 대기") >= 5 and not re.search(r"독립 검수 전|before independent review", ht)))
stale = ["2026-12-26", "not received", "받지 않았습니다. 공개", "17–40 ms later", "재현되지 않습니다", "cannot both come from one trap population", "is not sufficient", "no measured point at 10 krad"]
print("[9b] stale wording:", [z for z in stale if z in allp], ck("stale", not any(z in allp for z in stale)))
# [10] DOI links
dois = sorted(set(re.findall(r'href="https://doi\.org/([^"]+)"', tail.split('id="sources"')[-1])))
print("[10]", len(dois), dois, ck("doi", len(dois) == 5 and all(sum(d in v for v in items.values()) >= 1 for d in dois)))
print("FAILED:", fail if fail else "none")
sys.exit(1 if fail else 0)
