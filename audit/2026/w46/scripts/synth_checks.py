# W46 report-level (head/synthesis) checks. Not published. Run: venv_sympy python -I synth_checks.py
# Re-checks numbers/relations that the head/tail quote from the items, the window classification,
# and mechanical properties of the assembled page (head + i1..i5 + tail). No new physical number is produced.
# pint/uncertainties are not installed in this venv; units use sympy.physics.units. No uncertainty propagation:
# the synthesis adds no measured input.
import datetime as dt
import html as htmlmod
import os
import re
import sys
import sympy as sp
from sympy.physics import units as u
from sympy.physics.units import elementary_charge, boltzmann_constant
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
R = sp.Rational
print("sympy", sp.__version__)

# [1] window, classification
lo, hi = dt.date(2026, 11, 9), dt.date(2026, 11, 15)
assert lo.isocalendar()[:2] == (2026, 46) and lo.weekday() == 0 and hi.isocalendar()[:2] == (2026, 46) and hi.weekday() == 6
online = {1: dt.date(2026, 11, 10), 2: dt.date(2026, 11, 14), 3: dt.date(2026, 11, 13), 4: dt.date(2026, 11, 10)}
assert all(lo <= d <= hi for d in online.values())
print("[1] window", lo, "..", hi, "; items 1-4 inside -> new_this_week; item 5: repository release", dt.date(2026, 11, 13),
      "is not the first publication (conference", dt.date(2026, 6, 9), ") -> archive_gap")
access = {1: "abstract_only", 2: "full_text", 3: "full_text", 4: "abstract_only", 5: "full_text"}
print("[1] full_text", list(access.values()).count("full_text"), "/ 5 ; abstract_only", list(access.values()).count("abstract_only"), "/ 5")
for label, d in (("search 2026-11-20", dt.date(2026, 11, 20)), ("writing / issue date 2026-12-22", dt.date(2026, 12, 22))):
    print("[1]", label, "is", (d - hi).days, "days after window end")

# [2] single coaxial layer
Qp, eps, r, rch, t, V, ts, G, q = sp.symbols("Qp epsilon r r_ch t V t_s G q", positive=True)
x, y = sp.symbols("x y", positive=True)
g = sp.log(1 + x) / x
dV = sp.integrate(Qp / (2 * sp.pi * eps * r), (r, rch, rch + t))
Ccoax = sp.simplify(Qp / dV)
Cpl = 2 * sp.pi * rch * eps / t
ratioC = sp.simplify((Ccoax / Cpl).subs(t, x * rch))
Qsol = sp.solve(sp.Eq(dV, V), Qp)[0]
ratioE = sp.simplify((Qsol / (2 * sp.pi * eps * rch) / (V / t)).subs(t, x * rch))
ratioEo = sp.simplify((Qsol / (2 * sp.pi * eps * (rch + t)) / (V / t)).subs(t, x * rch))
assert sp.simplify(ratioC - 1 / g) == 0 and sp.simplify(ratioE - 1 / g) == 0
f1 = x - sp.log(1 + x)
assert f1.subs(x, 0) == 0 and sp.simplify(sp.diff(f1, x) - x / (1 + x)) == 0   # -> 1/g > 1 for x > 0
print("[2] C'coax/C'planar = E(r_ch)/(V/t) =", ratioE, "= 1/g(x) > 1 ; limit x->0:", sp.limit(ratioE, x, 0),
      "; at x=1/2: inner", sp.N(ratioE.subs(x, R(1, 2)), 4), "outer", sp.N(ratioEo.subs(x, R(1, 2)), 4))
qu, eu = u.coulomb / u.meter, u.farad / u.meter
print("[2] units E:", u.convert_to(qu / (eu * u.meter), u.volt / u.meter), "; dV:", u.convert_to(qu / eu, u.volt))

