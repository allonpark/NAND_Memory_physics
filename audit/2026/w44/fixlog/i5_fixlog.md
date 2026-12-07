# i5 fixlog — response to W44 independent review (item 5 FAIL)

Pre-fix copies: sections\_orig\i5.html, i5_checks.py, i5_checks_out.txt, i5_notes.md (copied 2026-12-03 before any edit).
Files changed: i5.html (full rewrite), i5_checks.py (entries [10]-[13], [11b]-[11d] appended; [1]-[9] unchanged), i5_checks_out.txt (regenerated).
Not changed (out of scope): i5_notes.md, fulltext_notes_S5.md, sources.yaml (see MINOR g).
Verification method: PDF pages rendered with PyMuPDF (system Python 3.14, -I) into the session scratchpad; pages 2-7 and zoomed crops of
Figs. 9, 10, 12 viewed as images. Script re-run 2026-12-07: venv_sympy python -I i5_checks.py, rc 0, 61 output lines.
The work was interrupted after the HTML rewrite; on resume, diff vs _orig confirmed the rewrite was complete (file ends with </section>, 181 lines).

## 5-B1 BLOCKER — accepted
Rendered p.5-6: Sec 3.1 "While n_DTL increases, n_STL does not increase significantly after the charge loss during the interval";
Fig. 9 caption "during the 2nd program, the majority of the charges are trapped into DTL". The original HTML said the 2nd program "refills the
emptied sites" (SOURCE_REPORTED, New vs known with quote marks, causal chain, SVG desc and text, claim card). All replaced with: STL loss in the
interval; replenished charge mostly captured in DTL; STL recovers only slightly; the authors' three reasons (equal CCS, stronger STL emission,
more empty DTL sites). The quoted phrase that was not in the source has been removed.
Own Fig. 9 reading (300 dpi crop, approximate): STL 4.4 -> 2.9 -> 3.5e18; DTL 2.20 -> 2.40e19; one-shot STL 4.4e18, DTL 2.23e19;
R_Deep 0.873 vs 0.835; with STL refilled 0.845 (script [13]). Agrees with the reviewer's reading within reading precision.
Exhaustive search after the fix (refill|re-fill|다시 채|빈 자리|emptied sites|replenish): remaining hits are (i) the authors' "more empty
DTL sites" reason, (ii) the source's own word "replenish(ment)" tied to DTL capture, (iii) the explicit counterfactual "had the STL been
refilled ... 0.845". No statement remains that the 2nd program refills shallow traps.
New DOE arm G and falsification (e) target this link directly.

## 5-M1 MAJOR — accepted
Rendered p.3 Fig. 3: model vs measurement [14], two diameters, legend r_Channel/t_TOX/t_CTL/t_BOX = 22/6/6/6 and 42/6/6/6 nm (differs from Table 1).
Rendered p.4 Fig. 7: PV7, 25 C time series, approx. 1e-4 to 1e2 s. Removed "one condition / one point" from title, grade, UNKNOWN, EVIDENCE,
Change vs archive; replaced with "program model: Fig. 3 (literature measurement, different dimensions); charge-loss model: Fig. 7 time series;
no measured R_Deep". report_head/tail and the contrast table are outside my files: the coordinator must propagate this (S-M3).

## 5-M2 MAJOR — accepted
Eq. 8 as printed gives 0 at t=0 and n0 as t->oo (script [12]); corrected form sum n_t(0)exp(-e_n t) satisfies Eq. 5. Recorded in the new
"Printing defect in Eq. (8)" paragraph, checks table, CONTRADICTING DATA, CONFIDENCE. Grade B now limited to the directly checked items
(Eq. 1, Eq. 6 C, Table 3 arithmetic); whole-model consistency stated as not raised to B (C).
MINOR in the same finding (Eq. 10 sign): recorded as the printed form -q n_T/eps; sign convention UNKNOWN. Eq. 6 r-term sign consistent with electrons.

## 5-M3 MAJOR — accepted
Rendered p.4 confirms C and alpha with ln(r_TOX/r_f) without a permittivity ratio. Script [10]: the source C equals my Poisson solution with the inner
electrode at r_f and eps_TOX on r_f..r_TOX (max relative difference 4.63e-14 over 20 random parameter sets).
Script [11]: cases A (28 nm), B (20 nm, source boundary), C (20 nm, eps_Si 11.7 channel, sensitivity). B reproduces the reviewer's numbers:
TOX 1.0522/0.89279, zero radius 34.871 nm, image share 29.40 %. HTML now has a three-column table, a note that the max-field CTL edge flips
between A and B, and that the source's channel-as-dielectric treatment is ENGINEERING_INFERENCE. Planar comparison for B added ([11b], [11d]: 0.954/0.809).
Schematic (a) now marks both electrode positions and both zero-field radii.

