# W47 report-level (head/synthesis) checks. Not published as page text. Run: venv_sympy python -I synth_checks.py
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
lo, hi = dt.date(2026, 11, 16), dt.date(2026, 11, 22)
on = {1: dt.date(2026, 11, 20), 2: dt.date(2026, 11, 17), 3: dt.date(2026, 11, 16), 4: dt.date(2026, 11, 18)}
kst = {1: dt.date(2026, 11, 20), 2: dt.date(2026, 11, 18), 3: dt.date(2026, 11, 17), 4: dt.date(2026, 11, 19)}
i5, iss = dt.date(2026, 8, 15), dt.date(2026, 12, 25)
print("[1]", lo, hi, ck("window", lo.isocalendar()[:2] == hi.isocalendar()[:2] == (2026, 47) and lo.weekday() == 0 and hi.weekday() == 6
      and all(lo <= d <= hi for m in (on, kst) for d in m.values())), "; item 5 days before window:", (lo - i5).days, "; issue days after end:", (iss - hi).days)
ck("days", (lo - i5).days == 93 and (iss - hi).days == 33)

# [2] single layer
Qp, eps, r, a, t, V, x = sp.symbols("Qp epsilon r a t V x", positive=True)
dV = sp.integrate(Qp / (2 * sp.pi * eps * r), (r, a, a + t)); Q = sp.solve(sp.Eq(dV, V), Qp)[0]
inn = sp.simplify((Q / (2 * sp.pi * eps * a) / (V / t)).subs(t, x * a)); out = sp.simplify((Q / (2 * sp.pi * eps * (a + t)) / (V / t)).subs(t, x * a))
print("[2]", ck("single", sp.simplify(inn - x / sp.log(1 + x)) == 0 and sp.simplify(out - x / ((1 + x) * sp.log(1 + x))) == 0),
      inn, out, "; x=1/2:", sp.N(inn.subs(x, R(1, 2)), 4), sp.N(out.subs(x, R(1, 2)), 4), "; x=1:", sp.N(inn.subs(x, 1), 4), "; limits:", sp.limit(inn, x, 0), sp.limit(out, x, 0))

# [3],[4] ferroelectric stack at V=0, no free charge
P, tI, tF, eI, eF, r0, e0 = sp.symbols("P t_I t_F e_I e_F r_0 epsilon_0", positive=True); EI, EF, K = sp.symbols("E_I E_F K", real=True)
pl = sp.solve([EI * tI + EF * tF, e0 * eI * EI - e0 * eF * EF - P], [EI, EF], dict=True)[0]
den = e0 * (eI * tF + eF * tI)
print("[3] planar", ck("planar", sp.simplify(pl[EI] - P * tF / den) == 0 and sp.simplify(pl[EF] + P * tI / den) == 0))
def coax(inside):
    t1, t2 = (tI, tF) if inside else (tF, tI)
    b, c = r0 + t1, r0 + t1 + t2
    f = lambda rr: (K / rr - P) / (e0 * eF); g = lambda rr: K / (e0 * eI * rr)
    lnF = lambda p, q: (K * sp.log(q / p) - P * (q - p)) / (e0 * eF); lnI = lambda p, q: K * sp.log(q / p) / (e0 * eI)
    p, q = sp.symbols("p q", positive=True)
    assert sp.simplify(sp.diff(lnF(p, q), q) - f(q)) == 0 and lnF(p, p) == 0 and sp.simplify(sp.diff(lnI(p, q), q) - g(q)) == 0 and lnI(p, p) == 0
    eq = lnI(r0, b) + lnF(b, c) if inside else lnF(r0, b) + lnI(b, c)
    Ks = sp.solve(eq, K)[0]
    res = sp.simplify(eq.subs(K, Ks))
    vals = (g(r0), f(b), f(c)) if inside else (g(b), f(r0), f(b))
    return Ks, res, [w.subs(K, Ks) for w in vals]
