# i4 notes (W51 item 4, w51-s4) - writer notes, not published
Source: arXiv:2612.26161 v1, full_text, new_this_week, online 2026-12-16. Existing quarantine PDF used; no new download.

## Read
- All text of 39 pages (reference list skimmed). Rendered and viewed: pp. 23, 25, 27 (Figs 2-4), 33-37 (SI Figs 4-8); zooms of Fig 3d, 4a, 4e, 4g/h.
- Text only: Fig 1 (p.21), SI Figs 1-3 (pp.30-32).
- NOT read: GitHub code, cited originals.

## Files
- i4_figread.py PDF OUT.json (system Python -I, fitz) -> i4_figread_out.json/.txt (vector coordinates)
- i4_refit.py JSON (numpy, grid search) -> i4_refit_out.txt
- i4_datacheck.py PDF JSON (numpy) -> i4_datacheck_out.txt
- i4_checks.py (sympy 1.14.0 venv) -> i4_checks_out.txt. C-numbers there differ from the HTML table numbering.

## Points for the critic
1. F1/F4: author's parameter sharing among stacks is UNKNOWN (Fig 4a writes beta without T; Fig 4g/h drops T from tau_n). Refit: per T, A/tau/beta free per stack. Grid steps: beta 0.02, log tau 0.25, n 0.01; holdout RMSE moves by a few mV with grid step.
2. F2: "fit window" identification rests on matching both Zero and SE+PL bars. Caption/text never say which window; text wording is not claimed to be false.
3. F7: assumes 90 deg, bias-independent feed-through; at -1 V the HfOx 10 Hz value is 2.1 uS (not fully off). No X/Y data. SI Fig 4 device size not stated.
4. F8: dashed falling trace read from the outline of dashes (0.25 us bins); own lobe integrals 1.51/1.65 pC vs authors' 1.37/1.57 pC.
5. F5: energies use RT = 25 C (assumed).
6. SI Fig 5d legend markers fall inside the frame and are filtered out by Dt < 13.

## Manifest vs source
- "Methods, SI and figures NOT read" is superseded.
- "validated on the last 500 s": held-out points are 1100-1500 s; the plotted RMSE (Fig 4e) matches the fitted window, not validation.
- "+153/+416/+46/-255 mV": fit components at 1000 s, RT; differences only are fixed by data.
- Stress V_G +3 V, W/L 40/20 um, Vth at 30 uA are in the SI, not in the manifest.
- Named agent platform/model omitted by rule.

Supplementary Table 4 is a temporary number. Independent review pending.
