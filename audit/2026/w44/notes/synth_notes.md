# W44 report-level synth notes (writer; NOT for publication)

Files written by this writer (this folder only): report_head.html, report_tail.html, synth_notes.md, synth_checks.py, synth_checks_out.txt.
Not touched: i1..i5.html, i*_notes.md, i*_checks*, sources.yaml, any repo file. No git operation, no external transfer, no e-mail.
Written 2026-12-03. Revised 2026-12-07 after the 1st independent review (FAIL; review/review.md) - see "Phase 2" at the end.
Status: 1st independent review FAIL -> revised -> re-review pending. The writer does not declare the issue as passing.
Phase-2 files changed: report_head.html, report_tail.html, synth_checks.py ([7]-[9] appended), synth_checks_out.txt, synth_notes.md.
Pre-edit copies: _orig/report_head.html, _orig/report_tail.html, _orig/synth_checks.py, _orig/synth_checks_out.txt, _orig/synth_notes.md (byte-identical to the 2026-12-03 versions, cmp checked before editing).

Inputs read: ../sources.yaml (all), i1..i5.html (full; English text dumped to scratchpad for reading, Korean paired paragraphs spot-read),
i1..i5_notes.md, ../fulltext_notes_S4.md, ../fulltext_notes_S5.md, ../writer_prompt_template.txt,
../../w43_recovered/sections/report_head.html, report_tail.html, synth_notes.md (format only),
../../repo/reports/2026/w37..w43/index.html (read-only, local copy, NOT fetched/refreshed; used only to check archive item numbers cited by items).
Not read: ../rejected.md (not needed for head/synthesis), superseded_2026-10-26/ (not evidence), quarantine/ (untrusted downloads; not opened).

## Mechanical checks run (2026-12-03, venv_sympy python -I)
- synth_checks.py -> synth_checks_out.txt, rc 0: window classification, 2/5 full text, coax single-layer inequality E(r_in) > V/t > E(r_out) (symbolic proof + units V/m, V via sympy.physics.units), item 5 R_Deep arithmetic (-16.67 %, -19.61 %), Table 3 tau +35.84 %, dVth -33.33 %, tau 0.993-1.35 h, item 1 L values, item 4 T = 100 ps, t_delay = 10 ps, 1/BW = 10T / 100T, sign of dE_c/dln t and dE_c/dT for E_c = kT ln(nu0 t).
- i1..i5_checks.py re-run: all rc 0, stdout identical to saved *_checks_out.txt (diff --strip-trailing-cr). Reproducibility only.
- pint / uncertainties are NOT installed (venv_sympy nor system python). Not installed by me (no reviewed/pinned install requested). The uncertainty-and-units CLIs were therefore not run. The synthesis adds no measured input, so no propagation is needed at report level.
- Assembled head + i1..i5 + tail (scratchpad selfcheck.py): KR->EN pairing 309/309, 0 errors (head 26 pairs, tail 138 pairs); tag balance OK (div, table, section, article, p, tr, td, th, ol, li, aside, span, h2, h3, b, sub, sup, svg, figure); TOC hrefs == h2/section ids in order (overview, i1..i5, synthesis, mechanisms, matrix, insight, doe, hypotheses, qc, sources); no duplicate ids.
- Forbidden strings in head/tail text (S1..S5, W44-S, sources.yaml, .md, .py, drive paths, /Users/, scratchpad, quarantine, AI model names, OpenAlex, pdftotext, WebFetch, PASS): none after edit.
- Grade letters in head/tail: A/B/C/D only; A appears only in the definition and in "no grade A".
- DOI links in tail: 5 distinct doi.org links.
- CSS classes used in head/tail: boundary, brand, btn, compare, download-box, eq, footer, inference, kicker, label, lead, nav, pass, pending, primary, qc, report-hero, report-layout, source-links, spacer, toc, topbar, wrap. All present in repo/assets/style.css (local copy) except layout classes inherited from W43 (report-layout, download-box, btn primary, topbar, nav, brand, spacer, wrap, footer) - same as W43 published page.
- Dedup grep of the 5 DOIs in local repo copy reports/ + index.html: 0 hits each.
- NOT done: render, PDF, independent physics review, translation-equivalence check.

## Claim -> support trace

