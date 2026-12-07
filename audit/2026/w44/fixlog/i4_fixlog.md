# i4 fixlog (W44 item 4, RTN jitter) — response to review/review.md, item 4

Pre-fix copies: sections/_orig/i4.html (state of 2026-12-03 19:25, incl. coordinator renumbering to Supplementary Table 3), _orig/i4_checks.py, _orig/i4_checks_out.txt.
Files changed: sections/i4.html, sections/i4_checks.py, sections/i4_checks_out.txt (re-run `venv_sympy python -I i4_checks.py`, exit 0, 2026-12-07).
Not changed (out of scope): i4_notes.md (now stale on Fig./Eq.12 points), report_head/tail, sources.yaml, fulltext_notes_S4.md.

## Re-verification method
- PDF: w44/quarantine/S4/paper.pdf (same file as 2026-11-20). Rendered all 18 pages at 150 dpi with PyMuPDF 1.26.5
  (pinned, installed in a scratchpad venv only; run with python -I). Pages read by eye: p.7-12, 14, 15.
- Figure values below are visual approximations, not digitized data.

## Item-by-item
| ID | Reviewer claim | My re-check against the PDF | Verdict | Change |
|---|---|---|---|---|
| 4-B1 | Eqs. (12)(13) are stacked fractions 1/(BW_PLL·t_delay); my "typesetting error / s²" claim is false | p.14 render: both equations are stacked fractions, denominator "BW_PLL · t_delay". Only the inline sentence "tmax/tmin is equal to 1/BWPLL · tdelay" is linear | **Accepted** (my claim was wrong; it came from the text extraction) | Variables para, D3, CONTRADICTING DATA rewritten; script [4c] now a dimension check of 1/(BW·t_delay), states the withdrawal |
| 4-M1 | Fig. 9 ratios ~31-50 (abs), ~1.22 (period) reject both 1.5 and 150; Fig. 5/9 mismatch | Fig. 9: 1 GHz abs plateau ~1.8-2.2e-4; 0.1 GHz ~6.5e-3 (N 400-1600) rising to ~1e-2 (N~1e4) -> ratio ~29.5-55.6. Period 1.665e-5 / 1.365e-5 = 1.22. Fig. 5 PLL abs flattens only at N~100-200 (~6-7e-3, like 0.1 GHz); Fig. 5 period ~1.37e-5 (like 1 GHz). **Additional finding:** Fig. 11 puts the 1/BW marker at N~100 and its plateaus (~6.5e-3, ~1.66e-5) match the 0.1 GHz curves | **Accepted**, extended with Fig. 11 | F1 rewritten; new SOURCE_REPORTED figure-reading paragraph; falsification (C) states condition already met; DOE arm C now digitize/refit; script [4g] added |
| 4-M2 | Fig. 6 c2c rises monotonically to 100 ps, contrary to the "decreases toward 10 ps" text; per-metric split needed | Fig. 6: VCO ~2e-9 -> ~3e-5, PLL ~1.5e-8 -> ~3.7e-5 (1 μs -> 100 ps), monotonic. Fig. 7: VCO nearly flat, slight drop 1 ns -> 100 ps; PLL max ~150 ps. Fig. 8(a) VCO abs falls ~55 -> ~0.1 with faster τ; 8(b) PLL max ~4.5e-4 near 0.3 ns. Axes start at 1e-10 s | **Accepted** | F3 rewritten per metric; Fig. 6 recorded as contrary data (card, competing table new row, boundary (1)); SR (iv) reworded as "text states"; CLAIM qualified; UNKNOWN on τ-axis removed |
| 4-M3 | D11 sign: ΔV_FB = −Q′ln(r_g/r_t)/(2πε) for signed Q′ | Independent derivation in script [8c]: Gauss field with image on gate, zero field at channel (flat band), V_ch = 0 -> V_g = −Q′/(2πε)ln(r_g/r_t); planar limit −σx/ε | **Accepted** | D11 eq and coaxial paragraph (signed Q′, electrons raise V_FB, |ΔV| larger at smaller r_t) |
| 4-M4 | Circuit-trend grade B not justified -> C | Single simulation source, qualitative per authors, checks only arithmetic, plus F1/F3 | **Accepted** | Source box, EVIDENCE, CONFIDENCE -> C; cross-BW scaling of Eqs. (12)(13) -> D |
| MINOR a | Fig. 8 τ axis ends at 1e-7; "Fig. 8(a) window = slowest trap" wrong | Confirmed (p.11, both panels 1e-10..1e-7) | Accepted | D5, F5, script [3] now refer to Figs. 5, 9-11 window and baseline distribution |
| MINOR b | T used for period and temperature | Confirmed | Accepted | Temperature -> T_K in competing table and DOE arm N |
| S-M2 (item-4 part) | Supplementary Table referenced but absent | Confirmed | Accepted | `<h3>Supplementary Table 3</h3>` + KO/EN explanation + 12-row table (D1-D11, D6-fig) appended at section end |

No reviewer point was rebutted.

## Checks after edit
- Script re-run: exit 0; output in i4_checks_out.txt ([4c], [4g], [8c] new/changed).
- KO/EN: 36 `<p lang="ko">` each directly followed by `<p lang="en">` (72 p). HTML tag stack balanced, one `<section>`.
- No internal identifiers (S4, .py, .md, paths, tool names) in i4.html.

## Points for the coordinator (outside my write scope)
- report_tail QC "item 4 (3)" (Eq. 12/13 typo claim) must be removed, and the item-4 QC should add the Fig. 5/6/9/11 inconsistencies (S-M3).
- report_head grade summary: item 4 circuit trend is now C, not B.
- sources.yaml / fulltext_notes_S4.md: τ upper bound is 1 μs, not 1 s (reported 2026-11-20, still open).
- i4_notes.md is stale on Eq. 12/13 and "figures not read".
- Self-PASS not declared; re-review by nand-physics-critic required.

---
## Recheck round (review/recheck.md items 5 and 6, MINOR) — 2026-12-07

Pre-edit copies: _orig/i4_before_recheck.html, _orig/i4_checks_before_recheck.py.

| Recheck item | Re-check against the rendered PDF | Verdict | Change |
|---|---|---|---|
| 5: D11 "planar limit −σx/ε" with x undefined | Script [8c] uses x = r_g − r_t, σ = Q′/(2π r_t) | Accepted | D11 eq line and Supplementary Table 3 D11 row now define σ (sheet density) and x (sheet-to-gate distance); script label also defines them |
| 6: c2c called "independent of N" but rises below N ≈ 100 in Fig. 5 | p.8 render, Fig. 5 right panel: VCO about 3.5e-6 (N ≈ 6) → 4.9e-6 (N ≈ 100), PLL about 5.3e-6 → 7.6e-6, then flat | Accepted | SR (iii) now attributes N-independence to the text and adds the Fig. 5 trend; competing-table row, Electrical signatures card, CONTRADICTING DATA (vi), Supplementary Table 3 row "D5-fig"; script [4g] line added |
| Draft-history wording in the published body | grep for withdrawal/draft phrases in i4.html: none found. The check script contained one ("earlier ... claim was WRONG and is withdrawn") and "[fix ...]" tags | Cleaned | Script comments/print text made neutral (history stays only in this fixlog) |

Script re-run with -I: exit 0, i4_checks_out.txt updated. KO/EN: 36 adjacent pairs (72 p). Tags balanced, one section. No self-PASS; re-review required.