# [3] boost-loss ratio (item 4) = volume factor / capacitance ratio (item 3)
rate_c = q * G * sp.pi * (rch**2 - (rch - ts) ** 2) / Ccoax
rate_p = q * G * ts * t / eps
ratioB = (rate_c / rate_p).subs({t: x * rch, ts: y * rch})
assert sp.simplify(ratioB - (1 - y / 2) * g) == 0
vol = sp.simplify((sp.pi * (rch**2 - (rch - ts) ** 2) / (2 * sp.pi * rch * ts)).subs(ts, y * rch))
assert sp.simplify(vol - (1 - y / 2)) == 0 and sp.simplify(ratioB - vol / ratioC) == 0
print("[3] boost-loss coax/planar - (1-y/2) g(x) = 0 ; volume factor =", vol, "; ratio = volume factor / C' ratio ; x=1/2,y=1/4:",
      sp.N(ratioB.subs({x: R(1, 2), y: R(1, 4)}), 4), "(item 4: 0.710)")
print("[3] unit of q G t_s t/eps:", u.convert_to(u.coulomb / u.meter**3 / u.second * u.meter**2 / eu, [u.volt, u.second]))

# [4] g across items
v = (R(1, 2), 1, 2)
print("[4] 1/g:", [sp.N(1 / g.subs(x, k), 4) for k in v], "; g:", [sp.N(g.subs(x, k), 3) for k in v],
      "; mid-dielectric lever arm at r_ch/t = 1:", sp.N(sp.log(R(2) / R(3, 2)) / sp.log(2), 3))

lever = sp.log((1 + x) / (1 + x / 2)) / sp.log(1 + x)      # sheet at mid-dielectric, x = t/r_ch
print("[4] item 5 lever arm is not g: at x=1", sp.N(lever.subs(x, 1), 4), "vs g(1) =", sp.N(g.subs(x, 1), 4), "; limits x->0:", sp.limit(lever, x, 0), "vs", sp.limit(g, x, 0))
assert abs(float(lever.subs(x, 1) - g.subs(x, 1))) > .1

# [5] latch condition: item 2 Eq. (1) pole vs item 4
M, b, IB = sp.symbols("M beta I_B", positive=True)
pole = sp.solve(sp.Eq(1 - (M - 1) * b, 0), M)[0]
assert sp.simplify(pole - sp.solve(sp.Eq(b * (M - 1), 1), M)[0]) == 0
print("[5] latch: M =", pole, "for both items")

# [6] item 2
qe = R("1.602176634e-19"); kB = R("8.617333262e-5")
N1 = R("6.3e17") * R("20e-7") ** 2 * R("50e-7")
print("[6] holes:", sp.N(N1, 3), "; qN/tau =", sp.N(qe * N1 / R("5e-7") * 10**12, 3), "pA ; V_hold-V_LD2 =", sp.N(R("0.8") - R("0.76"), 2),
      "V ; Eg - drop =", sp.N(R("0.92") - R("0.54"), 2), "eV ; half-select read, write1 =",
      [sp.N(R("0.8") + (R(k) - R("0.8")) / 2, 3) for k in ("2.7", "5.7")], "V vs V_LU 1.53 V")
ri = sp.sqrt(400 / sp.pi)
print("[6] S_f circle of equal area:", sp.N(2 * sp.pi / sp.log((ri + 10) / ri), 3))

# [7] item 3
kTq = lambda T: u.convert_to(boltzmann_constant * T * u.kelvin / elementary_charge, u.volt) / u.volt
print("[7] 8e7 x 50 ns =", sp.N(8 * 10**7 * R("50e-9"), 3), "s ; SS limit 85 degC =", sp.N(sp.log(10) * kTq(R("358.15")) * 1000, 3),
      "mV/dec ; 65 mV/dec ->", sp.N(R("0.065") / (sp.log(10) * kB) - R("273.15"), 3), "degC ; 3.37 uV x 10 fF / q =",
      sp.N(R("3.37e-6") * R("10e-15") / qe, 2), "e")