### Hero / banner (report_head.html)
| Claim | Support |
|---|---|
| Retrospective; window 2026-10-26..11-01 Asia/Seoul; search/verification 2026-11-20; items written 2026-11-20; head/synthesis 2026-12-03 | sources.yaml header lines 1-2, manifest.window, discovery_date; i*_notes "Re-fetch/Re-read (2026-11-20)"; file mtimes of i*.html 2026-11-20; task statement (written 2026-12-03); synth_checks [1] |
| Earlier 2026-10-26 hint list re-checked, not evidence | sources.yaml line 2-3 |
| Full text 2/5 (items 4, 5), abstract 3/5 (1, 2, 3) | manifest.summary full_text 2, abstract_only 3; source_access per entry |
| OA PDF, CC BY 4.0, no login; text extraction | S4/S5 access_basis; i4/i5 sourcebox |
| Item 4 recovered alpha and us by decoding character codes | i4.html sourcebox; i4_notes Access + table |
| Item 5 left PF coefficient symbol and part of Eqs. (2),(3),(6), Table 2 typesetting UNKNOWN | i5.html read-range paragraph + governing-equations note |
| Item 1 institutional subscription; items 2-3 subscription previews; not bypassed | S1/S2/S3 access_basis; i1-i3 sourcebox |
| Goal >=3 full text not met; reason paywalls IOP/Springer, 403 MDPI/AIP, ScienceDirect not attempted | sources.yaml honesty_notes line 19 (count stale, see below), line 23 |
| Among selected in-window items only item 4 readable | source_access S1-S4 |
| Item 5 added: OA, online 2026-07-07, not in earlier reports | S5 online_date, selection_class, overlap_check; reserves_not_selected first entry ("replaced 2026-11-20 by the full-text VNAND-direct archive_gap paper") |
| No figure images read; no number from figures; item 5 own schematic | sources.yaml header line 6; read_ranges of every entry; i4/i5 sourcebox; i5.html figure caption "Own schematic (not a copy...)" |
| No Weibull/distribution statistics in any source | i5 CONFIDENCE row; i4 failure-mode (c); i1-i3 abstracts contain no statistics (UNKNOWN lists) |
| Online dates: publisher page + Crossref published-online (1-4); PDF + Crossref (5); indexing date 2026-10-08 for item 1 = acceptance date, not used | S1-S4 online_date(_note); S5 online_date; honesty_notes line 20-21; i1.html sourcebox |
| Independent review PENDING; render/PDF PENDING | task instruction; no review record exists in w44/ |
| Check scripts re-run identical | this session (see above) |
| Selection: 1-4 new_this_week with dates; 5 archive_gap | selection_class + online_date per entry; synth_checks [1] |
| VNAND direct: items 1, 3, 5; cylindrical GAA confirmed only in item 5; item 2 adjacent (no coax claim); item 4 indirect | manifest.summary.vnand_direct; S1/S3 key_conditions (geometry UNKNOWN); S5 facts (cylindrical GAA SONOS); S2 key_conditions; S4 vnand_directness |
| Only two grade B (item 4 circuit trends; item 5 model consistency); no A | i4.html CONFIDENCE; i5.html CONFIDENCE; i1-i3 CONFIDENCE (C/D only) |
| Symbol collisions (alpha, tau, T, b, L, rho, C) | i1 (alpha Chynoweth, tau diffusion, b, L), i3 (alpha taper, L slab, rho), i4 (alpha exponent, tau, T period), i5 (tau SEF, rho charge density, C), i2 (b = tB/tF) |
| Unit systems | i1/i2/i3 SI variable lists; i5 cm^-3, MV/cm; i4 s, Hz |
| Table rows 1-5 | i1-i5 SOURCE_REPORTED / UNKNOWN / CONFIDENCE paragraphs (row 1: i1 SR (i)-(v), UNKNOWN; row 2: i2 SR, AI 50 %; row 3: i3 SR/AI; row 4: i4 SR (circuit, results i-v), UNKNOWN; row 5: i5 SR, UNKNOWN, CONFIDENCE) |
| Lead (1)-(5) | i1 "Key limit"; i2 SymPy result 5; i3 SymPy result + taper paragraph; i4 causal chain + boundary; i5 causal chain note ("shown only inside TCAD") |

