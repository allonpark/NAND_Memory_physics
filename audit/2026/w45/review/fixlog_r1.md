# W45 review round 1 – fix log (2026-12-20)

Review status wording used everywhere: "2026-12-20 1차 검수 FAIL, 지적 반영 후 재확인 대기" / "first review on 2026-12-20 FAIL; findings addressed, re-check pending". No PASS claim.
Backup of pre-fix sections: sections/_orig_r1/ (i1–i5.html, report_head.html, report_tail.html).
Check interpreter: venv_sympy python -I (sympy 1.14.0). Figure extraction: system python -I with PyMuPDF, script outside quarantine.

## Verification of findings against originals
| # | Verdict | Basis |
|---|---|---|
| B1 | agree | Fig. 7 is one embedded raster (1985×1703 px, ~300 dpi). Read at native resolution with tick-mark rows: the grey dashed line sits +0.050 V above tick 0 (7d FST), +0.030 V (7d REF), +0.019 V (7b FST). Tick-0 readings: FST LVT +0.11 V (1 s) … +0.007 V (10^3.96 s), −0.037 V (10^4.65 s), −0.074 V (10^5 s); drawn 10-year line −0.163 V; fit crossing 10^3.41±0.22 s; ±0.02 V reference shift moves it to 10^2.77 / 10^4.05 s. |
| M1 | agree | Crossref title/abstract: "4H-SiC MOSFET", no "power". |
| M2 | agree | sympy: equal-V surface-field ratio 1/g = 1.233/1.443/1.820 (x = 0.5/1/2); ONO-stack sheet ratio depends on sheet position (example stack 0.766–0.892 vs single-layer g ratio 0.855). |
| M3 | agree | native image: 7b FST LVT −0.006 (cycle 1) → +0.071 (10^4) → +0.259 V (10^8); 7c ≈ +0.01…+0.17 V pristine, +0.14…+0.17 V after 10^7. |
| m1 | agree | (1+xs)w = 0.6226, absolute same-σ ratio 0.8630 at x = 1, s = 1/2 (synth [4b], i5 R1-m1). Note: the cited locations tail 114 and head 26 contain no lever-arm sentence (tail 114 = item 1 QC, head 26 = notation); the sentence was fixed where it actually occurs (tail 11/12, 22, 53, 59; head lead 36/37; i4 44/45 and Supp. Table 4 caption; i5 70/71 and C11 row). |
| m2 | agree | item 1 source does not measure cycling defects/bake recovery. |
| m3 | agree | rendered p35: the sentence lists two-electron bands. |
| m4 | agree | rendered p16 and p58: both h definitions confirmed; inconsistency statement kept (definitions differ), "render unconfirmed" removed. |
| m5 | agree | LEVEL 1 ΔVth ∝ N_T, shape independent of N_T. |
| m6 | agree | sympy (i5 R1-m6): exact/Eq.(5) at x = 1, u = 1/2 = 0.830 (exact coax C), 0.575 (channel area), 1.151 (gate area). |
| m7 | agree | incomplete ionization: ΔE* = kT ln(N_C/p0), deeper by kT ln(N_A/p0) (i4 check [5]). |
| m8, m9 | agree | – |
Disagreements: none.

