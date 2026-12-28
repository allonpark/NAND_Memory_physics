# i3 notes (W52 item 3, w52-s3) - writer notes, not published
Source: arXiv:2612.37929 v1, full_text, new_this_week, online 2026-12-22 UTC. Existing quarantine PDF used; no new download.

## Read
- Text and Tables I-III of all 9 pages (reference list skimmed). Rendered: pp. 2-8. Zoomed: maps of Figs 8, 9, 10, 11, 12, 14 and the 34.52 fC/um line.
- Not opened: cited originals, IRDS.

## Files
- i3_figread.py PDF (system Python -I, pymupdf + numpy + PIL) -> i3_figread_out.txt
- i3_checks.py (sympy 1.14.0 venv) -> i3_checks_out.txt. C-numbers there follow the HTML table (aux = not in the table; C9 is in i3_figread_out.txt).

## Points for the critic
1. F1: length scale = epi/pillar junction to track centre (20 nm), junction row placed by eye (about +-2 px of 31). Hue mapped through the legend bar of each panel. Assumes exp(-r^2/w^2).
2. F2: map quantity is deposited charge, not solved carrier density. Densities 5.0e22 / 2.0e23 and Auger C 3.8e-31 are textbook values, not from the source.
3. F3: LET and time of maps not in captions; no claim that Table II is wrong.
4. F4: uniform resistor (z/W) is this report's reading; authors give no formula or value.
5. F6: equal critical charge in GAA and GAA-BDI is assumed.
6. F9: point sampling is a worst-case scheme; the tool's scheme is unknown.
7. F10: unit slip judged from own capacitance calculation; print checked in render.

## Manifest vs source
- Results are in Sec. IV (Figs 8-14); Sec. V is the discussion with Tables II-III. Manifest says Sec. V for Figs 9-10.
- "about 3x for substrate strikes" holds at 20 nm depth only; at 1.5 nm it is 22.9 %.
- "50 ps start": 50 ps is the Gaussian peak, sigma 2 ps.
- "IRDS-guided dimensions": FinFET only; GAA dimensions follow another paper (ref. 16).
- "figures not viewed" is superseded.
- Tool names omitted by rule. Supplementary Table 3 is a temporary number. Independent review pending.