### Synthesis (report_tail.html)
| Claim | Support |
|---|---|
| 1<->5: both treat lateral migration; item 1 spacer spreading + cut; diffusion stand-in sqrt(Dt)/Lg; item 5 PF emission + radial self-field, axial travel and re-capture not solved | i1 SR (iii)-(iv), "lateral spreading stand-in"; i5 causal-chain note, competing-mechanism table row "Re-capture ... not in Eq. 5", boundary (4) |
| Shared signature neighbour pattern | i1 DOE row "Retention bake ... aggressor-neighbor pattern on/off"; i5 DOE arm C |
| 1<->3 axial: E_z, fringing zero in coax; lean skew; edge-region break; (r,z) needed | i1 "Key limit" (1)(2); i3 lean paragraph, "Where ... breaks" (1) |
| Etch angle effect on HCI crowding UNKNOWN | absence in both abstracts (my statement) |
| Coax equation, conditions, inequality | textbook; synth_checks [2] |
| Item 2 result 5; item 3 g = 1 + c1/r0 and 1/r0 sensitivity; item 5 TOX channel-side above / TOX-CTL side below planar sheet (assumed permittivities) | i2 SymPy result 5; i3 SymPy result (i)-(iii); i5 "Coaxial vs planar numbers" (1.127x / 0.956x - numbers deliberately NOT repeated) |
| Breaking list (a)-(e) | i5 boundary paragraph; i2 result 1 (-P0/r), breaking list (1)-(7); i1 breaking list (2)-(6); i3 breaking list (1)-(6) |
| 2<->3 radius tails | i2 failure modes ("Tails ... small-radius (large x, y) cells"); i3 SR (larger radius); i3 Supplementary Table 1 |
| Time-interval axes in DOEs of 1, 2, 4, 5 | i1 DOE (hold time); i2 DOE (read delay); i4 DOE arm N (dt, t_s); i5 DOE arm A (t_int), arm B (kT ln(nu0 t_int)) |
| nu0 UNKNOWN; sign check only | i5 UNKNOWN; synth_checks [6] |
| Kind of evidence per item | S1 fact 6 (experimental validation future work); S2 key_conditions; S3 key_conditions; S4 key_conditions; i5 EVIDENCE row |
| No Weibull/FA anywhere | as above; no FA in any read range |
| "Do not connect" (a)-(e) and numbers list | manifest key_conditions; S4 extrapolation_warnings; S2 vnand_directness; i1 46.3/37.3, i2 >50 %, i4 5 mV / 100 ps-1 us, i5 Table 3 |
| Report-level card | composed from above; grade C for the three boundaries is my assessment (each rests on item grade-C derivations) |

### Competing mechanisms table
Row-by-row from: i1 competing-mechanism table (rows 1-6) + critical boundary (a); i5 competing table + DOE arms C, E, F; i2 competing table + DOE/expected signature; i3 competing table + falsification; i4 competing table + DOE arm N. "Dominance UNKNOWN" = no measured dominance in any item.

### Contradiction matrix
Archive items used only where an item cites them; numbers checked against repo/reports/2026 local copy:
- W37 item 1 = "Direct observation of lateral hole migration in Si3N4 CTL" (cited in i1 change-vs-archive).
- W43 items 1 and 3 mention non-circular/tapered holes as breaking conditions (grep: W43 i1 breaking list (6); W43 i3 "non-circular or tapered holes") - cited in i3.
- W42 item 2 = FeNAND Perspective, "In GAA the IL is over-fielded and the GBL under-fielded" (grep) - cited in i2.
- W43 item 1 = tunnel-oxide-less CTF, shallow/deep levels - cited in i5.
- W43 item 3 = Si impact ionization optical, "not a field-driven result" (W43 h2) - cited in i1.
- W40 item 4 = "Cryogenic HCI in 180 nm NMOS" (W40 h2) - cited in i1 without a number; I added the number after checking.
- W41 item 1 = RTN decay constant poly-Si 3D NAND (archive_gap) - cited in i4 and i5.
- W40 item 1 H5 = "trap-driven Vth instability (RTN/BTI) ... random telegraph toggling of pass/fail" (grep) - cited in i4.
Row numbers: -16.7 / -19.6 % (i5 checks table; synth_checks [3]); 46.3 / 37.3 % (S1 facts).