## Changes (finding – file – before → after)
- B1 – i3.html (source box, figure-reading paras, uncertainty para, F1, F2, F3, critical boundary, falsification A, CLAIM, CONTRADICTING DATA (i), CRITICAL BOUNDARY, CONFIDENCE, SOURCE TRACE, DOE row, C8 row): "below 0 V dashed line after ~10^2 s, ~−0.1 V at 10^5 s, line −0.21 V, ±0.2 V" → tick-0 readings 1 s +0.11 V, crossing between 10^4 and 5×10^4 s (fit 10^3.4), 10^5 s −0.07±0.02 V, line −0.16 V; dashed line +0.05 V above tick 0; ±0.6 decade per ±0.02 V; excursion only 2–4× reading uncertainty. REF readings re-read natively (changes ≤0.04 V): MW FST 1.60→1.94 V, REF 1.20→1.58 V.
- B1 – report_head.html (figure text, matrix row, lead) and report_tail.html (CONTRADICTING DATA, matrix 10-year row and its contradiction cell, QC item 3 (1)): same replacement.
- M3 – i3.html: added F1/CONTRADICTING DATA (ix): 7b/7c FST LVT above 0 V; sign splits by measurement type (cause UNKNOWN); grade-C reason updated. Tail CONTRADICTING DATA, matrix and QC: 7b/7c mention added.
- M1/m9 – i4.html title, lines 12/13, 28/29, 40/41, 48/49, 65/66: "SiC power MOSFET (SOURCE_REPORTED)" → "4H-SiC MOSFET (SOURCE_REPORTED); vertical power device = ENGINEERING_INFERENCE; 1-D planar is a local first-order approximation". report_head 22/23 and report_tail 19/20: "SiC 전력 소자" → "4H-SiC MOSFET; 전력 소자라는 것은 추론".
- M2 – i2.html N2 DOE row and expected-signature para; i5.html arm N row and falsification (N); report_tail P3 row and W45-H5 row: "radius-class difference follows the coaxial lever-arm ratio / g(x) ratio" → compare at matched channel-surface field (or J/fluence) via per-class voltage sweep; predicted ratio from whole ONO stack and sheet position, interval s = 0…1 when position unknown (example 0.77–0.89); equal-V mismatch not used for rejection. Supp. Tables 2 and 5: R1 rows added.
- m1 – tail 11/12, 22 (CLAIM i), 53 (matrix), 59 (insight 1); head lead; i4 44/45 + Supp. Table 4 caption; i5 70/71 + C11 row: "same relative position → smaller lever arm", "ratio flips g ↔ 1/g" → same-Q′ basis stated; same-σ weight (1+xs)w can exceed 1−s (0.62), absolute same-σ shift still 0.86 of planar; g and 1/g are ratios of different observables. Supp. Table 6: row [4b] added.
- m2 – tail 13/14 (c): "(항목 1)" → "(배경, 항목 1 원문이 측정하거나 주장한 내용 아님)".
- m3 – i2 F2, i2 CONTRADICTING DATA, tail 116/117 (4): "불일치" → "표기 축약 가능성".
- m4 – i2 F2 and tail 116/117 (3): render pages 16/58 cited, "렌더로 확인하지 않았습니다" removed; tail QC 90/91 and QC div "Physics independent review NOT YET MADE" → review status wording; "Item check scripts" QC text updated; head 18/19 status para (items 2, 3, 4, 5 and synthesis re-run).
- m5 – i5 DOE arm C row and falsification (C): N_T only for magnitude; time shape tested with LEVEL 2, site weighting, ν.
- m6 – i5 70/71: overestimate stated only for exact coaxial C or channel-side area; gate-side area underestimates (0.83/0.58/1.15).
- m7 – i4 40/41: incomplete-ionization paragraph added.
- m8 – i4 title: "no numbers reported" → "no numbers in the abstract".

## Check scripts re-run (2026-12-20, all exit 0)
- i2_checks.py: + R1-M2 block → i2_checks_out.txt replaced (earlier lines unchanged).
- i3_checks.py: C8 block rewritten with native readings, sympy uncertainty propagation, reference-shift sensitivity → i3_checks_out.txt replaced (Appendix A native figread run; Appendix B old 2026-12-08 runs marked SUPERSEDED). New helper sections/i3_figread_native.py.
- i4_checks.py: + incomplete-ionization assert → i4_checks_out.txt replaced (one added line).
- i5_checks.py: + R1-M2, R1-m6, R1-m1 → i5_checks_out.txt replaced (earlier lines unchanged).
- synth_checks.py: item-3 quoted strings replaced (−0.21 V, 10^2 s, −0.1 V, ±0.2 V removed; −0.16 V, −0.07 ± 0.02 V, 5×10^4 s, 0.05 V, ±0.6 decade, +0.26 V, +0.17 V added), new item 2/4/5 strings, [4b] same-σ check → synth_checks_out.txt replaced: 154 quoted strings, missing []; KR/EN 349/349, unpaired 0; supp tables 1–6; forbidden patterns {}.
- i1_checks.py re-run: output identical to saved file.
- No package installed (numpy/uncertainties/pint absent; uncertainty propagated with sympy, linearized).

## Not done / open
- Rendered page/PDF of the assembled issue not checked.
- Fig. 7d sign disagreement between figures and text: cause UNKNOWN (reading-only; no source data).