Ki, res_i, vi = coax(True); Ko, res_o, vo = coax(False)
bb, cc = r0 + tI, r0 + tI + tF
printed = P * (cc - bb) / ((eF / eI) * sp.log(bb / r0) + sp.log(cc / bb))
print("[3] coax potential residuals", res_i, res_o, "; printed K:", ck("K", sp.simplify(Ki - printed) == 0 and res_i == 0 and res_o == 0))
it2 = {tI: 1, tF: 10, eI: 9, eF: 30}
for nm, vv in (("inside", vi), ("outside", vo)):
    lim = [sp.limit(sp.simplify(w / q).subs(it2), r0, sp.oo) for w, q in zip(vv, (pl[EI], pl[EF], pl[EF]))]
    print("[3] planar limit,", nm, lim, ck("limit " + nm, lim == [1, 1, 1]))
print("[3] unit of P/eps0:", u.convert_to(u.coulomb / u.meter**2 / (u.farad / u.meter), u.volt / u.meter))
E0 = R("8.8541878128e-12"); MV = 10**8
e2 = pl[EI].subs({P: R("0.163"), tI: 1, tF: 10, eI: 9, eF: 30, e0: E0}) / MV; e2f = pl[EF].subs({P: R("0.163"), tI: 1, tF: 10, eI: 9, eF: 30, e0: E0}) / MV
e3 = pl[EI].subs({P: 1, tI: 4, tF: 10, eI: 20, eF: 20, e0: E0}) / MV; e3s = 1 / (20 * E0) / MV
print("[3] E_I MV/cm: item 2 inputs", sp.N(e2, 4), "(E_F", sp.N(e2f, 3), ") ; item 3 inputs V=0", sp.N(e3, 4), "; item 3 with E_F=0", sp.N(e3s, 4),
      ck("fields", near(e2, 15.3, .06) and near(e3, 40.3, .06) and near(e3s, 56.5, .06)))
want = {"inside": [(1.10, 1.19, 1.35, 1.63), (.77, .58, .28, -.13), (1.36, 1.62, 1.97, 2.37)], "outside": [(.93, .87, .79, .69), (.58, .19, -.54, -1.84), None]}
for nm, vv in (("inside", vi), ("outside", vo)):
    for j, (w, q) in enumerate(zip(vv, (pl[EI], pl[EF], pl[EF]))):
        got = [float(sp.N((w / q).subs(it2).subs(r0, k * 11))) for k in (4, 2, 1, R(1, 2))]
        ok = want[nm][j] is None or all(abs(g - z) < .0065 for g, z in zip(got, want[nm][j]))
        print("[4] interlayer", nm, ("E_I inner", "E_F inner", "E_F outer")[j], [round(g, 3) for g in got], ck(f"ratio {nm} {j}", ok))

gg = lambda rr, Kx: Kx / (e0 * eI * rr)
for nm, Kx, rr, w in (("inside, outer face", Ki, r0 + tI, 1.24), ("outside, outer face", Ko, r0 + tI + tF, .756)):
    got = float(sp.N((gg(rr, Kx) / pl[EI]).subs(it2).subs(r0, 11)))
    print("[4b] interlayer", nm, "r0 = 11 (stack thickness 11): E_I", round(got, 3), ck("outer " + nm, near(got, w, .0055)))
print("[4c] P -> -P reverses every field, ratios unchanged:", ck("sign", all(sp.simplify(z.subs(P, -P) + z) == 0 for z in vi + vo + [pl[EI], pl[EF]])))
lim = sp.solve(sp.Eq(1 - x * R(450, 1400), R(1, 2)), x)[0]
print("[4d] item 4 bound: rho=1", round(float(1 - R(450, 1400)), 3), "rho=2", round(float(1 - 2 * R(450, 1400)), 3), "; above 1/2 for rho <", lim, round(float(lim), 3), ck("item4", near(lim, 1.556, .001)))

