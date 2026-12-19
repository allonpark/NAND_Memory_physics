# W45 report-level (head/synthesis) checks. Not published. Run: venv_sympy python -I synth_checks.py
# Re-checks only numbers/relations that the head/tail quote from the items, the window classification,
# and mechanical properties of the assembled page (head + i1..i5 + tail). No new physical number is produced.
# pint/uncertainties are not installed in this venv; units use sympy.physics.units. No uncertainty propagation:
# the synthesis adds no measured input (item-level propagation is in the items' own tables).
import datetime as dt
import html as htmlmod
import os
import re
import sys
import sympy as sp
sys.stdout.reconfigure(encoding="utf-8")
from sympy.physics import units as u
from sympy.physics.units import elementary_charge, boltzmann_constant, vacuum_permittivity

HERE = os.path.dirname(os.path.abspath(__file__))
print("sympy", sp.__version__)

# [1] ISO 2026-W45 window, classification from the online dates in the verification record
assert dt.date(2026, 11, 2).isocalendar()[:2] == (2026, 45) and dt.date(2026, 11, 2).weekday() == 0
assert dt.date(2026, 11, 8).isocalendar()[:2] == (2026, 45) and dt.date(2026, 11, 9).isocalendar()[1] == 46
lo, hi = dt.date(2026, 11, 2), dt.date(2026, 11, 8)
online = {1: dt.date(2026, 11, 3), 2: dt.date(2026, 11, 3), 3: dt.date(2026, 11, 4),
          4: dt.date(2026, 11, 5), 5: dt.date(2026, 3, 12)}  # item 5: arXiv v1 (journal online date UNKNOWN)
cls = {k: ("new_this_week" if lo <= d <= hi else "archive_gap") for k, d in online.items()}
print("[1] window", lo, "..", hi, "->", cls)
assert [cls[k] for k in (1, 2, 3, 4)] == ["new_this_week"] * 4 and cls[5] == "archive_gap"
access = {1: "full_text (Article in Press)", 2: "full_text (arXiv v1)", 3: "full_text (VOR)",
          4: "abstract_only", 5: "full_text (arXiv v1)"}
print("[1] full_text", sum(v.startswith("full_text") for v in access.values()), "/ 5 ; abstract_only",
      sum(v == "abstract_only" for v in access.values()), "/ 5")
for label, d in (("search/verify 2026-11-19", dt.date(2026, 11, 19)), ("search/verify 2026-11-20", dt.date(2026, 11, 20)),
                 ("items written 2026-12-08", dt.date(2026, 12, 8)), ("issue date 2026-12-20", dt.date(2026, 12, 20))):
    print("[1]", label, "is", (d - hi).days, "days after window end")

# [2] single coaxial layer vs planar V/t (common background of items 1-5), symbolic, as in the W44 synthesis
Qp, eps, r, rin, t, V = sp.symbols("Qp epsilon r r_in t V", positive=True)
x = sp.symbols("x", positive=True)
E = Qp / (2 * sp.pi * eps * r)
dV = sp.integrate(E, (r, rin, rin + t))
Qsol = sp.solve(sp.Eq(dV, V), Qp)[0]
gin = sp.simplify((E.subs({Qp: Qsol, r: rin}) / (V / t)).subs(t, x * rin))
gout = sp.simplify((E.subs({Qp: Qsol, r: rin + t}) / (V / t)).subs(t, x * rin))
print("[2] dV =", sp.simplify(dV), "; E(r_in)/(V/t) =", gin, "; E(r_out)/(V/t) =", gout)
f1 = x - sp.log(1 + x); f2 = sp.log(1 + x) - x / (1 + x)
assert f1.subs(x, 0) == 0 and f2.subs(x, 0) == 0
assert sp.simplify(sp.diff(f1, x) - x / (1 + x)) == 0 and sp.simplify(sp.diff(f2, x) - x / (1 + x) ** 2) == 0
print("[2] x - ln(1+x) > 0 and ln(1+x) - x/(1+x) > 0 for x > 0  =>  E(r_in) > V/t > E(r_out); planar limit",
      sp.limit(gin, x, 0), sp.limit(gout, x, 0))
q_unit = u.coulomb / u.meter; e_unit = u.farad / u.meter
print("[2] units E:", u.convert_to(q_unit / (e_unit * u.meter), u.volt / u.meter), "; dV:", u.convert_to(q_unit / e_unit, u.volt))

