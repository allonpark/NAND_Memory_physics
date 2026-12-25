# i4 notes (W49 item 4, w49-s4) - writer notes, not published
Source: Research Square rs-11718451 v1, full_text, new_this_week, online 2026-12-04.

## Read
- All 18 PDF pages of text incl. references; Figs. 1-5 and Table I viewed (embedded rasters, enlarged); pp. 4, 10, 11 rendered as pages. HTML used only for symbols/status.
- NOT read: cited originals. TCAD data not public.

## Files
- i4_checks.py -> i4_checks_out.txt (venv, sympy 1.14.0, pure Python MC, seed 20261225)
- i4_figread.py <pdf> -> i4_figread_out.txt (system Python, numpy/PIL/pymupdf)

## Points for the critic
1. F1: Table I (p.14) vs conclusion (p.11), both rendered. PV5 0.21 vs 0.26 from printed boundaries.
2. F2: "shifted erased distribution, trimmed" is my reading of Fig. 4(d); centre +0.37 V is from the read peak near 1.85-1.87. MC gives 1.2-1.4 %, not exactly 1.8 %.
3. F3 assumes one error per waveform; the text says "32 pre-generated waveforms assigned according to cell position within each 32-cell netlist".
4. F5: sign argument is textbook inference; text/caption say page buffer + cell body, Fig. 4(a) draws source at CSL.
5. F6: volts is inferred from R2, not stated.
6. G2/G3 use background permittivities; 1 V/nm is illustrative.
7. Reference 14, cited for XGBoost, is by its title a cognitive-impairment paper (p.12); left out of the HTML.

## Manifest vs source
- Manifest "tunnel body-oxide": Fig. 1 labels it Tn1 (material unclear).
- Manifest calls the radius a channel-hole radius (as in the text); figure and arithmetic show core-filler radius.
- Manifest does not list the Table I vs conclusion mismatch. "Figures not viewed" is superseded.

Supplementary Table 4 is a temporary number. Independent review pending.