# [8] item 4
Ea = lambda Tc, Th: kB * sp.log(10) / (1 / R(Tc) - 1 / R(Th)) * 1000
print("[8] Ea for 10x:", sp.N(Ea(77, 300), 3), "meV (300->77 K),", sp.N(Ea(4, 77), 2), "meV (77->4 K) ; 95% lower bound, N=1, 500 s:",
      sp.N(500 / sp.log(20), 3), "s ; 414 uA x 1 V =", u.convert_to(414 * u.ampere * u.volt / 10**6, u.watt))

# [9] item 5
tau = lambda E, Tc, Th: (R(Th) / R(Tc)) ** 2 * sp.exp(R(E) / kB * (1 / R(Tc) - 1 / R(Th)))
print("[9] 42/9.6 =", sp.N(R(42) / R("9.6"), 3), "; tau_e(77)/tau_e(100) at 0.1 eV =", sp.N(tau("0.1", 77, 100), 3),
      "; Ea moving 6.4 -> 15 min (296->100 K, no T^2) =", sp.N(kB * sp.log(15 / R("6.4")) / (1 / R(100) - 1 / R(296)) * 1000, 3),
      "meV ; 32.8/0.50 =", sp.N(R("32.8") / R("0.5"), 3))

# [10] item 1
m0, m1, d, se, Mm, gg = sp.symbols("mu0 mu1 delta s_e M_dev g_a", positive=True)
assert sp.simplify(((m1 - d) - (m0 - d)) - (m1 - m0)) == 0
res = (1 - gg) ** 2 * Mm**2 + gg**2 * se**2
print("[10] common shift leaves gaps unchanged ; residual(g=1) - residual(g=0) =", sp.factor(res.subs(gg, 1) - res.subs(gg, 0)), "-> > 0 iff s_e > M")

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
    s = htmlmod.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s)

# [11] numbers quoted in head/tail must occur in the cited item's text
quoted = {
    1: ["HTTP 403", "CC BY 4.0", "MLC mode to TLC mode", "storage channel of communication theory", "s_e < M", "1.233", "1.443", "1.820",
        "0.811", "0.693", "0.549", "W42 item 1", "W42 item 3", "W45 item 1", "(a) If the error difference", "g*", "17(11), 1306", "2026-11-10"],
    2: ["4.5 pA", "220 mV/dec", "1.42 V", "0.76 V", "1.53 V", "0.54 eV", "0.92 eV", "0.04 V", "40 mV", "4.0 pA", "12.6 holes", "10 ms", "10 s",
        "2.25–2.5 V", "10.24", "9.90", "1.75 V", "3.25 V", "20×20 nm^2", "11-page", "10^26–10^28", "0.65 pA", "0.36 pA", "0.36 pW", "1.1×10^28",
        "2.1×10^28", "N_3 (cathode)", "Sub-10 ns", "W43 item 3", "W44 item 1", "CC BY-NC-ND 4.0", "temperature is never mentioned", "2026-11-14",
        "(A) If a model with an energy threshold", "biristor"],
    3: ["85 °C", "V_G ≤ −0.77 V", "+0.33 V", "about 19", "3.8", "about 23", "65 mV/dec", "71.1 mV/dec", "56 °C", "0.21 electron", "3.37 μV",
        "1.23", "0.82", "35 ns / 7.2 μs / 70.2 μs", "13.5 ns", "7.8 μs", "1.75 μV", "3.1 μV", "skip number 1", "17-page", "W44 item 1",
        "first-failure thresholds", "No impact", "Sec", "DDR4", "2026-11-13", "(N) If boost loss", "(C) If remote bitflips"],
    4: ["0.26 V", "2.26 V", "414 μA", "500 s", "1000 s", "0.84 meV", "20.6 meV", "167 s", "414 μW per volt", "β(M − 1) = 1", "0.710", "T_x",
        "HTTP 403", "129(19), 193301", "item 2 (two-terminal refresh-free memory)", "item 5 (GaN HEMT", "split-plot", "latch-up voltage"],
    5: ["42 mΩ", "9.6 mΩ", "32.8 mΩ", "0.5 mΩ", "±1 mΩ", "+0.59", "−0.42", "about 10 K", "about 54×", "11 meV", "about 6 min", "85 K", "100 K",
        "77 K", "90.6 K", "0.28–0.43 mΩ", "1.3 mΩ", "9-page", "W44 item 4", "W45 item 5", "item 4 of this week", "KITopen-Lizenz", "2735–2743",
        "06-11", "T*", "0.415", "zero-bias", "inefficient electron capture"],
}
missing = [(k, key) for k, keys in quoted.items() for key in keys if key not in plain(items[k])]
print("[11] quoted strings checked:", sum(len(w) for w in quoted.values()), "; missing in item text:", missing)