# [5],[6]
y10 = 10 * R("365.25") * 86400
d3, d5 = sp.log(y10 / 50000, 10), sp.log(y10 / 10000, 10)
print("[5] decades to 10 y: from 5e4 s", sp.N(d3, 3), "; from 1e4 s", sp.N(d5, 3), ck("decades", near(d3, 3.8, .005) and near(d5, 4.5, .005)))
rat = {"47/48": (R(47, 48), .979), "42.8/17.6": (R("42.8") / R("17.6"), 2.43), "1400/450": (R(1400, 450), 3.11), "5/4.5": (5 / R("4.5"), 1.11), "6/4.5": (6 / R("4.5"), 1.33),
       "10/8.1": (10 / R("8.1"), 1.23), "10/12.8": (10 / R("12.8"), .78), "10/15.5": (10 / R("15.5"), .65)}
print("[6]", {k: round(float(v), 3) for k, (v, _) in rat.items()}, ck("ratios", all(near(v, w, .0055) for v, w in rat.values())))

# joined page
rd = lambda n: open(os.path.join(HERE, n), encoding="utf-8").read()
head, tail = rd("report_head.html"), rd("report_tail.html"); items = {k: rd(f"i{k}.html") for k in range(1, 6)}
page = head + "".join(items.values()) + tail
def plain(s):
    s = re.sub(r"<sub>(.*?)</sub>", r"_\1", s, flags=re.S); s = re.sub(r"<sup>(.*?)</sup>", r"^\1", s, flags=re.S)
    return re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", " ", s)).replace("\u00a0", " "))
