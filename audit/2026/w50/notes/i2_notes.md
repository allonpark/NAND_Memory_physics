# i2 notes (W50 item 2, w50-s2) - writer notes, not published
Source: 10.1002/advs.79192, PMC13848664, full_text, new_this_week, online 2026-12-08.

## Read
- JATS XML (Europe PMC), then PDF (11 p.), docx Supporting Information from the public NCBI open-access bucket pmc-oa-opendata/PMC13848664.1 (anonymous, listed by NCBI). This route is NOT in the manifest. Reason: Europe PMC "pdf=render" returned 403 and its supplementaryFiles zip arrived truncated; neither was retried or worked around.
- Viewed: Figs. 1-5, SI-1..SI-17, Table SI-1; formulas checked on rendered p. 9.
- NOT read: Wiley page (403), cited originals, author data.
- Files in quarantine/w50-s2/pmc_oa; supp.zip there is the truncated archive.

## Files
- i2_figread.py <pdf> <docx> <out.json> (system Python -I) -> i2_figread_out.json/.txt
- i2_checks.py i2_figread_out.json (sympy 1.14.0 venv) -> i2_checks_out.txt

## Points for the critic
1. F1/F2 depend on series charge balance with a neutral FG and on C0 estimated from Fig. 2d (2.4 pF; bound 12.9 pF). With the bound, F1 needs 11 V, similar to (not above) the PFM switching points, and F2's linear share alone (0.77 nC) would cover 0.45 nC.
2. C0 error (0.4 pF) is pixel error only. Relaxing polarization in the 0-60 V branch would lower C0.
3. Hand readings, coarse: MIMIS window 8.6 V, SI-7 currents, SI-16 windows and sweep ends.
4. 400 K value at ratio 2 in the script (0.9 V) is the drawn box, not a bar; HTML says < 1 V.
5. F5 (over-erase) is a hypothesis, not in the source.
6. A in alpha = 1.726/(A+0.162) taken in raw pulses; supported by MFS (A 5.8) but not stated.
7. Not in HTML: SI-2b height axis is labelled um while the step is 136 nm.

## Manifest vs source
- "Supporting Information and figures NOT read" is superseded.
- Manifest ratios 2, 3, 5: ratio 1 also measured (Q-V, SI-10, MIMIS).
- Manifest "room-temperature pulsed measurements": 300-400 K transfer curves exist too.
- Manifest quotes "500-device wafer-scale statistics": 500 fabricated, 108 measured.
- No AI-tool disclosure found.

Supplementary Table 2 is a temporary number. Independent review pending.
