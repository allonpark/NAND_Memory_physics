# i1 notes (W44 item 1) — writer notes, not published

Source: Joo, Kim, Lee, Kim, Hwang, Baik, Kim, Jeon, "Reliable HCI-based programming in V-NAND flash memory:
co-optimization of SWL waveform and trap-cut architecture", Semicond. Sci. Technol. 41(10) 105017,
DOI 10.1088/1361-6641/aeb1e8. Access: abstract_only. Selection: new_this_week. Online 2026-10-26.

## What I read
- sources.yaml entry (verifier record; publisher page, dates received 2026-06-27 / revised 2026-09-13 / accepted 2026-10-08 come from there).
- Crossref /works API re-fetched 2026-11-20 by me (plain GET, saved in w44/quarantine/S1/crossref.json):
  title, 8 authors, vol 41 iss 10, page/article 105017, published-online 2026-10-26, published-print 2026-10-01, abstract (full).
- I did NOT reopen the IOP landing page. HTML wording reflects this (verifier stage vs writing stage).
- No fulltext notes exist for this item. Body/figures/tables/equations: not read.
- Format reference: w43_recovered/sections/i1.html, i1_notes.md (structure only).

## Abstract facts vs manifest: discrepancies / nuances
1. Manifest fact says "37.3% Z-interference improvement vs the conventional FN baseline" — matches abstract. Note: baseline is FN
   (+ presumably continuous CTL), compared with HCI + trap-cut: two factors mixed. HCI-continuous vs HCI-cut gain not given. Flagged in HTML.
2. Abstract says trap-cut "eliminating spacer charge trapping" — in the manifest only implicitly. True by construction in simulation (no CTL in spacer). Flagged.
3. Abstract: "severe program disturb observed during the hold phase" — "observed" presumably in simulation; whether measured is UNKNOWN.
4. The 46.3% reference case (what it is reduced from) is not stated. UNKNOWN.
5. Manifest "Crossref published-print 2026-10-01 (issue date)" confirmed in Crossref.
6. Crossref has no 'article-number' field; 105017 is in 'page'. Not an inconsistency of substance.

## Labels
- SOURCE_REPORTED: only abstract statements (i)-(v).
- AUTHOR_INTERPRETATION: causal attributions inside simulation.
- ENGINEERING_INFERENCE: causal chains' links, coaxial limits (E_z, fringing), delta mapping, lucky-electron coupling, diffusion stand-in, failure modes, DOE.
- EXTRAPOLATION_ONLY: 46.3/37.3 as product values; 37.3% row in Supplementary Table 1.
- Background (not re-checked in session): CHE programming in NOR, boosting HCI disturb, CTL separation literature, Chynoweth, lucky-electron, negative T coefficient of impact ionization.

## Checks (i1_checks.py -> i1_checks_out.txt, exit 0, sympy 1.14.0)
- [1] coaxial E, DeltaV integral, planar limit sigma*t/eps, E(r_in)/(V/t)=x/ln(1+x)=1+x/2-x^2/12, E(r_out)/(V/t)=1-x/2+5x^2/12; units V/m, V (sympy.physics.units; printed "volt/(2*pi*meter)" = V/m times the formula's 1/(2pi) numeric factor).
- [2] delta = L/(b+L), L(46.3%)=0.621757, L(37.3%)=0.466809; grid b=5,10,20,40 -> table in HTML matches output.
- [3] rounding u(L): GUM 5.38e-4 / 4.60e-4, MC 5.38e-4 / 4.61e-4 (stdlib random, seed 20261120, 2e5 samples). pint/uncertainties not installed in venv; unit check done with sympy.physics.units, propagation by sympy derivative + MC.
- [4] d ln Ig / d ln Iii = phi_b/phi_i.
- [5] diffusion escaped fraction closed form = numeric integral (tau 0.02..1), leading term 2 tau/sqrt(pi) verified.

## Cross-references used in "Change vs archive" (not independently re-verified by me)
- W43 item 3 (Si impact ionization rate): from w43_recovered/sections/i3.html title. OK.
- W43 item 1 (tunnel-oxide-less stack injection): read directly.
- W37 item 1 (lateral hole migration in Si3N4 CTL): taken from W43 i1 'Change vs archive' text; W37 file not opened.
- W40 cryogenic CMOS HCI: from used_sources.md (10.3390/s26196254); item number not stated in HTML.
- "This week's item 5" assumes item numbering n = source index (S5 -> i5). Check at assembly.

## UNKNOWN list
SWL position/role; set-up/hold definitions and durations; all biases; HCI carrier source; which model PN-junction data calibrate;
geometry (radius, thicknesses, WL/spacer lengths); poly-Si; temperature; "most stringent victim state"; metric definitions of 46.3%/37.3%;
reference case of 46.3%; cut position/width/process; retention time/temperature/size; TCAD tool and models; statistics.
