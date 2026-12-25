# i4 notes (W50 item 4, w50-s4) - writer notes, not published
Source: MDPI Electronics 10.3390/electronics15245842, full_text, new_this_week, online 2026-12-12.

## Read
- Main PDF 17 pages (reference list only skimmed), supplement PDF 21 pages, all figures rendered at 110 dpi. Per-device workbook parsed (22 sheets).
- NOT read: cited originals, raw waveforms/measurement files.
- Supplement from https://www.mdpi.com/article/10.3390/electronics15245842/s1 -> quarantine/w50-s4/suppl/ (HTTP 200, zip: PDF + Data_S1.xlsx).

## Files
- i4_checks.py (sympy venv) -> i4_checks_out.txt
- i4_datacheck.py <csv dir> (system Python, numpy, -I) -> i4_datacheck_out.txt. Input: sheets of Data_S1.xlsx exported one csv per sheet with i4_xlsx2csv.py <xlsx> <outdir>; csv not kept.

## Points for the critic
1. F2 LR test is ours. Campaign, temperature and read-out grid are confounded.
2. F3: Fig. SI-8 / sheet Coupling_allN for 600 V/5 us/75 C: rho -0.03,-0.03,-0.26,-0.30,+0.50 at N 100,200,250,300,350.
3. F4 correction uses m from pulse-length series at 600 V; authors call m order-of-magnitude. SD of three waveforms used, not SEM.
4. F6: SI Table 5 last row and SI Sec. 3.3; reversal absent from main text (text search and reading).
5. 600 V regression 0.826 vs 0.823 (LR 41.8 vs 42.9) unexplained. 25 C subset reproduces exactly; 75-125 C is 0.893 vs 0.889, so the difference sits in campaign 2.
6. Pooled rho 0.10/0.66 vs 0.12/0.65: rank pooling convention not identified.
7. Fig. 4a medians (-2.0, -0.75 V) computed from the Devices sheet (-2.02, -0.754 V).
8. Authors' "33 mV" gate-voltage change is counted from the first >=3x read-out; from the read-out before it the change is up to 94 mV. Not in the HTML.
9. The claim that a resistive path can also follow oxide breakdown is general background without a citation.

## Manifest vs source
- "Sec. 3.3 onward, Supplementary and figures NOT read" is superseded.
- Manifest "read-outs 9-19 min" applies to campaigns 1-2 medians; condition medians span 2-36 min.
- Manifest "each extra 0.1 V of early drift": wording of the abstract; N* is mid-to-late life (F3).
- AI-tool disclosure (statistics scripts, figures, drafting) not in the manifest; tool name omitted by rule.
- Supplement count "S1-S18" = 18 tables, 8 figures, 8 sections, 1 workbook.

Supplementary Table 4 is a temporary number. Independent review pending.
