# i5 writer notes (not published) — W45 item 5, source W45-S5 (RASP, arXiv:2603.12042v1)

## Version and dates
- Read: arXiv v1 PDF only (downloaded 2026-12-08 via curl from https://arxiv.org/pdf/2603.12042v1 into quarantine/W45-S5/, 26 pages, 5,027,033 bytes). NOT the Elsevier VOR.
- Journal online date: UNKNOWN (kept as in sources.yaml). Selection archive_gap (sources.yaml).

## Read range (this pass)
- Text extraction (PyMuPDF, system python, -I, scripts in scratchpad outside quarantine) of all 26 pages.
- Page renders at 130 dpi viewed by eye: pp. 2–22 (pp. 1 and 23–26 via text: abstract/intro and references).
- 400 dpi zoom renders: Fig. 7(b) inset (p.17), Fig. 5 caption (p.9), Fig. 8 caption (p.18), p.18 V_th sentence, Fig. 12 header (p.21), Fig. 13 (p.21).
- Formalism Secs. II–VI (Eqs. 1–36), Table I, Algorithms 1–2, Sec. VII (Eqs. 37–38), Figs. 1–13 all read.
- Not available in v1: Appendix (cited for two-state reduction proof, M×N generalization, existence/uniqueness), Supplementary Tables I–III. Cited originals ([22],[52],[53],[103]–[107]) not read.

## Checks
- i5_checks.py run with venv_sympy (sympy 1.14.0, mpmath for expm); output i5_checks_out.txt (49+ lines, all identity checks True).
- pint/uncertainties are not installed in venv_sympy; GUM linear propagation done with sympy derivative (only for the assumed epsilon_r in C10). Not installed anything.
- Process note: first run used sympy symbolic Matrix.exp and hung; that stray process (my own, PID 239) was killed with `kill`, script switched to mpmath.expm, and the final output file was regenerated afterwards.

## Findings (all render-confirmed)
- F1 Eq.(5): q_T,n/C_ox has units V·m^2; needs /area (W·L in Table I). Text does not state.
- F2 V_O+ ground-state labels: Fig.5 caption (left-in-plane) vs Sec. IV text (right-in-plane); Fig.8 caption (left-in-plane) vs Sec. VII B text, Fig.8 schematic label, Fig.11(a) (right-BP).
- F3 N_T differs: Fig.7(b) 1.4e17, Fig.12 2.1e17, Sec. VII D text 8e17 cm^-3. LEVEL 1 ⇒ ΔVth ∝ N_T, so magnitude agreement is weakly discriminating.
- F4 Refs [103]–[106] cited for "experimental V_O concentration 1e16–1e18 cm^-3" are titled on silicon nitride (titles only; originals not read).
- F5 "V_th = −0.47 eV" and Fig.11 axis "(eV)"; Appendix missing in v1.
- F6 Arrhenius ratios (EI / EXTRAPOLATION_ONLY).

## Discrepancies vs sources.yaml / fulltext_notes_W45-S5.md
- read_ranges in sources.yaml / notes say Secs. II–VI, Table I, figures not read — now read (update recommended).
- Notes item 5 "8 NMP pathways" and item 6 "12 NMP paths per site": both correct but for different sites (Fig. 8 site: 4 neutral × 2 charged = 8; Fig. 5 / ten-site set: 4 × 3 = 12).
- Notes/yaml record only N_T = 8e17; figures use 1.4e17 (Fig. 7b) and 2.1e17 (Fig. 12) — not recorded before.
- Notes' "(+/0) level 2.1 eV" corresponds to V_O0(Si-dimer) → V_O+(Si-dimer); four-state literature range 1.55–2.47 eV ([107]) also stated in Sec. VII D.
- yaml key_conditions "comparison to Comphy-published data (refs 52,53)" confirmed: [52] Comphy v3.0 (MR 146, 2023), [53] Comphy (MR 85, 2018).
- Stress segment durations (2, 12, 44, 171, 514, 1272 s; recovery 12 s ×5, last 112 s) are this writer's reading of tick labels, not stated in text.

## Assembly notes
- Supplementary table numbered "Supplementary Table 5" assuming sequential numbering by item; assembler may need to renumber.
- Change-vs-archive cites "item 2 of this week" assuming W45-S2 (a-SiO2 polaron/bipolaron) is placed as item 2; adjust if ordering differs.
- No self-made figure image; schematics are div.chain blocks only.
