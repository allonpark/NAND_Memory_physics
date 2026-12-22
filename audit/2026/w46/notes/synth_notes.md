# W46 synthesis writer notes (not published)

Written 2026-12-22. Independent review not done; no verdict is claimed.

## Files
- report_head.html, report_tail.html (structure, classes and anchors as W45). synth_checks.py, synth_checks_out.txt (venv sympy 1.14.0, `-I`, rc=0).
- The five item check scripts were re-run 2026-12-22: rc=0, output identical to the saved files (i2's saved file has an appended figure-reading output that i2_checks.py does not produce). Figure-reading scripts not re-run.

## Permitted item edits (originals in _orig/)
Own supplementary-table numbers only, 3 occurrences per file:
- i1.html unchanged (1, 2). i2.html 2 -> 3. i3.html 3 -> 4. i4.html 4 -> 5. i5.html 5 -> 6. Synthesis = 7.
- i3.html is generated from tools_s3/i3_src.txt by tools_s3/build.py. Resolved in review round 1: the source now says "Supplementary Table 4" and i3.html is a fresh build from it.
- i1-i5 notes and check scripts still carry the provisional numbers.
- No item cites source supplementary material, so no SI-n labels are used this week.

## Cross-references inside the issue
item 4 -> item 2 (2-terminal memory), item 5 (GaN HEMT); item 5 -> item 4 (cryogenic 1T-DRAM). All match the order.

## Synthesis claims -> support
| Claim | Support |
|---|---|
| item 1: common shift gives no write gain; s_e vs M | i1 equations; synth [10] |
| 2<->4: "refresh-free" is bias-sustained; same latch condition | i2 results (v), Eq. (1); i4 conditional latch; synth [5] |
| 4<->5: no change seen is not a mechanism | i4 activation block; i5 missing link, F2, F6; synth [8][9] |
| 3<->2<->4: loss of a floating node depends on bias history | i3 Fig. 2 reading, arm N; i2 F4, F5, boundary (2) |
| temperature labels in all five | i1 UNKNOWN list; i2 UNKNOWN list; i3 F2; i4 read-dissipation block; i5 temperature box |
| models used outside their data | i2 F2, F6; i3 F1, F6 |
| boost-loss ratio = volume factor / capacitance ratio | i4 transfer block; i3 coaxial block; synth [3] (new combination, ENGINEERING_INFERENCE) |

## Item points to look at (all three fixed in review round 1, see review/fixlog_r1.md)
1. i5 "Change vs archive": says item 4 explains cold retention by suppressed "generation/recombination"; the abstract of item 4 names recombination only.
2. i3 source box: "F1-F7 below", while the findings run F1-F9.
3. sources.yaml: s2 access_detail says 9 pages, the PDF has 11; s2 key_conditions and s3/s5 read_ranges are out of date.

## Not done
Render and PDF, independent physics review, translation equivalence (only paragraph order and digits compared by script).