# [3] the same function g(x) = ln(1+x)/x appears in items 2, 3 and 4 with different meanings
g = sp.log(1 + x) / x
print("[3] g(x)=ln(1+x)/x at x=0.1,0.5,1,2:", [sp.N(g.subs(x, v), 4) for v in (sp.Rational(1, 10), sp.Rational(1, 2), 1, 2)],
      "(item 2 C11: 0.953, 0.811, 0.693; item 4 lambda ratio 0.8109, 0.6931, 0.5493; item 3 g_IL)")
a_, b_ = sp.symbols("a b", positive=True)
gIL = sp.log(1 + a_) / a_; gFE = sp.log((1 + a_ + b_) / (1 + a_)) / b_
print("[3] item 3 example a=0.2, b=0.5: g_FE =", sp.N(gFE.subs({a_: sp.Rational(1, 5), b_: sp.Rational(1, 2)}), 4),
      ", 1/(1+a) =", sp.N(1 / (1 + sp.Rational(1, 5)), 4), ", g_IL =", sp.N(gIL.subs(a_, sp.Rational(1, 5)), 4))
# g_IL > 1/(1+a) is f2(a) > 0 (above); g_FE < 1/(1+a) is ln(1+y)/y < 1 with y = b/(1+a), i.e. f1(y) > 0
y = sp.symbols("y", positive=True)
assert sp.simplify(gFE * (1 + a_) - (sp.log(1 + y) / y).subs(y, b_ / (1 + a_))) == 0
print("[3] g_FE*(1+a) == ln(1+y)/y with y=b/(1+a): True -> g_FE < 1/(1+a) < g_IL < 1 for all a, b > 0")

# [4] item 4 and item 5 lever-arm functions are identical (x = t/r_ch, s = u = relative position from channel side)
s_, rch, tt, uu = sp.symbols("s r_ch t_ox u", positive=True)
w4 = sp.log((1 + x) / (1 + x * s_)) / sp.log(1 + x)
w5 = sp.log((rch + tt) / (rch + uu * tt)) / sp.log((rch + tt) / rch)
diff45 = sp.simplify(sp.expand_log(w5.subs({tt: x * rch, uu: s_}), force=True) - sp.expand_log(w4, force=True))
print("[4] w_item5(r_ch, t=x*r_ch, u=s) - w_item4(x, s) simplifies to", diff45)
assert diff45 == 0
print("[4] x = 1 (r_ch/t = 1): w =", [sp.N(w4.subs({x: 1, s_: v}), 4) for v in (sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4))],
      "vs planar 0.75, 0.5, 0.25 (item 4 table 0.6781/0.4150/0.1926; item 5 C11 0.678/0.415/0.193)")
print("[4] r_ch/t = 5 (x = 1/5): w =", [sp.N(w4.subs({x: sp.Rational(1, 5), s_: v}), 3) for v in (sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4))],
      "(item 5: 0.732, 0.477, 0.233); limit x->0:", sp.limit(w4, x, 0))
print("[4] d w/ds at s=0:", sp.simplify(sp.diff(w4, s_).subs(s_, 0)), "= -x/ln(1+x) (item 4: slope steeper by x/ln(1+x))")
# w < 1 - s for 0 < s < 1: 1 - w = ln(1+xs)/ln(1+x) > s because h(s) = ln(1+xs) - s ln(1+x) is concave with h(0) = h(1) = 0
h = sp.log(1 + x * s_) - s_ * sp.log(1 + x)
assert sp.simplify(h.subs(s_, 0)) == 0 and sp.simplify(h.subs(s_, 1)) == 0
assert sp.simplify(sp.diff(h, s_, 2) + x**2 / (1 + x * s_) ** 2) == 0
print("[4] h(s)=ln(1+xs)-s ln(1+x): h(0)=h(1)=0, h''=-x^2/(1+xs)^2 < 0  =>  w_coax < 1 - s on 0 < s < 1")
# equal areal charge sigma at r_in (single layer): coax/planar dV = ln(1+x)/x; equal voltage: field ratio is its reciprocal
sig = sp.symbols("sigma", positive=True)
dV_coax = (2 * sp.pi * rin * sig) / (2 * sp.pi * eps) * sp.log(1 + t / rin)
ratio_sigma = sp.simplify((dV_coax / (sig * t / eps)).subs(t, x * rin))
print("[4] equal sigma at r_in: dV_coax/dV_planar =", ratio_sigma, "; product with E(r_in)/(V/t):", sp.simplify(ratio_sigma * gin))
assert sp.simplify(ratio_sigma * gin) == 1
# [4b] review round 1 (m1): basis of the lever-arm statement. w4 is normalized on the same Q' (charge per unit length).
# On the same areal density sigma, a sheet at r_t = r_in(1+xs) carries Q' = 2 pi r_t sigma, so the weight relative to an
# interface sheet of the same sigma is (1+xs) w4, and the absolute coax/planar shift is (1+xs) ln((1+x)/(1+xs))/(x(1-s)).
w_sig = (1 + x * s_) * w4
abs_sig = (1 + x * s_) * sp.log((1 + x) / (1 + x * s_)) / (x * (1 - s_))
v11 = {x: 1, s_: sp.Rational(1, 2)}
print("[4b] x=1, s=1/2: same-Q' weight w =", sp.N(w4.subs(v11), 4), "< 0.5 ; same-sigma weight (1+xs)w =",
      sp.N(w_sig.subs(v11), 4), "> 0.5 ; absolute same-sigma coax/planar shift =", sp.N(abs_sig.subs(v11), 4), "< 1")