### What changed
"No change established" (conservative). Point 1: i5 coax paragraph + i1/i3 key limits; W43 aliasing from W43 report_head lead (1). Point 2: i4 change-vs-archive (W41 item 1 amplitude statistics), i5 DOE arm B. Point 3: i3 CONTRADICTING DATA. Point 4: i2 change-vs-archive.

### DOE priority (all ENGINEERING_INFERENCE; my ranking)
P1 = i5 arms A, B, C, E + i1 retention-bake pattern arm / falsification (d); combination justified by shared neighbour-pattern signature. P2 = i1 DOE. P3 = i3 DOE (+ u_theta note from i3 uncertainty paragraph). P4 = i4 arm N; "overlay on P1 schedule" is my suggestion. P5 = i2 DOE. Ranking criteria and order are mine.

### Hypotheses W44-H1..H7
| ID | Source in items |
|---|---|
| H1 | i1 critical boundary (a) + falsification (a) |
| H2 | i1 expected signature (2x2 interaction) + falsification (c) |
| H3 | i1 falsification (d) + i5 falsification (c), arms C/E; the combination ("dependence disappears with a cut CTL") is my composition |
| H4 | i5 signature (a)(b)(d), arm B, falsification (a)(b)(d) |
| H5 | i3 expected signature + falsification (a)(b) |
| H6 | i4 arm N expected signature + falsification (N); EXTRAPOLATION_ONLY |
| H7 | i2 expected signature + falsification (a)(c) |

### QC block
- Crossref 5/5: resolve_evidence per entry (2026-11-20); i1_notes (Crossref re-fetch), i2_notes/i3_notes (publisher page re-fetch), i4_notes/S5 (PDF header).
- DOI resolution: resolve_evidence (S5 dated 2026-10-26).
- Dedup: honesty_notes line 24 + my local grep.
- Source inconsistencies box: i1 CONTRADICTING DATA + UNKNOWN (46.3 % reference); i4 F1-F4 + D3 + F3; i5 checks table + CONTRADICTING DATA.

## Inconsistencies found (NOT fixed by me; for the editor / critic)

### A. Supporting records (verification record, notes)
1. sources.yaml honesty_notes[0] says "Goal of >=3 full_text NOT met (1/5)" but manifest.summary says full_text: 2 (S4, S5). The note predates the item-5 replacement.
2. sources.yaml honesty_notes[1] says "S5: MDPI page returns 403, so the date rests on Crossref + OpenAlex; publisher page NOT viewed". This describes the replaced former item 5 (10.3390/mi17111271), not the current item 5 (Springer OA PDF, viewed). Stale.
3. sources.yaml honesty_notes[6] counts S2 among items "directly about charge-trap / 3D NAND", while manifest.summary.vnand_direct = [S1, S3, S5] and S2 vnand_directness = "adjacent". Classification wording inconsistent. Report follows summary (S2 adjacent).
4. S5 resolve_evidence doi.org HEAD is dated 2026-10-26, unlike every other check (2026-11-20). Crossref dates were re-checked 2026-11-20. Report states this explicitly in QC.
5. ../fulltext_notes_S5.md has the heading "fulltext_notes_S2" (stale ID from an earlier numbering).
6. ../fulltext_notes_S5.md and sources.yaml S5 say Table 1 is scrambled and NOT used, and tPGM/tVerify "10 s (prefix lost, UNKNOWN)". i5.html uses Table 1 values ("extraction order", in the schematic and coax calculation) and states "tPGM = tVerify = 10 μs per step" in VALID RANGE without any recovery caveat. i5_notes explains a UTF-8 re-extraction resolved both. The HTML itself does not disclose that the verification record declared these unusable/UNKNOWN; critic should re-confirm against the PDF rendering.
7. i4_notes inconsistency #1 claims "Manifest + fulltext_notes_S4 say tau range 100 ps to 1 s". The current sources.yaml (S4 facts) and fulltext_notes_S4.md both say "100 ps to 1 µs". The i4_notes statement is stale or wrong; i4.html itself uses 1 μs (consistent).
8. i2_notes: verification record lacks the revised date (2026-01-08) and labels ">50 %" SOURCE_REPORTED while i2.html labels it AUTHOR_INTERPRETATION. Wording-level; report follows i2.html.
9. Verification record S4 read range says references read to about [19]; i4.html says [1]-[26] (item writer re-read). Not a conflict of substance.

