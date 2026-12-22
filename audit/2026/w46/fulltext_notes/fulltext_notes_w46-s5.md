# fulltext_notes_w46-s5: KITopen preprint of PCIM 2026 paper, GaN-HEMT charge trapping at cryogenic temperature

Access: KITopen preprint PDF (KITopen-Lizenz, not CC), curl + pdftotext -raw, retrieved 2026-11-20. Quarantine: nand-ops/work/w46/quarantine/h/.
Read ranges: extracted text characters 0 to about 25,800 of 33,283 (abstract, Sec. 1-5, acknowledgments). Remaining characters are the reference list, not read. Figure images NOT read; only axis labels/text in the extract.
Date facts: KITopen landing page "Veroeffentlicht am 13.11.2026"; RIS: PCIM Conference 2026, pp. 2735-2743, Nuernberg. Conference dates June 9-11, 2026 per web search of organizer pages. Proceedings online date unverified.
One short quoted phrase (permitted): the authors say future work will extract "trapping and de-trapping time constants" over longer times.

| # | Location | Condition | Number / statement | Unit | Label |
|---|---|---|---|---|---|
| 1 | Sec. 2.2 | DUT | 50 mOhm GaN-HEMT Infineon GS-065-030-2L, Schottky gate | mOhm | SOURCE_REPORTED |
| 2 | Sec. 2.1 | cryostat | LN2 cooled, vacuum chamber 400 mm deep, 200 mm diameter; pressure below 1e-5 mbar makes convection negligible | mm, mbar | SOURCE_REPORTED |
| 3 | Sec. 2.2 | circuit | modified DPT with LS1 parallel to DUT to reduce self-heating; inductor L_DPT = 90 uH; DC link ten 200 nF NP0 caps | uH, nF | SOURCE_REPORTED |
| 4 | Sec. 3 | timing | tmeas = 5 us on-time; Rds,on = mean of I_D and V_DS,on over 500 ns in the middle of tmeas; clamp limits V_DS,on range to 1 V | us, ns, V | SOURCE_REPORTED |
| 5 | Sec. 4.1, Fig. 6 | HS transients | RT 296 K vs CT 85 K; VGS -0.5 V/6 V; ID 10 A | K, V, A | SOURCE_REPORTED |
| 6 | Sec. 4.1 | thermal | DUT temperature (PT1000 on PCB) may differ from Tj by about 10 K (estimated via Rds,on as TSEP) | K | SOURCE_REPORTED (estimate) |
| 7 | Sec. 4.2, Fig. 7 | VDC 100 V, ID 10 A, VGS 6 V, 2 h cool-down, one point per 7 s idle | Rds,on drops from 42 to 9.6 mOhm (factor about 4.5) RT to CT; hard switching adds about 2 mOhm (Tj or hot electrons, not separated) | mOhm | SOURCE_REPORTED |
| 8 | Sec. 4.3, Fig. 8 | RT, VGS 6 V, ID 10 A; phase I 3 min unbiased, II 15 min biased, III 15 min unbiased; VDS,idle 50/100/150/200 V | dRds,on peaks at 100 V and is lower at both lower and higher voltage; trapping time constant decreases as VDS,idle rises; de-trapping time constant has no significant VDS,idle dependence; HS adds offset in phase I | V, min | SOURCE_REPORTED |
| 9 | Sec. 4.3, Fig. 9 | CT (text says 100 K here), VDC 50/100 V | dynamic variation within +-1 mOhm; 100 V peak vanishes; SS shows minimal increase in phase II | mOhm, K | SOURCE_REPORTED |
| 10 | Sec. 4.3 | interpretation | suppressed trapping/de-trapping attributed to trap freeze-out (Arrhenius-reduced emission) | n/a | AUTHOR_INTERPRETATION |
| 11 | Sec. 4.3 | limitation | no active temperature control, so slow cooling gives slight Rds,on decrease in Fig. 9; stress durations to be extended in future work | n/a | SOURCE_REPORTED (limitation) |
| 12 | Abstract, Sec. 5 | temperature naming | abstract/conclusion say 77 K; results text states 85 K (Fig. 6) and 100 K (Fig. 9) | K | UNKNOWN which applies per figure |

Not read: figure images (Figs. 1-9 plots), reference list.
Extrapolation: GaN-HEMT on one commercial part; does not transfer to VNAND traps; trap freeze-out inference only for tested stress durations.
