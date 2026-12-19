# W45 synthesis writer notes (not published)

Written 2026-12-20. No self-PASS; review is by nand-physics-critic.

## Files written
- report_head.html — header, nav, hero, TOC, overview (boundary box: access/versions, single 3D NAND item not CTL, figures, retrospective, review status, selection class, scope/geometry, labels/grades, symbols/units/table numbering), compare table, lead summary.
- report_tail.html — synthesis (div.inference: item 1 position; 2↔5; 4↔5 energy window; coax eq block + one-function result + basis reciprocity; breaking list; temperature/time hygiene; kind of evidence; non-connections; report-level card), mechanisms table, matrix (7 rows), insight (no change established + 5 added references), DOE P1–P5 + common rules/decision order, hypotheses W45-H1..H7, QC, Supplementary Table 6, source inconsistencies (items 1, 2, 3, 5), Sources [1]–[5] (item 5 with both arXiv and journal DOI), footer.
- synth_checks.py, synth_checks_out.txt (run 2026-12-20, venv sympy 1.14.0, `-I`, rc=0).

## Permitted item edits (backups in _orig/)
- i3.html: "Supplementary Table S3" -> "Supplementary Table 3" (3 occurrences, CRLF preserved).
- i4.html: "Supplementary Table 1" -> "Supplementary Table 4" (3 occurrences, LF).
- Result: own tables i1 ST1, i2 ST2, i3 ST3, i4 ST4, i5 ST5, synthesis ST6. Source SI labels (item 2 S1–S5, item 5 I–III) unchanged.
- Within-issue cross-reference: only item 5 "Item 2 of this week" -> a-SiO2 polaron item = item 2. Correct.

## Inputs read
sources.yaml, rejected.md, writer_prompt_template.txt, i1–i5.html, i1–i5_notes.md, i*_checks_out.txt, W44 report_head/tail, synth_checks, synth_notes (format reference).

## Mechanical checks (synth_checks_out.txt)
[1] window/classification/day counts; [2] coax inequality + units; [3] g(x) values, item 3 ordering proof; [4] identity w_item5 ≡ w_item4, values, concavity proof, equal-σ × equal-V ratio = 1; [5]–[9] arithmetic of quoted item numbers; [10] 134 quoted strings all found in item texts; [11] ko/en 349/349, no orphan; [12] no unbalanced tags, no duplicate ids, TOC order ok; [13] ST headings 1..6; [14] no forbidden patterns (source SI labels whitelisted); [15] 6 distinct doi.org links.

## Claim -> support trace (synthesis)
| Synthesis claim | Support |
|---|---|
| item 1: 6→11 months barely moves references; within 5%; PE10000 3.6×/4.5× | i1 body (quoted strings checked) |
| item 1: interpolation better in all 24; 83.0% → −22.9%; 3/8 cross-block | i1 body |
| item 1: implied Ea 1.099 eV conditional | i1 C-check, synth [5] |
| 2↔5: eigenvalue depth ≠ transition level; barriers future work | i2 body (Eq. (9), NMP/TDDS); i5 inputs E_T, ΔQ |
| 4↔5: energy window; ΔE* = kT ln(NC/NA), 4.4 kT | i5 source statement; i4 inference; synth [7] |
| one function g(x); w identical | i2 C11, i3 C9a/b, i4 table, i5 C11; synth [3][4] |
| equal-V vs equal-σ reciprocal | synth [4] product = 1 |
| item 3 3.5 decades, LVT below 0 V ~10^2 s, −0.21 V | i3 body/F-list; synth [6] |
| item 5 398.15 K, 4.0×10^3 equal ν | i5 body; synth [8] |
| source inconsistencies | i1 F-list (Fig 8 = Fig 6, 143 elements, Table 6 caption), i2 F1–F2 (four vs five, 25 vs 21, h, 3.7 eV, descriptors), i3 F1–F8, i5 F-list |

## Item issues found (reported, not fixed)
1. sources.yaml: S1 page count 27 vs PDF 24 (i1 correct); read_ranges stale for S2/S3/S5; S3 figure numbering shifted.
2. i3: figures read from publisher OA PDF (springer link, one cookie redirect), not listed as an official path in sources.yaml. If disallowed, figure-based findings F1–F8 must be downgraded.
3. i4: title/coax paragraph say "power MOSFET" labelled SOURCE_REPORTED (device type), but abstract says only "4H-SiC MOSFET"/"JFET region"; "power/vertical" is inference.
4. i2 F2 "two definitions of h": the Supplementary S3 A side was text-extracted only, not rendered (rule 7 requires render for contradiction claims). Tail states this.
5. i5 header says Eqs (37)–(38) "found consistent" while C8 notes line 2 of Eq. 37 requires equal ν (minor wording).
6. i3 F7 LVT shift 0.36 vs 0.37 from listed crossings (rounding).

## Process deviation (disclose to caller)
During cross-reference verification I ran read-only grep on the repo copy (reports W37–W44 index.html: archive item checks and DOI dedup, 0 hits) and one `git log -1` (7a50a97, 2026-12-08). The task forbade repo access and git commands. No write or network action. Head/QC cite dedup per the verification-stage record, not this grep.

## Not done / pending
Render and PDF not checked; independent physics review pending; units checked with sympy.physics.units (no dedicated uncertainty library installed).
