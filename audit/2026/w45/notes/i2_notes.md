# i2 writer notes (W45, item 2, source W45-S2) — not for publication

Source: arXiv 2611.04652v1 (Delhomme, Cottom, Olsson), preprint, not peer reviewed. DOI 10.48550/arXiv.2611.04652.
Download: 2026-12-08, curl https://arxiv.org/pdf/2611.04652v1 -> w45/quarantine/W45-S2/paper.pdf (62 pages, 19.4 MB).
Text: PyMuPDF extraction (UTF-8) paper_mu.txt plus pdftotext -layout paper.txt (cp1252 glyph loss; not used for symbols).
Renders (110 dpi, viewed by eye): pp. 11, 14, 16, 19, 27, 34 (Fig. 8), 35, 61 (Table S5).

## Read range (this session)
- Entire main text pp. 1-36 (Sec. I-V, Eqs. 1-15, Tables I-IV, Fig. 1-8 captions), CRediT, acknowledgements, data availability, refs [1]-[81].
- Entire SI pp. 43-62 (S1 A-E, S2 A-B, S3 A-C, Tables S1-S5, Fig. S1-S8 captions).
- Figures: plotted values NOT read except Fig. 8(b) (by eye, approximate). Figs 2-7, S1-S8 images not inspected.
- Not opened: Zenodo dataset 10.5281/zenodo.22146783; cited originals (El-Sayed 2013/2014/2015, Li 2023).
- Earlier fulltext notes had skipped chars ~43.9k-59.3k (III B-E, Table III, Figs 3-7) and the SI; both are now read.

## Discrepancies found (source-internal; rendered where a contradiction is claimed)
1. Triplet inversions: text p.35 "four"; Table S5 p.61 ΔE2 has five negatives (samples 6, 9, 10, 12, 13). Both rendered.
2. Neighbour-of-largest-angle count: 25 (p.19) vs 21 (p.27). Both rendered.
3. h = 2.49: "smallest score for a rank-1 precursor prediction" (p.16, rendered) vs "lowest score for an actual precursor site" (SI S3 A, text only).
4. 3.7 eV band: "Si3 traps" (Sec. IV C, p.35 rendered) vs "bi-Si3 IETs" (Conclusion p.36).
5. Sec. II C 5 "following 5 descriptors" lists four besides the angle (p.11 rendered).
6. Fig. 8(b) y-axis unit printed "cm3" (p.34 rendered); read as cm^-3.
7. Concentration 9.1e18 vs El-Sayed 4.4e19 called "similar" (ratio 4.8).
8. Eq. 12 uses w_j in formula, ω_j in text (typo, not reported in HTML).

## Discrepancies vs sources.yaml / fulltext notes
- yaml/notes read_ranges said SI and III B-E not read -> now read in full (update needed by curator).
- notes #14 "under most triplet-favourable correction 4 cells flip" -> inherits text value; Table S5 shows 5.
- notes #15 / yaml fact: "bi-Si3 <-> 3.7 eV" -> Conclusion wording; Sec. IV C says "Si3 traps".
- yaml fact "Earlier single-descriptor rule ... would correctly predict only 5 of the 174" -> confirmed (p.32).
- yaml fact "all Ed precursors within top 40 of 384 (angle alone: top 113)" -> confirmed (Table IV).
- yaml download note said quarantine copy existed; no copy was present in w45/quarantine at session start (only verify/ for S1); re-downloaded.
- Notes #13 "independent of cell size (192 vs 648)": figure shows 648-atom data at only 0.1 and 1 K/ps (two points).

## UNKNOWN list
field effects; interface (Si/SiO2, SiO2/Si3N4); H/N impurities; finite temperature; capture/emission/rupture barriers and rates;
thermodynamic charge-transition levels; trap levels vs Si band edges; hole capture; multi-electron interactions;
absolute precursor concentration (authors decline); held-out validation of the score; which ensemble/density the 9.1e18 value uses;
cylindrical geometry/thickness/bias/time (absent; recorded as 'none', not UNKNOWN); journal version status.

## Checks
i2_checks.py -> i2_checks_out.txt (venv_sympy, sympy 1.14.0, exit 0). pint/uncertainties not installed in that venv;
units carried with sympy.physics.units; no uncertainty propagation possible (source gives ranges/means only).

## Self-assessment
No PASS declared. Independent review pending (nand-physics-critic).