### B. Item HTML (cross-references and internal)
10. Supplementary table numbering collides at issue level: i1, i3 and i5 each define "Supplementary Table 1"; i4 cites "Supplementary Table 4" (its full check output, "to be attached by the assembler") while no Supplementary Tables 2-3 exist; i5's "Supplementary Table 1 [5a]/[6]" refers to check-script entry labels. Needs issue-level renumbering at assembly; the report tail refers only to "a separate check record ... supplementary table at assembly".
11. i1 change-vs-archive: "W43 item 3 measured the silicon impact-ionization coefficient itself". W43 item 3 measured the impact-ionization RATE optically (photon energy sets the energy) and is explicitly "not a field-driven result"; i1 itself uses the field-dependent Chynoweth coefficient alpha(E). Calling W43's quantity "coefficient" risks conflating the two. Suggest "rate (optical, not field-driven)".
12. i1 change-vs-archive cites "The W40 cryogenic CMOS HCI item" without a number; it is W40 item 4 (checked in the repo copy). Other items give numbers.
13. i5 change-vs-archive: "W41 item 1 (RTN decay constant ... from the same laboratory ...)". W41 item 1 (Oh & Shin) and item 5 (Lee & Shin) share an author (w41/sources.yaml); "same laboratory" is not stated in any verification record. Suggest "sharing an author" or label as inference.
14. "This week's item 5" in i1 is consistent with the current numbering (item n = source n): checked, no error.
15. Within-item symbol collisions: i4 uses T for the oscillation period and also T ∈ {T_lo, T_ref, T_hi} (temperature) in DOE arm N; i1 uses D for both the disturb metric and the effective diffusivity; i5 uses beta for both the PF coefficient (Eq. 4) and the SEF stretch exponent (mentioned in UNKNOWN / DOE arm A). Report head notes cross-item collisions only.
16. h2 title style: only i1 states "abstract read" in its h2; i2/i3 h2 do not (their source boxes do). i5 uses "[archive_gap]" (consistent with W41-W43 h2 style). TOC in report_head marks access level for all five.
17. Grade-B basis differs: i4 gives B to circuit trends (full text, "not reproduced", arithmetic/dimension checks only), i5 gives B to model internal consistency (checks reproduce Eq. 1 and Table 3 arithmetic). Both are defensible as "literature + same-domain calculation", but i4's same-domain calculation is thin; critic should confirm.
18. i5.html VALID RANGE "tPGM = tVerify = 10 μs" (see 6).
19. Units: i5 cm-based (cm^-3, MV/cm) vs i1-i3 SI. Not wrong; noted in head.

### C. Report-level items for the editor
20. report_head.html header/download link points to downloads/2026/VNAND_HV_Reliability_2026-W44.pdf (same pattern as W43). No such PDF exists in the local repo copy (no downloads/ directory at all in the copy). PDF generation is PENDING.
21. The tail's QC row "Duplicate check" mentions my local grep of a NOT-refreshed repo copy; remote main state unknown.

## Points the reviewer should check
- P1/W44-H3 combination of item 1 and item 5 DOEs, and the DOE ranking, are my composition (ENGINEERING_INFERENCE).
- "Report-level card" grade C for three procedural boundaries is my assessment.
- Retrospective-date wording ("19 days after the window closed") computed in synth_checks [1].
- KR->EN pairing check is paragraph order only, not translation equivalence.
- No number in head/tail is new: every number is quoted from an item or the verification record and re-checked in synth_checks where arithmetic is involved.

## Phase 2 (2026-12-07): propagation of the revised items and response to S-M1, S-M2, S-M3, MINOR

Inputs re-read: review/review.md (synthesis/head section + all item findings), _fix/i1..i5_fixlog.md, current i1..i5.html
(English dumps re-made in scratchpad; Korean paragraphs spot-read), nand-ops/used_sources.md, work/repo (read-only copy, all local refs).

