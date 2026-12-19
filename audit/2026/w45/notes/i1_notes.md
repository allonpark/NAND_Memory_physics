# i1 author notes (W45, source W45-S1) — not for publication

## Access and read range
- PDF: https://www.nature.com/articles/s41598-026-78001-7_reference.pdf, curl 2026-12-08 -> quarantine/W45-S1/s1.pdf
  (HTTP 200 application/pdf; sha256 7a47f50d...d78e, identical to the earlier quarantine/verify/s1.pdf).
- Version: Article in Press (page 1 banner). **24 pages**, not 27 as written in sources.yaml access_note.
- Read: all 24 pages. Text extraction (PyMuPDF 2.1, system python, -I) lost all inline equations and the
  numeric cells of Tables 4, 6, 7, 8, 9 -> pages 1-21 rendered at 110 dpi and read by eye; Table 4 re-rendered
  at 220 dpi. Renders kept in the session scratchpad only (not in the repo).
- Not read: cited originals, in particular [35] (acquisition protocol, acceleration conversion).

## Abstract vs body (requested cross-check)
- 83.0% (67.2-98.8) = Table 9, B=2, vs scratch/error. Exact. Unadjusted CI; scratch LR 5e-4 vs transfer 5e-5.
- 42.1% (34.7-49.5) = p.14 text, K=32, two-sided t on 5 seed means, p=9.21e-5; = mean of six Table 5 gains (42.10).
- "24 matched-budget comparisons" = 6 targets x B in {2,4,8,16}; Table 9 vs interpolation all negative.
- "32 target training records and 13 validation wordlines" = fixed-validation experiment. Matches.
- Abstract is faithful; it omits: B=16 reversal (-22.9%), only 2/6 Holm-significant conditions, P/E-block confounding,
  LR difference, single chip.

## Discrepancies with sources.yaml / earlier notes
1. access_note says 27 pages; the PDF has 24 pages.
2. key_conditions "vendor, P/E, retention, temperature, voltage units: UNKNOWN" -> now known from full text:
   Micron B17A 3-D TLC, one chip; P/E 5000 (block B0076) and 10000 (B0079); T in {4,6,9,11} months 25 C-equivalent
   via 70 C bake (2.64 h/month); bin nominal 0.06 V (8 x 0.0075 V). Still UNKNOWN: layer count, program/read
   temperature, geometry, absolute voltage origin, data pattern.
3. facts list: all five abstract facts are confirmed by the body. The yaml fact "Direct target-wordline interpolation
   had lower mean restricted RBER ... in all 24" is correct; additionally, at PE5000/T11 plain source reuse (0.327)
   beats interpolation (0.357) in Table 4 (not mentioned in yaml).
4. Version defects in the AiP: Fig. 8 artwork = Fig. 6 artwork; Table 6 caption refers to "main-run row in Table 6"
   (context suggests Table 4).

## F1 check (system python with PyMuPDF; script kept in scratchpad, reproduced here)
```python
import sys, pymupdf
d = pymupdf.open(sys.argv[1])
def words(p, y0, y1):
    return [(w[0], w[1], w[4]) for w in d[p-1].get_text('words') if y0 < w[1] < y1]
a = words(15, 40, 330); b = words(16, 230, 520)
ax=[w for w in a if w[2]=='PE10000/T6'][0]; bx=[w for w in b if w[2]=='PE10000/T6'][0]
dx, dy = bx[0]-ax[0], bx[1]-ax[1]
sa=sorted((round(x+dx,1), round(y+dy,1), t) for x,y,t in a)
sb=sorted((round(x,1), round(y,1), t) for x,y,t in b)
print(len(sa), len(sb), sum(1 for w in sa if w in set(sb)))
```
Output: `a words 143 b words 155 a in b 143` (dx = 0, dy = 174.78 pt; the 12 extra words in the Fig. 8 area are the
bottom-row "K (full = 343)" axis labels that fell outside the p.15 y-cut). Visual comparison of renders agrees.
Figures are vector (no embedded raster images on pp. 13, 15-17, 19-20).

## Label mapping (html D-labels -> checks script tags)
D1 -> [C1]; D2 -> [C2]; D3 -> [C3]; D4 -> [C4]; D5, D5-fig -> [C5]; D6 -> [C8]; D7 -> [C7]; D8 -> [C6]; D9 -> [C9]; F1 -> this note.

## Recheck flags for the critic
- Implied Ea 1.099 eV is conditional on an Arrhenius conversion; the paper states none (delegated to [35]).
- Parameter/MAC reconstruction reproduces 217,347 / 215,296 / 83,715 / 219,235 exactly, but uniqueness not proven.
- Fig. 9 sigma estimate assumes 131,072 cells per WL and equal state populations (not stated in the paper).
- "Crossover near B ~ 8" is read from Table 9 means (0.8% at B=8 with CI -34.7..36.4) - inference, not a source claim.
- Numbers read from renderings (Table 4/6/7/8/9 cells, inline values) were transcribed by eye; Tables 4, 6, 7, 8 and 9 double-checked on 220 dpi crops (all values used in the checks agree).
- No figure was copied; no self-made figure was needed (chains and tables only).