assert w_sig.subs(v11) > sp.Rational(1, 2) and abs_sig.subs(v11) < 1
print("[4b] limit x->0 of (1+xs)w and of the absolute ratio:", sp.limit(w_sig, x, 0), ",", sp.limit(abs_sig, x, 0))

# [5] item 1 numbers quoted in the synthesis (arithmetic only)
kB = sp.Rational("8.617333262e-5")  # eV/K (CODATA, exact by SI 2019 definition)
AF = sp.Rational(720) / sp.Rational("2.64")
Ea = kB * sp.log(AF) / (1 / sp.Rational("298.15") - 1 / sp.Rational("343.15"))
print("[5] item 1: AF =", sp.N(AF, 4), "; conditional Arrhenius Ea =", sp.N(Ea, 4), "eV ; 24 comparisons = 6 x 4 =", 6 * 4)
print("[5] item 1: default/interp 4.512/0.350 =", sp.N(sp.Rational("4.512") / sp.Rational("0.350"), 3),
      "; source reuse/interp PE10000/T6 2.519/0.705 =", sp.N(sp.Rational("2.519") / sp.Rational("0.705"), 3))

# [6] item 3 numbers quoted (criterion current, 0 V current ratio, extrapolation span, nominal planar field)
Icrit = sp.Rational(1, 10**7) * 40 / 10
print("[6] item 3: I_crit =", sp.N(Icrit * 10**6), "uA ; 0.8 uA / I_crit =", sp.Rational(8, 10) / (Icrit * 10**6),
      "; 34/0.8 =", sp.N(sp.Rational(34) / sp.Rational(8, 10), 3))
ten_y = 10 * sp.Rational("365.25") * 86400
print("[6] item 3: 10 y =", sp.N(ten_y, 4), "s ; decades beyond 1e5 s =", sp.N(sp.log(ten_y / 10**5, 10), 3),
      "; 6.5 V / 11.5 nm =", sp.N(sp.Rational("6.5") / sp.Rational("11.5e-7") / 10**6, 4), "MV/cm")

# [7] item 4 illustrative numbers quoted (kT/q, lambda grid, shallow/deep boundary width)
kTq300 = u.convert_to(boltzmann_constant * 300 * u.kelvin / elementary_charge, u.volt)
kTq = sp.N(kTq300 / u.volt)
lam = [sp.N(kTq / (Es * 10**6) * 1e7, 3) for Es in (sp.Rational(3, 10), 1, 3)]  # V / (V/cm) -> cm -> nm
print("[7] item 4: kT/q(300 K) =", sp.N(kTq * 1000, 5), "mV ; lambda at 0.3, 1, 3 MV/cm =", lam, "nm ; 2 ln 9 =",
      sp.N(2 * sp.log(9), 4), "; kT ln(10,100,1000) at 300 K =", [sp.N(kTq * sp.log(10**k), 3) for k in (1, 2, 3)], "eV")

# [8] item 5 numbers quoted (temperature, Arrhenius ratios as conditional, fully-charged planar bound)
kT398 = kB * sp.Rational("398.15")
print("[8] item 5: 398.15 K =", sp.N(sp.Rational("398.15") - sp.Rational("273.15")), "degC ; kT =", sp.N(kT398 * 1000, 4),
      "meV ; exp(0.12/kT) =", sp.N(sp.exp(sp.Rational("0.12") / kT398), 3),
      "; 0.87 eV step 398.15->300 K slower by", sp.N(sp.exp(sp.Rational("0.87") / kB * (1 / sp.Rational(300) - 1 / sp.Rational("398.15"))), 3))