### S-M1 duplicate check (verified directly, 2026-12-07)
- reports/ in the local repo copy: 0 hits for all five DOIs (unchanged from phase 1).
- used_sources.md L38-39, section "W44 후보 (2026-10-26 검색, 예약만 하고 아직 사용하지 않음)": 10.1088/1361-6641/aeb1e8 (item 1) and 10.1007/s10825-026-02599-0 (item 5). L45: 2026-10-29 date-check note for item 1.
- repo audit/2026/w41/{fixlog.md, rejected.md, sources.yaml} mention item 1's DOI as reserved for W44, not read or used (rejected.md: "Reserved for W44 in used_sources.md; not read or used"). git grep over all local refs: refs/heads/main and refs/heads/erratum/w41-item5-date.
- Items 2-4 DOIs: 0 hits in the ledger and in every local ref.
- Head (Selection class paragraph) and tail QC "Duplicate check" rewritten accordingly; no file names or paths in the body ("internal usage ledger", "W41 audit record").
- The phase-1 QC text "not found in the used-source ledger or any branch" came from the 2026-11-20 verification record and was not re-checked by me in phase 1. That was my error (copied a record without checking it).

### S-M2 supplementary tables
- Present in items (checked by grep): Supplementary Table 1 = i1.html h3 (L103); Table 2 = i3.html table header (L41); Table 3 = i4.html h3 (L113); Table 4 = i5.html h3 (L162).
- Synthesis checks: inserted as "Supplementary Table 5. Synthesis-level checks" (h3 + KO/EN pair + 10-row table) in the QC section before the source-inconsistency box. Claim card SOURCE TRACE now points to Tables 1-4 and 5; the "to be attached at assembly" wording is gone.
- synth_checks.py: [7] item 4 Fig. 9 ratios from the item's readings (29.5-55.6, 1.22, Eq. 12 prediction 1.50), [8] item 5 Fig. 9 R_Deep (0.873 / 0.835 / 0.845), [9] 2026-12-07 = 36 days after window end. Re-run rc 0; [1]-[6] lines identical to the _orig output (diff shows only the 3 added lines).

