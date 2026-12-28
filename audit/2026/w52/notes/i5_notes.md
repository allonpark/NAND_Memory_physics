# i5 notes (W52 item 5, w52-s5) - writer notes, not published
Source: arXiv:2612.40772 v1, full_text, new_this_week, online 2026-12-24. Quarantine PDF reused; re-download gave an identical file.

## Read
- All text of 38 pages (reference list skimmed). Rendered and viewed: pp. 4, 5, 6, 14, 15, 16, 17, 18, 21, 28, 32, 33, 35, 36.
- Text only: Figs 1, 3, 4, 10, SI Figs 1-3; Eqs 16-21 and SI Eqs 4-13 (stencils) were not checked symbol by symbol.
- NOT read: code repositories, input archive (doi 10.48436/g8x5x-v7g76), cited originals.

## Files
- i5_figread.py PDF OUT.json (system Python -I, pymupdf) -> i5_figread_out.json/.txt
- i5_model1d.py: independent 1-D radial model (numpy), from printed equations only
- i5_modelruns.py DIR (system Python, about 8 min) -> i5_modelruns_out.txt
- i5_checks.py DIR (sympy 1.14.0 venv, -I) -> i5_checks_out.txt. C-numbers there and in i5_modelruns_out.txt follow the HTML table (aux = not in the table).

## Points for the critic
1. Table 1 B/A: the text says the (100) rate is (111)/1.68. The printed values are already (100): only then do 0.74 um/h, 67 h and 19.5 h come out. My first run divided again and was wrong; corrected.
2. 1-D model: wet flat thickness 500 nm for all T (source: 458-555 nm, values per T not printed). Pressure ratio at 1200 C 5.59 vs 4.7 printed: unresolved.
3. F3: region limits (0.30-0.65, >=0.7 um) and depth levels are my choice; the lateral offset is interpolated between points 50 nm apart.
4. F5: "only physics comparison named as 3-D" rests on Table SI-1 wording; other tests may have been run in 3-D without saying so. The 4.8 % is a 2-D LOCOS geometry, not the 3-D window.
5. F7: 10 nm De uses the plain linear-parabolic law from 2 nm; X/a = 0.0035 is a linear-elastic estimate.
6. C12 scales the 14.5 A^3 sensitivity linearly.
7. Planar open oxide with the Al2O3 constants is 155.1 nm (own calculation) vs 152.2 run vs 149.0 image; listed in the table without interpretation.

## Manifest vs source
- "Sections 2-6, SI and figures NOT read" is superseded.
- "verified within 0.5 %" is planar runs only. "Parts are verified against exact solutions" is right.
- The manifest does not mention: two 3-D limits in F5, the transition-width misfit, 11 points above 1.
- Software names (open source and commercial) and the AI tool name omitted by rule.
- used_sources.md was not found outside the repository folder, which was not accessed; archive comparison uses W49-W51 section files (headings and selected passages) only.

Supplementary Table 5 is a temporary number. Independent review pending.
