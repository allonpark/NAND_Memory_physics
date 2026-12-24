# i5 writer notes (not published) - W47 item 5, source w47-s5 (10.3390/mi17080965, PMC13515094)

## Read range
- Europe PMC fullTextXML (existing quarantine copy): abstract, Secs. 1-4, Eqs. (1)-(3) as MathML, Tables 1-2, all captions, declarations. Reference list only partly looked at (refs 1-5, 33, 36-40). Cited originals not read.
- Figs. 1-11: original webp images from the Europe PMC REST open-access package (supplementaryFiles?includeInlineImage=true), all viewed. No separate supplementary file in the package.
- Publisher PDF not read: the Europe PMC "pdf=render" URL returned a bot-challenge HTML page (deleted, not bypassed). www.mdpi.com not requested.

## Checks
- i5_figread.py (system Python, numpy+Pillow, run with -I <png_dir>) -> i5_figread_out.json / .txt. Pixel readings of Figs. 8, 9a, 10, 11b, 7 scale bar.
- i5_checks.py (venv_sympy, sympy 1.14.0) -> i5_checks_out.txt. pint/uncertainties/scipy not installed there; Welch p/CI via mpmath.
- Eye-read inputs typed into i5_checks.py: Fig. 8e +-6/+-8 V windows and error bars, Fig. 11a values at 1e3 cycles, end points of the drawn Weibull lines, TEM arrow length (166 px). Fig. 4c and 9b values also by eye. In i5_figread.py the RP and DP dash fits of Fig. 11b use an eye-chosen seed line.
- In i5_figread_out.* the first block "Fig11b VFB shift [V] at t" and the first Fig10b component list are raw passes with overlap artefacts; the section uses the later "straight-line fit" and "by rank" blocks only.
- Permittivity 8 or 9 for Al2O3 is an assumption; HfO2 value is fitted to 121 pF, not measured.

## Discrepancies vs sources.yaml
- 10-year +3.37/-2.6 V (yaml, text): the drawn lines of Fig. 11b read about +2.40/-2.25 V; +3.37 V is the 1e4 s point.
- "midgap Dit": the minimum is at E-Ei about -0.2 eV in Fig. 9b.
- "DP device has the highest Dit": not at -0.08 eV in Fig. 9b.
- BDV DP -8.4 V: Fig. 10a legend colours give DP -7.6, 1/8/1 -8.3 V.
- "15 devices": 14 markers visible for DP and 3/4/3 in Fig. 10b.
- yaml read_ranges "figures and tables NOT viewed" -> now viewed.

## Assembly
- Supplementary Table 5 is a provisional number. "Change vs archive" cites W44 item 5 and W45 item 3 only (sections read).
