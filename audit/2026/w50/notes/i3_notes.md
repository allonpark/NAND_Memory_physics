# i3 notes (W50 item 3, w50-s3) - writer notes, not published
Source: arXiv:2612.18761 v1, full_text, new_this_week, online 2026-12-11 UTC. Existing quarantine PDF used; no new PDF download. arXiv abs page showed v1 only on 2026-12-25.

## Read
- All text of 15 pages incl. Appendices A/B and reference list. Pages 3-13 rendered and viewed (Eqs, Figs 2-9, Table I). Pages 1, 2, 14, 15 text only (Fig. 1 on p.1 not viewed; third-party reproduction).
- NOT read: journal version (J. Phys. D aecea6), cited originals, code (none).

## Files
- i3_checks.py (sympy 1.14.0 venv, pure Python solver, about 1 min) -> i3_checks_out.txt

## Points for the critic
1. F1: Eq. (3) prefactor checked in a 300 dpi zoom. Neck values match r=0.007, not 0.018.
2. F3: factor in Eq. (10) is Lw/R0=15.6; Fig 5(c) shows 19.5 = 15.6*lambda/R0. lambda/R0=1.25 also equals 1/0.8 V, so its origin is not certain.
3. F4: as-printed solver uses slit half width from Eq. (A1) (0.58 R0); Fig 4(d) shows about 0.50. Not enough to explain 0.63 vs 0.94 V. No-neck case is a closed solution and does not depend on it.
4. F5/C10: contact section = wire section is this report's assumption (Eqs 19-20 have no area ratio). Diffusive transport at the neck is assumed too. Kohlrausch limit is textbook background, not from the source.
5. C5 mean resistivity uses base-line ratio 0.82/0.62 read from raster Fig 5(c).
6. F7: pairing of range ends assumes measured J falls with radius.
7. F8(d) could be an exponent misprint (7.82e11); not stated in the HTML.

## Manifest vs source
- "Derivation, Appendix and figures NOT read" is superseded.
- Manifest places closing remarks in Sec. V; Sec. V is specularity/melting temperature, conclusions are Sec. VI.
- Manifest "increases by about 350%": as in the text; Fig 5(f) gives about 180 % (factor 2.8).
- "Failure" is a melting threshold with a static neck; no electromigration kinetics.

Supplementary Table 3 is a temporary number. Independent review pending.