# [12] KR->EN pairing
def pairs(s):
    tg = re.findall(r'<p(?: class="[^"]*")? lang="(ko|en)"', s)
    return tg, tg == ["ko", "en"] * (len(tg) // 2)
for name, part in [("page", page), ("head", head), ("tail", tail)] + [(f"i{k}", items[k]) for k in items]:
    tg, ok = pairs(part)
    print("[12]", name, "ko", tg.count("ko"), "en", tg.count("en"), "strict ko/en alternation:", ok)

# [13] tag balance (stack parser), ids, TOC
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.st, self.err = [], []
    def handle_starttag(self, tag, a):
        if tag not in ("meta", "link", "br", "hr", "img"): self.st.append(tag)
    def handle_endtag(self, tag):
        if self.st and self.st[-1] == tag: self.st.pop()
        else: self.err.append((tag, self.st[-2:], self.getpos()))
p = P(); p.feed(page)
ids = re.findall(r'\bid="([^"]+)"', page)
toc = re.findall(r'<a href="#([^"]+)"', head.split("</aside>")[0])
print("[13] nesting errors:", p.err[:5], "; unclosed:", p.st, "; duplicate ids:", sorted({i for i in ids if ids.count(i) > 1}),
      "; TOC entries:", len(toc), "in order:", [i for i in ids if i in toc] == toc)
rows = {n: [len(re.findall(r"<t[dh][\s>]", w)) for w in re.findall(r"<tr>(.*?)</tr>", tb, flags=re.S)] for n, tb in
        enumerate(re.findall(r"<table.*?</table>", head + tail, flags=re.S))}
print("[13] cells per row in head/tail tables:", {n: sorted(set(c)) for n, c in rows.items()})

# [14] own supplementary tables
heads = re.findall(r"<h[23][^>]*>\s*(?:<[^>]+>)*Supplementary Table (\d+)", page)
print("[14] supplementary-table headings in page order:", heads)
for k in items:
    print("[14] item", k, "references:", sorted(set(re.findall(r"Supplementary Table (\d+)", items[k]))))
assert heads == [str(k) for k in range(1, 8)]

# [15] forbidden strings
forbid = [r"w46-s", r"W46-S", r"\bS\d\b", r"sources\.yaml", r"\.md\b", r"\.py\b", r"[A-Z]:\\", r"/Users/", r"scratchpad", r"quarantine",
          r"Claude", r"Opus", r"GPT", r"pdftotext", r"PyMuPDF", r"\bPASS\b", r"WebFetch", r"sse\.2026", r"aec1ea", r"14686996", r"_\{", r"\^\{", "¦", r" // "]
for name, part in [("head+tail", head + tail)] + [(f"i{k}", items[k]) for k in items]:
    txt = plain(part)
    print("[15] forbidden hits in", name, ":", {f: len(re.findall(f, txt)) for f in forbid if re.search(f, txt)})

# [16] DOI links
dois = sorted(set(re.findall(r'href="https://doi\.org/([^"]+)"', tail.split('id="sources"')[-1])))
print("[16] distinct doi.org links in Sources:", len(dois), dois)
for k in items:
    print("[16] item", k, "DOI present in item:", [d_ for d_ in dois if d_ in items[k]])
print("done")
