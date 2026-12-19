# i3 author notes (not for publication) — item 3, Nano Convergence 13:53 (2026), DOI 10.1186/s40580-026-00573-x

Date: 2026-12-08. Writer for item 3 only. No PASS declared; independent review pending.

## Access and read range
- Europe PMC REST fullTextXML for PMC13737376: HTTP 200, 93,341 bytes, saved under w45/quarantine/W45-S3/ (converted to text with a scratch script; `-I`).
  Read in full: abstract, introduction, device design/process, Results A, B ("Major effects"), C ("Reliability and synaptic"), conclusion, acknowledgements, author contributions, funding, data availability, declarations, all figure captions (Figs. 1–9). Reference list entries not read; cited originals not read.
- Europe PMC figure/PDF endpoints (europepmc.org/backend/ptpmcrender.fcgi, /articles/PMC.../bin/...) returned HTTP 403; not retried, no bypass.
- Publisher open PDF: https://link.springer.com/content/pdf/10.1186/s40580-026-00573-x.pdf via plain `curl -L` (one cookie-redirect hop `?error=cookies_not_supported`, no login, no header spoofing). 6,150,344 bytes, 15 pages, PDF dated 2026-11-04. **Access-path note for caller:** the prompt lists access_note URL / arXiv / Europe PMC XML as the official paths; this item's sources.yaml has no access_note, and the publisher OA PDF (same DOI, CC BY-NC-ND) was used only to view figures and the two image-only equations. If the caller considers this outside the permitted paths, the figure-reading findings F1–F8 must be downgraded to "caption/text only" and the HTML re-cut.
- Rendered with PyMuPDF (system Python, `-I`): all pages at 110 dpi; figure regions at 300 dpi; Fig. 5a 600 dpi, Fig. 6c 800 dpi, Fig. 7b/7d 700 dpi, Fig. 4c 600 dpi. Viewed: Figs. 3, 4, 5, 6, 7, 8, 9; pages 7, 8 (read-energy eq.), 12 (update-energy eq.), 13. Not viewed in detail: Figs. 1, 2 (schematics/TEM), graphical abstract.

## Files
- i3.html (section), i3_checks.py (SymPy 1.14.0 venv), i3_checks_out.txt (actual output + appendix of pixel-reading runs), i3_figread.py (helper for pixel readings; system Python with numpy+Pillow; not in the venv). Supplementary table named "Supplementary Table S3" to avoid collision with other items; integrator may renumber.

## Discrepancies: sources.yaml / fulltext_notes vs the article
1. Figure numbers in sources.yaml facts and in fulltext_notes_W45-S3.md are shifted (notes say "inferred from caption order"). Actual: gate stack TEM = Fig. 2c (not 1c); XPS sub-oxide = Fig. 3b (not 2b); Hf–F = Fig. 4d; transfer/MW sweep/leakage/D2D/read energy = Fig. 5a–e (not 3a–e); duration split = Fig. 6; endurance/retention = Fig. 7 (not 5); LTP/LTD = Fig. 8; NeuroSim = Fig. 9.
2. fulltext_notes listed Result chars ~15.5k–22.8k and ~28.2k–38.5k as not read; now read in full. New content found there: treatment-time split (Fig. 6: sub-oxide 16.3/15.7/9.6 %, LVT +0.2/+0.3 V, MW 1.2/1.4/1.9 V), update energy 141/201 pJ, negative-bias argument, Fig. 9c parameter table, single-run NeuroSim statement, leakage not in NeuroSim.
3. sources.yaml says "Retention measured to 1e5 s at room temperature"; Fig. 7d is labelled 25 °C (consistent).
4. sources.yaml lists "leakage ~x40 lower (800 nA vs 34 uA, 10 devices)" — correct; but see F1: all ten FST points exceed the authors' own Vt criterion current (0.4 uA), so "normally-off" is not supported for that lot if VD = 0.1 V.
5. Received/accepted dates (2026-05-07 / 2026-08-14) come from the Europe PMC XML history; not in sources.yaml.

## Findings that rely on figure rendering (must be re-checked by reviewer)
F1 LVT vs criterion (Fig. 5a/5c/6c/7b/7d); F2 Fig. 7d FST LVT below the 0 V line at 1e5 s and on the drawn 10-y line, contrary to text; F3 diverging HVT/LVT in retention; F4 +4 V -> HVT label vs FE polarity (n-channel; Fig. 8 positive LTP); F5 read currents 15/1/3.5 uA (FST); F6 C–V stretch-out; F7 Fig. 6c labels vs crossings (MW 1.67/2.21 vs 1.4/1.9); F8 REF pulse-label step counts and displacement-current magnitude of I_G.
Pixel-reading caveats: marker overlap (e.g. Fig. 7d x=737 FST LVT reading −0.054 V looks like an overlap artefact), legend/arrow text captured in colour masks (Fig. 6c red/green components with large area), zero-line vs frame offset 0.044 V in Fig. 7d. These are recorded in i3_checks_out.txt.

## UNKNOWN list (short)
VD of Fig. 5c; how the Fig. 5e LVT state was written; retention read method; endurance pulse→state map; capacitor area and C–V correction; HZO permittivity/EOT; F areal charge; Dit; mobility; device counts for Fig. 6 splits and retention; any temperature other than room temperature; SDs for all numbers.

## Not done
- No GUM propagation (no SDs in source). No digitization claims. No Weibull or lifetime numbers constructed.
- Coaxial section is background derivation only (C9), not from the source.