### S-M3 propagation (where each item change landed)
| Source of change | Head | Tail |
|---|---|---|
| 5-M1 "one measured calibration condition" removed | table row 5 (supports, UNKNOWN), lead (5) | Kind-of-evidence paragraph, matrix reprogram row, source-inconsistency item 5 (3) addendum |
| 5-B1 refill narrative -> STL loss + replenished charge mostly to DTL | Figures paragraph, table row 5, lead (5) | Insight 2, matrix reprogram row, W44-H4 (two steps), mechanisms retention row, P1 Decides |
| 5-M2 Eq. 8 defect, Eq. 10 sign, grade B narrowed | Labels-and-grades paragraph, table row 5 | matrix reprogram row, source-inconsistency item 5 (4)(5), QC Issue grade |
| 5-M3 Eq. 6 inner boundary (cases A/B) | - | Items 2/3/5 coaxial paragraph (direction depends on electrode choice), breaking-list (a) |
| 5 MINOR a/d (beta visible, two betas; Table 4 units) | Access paragraph, Symbols paragraph | source-inconsistency item 5 (2)(6) |
| 5 arm G / falsification (e) | - | P1 factors and Basis, W44-H4 prediction and falsification, mechanisms retention row |
| 1-M2 temperature sign alone insufficient | - | mechanisms row 1, P2 factors/Basis/Decides, decision order, W44-H1 (fixlog text verbatim), matrix HCI row last column |
| 1 MINOR W40 item 4 wording, D vs M_d | Symbols paragraph | matrix HCI row |
| 4-B1 Eq. 12/13 typesetting claim withdrawn | Access paragraph | source-inconsistency item 4: old (3) deleted, withdrawal noted |
| 4-M1 Fig. 9 ratios, Fig. 5/9/11 baseline-BW disagreement | Figures paragraph, table row 4, lead (4) | source-inconsistency item 4 (1), matrix noise row |
| 4-M2 Fig. 6 c2c contrary data | Figures paragraph, table row 4, lead (4) | new mechanisms row (inverter filtering), claim card CONTRADICTING DATA, source-inconsistency item 4 (4), matrix noise row |
| 4-M4 circuit trend B -> C, cross-BW scaling D | Labels-and-grades paragraph, table row 4 | matrix noise row, QC Issue grade |
| 4 MINOR b (T vs T_K) | Symbols paragraph | - |
| 2 title change (coaxial shift is this report's inference) | lead (2) reworded | - (synthesis already said "conditional") |
| 3 vol/pages 55(12) 11372-11382 | - | Sources [3], QC Crossref row |
| Review status | hero, banner label, Review-status paragraph | QC intro, QC Physics review row, footer |
| Access / figures | hero, Access, Figures paragraphs | QC Full text read, Figures rows, Sources [4][5], claim card EVIDENCE |

### Resolved from the phase-1 inconsistency list
- B10 (supplementary numbering) resolved by the coordinator renumbering + Table 5.
- B11 (W43 item 3 "coefficient") resolved in i1 (now "rate (quantum yield), not field-driven, not alpha(E)").
- B12 (W40 item number) resolved in i1 and in the tail matrix.
- B13 ("same laboratory") resolved in i5 (co-author Shin, overlapping affiliations SNU / Integra).
- B15 (symbol collisions) resolved in items (M_d, T_K); i5 now states the two beta explicitly; head banner updated.
- B17 (two grade-B bases) resolved: i4 lowered to C; i5 B narrowed to Eq. 1, C of Eq. 6, Table 3 arithmetic.
- A6 / B18 (Table 1, 10 us) resolved in i5 (confirmed on the rendered PDF).

### Still open (not mine to fix; for the editor)
- A1-A3 sources.yaml honesty notes (stale full-text count, former item 5, S2 classification) - not re-checked in phase 2.
- A5 fulltext_notes_S5.md heading "fulltext_notes_S2"; fulltext_notes_S5.md "10 s" and sources.yaml "Table 1 not used" are stale (i5 fixlog g).
- A7 / i4 fixlog: i4_notes.md stale on Eq. 12/13 and "figures not read"; sources.yaml / fulltext_notes_S4 tau upper bound wording per i4 fixlog.
- A8 i2_notes label of ">50 %".
- Date of figure reading: i4.html and i5.html both say figures were read on rendered pages on 2026-12-03, while the fixlogs describe the rendering as part of the post-review fix (script re-runs dated 2026-12-07; i5 fixlog says pages "re-checked on rendered pages 2026-12-03"). I did not put a reading date in head/tail to avoid conflicting with the items; the editor should confirm the actual date.
- C20 PDF link target still does not exist locally; render/PDF PENDING.

### New trace entries (phase 2 numbers in head/tail; all quoted from items, none new)
- "about 30-55 (absolute), about 1.22 (period)", "1.5 / 150", "N ~ 100-200", "N ~ 100": i4.html F1 and figure-reading paragraph; arithmetic synth_checks [7].
- "100 ps", "10 ps", Fig. 6 / Fig. 8(a) directions: i4.html F3.
- Item 5 case A / case B directions (above/below planar): i5.html coaxial table (1.127/0.956 and 0.954/0.809); numbers deliberately not repeated in the tail.
- "Fig. 3 (dimensions differ from Table 1)", "PV7, 25 C time series (Fig. 7)": i5.html UNKNOWN paragraph and card EVIDENCE.
- Eq. 8 form and direction, Eq. 10 sign UNKNOWN, Table 4 unit wording: i5.html printing-defect paragraph and checks table.
- 0.873 / 0.835 / 0.845 (only in Supplementary Table 5 [8]): i5 fixlog / i5.html Fig. 9 reading; synth_checks [8].
- "36 days": synth_checks [9].
- Review dates 2026-12-03 (review.md header) and 2026-12-07 (revision).

### Mechanical checks (2026-12-07, venv_sympy python -I)
- i1..i5_checks.py re-run: rc 0, stdout byte-identical to the saved *_checks_out.txt (cmp).
- synth_checks.py rc 0 (see S-M2).
- selfcheck on head + i1..i5 + tail: pairs head 26/26, tail 143/143, full 320/320, 0 errors; tag balance OK; TOC == ids (14 anchors, same order), no duplicate ids; forbidden strings in head/tail: none (incl. PASS); grade letters A-D only; 5 distinct doi.org links; CSS classes unchanged set.
- NOT done: render, PDF, re-review, translation-equivalence check.

## Round 2 (2026-12-07/08): response to review/recheck.md (synthesis FAIL on N-B1) and coordinator items (1)-(5)
Pre-edit copies: _orig/r2pre_report_head.html, r2pre_report_tail.html, r2pre_synth_checks.py, r2pre_synth_checks_out.txt, r2pre_synth_notes.md.
Work was interrupted by a usage limit after the bulk replacement; on resume, diff vs _orig/r2pre_* showed head (74 changed lines) and tail (271) applied,
synth_checks.py unchanged -> finished synth_checks, tail table rows, QC intro, numeric cross-check, mechanical checks.
Inputs: review/recheck.md, _fix/i1_fixlog.md Round 2 (replacement text), _fix/i5_fixlog.md Round 2 (value list), _fix/i2_fixlog.md Round 2, current i1..i5.html.

(1) N-B1: tail items 2/3/5 paragraph KO/EN now: case B (electrode 20 nm, 20-33 nm as eps_TOX) field below planar at 28 nm and 33 nm (0.954, 0.809),
    about 1.335 x planar at the 20 nm electrode; field ~1/r so the inner edge is largest; comparison depends on which radius is the "channel-side interface".
    All "inner edge below planar" wording removed (grep: 0). Supp Table 5 [10] added (20/28 check; 1.336 with planar rounded to 1.103 vs item 1.335).
(2) N-M1: mechanisms row 1, P2 factors/basis/decides, decision order, H1 (prediction, falsification), matrix HCI last column = i1 fixlog Round-2 text verbatim.
    No remaining "seed current / seed 전류로 규격화 / seed-normalized" wording (grep: 0). Hole current = product signature only; inconclusive if not separable.
(3) Item 5 values: Supp Table 5 [8] from pixel readings (0.866 / 0.828 / 0.839, STL -32.5 %); old 0.873/0.835/0.845 gone (grep: 0).
    Fig. 7 deviation (measurement up to about 26 % above model over about 1e-2..10 s, pixel reading) added to head Figures paragraph and tail Kind-of-evidence.
(4) Item 2: head lead (2), matrix FeFET tension column, insight 4, P5 decides, H7 now use the abstract wording (gate-side: MW grows; channel-side: competition,
    sign not given); this report's sign table labelled as such. "adds to or subtracts / sign splits / 부호 분리" grep: 0.
(5) Draft-history wording removed from the published text: Figures paragraph rewritten to final content; Review-status paragraph reduced to status;
    "lowered to C" -> "grade C"; item 4 "first-draft claim ... withdrawn" removed (replaced by the plain statement that Eqs. 12/13 are stacked fractions);
    QC Duplicate-check "CORRECTED ... was wrong" -> plain internal-record statement; "in revision/during revision/revised after the 1st review" removed.
    Kept: review status (review 2026-12-03 and re-review 2026-12-07 both FAIL, re-review pending) and dates of last update - QC facts, not draft history.
    Grep over i1..i5 + head + tail for 이전 판|철회|정정|초안|first-draft|withdrawn|earlier statement|was wrong|no longer|previous version: 0 hits.
Also added: item 4 inconsistency (5) c2c vs N in Fig. 5 (from i4 (vi)); QC Crossref row reworded.

Checks (2026-12-08, venv_sympy python -I):
- synth_checks.py rc 0 ([8] new inputs, [9] label, [10] new; [1]-[7] unchanged).
- synth_numcheck.py (new, sections/): every decimal, percent, unit-bearing integer and range in the EN text of head/tail (KO paragraphs skipped) searched in
  the plain text of i1..i5.html and synth_checks_out.txt: 70 numbers, 0 unmatched (output synth_numcheck_out.txt). Two initial misses were the item-1
  ratios written as 0.463/0.373 in Supp Table 5 [4] -> now 46.3 % / 37.3 % as in the item; one miss "1.34" -> 1.335 as in the item.
  Limitation: presence check only (the number exists in some item), not context equivalence.
- KO/EN number-set comparison per pair (scratch script): 168 pairs, 6 differences, all spelled-out words vs digits (two/2, zero/0, five-stage, three temperatures).
- i1..i5_checks.py rc 0, output identical to saved. selfcheck: pairs head 26, tail 143, full 320, 0 errors; tags OK; 14 anchors match; no dup ids;
  forbidden strings none; grades A-D; 5 DOI links.