qN = elementary_charge * sp.Rational("8e17") / u.centimeter**3
bound = u.convert_to(qN * (u.nanometer) ** 2 / (2 * sp.Rational("3.9") * vacuum_permittivity), u.volt)
print("[8] item 5: q N_T (1 nm)^2/(2*3.9*eps0) =", sp.N(bound / u.volt, 4), "V per nm^2 ; x4 =", sp.N(4 * bound / u.volt * 1000, 3),
      "mV ; x9 =", sp.N(9 * bound / u.volt * 1000, 3), "mV ; N_T ratios", sp.Rational(21, 14), sp.N(sp.Rational(80, 21), 3), "; 8e17/1e16 =", 80)

# [9] item 2 numbers quoted
M = sp.Rational("60.083"); NA = sp.Rational("6.02214076e23"); rho = sp.Rational("2.26")
Vcell = 64 * M / (NA * rho)  # cm^3
print("[9] item 2: cell volume =", sp.N(Vcell * 1e24, 4), "A^3 ; 9.1e18 x V =", sp.N(sp.Rational("9.1e18") * Vcell, 3),
      "per cell ; x200 =", sp.N(200 * sp.Rational("9.1e18") * Vcell, 3), "; 133/174 =", sp.N(sp.Rational(133, 174) * 100, 3),
      "% ; 189/195 =", sp.N(sp.Rational(189, 195) * 100, 3), "% ; 1 of 185 one-electron traps breaks a bond")

# ---------------- mechanical checks on the assembled page ----------------
def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return fh.read()

head, tail = read("report_head.html"), read("report_tail.html")
items = {k: read(f"i{k}.html") for k in range(1, 6)}
page = head + "".join(items[k] for k in range(1, 6)) + tail

