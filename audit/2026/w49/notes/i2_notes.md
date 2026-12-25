# i2 notes (W49 item 2, w49-s2) - writer notes, not published
Source: arXiv:2612.01721 v1, full_text, new_this_week, online 2026-12-01.

## Read
- All text of 32 pages incl. references and Supporting Information. Figs. 1-10, Table 1, SI-1..SI-5 rendered and viewed.
- NOT read: cited originals, authors' data files.

## Files
- i2_figread.py <pdf> <out.json> (system Python, -I): marker centres and I-V curves of vector figures -> i2_figread_out.json
- i2_checks.py i2_figread_out.json (sympy 1.14.0 venv) -> i2_checks_out.txt

## Points for the critic
1. F1 reuse: marker coordinates agree within 0.3 mV (C1). Fig. 7 caption (p.12) cites Fig. 3; the data equal Fig. 10 bulk.
2. F2 swing uses 2e-8..1e-7 A, not the authors' 1e-8..1e-6 A. Cycle numbers of I-V curves come from the colour scale (decades), cross-checked with LVT markers at 1e8 and 1e9.
3. F4/C15 assumes every 10 ms cycle is effective; LVT uses a running maximum.
4. F6: Fig. 9 vs text p.15. t_D of Fig. 9 not given.
5. F8: Fig. 8 10 ms vs Fig. 10 bulk 1 us, same voltages; bulk pulse shape not stated.
6. F9: censoring at the sweep ceiling is an inference. Fig. 3(a) has VT up to 2.28 V although the sweep limit is given as 1.5-2 V; unexplained, not in the HTML.
7. C4 ratios use absolute LVT; starting LVT differs by 0.21 V between the 1 us and 10 ms curves (C16).
8. 1 us/10 ms N50 ratio is 3.5 decades vs "approximately four" in the abstract.

## Manifest vs source
- "Sec. 2 and SI not read, figures not viewed" is superseded.
- Manifest "roughly four orders" matches the abstract; figure gives 3.5 decades.
- Manifest reason: opposite-polarity pulse plus delay; source also names pulse amplitude.
- Authors disclose AI language editing (p.22), not in the manifest. Tool names omitted from the HTML by rule.
- W45 not used for comparison; only W47 item 2 and W48 item 5.

Supplementary Table 2 is a temporary number. Independent review pending.