## MINOR
(a) Accepted: beta is visible in Eq. 4; "lost/UNKNOWN symbol" removed, value stays UNKNOWN; noted that beta is reused for the SEF exponent.
(b) Accepted: Table 1 confirmed on render; "extraction order" caveat removed.
(c) Accepted: now -0.6415 MV/cm and 0.3795 eV (4 significant digits as printed by the script).
(d) Accepted: Table 4 row narrowed to "volume unit cm^-3 is a label error; C_CTL F/cm^2 consistent only if volume is per-area or C in F; UNKNOWN which".
(e) Accepted: W41 link now states co-author Hyungcheol Shin and the overlapping affiliations (SNU, Integra Semiconductor); "same laboratory" removed.
(f) Accepted: Figs. 10, 12 read approx. (Fig. 10 plateau ~0.822, rise ~1e-3..1 s, saturation ~0.875; Fig. 12 ~0.823/0.826/0.833). Added
inference: n=2->4 gain ~0.010 (18.9 % of the span) and the 2-cell interval estimate ~0.42 ms (21 steps x 20 us), both labeled.
One-shot R_Deep from Fig. 9 (~0.835) vs Fig. 10 plateau (~0.822): within reading uncertainty (0.842-0.823 for STL 4.2-4.8e18), reported as unresolved.
(g) Not changed by me (outside allowed files): fulltext_notes_S5.md still says "10 s" and sources.yaml says "Table 1 not used". Both are stale:
10 us and Table 1 values are confirmed on the render. Coordinator to update.

## Supplementary Table 4
The table did not exist in the HTML (only references). Added <h3>Supplementary Table 4</h3> with entries [1]-[13] at the end of the section,
each row matching i5_checks_out.txt.

## Checks after the fix
HTML parse: no unbalanced tags; 31 ko / 31 en paragraphs, every en directly after a ko. No internal identifiers (S5, .py, .md, sources.yaml, paths).
No self-PASS: re-review by nand-physics-critic required.

# Round 2 (2026-12-07) — response to review\recheck.md
Pre-round-2 copies: _orig\i5_round2.html, _orig\i5_checks_round2.py, _orig\i5_checks_out_round2.txt.
Changed: i5.html (targeted string replacements), i5_checks.py ([13] inputs replaced by pixel values, [13f], [14], [14b], [11e] added),
i5_checks_out.txt (re-run with venv_sympy python -I, rc 0, 65 lines). HTML parse clean, 31 ko / 31 en pairs, no internal identifiers.
Pixel work: PyMuPDF 600 dpi renders of Fig. 9 (p.5) and Fig. 7 (p.4) in the session scratchpad; measurement scripts kept there (not deliverables).

## N-B1 BLOCKER (i5 part) — accepted
Case B: 0.954 / 0.809 are the ratios at 28 nm and 33 nm, not at the inner edge. At the 20 nm electrode E = 1.4731 MV/cm per 1e19 cm^-3 = 1.335 x planar 1.103
([11e]; 1/r check E(28)/E(20) = 20/28). The i5 table row label is now "at 28 nm / at 33 nm", and the case B cell adds the 20 nm value.
The i5 body text did not contain the "inner edge below planar" statement; it was only in the table label (and in report_tail, which is not my file).

## MINOR 1 Fig. 9 — accepted, values updated by pixel measurement
Axis calibrated on major ticks (0 at row 1329.5, 3.0e19 at row 165.0, 600 dpi). Marker = colour-component centroid.
STL 4.576 -> 3.087 -> 3.716e18; one-shot STL 4.624e18; DTL 2.193 -> 2.393e19; one-shot DTL 2.221e19.
R_Deep 0.866 / 0.828 / refilled 0.839; triangle bbox-centre convention 0.863 / 0.837. Matches the reviewer (0.866/0.828/0.841) within the convention spread.
Direction and conclusion unchanged.

## MINOR 2 Fig. 7 — accepted
First measured squares at about 10^-4.6..10^-4.4 s (axis frame edge 1.95e-5 s); text now "about 2e-5 to 1e2 s".
Measurement/model by perimeter-template square detection: 1.09-1.26 over 1e-3..10 s, max 1.26 near 10^-1.7 s (about 2e-2 s).
Reviewer said "up to about 30 % by eye"; my pixel value is about 26 %. Added to UNKNOWN box and EVIDENCE card, noted overlap with the Fig. 10 rise.

## MINOR 3 title — accepted
Title now: program part "verified against literature measurements", charge-loss part "calibrated to a measured retention series".

## Draft-history wording
Searched (이전 판|철회|초안|수정|earlier|removed|no longer|replaced|revised): the only hits are legitimate ("이전 보고서"/"earlier reports" for the archive,
"the group's earlier calibration"). No draft-history phrasing in i5.html.

## Values that changed and must be propagated to the synthesis (report_tail, Supplementary Table 5 [8], contrast table)
- Fig. 9 STL: 4.4/2.9/3.5e18 -> 4.58/3.09/3.72e18; interval loss -34 % -> -32.5 %; 2nd-program STL gain 0.60e18 -> 0.63e18 (DTL gain 2.0e18 unchanged)
- Fig. 9 DTL: 2.20/2.40e19 -> 2.19/2.39e19; one-shot STL 4.4e18 -> 4.62e18, one-shot DTL 2.23e19 -> 2.22e19
- R_Deep reprogram / one-shot / refilled: 0.873/0.835/0.845 -> 0.866/0.828/0.839 (bbox convention 0.863/-/0.837)
- One-shot sensitivity range: 0.842-0.823 -> 0.834-0.822
- Case B: wording "inner edge" -> "28 nm"; new value at 20 nm 1.473 MV/cm, 1.335 x planar
- Fig. 7: measurement start 1e-4 -> about 2e-5 s; new item: measurement above model up to about 26 % over 1e-2..10 s
No self-PASS; re-review required.
