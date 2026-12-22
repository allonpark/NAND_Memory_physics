# fulltext_notes_w46-s3: arXiv 2611.17634v1, DRAM read disturbance device-level framework

Access: arXiv PDF (v1) via curl, pdftotext -raw. Quarantine copy: nand-ops/work/w46/quarantine/b/. Retrieved 2026-11-20.
Read ranges (PDF pages): 1-5 and 7-17 read. Page 6 (rest of Sec. 2.3, Fig. 2 caption and text) NOT read (pdftotext timed out twice). All figure images NOT read; captions only.
One short quoted phrase (permitted): the paper calls its tail-versus-bulk picture a "working hypothesis" (Sec. 4.1).

| # | Location | Condition | Number / statement | Unit | Label |
|---|---|---|---|---|---|
| 1 | Sec. 2.1 | DIMM, FPGA test (DRAM Bender) | measured at 85 C, 4 s retention reference interval | C, s | SOURCE_REPORTED |
| 2 | Sec. 2.1 | RowHammer | tRAS 36 ns, tRP 14 ns, 8x10^7 activations | ns, count | SOURCE_REPORTED |
| 3 | Sec. 2.1 | RowPress | aggressor ON 70.2 us, tRP 14 ns, 5.68x10^4 activations | us, ns, count | SOURCE_REPORTED |
| 4 | Sec. 2.1 | ColumnDisturb | tRAS 36 ns, tRP 14 ns, 8x10^7 accesses, remote row sharing column circuitry | ns, count | SOURCE_REPORTED |
| 5 | Sec. 2.1 | device measurement, retention-like vs CD-like | drain 1.0 V, body -0.7 V, source 0.5 V (retention-like) or 0 V (CD-like) | V | SOURCE_REPORTED |
| 6 | Sec. 2.2 | TCAD wordline coupling case | rise/fall 1.25 ns, VPP 2.5 V, VBBW -0.2 V, RWL 1 kOhm, CSN 10 fF, CC 515 fF | ns, V, kOhm, fF | SOURCE_REPORTED |
| 7 | Sec. 2.2, Fig. 1e caption | calibration | array-averaged leakage of about 700,000 devices; calibration near VBBW -0.2 V | count | SOURCE_REPORTED |
| 8 | Sec. 2.2 | TCAD models | Fermi-Dirac, mobility, high-field saturation, SRH with doping dependence, band-to-band tunneling | n/a | SOURCE_REPORTED |
| 9 | Sec. 2.2 | RowPress sim hold | 7.8 us in simulation vs 70.2 us in DIMM protocol (authors flag the difference) | us | SOURCE_REPORTED |
| 10 | Fig. 3g caption; Sec. 3.1; Sec. 6 | physical high state, VG = -0.2 V | OFF-state current about 9x higher at SA-held bitline 0 V than precharge 0.5 V (I_CD/I_RT about 9) | ratio | SOURCE_REPORTED (measured + fitted) |
| 11 | Fig. 3c caption; Sec. 3.1 | traps near passing wordline, 36 ns ON, double-sided, hammer cycles for 0.1 V shift | charge loss per cycle varies by orders of magnitude with trap position | n/a (no values in text) | SOURCE_REPORTED (simulation) |
| 12 | Sec. 3.2, Fig. 4a | 6F2 saddle-fin cell, double-sided RowHammer | removing EM strongly reduces per-cycle storage-node shift; SAMD alone is small; bars compare configurations, not additive parts | n/a (values in figure, not read) | AUTHOR_INTERPRETATION of TCAD |
| 13 | Sec. 3.2, Fig. 4c | RowPress | accumulated shift over multi-us hold much larger than first ~35 ns transient | n/a | SOURCE_REPORTED (simulation) |
| 14 | Sec. 4.1, Fig. 5a/5b | measured | 0->1 first failures appear at lower hammer counts than 1->0; 1->0 outnumber 0->1 at high counts | n/a | SOURCE_REPORTED |
| 15 | Sec. 4.1, Fig. 5c/5d | simulation | data-0 shift decreases as VSN rises from 0 to delta V (self-limiting); data-1 shift changes little as VSN falls from 1 V | V | AUTHOR_INTERPRETATION |
| 16 | Sec. 4.2, Fig. 6 | simulation | NWL gives larger shift at 36 ns; PWL larger at 70.2 us hold; long-ON RowPress shows 1->0 only | ns, us | SOURCE_REPORTED (sim) / AUTHOR_INTERPRETATION (cause) |
| 17 | Fig. 7 caption | ColumnDisturb data-0 TCAD | VBL 1.0 V, VWL -0.2 V, VSN 0 V, VSUB -0.7 V, victim WL off | V | SOURCE_REPORTED |
| 18 | Sec. 4.1/Sec. 5 | caveat | average-device calibration does not establish first-failure threshold distribution; predictive compact model beyond scope | n/a | SOURCE_REPORTED (authors' limitation) |

Not read: Fig. 2 (failure counts vs row address) and its text on p. 6; all plotted values in Figs. 1-7; supplementary material (none seen).
Mismatch risk: representative TCAD hold of 7.8 us vs DIMM 70.2 us; do not mix.
Extrapolation: DRAM saddle-fin access device; the authors themselves say mechanism hierarchy may differ for 4F2 and 3D DRAM.
