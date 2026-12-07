# i5 notes (W44 item 5) — writer notes, not published

Source: Lee & Shin, J. Comput. Electron. 25(4):146 (2026), DOI 10.1007/s10825-026-02599-0. CC BY 4.0.
Access: full_text. selection_class: archive_gap. Online 2026-07-07 (PDF header + Crossref per manifest).

## Re-read (2026-11-20)
- PDF re-downloaded with plain curl from the access_basis URL (HTTP 200, application/pdf, 1,753,423 bytes, 16 PDF pages incl. 9 article pages)
  into w44/quarantine/S5/. pdftotext twice: -layout (legacy encoding; Greek lost) and -enc UTF-8 (raw + layout). The UTF-8 raw
  extraction restores Greek letters and Table 1 order. No instructions found in the file; none followed.
- Read: abstract, Sec 1-4, appendix Eq 10-14, Tables 1-4, all figure captions, declarations, reference entries (bibliography only).
- Not read: figure images (Figs 1-12). Cited papers not read.

## Differences vs the earlier note (fulltext_notes) and manifest
1. tPGM/tVerify: earlier note said "10 s (prefix lost, UNKNOWN)". UTF-8 extraction shows "10 μs". Resolved -> 10 μs.
2. Table 1: manifest says "scrambled, NOT used". UTF-8 raw extraction lists labels and values in the same order:
   R_f(filler radius, printed 'Filter radius') 20, t_channel 8, t_TOX 5, t_CTL 6, t_BOX 8, L_WL 22 nm. Used with the caveat
   "extraction order" in HTML. A critic may want this re-confirmed against the PDF rendering (figure-free table, but layout-based).
3. Table 2: sigma_T = 0.2 eV confirmed in UTF-8 output; also confirmed indirectly by Eq. 1 normalisation (A*sigma*sqrt(2pi) = 5.77e18 ~ 0.6e19).
4. "20 %" STL reduction: fixed-total reading -16.7 %, fixed-n_DTL reading -19.6 %. Earlier note only had -16.7 %.
5. Eq. 4: coefficient in front of sqrt(F_n) lost even in UTF-8 extraction -> written as beta, UNKNOWN.
6. Eq. 6 constant C: garbled. Its denominator appears to contain eps_TOX/eps_BOX ln(r_BOX/r_CTL) + ln(r_TOX/r_f) + eps_TOX/eps_CTL ln(r_CTL/r_TOX),
   i.e. the inner boundary at the filler radius r_f with no separate channel permittivity. Could mean the channel is treated with eps_TOX
   or the inner electrode is at r_f. Too garbled to assert -> NOT in HTML as a finding; only "how F is reduced is UNKNOWN".
7. Table 4 units: C_CTL "F/cm2" makes Eq. 14 V*cm^2; CTL volume printed "(cm-3)". Flagged as source-table discrepancy.
8. Calibration wording differs: abstract "calibrated against measurement data and validated with TCAD"; intro "calibrated against TCAD";
   conclusion "equation is calibrated using TCAD data". Flagged in CONTRADICTING DATA.

## Checks
Script i5_checks.py, run with venv_sympy python -I; output i5_checks_out.txt (44 lines, rc 0).
pint/uncertainties/numpy/scipy are not installed in venv_sympy (not installed by me). Units via sympy.physics.units;
GUM linear propagation by sympy derivatives; Monte Carlo in pure Python (random, seed 20261120, 2e5 draws).
The uncertainty-and-units CLI scripts need numpy and were not run.
Assumptions (not from source): eps_TOX = eps_BOX = 3.9, eps_CTL = 7.5 (coax field), eps_r 7.5 or 4 (PF lowering),
eps_BOX 3.9 +/- 0.2 rectangular and dVth rounding +/- 0.005 V rectangular (electron count), channel surface and gate both 0 V in retention,
inner electrode at channel outer radius 28 nm, C_NG = ideal coax BOX capacitance (no fringing).
Key outputs: flux factor 11/12; CTL volume 2.986e-17 cm^3; deep sites ~1045, shallow ~179 per cell; coax per 1e19 cm^-3:
E_TOX 1.861 (channel side) / 1.579 (TOX/CTL) MV/cm, E_CTL 0.821 / -0.642, zero at 36.24 nm, image 52/48 %; planar sheet 1.651 -> 1.127x / 0.956x;
PF lowering 0.277 eV (eps 7.5) / 0.380 eV (eps 4) at 1 MV/cm; N_e 43.1 +/- 1.4 (0.27 V), 28.7 +/- 1.0 (0.18 V); MC 95 % 40.7-45.6.
[4e] implied nu0*exp(beta sqrtF/kT) = 4.4e10 s^-1 if tau = 1/e_n at mu: NOT put in HTML (SEF tau is not a single-level 1/e_n; too weak).

## Archive comparison
Used only from local work files (no repo access): W41 item 1 title/summary (w41/sources.yaml, same lab RTN paper) and W43 item 1
(w43_recovered i1). W37/W40 CTL items known only by title from W43 notes -> not cited in HTML.

## Grades
Model/consistency B; causal claim C; transfer D. No A. No Weibull in source.

## Left out on purpose
- Any number read from figures (Figs 3, 5b, 7, 9-12).
- R_Deep vs interval values, n-cell values, beta of SEF, nu0, capture cross section.
- Any claim about 10-year or high-T retention.