def plain(s):
    s = re.sub(r"<sub>(.*?)</sub>", r"_\1", s, flags=re.S)
    s = re.sub(r"<sup>(.*?)</sup>", r"^\1", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    s = htmlmod.unescape(s)
    return re.sub(r"\s+", " ", s)

# [10] numbers quoted in head/tail must occur in the cited item's text
quoted = {
    1: ["83.0%", "42.1%", "all 24", "1.099 eV", "0.327", "B = 16", "−22.9%", "Micron B17A", "P/E 5000", "10000",
        "2.64 h", "70 °C", "1.27–1.41", "17.98%", "24 pages", "2/6", "99.62–99.97%", "Fig. 8",
        "within 5%", "3.6배(T6), 4.5배(T11)", "6→11", "3/8", "143", "Holm", "ten times", "five seeds", "[35]", "pseudoreplication"],
    2: ["185 of 200", "174", "3.1–4.3 eV", "195", "136", "97%", "BL_c ≈ 2.03 Å", "5 of 174", "60%", "35%", "1 of 185",
        "0 K", "9.1×10^18", "4.4×10^19", "four", "five", "133 of 174", "3.7", "4.7", "6.4 eV",
        "Eq. (9)", "NMP", "TDDS", "five negative", "page 19", "page 27", "h = 2.49", "page 16", "page 58",
        "possible abbreviation", "0.77–0.89", "1.17×", "1.233, 1.443, 1.820"],
    3: ["+0.5 V", "1.1 to 1.6 V", "×40", "0.4 μA", "0.8 μA", "−0.05 V", "−0.16 V", "−0.07 ± 0.02 V", "10^5 s", "3.5 decades", "+4 V",
        "5.65 MV/cm", "0.697", "0.912", "1.08×10^13", "ten devices", "25 °C", "+0.11 V", "5×10^4 s", "0.05 V", "±0.6 decade", "+0.26 V", "+0.17 V",
        "0.28", "0.36", "1.67", "2.21", "130", "anti-clockwise", "W42 item 2", "W44 item 2", "C9a", "C9b"],
    4: ["acceptor-like", "channel entrance", "JFET", "shallow", "deep", "no numerical result", "0.86, 0.26, 0.086 nm",
        "25.85 mV", "4.4 kT", "0.060, 0.119, 0.179 eV", "0.415 vs 0.500", "HTTP 403",
        "W37", "W42 item 5", "ΔE*", "gamma", "pulsed", "0.62", "0.86", "same Q′", "kT ln(N_A/p_0)"],
    5: ["8×10^17", "1.4×10^17", "2.1×10^17", "398.15 K", "4.7 MV/cm", "0.87 eV", "0.99 eV", "[52]", "[53]",
        "first two", "V·m^2", "[103]–[106]", "0.678, 0.415, 0.193", "1.856", "7.4 mV", "16.7 mV", "about 80 times",
        "4.0×10^3", "33", "26-page", "on request", "10,000 defects in 87 ms",
        "216", "10개 사이트", "−0.47", "Appendix", "I–III", "Eq. (5)", "W44 item 4", "Item 2 of this week", "LEVEL 1", "silicon nitride", "(P control)", "0.77–0.89", "0.62", "0.83", "1.15", "same Q′", "LEVEL 2"],
}
missing = []
for k, keys in quoted.items():
    txt = plain(items[k])
    for key in keys:
        if key not in txt:
            missing.append((k, key))
print("[10] quoted strings checked:", sum(len(v) for v in quoted.values()), "; missing in item text:", missing)

# [11] KR->EN pairing: every <p lang="ko"> is immediately followed by <p lang="en">
tags = re.findall(r'<p lang="(ko|en)"', page)
bad = [i for i, l in enumerate(tags) if l == "ko" and (i + 1 >= len(tags) or tags[i + 1] != "en")]
orphan_en = [i for i, l in enumerate(tags) if l == "en" and (i == 0 or tags[i - 1] != "ko")]
print("[11] ko paragraphs:", tags.count("ko"), "en:", tags.count("en"), "; ko not followed by en:", len(bad),
      "; en without preceding ko:", len(orphan_en))
for name, part in (("head", head), ("tail", tail)):
    tp = re.findall(r'<p lang="(ko|en)"', part)
    print("[11]", name, "pairs:", tp.count("ko"), "/", tp.count("en"))

# [12] tag balance, ids, TOC
def balance(s, tag):
    return len(re.findall(rf"<{tag}[\s>]", s)), len(re.findall(rf"</{tag}>", s))
for tag in ("div", "table", "tr", "td", "th", "p", "section", "article", "aside", "ol", "li", "span", "h2", "h3", "b", "sub", "sup", "a"):
    o, c = balance(page, tag)
    if o != c:
        print("[12] UNBALANCED", tag, o, c)
ids = re.findall(r'id="([^"]+)"', page)
dups = sorted({i for i in ids if ids.count(i) > 1})
toc = re.findall(r'<a href="#([^"]+)"', head.split("</aside>")[0])
order = [i for i in ids if i in toc]
print("[12] ids:", len(ids), "duplicates:", dups, "; TOC entries:", len(toc), "; TOC targets present in order:", order == toc)

# [13] own supplementary tables: headings numbered 1..6 in order of appearance, no duplicates
heads = re.findall(r"<h3>(Supplementary Table [^<.]*)", page)
nums = [re.match(r"Supplementary Table (\S+)", h).group(1) for h in heads]
print("[13] own supplementary-table headings in page order:", nums)
assert nums == ["1", "2", "3", "4", "5", "6"]
own_refs = re.findall(r"Supplementary Tables? (\d+(?:[–-]\d+)?)", plain(page))
print("[13] numeric 'Supplementary Table n' references found:", sorted(set(own_refs)),
      "; source-SI references kept as printed: item 2 'S1–S5', item 5 'I–III'")

# [14] forbidden strings in head/tail (internal identifiers, paths, tool/model names, self-PASS)
forbid = [r"W45-S", r"(?<!Table )(?<!표 )(?<![–\"-])\bS[1-5]\b(?!–S5| A(?![A-Za-z])|\")",  # source SI labels (Table S5, 표 S5, S1–S5, S3 A) and the quoted old label "S3" allowed r"sources\.yaml", r"\.md\b", r"\.py\b", r"[A-Z]:\\", r"/Users/", r"scratchpad",
          r"quarantine", r"Claude", r"Opus", r"GPT", r"OpenAlex", r"pdftotext", r"PyMuPDF", r"\bPASS\b", r"WebFetch"]
hits = {p: len(re.findall(p, plain(head) + plain(tail))) for p in forbid}
print("[14] forbidden-pattern hits in head/tail:", {k: v for k, v in hits.items() if v})

# [15] DOI links in the source list
dois = sorted(set(re.findall(r'href="https://doi\.org/([^"]+)"', tail.split('id="sources"')[-1])))
print("[15] distinct doi.org links in Sources:", len(dois), dois)
print("done")