# [7] looked up with all white space removed (tag boundaries add spaces)
quoted = {
 1: ["2.33", "2.84%", "4.2 TOPS/W", "360 ns", "550 ns", "95.96%", "76.57%", "98%", "47", "24M", "11M", "282ns", "243ns", "321 and 282 ns", "3.95%", "4.1%", "28K/mm^2", "101K", "12 times", "orders of magnitude",
     "W45 item 1", "W46 item 1", "W44 item 3", "charge-retention", "2026-12-03", "4-bit line", "UNKNOWN", "16 levels", "unprogrammed reference block", "√N_a", "5-page"],
 2: ["4.13", "0.059", "10^9", "10^7", "77–80 pF", "∼3 pF", "1.2–1.3 nJ", "1 pJ", "6.3×10^4 s", "28%", "45%", "2.4", "+12 ± 2%", "+17 ± 3%", "below 8%", "all metrics", "15 MV/cm", "16.3", "W44 item 2", "W46 item 5",
     "15-page", "10 pulses", "Monte Carlo", "4×4", "4×8", "Self-heating", "factor of 100", "E_a"],
 3: ["35.6", "37.1", "283", "26 × 26", "194", "871", "4.5 V", "5 × 10^4 s", "60.8", "232", "0.78", "10 % of the sneak sum", "48–86 %", "56 MV/cm", "upper bound", "35-page", "seven|7 pages", "This Work", "about 82", "about 40",
     "W44 item 2", "W45 item 3", "W46 item 3", "non-ferroelectric", "3.8", "co-founded", "8-byte", "128 × 128", "read disturb", "10^3 s"],
 4: ["41.5", "31", "1.7", "15 °C", "1400", "450", "39.5 ps", "3–5%", "ICSEE 2026", "3-page", "compounding", "case 1", "hot/hot", "cool/hot", "16 nm", "3.1", "self-heating", "68%", "36%", "1.56", "flip-flop aging"],
 5: ["5.0", "8.7", "9.3", "+3.37", "+2.40", "2.25", "13 of the 14", "78%", "65%", "14.47", "12.0", "8.1–10.7 V", "3×10^−6", "1.1–1.4×10^−7", "1.64", "1.50×10^13", "9–10%", "6.8 V", "1.47", "1.87", "1.25", "1.13",
     "n = 3", "n = 15", "25 °C", "W45 item 3", "4.5 decades", "2026-08-15", "PMC13515094", "17(8), 965", "grain-boundary", "deposition run", "CC BY 4.0", "10^4 cycles", "normal accumulation", "134 pF"],
}
sq = lambda s: re.sub(r"\s+", "", s)
pi = {k: sq(plain(v)) for k, v in items.items()}
missing = [(k, q) for k, qs in quoted.items() for q in qs if not any(sq(z) in pi[k] for z in q.split("|"))]
print("[7] quoted strings:", sum(map(len, quoted.values())), "missing:", missing); ck("quoted", not missing)
# [8] pairing
for nm, part in [("page", page), ("head", head), ("tail", tail)]:
    tg = re.findall(r'<p(?: class="[^"]*")? lang="(ko|en)"', part); np = len(re.findall(r"<p[\s>]", part))
    print("[8]", nm, len(tg) // 2, "pairs; p without lang:", np - len(tg), ck("pairs " + nm, tg == ["ko", "en"] * (len(tg) // 2)))
# numerals that differ inside a ko/en pair of head/tail (printed for reading by eye)
num = lambda s: sorted(re.findall(r"\d+(?:\.\d+)?", plain(s)))
for ko, en in re.findall(r'<p(?: class="[^"]*")? lang="ko">(.*?)</p>\s*<p(?: class="[^"]*")? lang="en">(.*?)</p>', head + tail, flags=re.S):
    if num(ko) != num(en): print("[8] number difference:", plain(ko)[:50], "| ko only", [n for n in num(ko) if num(ko).count(n) > num(en).count(n)], "| en only", [n for n in num(en) if num(en).count(n) > num(ko).count(n)])
# [9] nesting, ids, contents, cells
class Ps(HTMLParser):
    def __init__(s): super().__init__(); s.st, s.err = [], []
    def handle_starttag(s, tag, at):
        if tag not in ("meta", "link", "br", "hr", "img"): s.st.append(tag)
    def handle_endtag(s, tag):
        if s.st and s.st[-1] == tag: s.st.pop()
        else: s.err.append((tag, s.st[-2:], s.getpos()))
p = Ps(); p.feed(page); ids = re.findall(r'\bid="([^"]+)"', page); toc = re.findall(r'<a href="#([^"]+)"', head.split("</aside>")[0])
dup = sorted({i for i in ids if ids.count(i) > 1})
print("[9] nesting", p.err[:5], p.st, "; duplicate ids", dup, "; contents", len(toc), ck("structure", not p.err and not p.st and not dup and [i for i in ids if i in toc] == toc))
bad = []
for n, tb in enumerate(re.findall(r"<table.*?</table>", head + tail, flags=re.S)):
    c = {len(re.findall(r"<t[dh][\s>]", w)) for w in re.findall(r"<tr>(.*?)</tr>", tb, flags=re.S)}
    if len(c) != 1: bad.append((n, c))
print("[9] tables with uneven rows:", bad); ck("cells", not bad)
# [10] supplementary tables
hs = re.findall(r"<h[23][^>]*>\s*(?:<[^>]+>)*Supplementary Table (\d+)", page); print("[10]", hs, ck("supp", hs == [str(k) for k in range(1, 7)]))
# [11] forbidden strings
forbid = [r"[wW]4\d-[sS]\d", r"\bS\d\b", r"sources\.yaml", r"\.md\b", r"\.py\b", r"[A-Z]:\\", r"/Users/", r"scratchpad", r"quarantine", r"Claude", r"Opus", r"GPT", r"Codex", r"pdftotext", r"PyMuPDF", r"\bPASS\b", r"WebFetch",
          r"aec415", r"aec0c5", r"aebef3", r"70730", r"_\{", r"\^\{", "¦", r" // ", r"@@", r"gh\.park", r"2026-W46", r"2026-12-22"]
for nm, part in [("head+tail", head + tail)] + [(f"i{k}", v) for k, v in items.items()]:
    h = {f: len(re.findall(f, plain(part))) for f in forbid if re.search(f, plain(part))}; print("[11]", nm, h); ck("forbidden " + nm, not h)
# [12] DOI links
dois = sorted(set(re.findall(r'href="https://doi\.org/([^"]+)"', tail.split('id="sources"')[-1])))
print("[12]", len(dois), dois, ck("doi", len(dois) == 5 and all(sum(d in v for v in items.values()) >= 1 for d in dois)))
print("FAILED:", fail if fail else "none")
sys.exit(1 if fail else 0)
