# i1 notes (W48 item 1, w48-s1) - writer notes, not published
Source: arXiv:2611.31206 v1, full_text, new_this_week, online 2026-11-23 UTC.

## Read
- All 21 pages of text incl. reference list; pages with Eqs. 1-7, Tables I-IV, Figs. 1-10 rendered and viewed.
- NOT read: cited originals, GitHub repo (stated not yet public), any later arXiv version.

## Files
- i1_checks.py -> i1_checks_out.txt (sympy 1.14.0 venv)
- i1_solver.py -> i1_solver_out.txt (system Python, numpy 2.5.4; about 5 min); i1_solver_conv.py -> i1_solver_conv_out.txt
- i1_figread.py <pdf> -> i1_figread_out.txt (Fig. 10a,b embedded raster)

## Points for the critic
1. F1: text p.16 col.1 (0.6x mean, cathode area back near mean) vs Fig. 10(b) p.15 (0.26x, 0.34x). Both rendered.
2. F2: p.18 "same side of the solvus" sentence rendered. Dissolution T for 2 wt% extrapolates the solvus fit (150-300 C data).
3. F3/F4/C5-C8 are from my own uniform-line solver, not the source. Assumes sigma_res = 0, blocking cathode, n = 2, no grain variation, f = 1 unless stated. Source populations (2.1-2.3 at 150 C, 1.2-1.3 at 200 C) vs mine 2.18 and 1.19.
4. F7 front formula ignores diffusion and bamboo grains; inference only.
5. F6(d) uses the authors' "about 6 / 11 days".

## Manifest vs source
- "Remaining Sec. V/VI not read; figures not viewed" is now superseded.
- Manifest "factor from about 1.0 to 6-10": source gives 1.0 to 6.25-10.5 (Sec. VII D), 1.0 to 10.5 (Sec. VIII).
- Manifest gives the all-mobile factor only for 2 wt% (2.24-2.36); 0.5 wt% is 1.33-1.38.
- AI disclosure is Sec. III F, not III E. Tool/model names omitted from the HTML by rule.
- Manifest "10% for 0 and 0.5 wt%" and "2.33" match the source.

Supplementary Table 1 is a temporary number. Independent review pending.
