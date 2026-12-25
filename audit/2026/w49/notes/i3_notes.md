# i3 notes (W49 item 3, w49-s3) - writer notes, not published
Source: arXiv:2612.02813 v1, full_text, new_this_week, online 2026-12-01 UTC.

## Read
- All 22 pages of text (main pp. 1-9, supplement pp. 10-22) incl. references.
- Rendered and viewed: pp. 1-5, 7, 11, 12, 14-16, 18-21 and the embedded images of Figs. 3 and 4. Pp. 6, 8-10, 13, 17, 22: text extraction only.
- NOT read: refs [25]/[SI 1] (plasticity paper with the original scaling derivation), originals of the breakdown data, any journal version.

## Files
- i3_checks.py -> i3_checks_out.txt (sympy 1.14.0 venv; includes OLS on hand-assigned marker centres)
- i3_solver.py -> i3_solver_out.txt (system Python, numpy)
- i3_figread.py <embedded Fig. 3 png> -> i3_figread_out.txt (colour components; merged markers were separated by eye)

## Points for the critic
1. F1 is the main claim. Exact part: volume mean of the nonlocal term is 0 for symmetric J (C4). Numerical part: film lattice, T_hat >> 1 only, simple cubic, alpha 3.2/3.4/3.8, two couplings. Not a proof for all shapes. Needs an independent recalculation and a look at SI-Eqs. 66, 73, 74 (pp. 19-20).
2. F3 PE curvature rests on 9 pixel-read points, some overlapping; test conditions of the original unknown.
3. F6 split at 1 um / 5 um was chosen after seeing the data (exploratory).
4. C9 is my own background relation, single layer, no trapped charge.

## Manifest vs source
- Manifest "thickness range mostly bulk/mm scale": Fig. 3 spans about 10 nm to 3 mm; 6 of 15 ceramic sets are below 1 um.
- Manifest "derivation not read" / "figures not viewed" is superseded.
- s 0.003-0.666, alpha 3.0-4.3 and d + 2s agree with the source.

Supplementary Table 1 is a temporary number. Independent review pending.
