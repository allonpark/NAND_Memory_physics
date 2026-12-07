"""Match every decimal / percent number quoted in report_head.html and report_tail.html
against the plain text of the current items i1..i5.html and synth_checks_out.txt.
Prints each head/tail number with where it was found; exit code 1 if any is unmatched.
Run: python -I synth_numcheck.py <sections dir>"""
import html, pathlib, re, sys
sys.stdout.reconfigure(encoding="utf-8")

d = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")

def plain(s):
    s = re.sub(r"<sup>", "^", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = s.replace("−", "-").replace(" ", " ").replace("\xa0", " ")
    return re.sub(r"\s+", " ", s)

items = {f"i{i}": plain((d / f"i{i}.html").read_text(encoding="utf-8")) for i in range(1, 6)}
checks = (d / "synth_checks_out.txt").read_text(encoding="utf-8")
items["synth_checks"] = checks.replace("−", "-")

# decimal numbers (x.y), percentages, and mantissas of x10^n; skip DOIs, dates, eq/fig/section refs
num_re = re.compile(r"(?<![\w./-])(\d+\.\d+|\d+(?= ?%)"
                    r"|\d+(?=(?:–\d+)? ?(?:nm|ps|ns|μs|s\b|GHz|mV|°C|h\b|days|cycles))"
                    r"|\d+(?=–\d))")
skip_ctx = re.compile(r"(doi|10\.\d{4}/|20\d\d-\d\d|Eq|Fig|Section|item|W4\d|Table|\[\d+\])", re.I)

def numbers(text):
    out = []
    for m in num_re.finditer(text):
        v = m.group(1)
        ctx = text[max(0, m.start() - 12): m.end() + 2]
        if re.search(r"10\.\d{4}/", text[max(0, m.start() - 3): m.end() + 10]):
            continue  # DOI
        out.append((v, ctx))
    return out

def found(v):
    hits = []
    cand = {v}
    if "." in v:
        a, b = v.split(".")
        cand.add(v.rstrip("0").rstrip(".") if b.strip("0") == "" else v)
    for name, t in items.items():
        for c in cand:
            if re.search(r"(?<![\d.])" + re.escape(c) + r"(?!\d)", t):
                hits.append(name); break
    return hits

bad = 0
for fname in ("report_head.html", "report_tail.html"):
    raw = (d / fname).read_text(encoding="utf-8")
    # English paragraphs + table cells without lang (Supplementary Table 5)
    raw = re.sub(r'<p lang="ko">.*?</p>', " ", raw, flags=re.S)
    text = plain(raw)
    seen = {}
    for v, ctx in numbers(text):
        seen.setdefault(v, ctx)
    for v, ctx in sorted(seen.items(), key=lambda x: float(x[0])):
        h = found(v)
        flag = "ok " if h else "NO "
        if not h:
            bad += 1
        print(f"{flag}{fname[7:11]} {v:>8}  {','.join(h) or '-':<30} ...{ctx.strip()}...")
print("unmatched:", bad)
sys.exit(1 if bad else 0)
