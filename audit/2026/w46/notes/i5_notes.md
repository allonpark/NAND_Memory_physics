# i5 writer notes (not published) - W46 item 5, source w46-s5 (KITopen preprint 10.5445/IR/1000199117)

## Read range
- Existing quarantine copy quarantine/h/kit.pdf (9 pages, sha256 0a088ef2c15aa57123905f6173daf64cd5a96a87a571524772fbc564ddcfdc14); not downloaded again. PDF metadata creation date 2026-04-08 (not a publication date, not used in the section).
- All text incl. reference list (pp.1-9). Rendered and viewed: pp.1-7 (110-170 dpi), zoom 330 dpi of Figs. 7 and 9. pp.8-9 (references) as text only.
- Figs. 6-9 are vector: polylines read with PyMuPDF (i5_figread.py, system Python), summary in i5_figread_out.json. Figs. 1-3 photos and Fig. 4 circuit viewed only at page scale.
- Landing page: repository release 13.11.2026, conference 09.-11.06.2026, pp. 2735-2743. Proceedings online date UNKNOWN.

## 77 K vs 85/100 K
- 77 K: abstract + Sec. 5 as condition; Sec. 2.1 as LN2 temperature; Sec. 2.2 as cited driver limit.
- 85 K: Sec. 4.1 (Fig. 6). 100 K: Sec. 4.3 (Fig. 9). Figures 6/8/9 carry no temperature number. Fig. 7 coldest points 90.6 K (SS), 90.8 K (HS).
- Decision: 85/100 K are the supported (PCB-sensor) labels, 77 K = coolant/nominal; T_j UNKNOWN (~10 K offset, sign not given).

## Checks
- i5_checks.py with venv_sympy (sympy 1.14.0) -> i5_checks_out.txt. pint/uncertainties/scipy not installed; linear propagation by sympy derivatives, u(slope)=20 % and u(dR)=0.05 mohm are assumptions.
- Step errors in Fig. 9 assume white noise; tail fits are descriptive (tau scan 0.5-60 min).

## Discrepancies vs sources.yaml / fulltext notes
- yaml read_ranges and notes: figures and reference list "not read" -> now read.
- yaml date_note otherwise consistent. yaml key_conditions "296 K vs 85-100 K" consistent.
- yaml/notes repeat the source's "100 V peak disappears" without noting that only 50 and 100 V were measured cold.
- yaml overlap/adoption text unchanged.

## Assembly
- Supplementary Table 5 is a provisional number. "Change vs archive" cites W42 item 1, W44 item 4, W45 item 5 and this week's item 4 (cryogenic 1T-DRAM); adjust if the order changes.
