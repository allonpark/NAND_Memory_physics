# i4 notes (W45 item 4) — writer notes, not published

Source: Gibeom Park, Jungsik Kim, "Prediction of Deep Neural Network for TCAD Analysis of Degradation Induced by
Near-Interface Displacement Defects in 4H-SiC MOSFETs", Electronics 15(21) 5130, DOI 10.3390/electronics15215130.
Access: abstract_only. Selection: new_this_week. Online 2026-11-05 (Crossref published-online). VOR, CC BY 4.0.

## What I read
- sources.yaml entry W45-S4 (verifier record; OpenAlex date agreement, MDPI 403, Europe PMC hitCount 0 come from there; not re-done by me).
- Crossref /works API re-fetched 2026-12-08 by me (plain GET, generic UA), saved in w45/quarantine/W45-S4/crossref.json:
  title, 2 authors (+ affiliation Gyeongsang National University, CRediT roles), vol 15 iss 21 page 5130,
  published-online = published = issued = 2026-11-05, created 2026-11-05T10:01Z, license CC BY 4.0 (vor + tdm), abstract (full JATS), 20 references (not read).
- MDPI landing page / PDF: NOT fetched (yaml says 403; I did not retry or bypass). No fulltext notes exist.
- Body, figures, tables, equations, supplement: not read.
- Format reference: w44/sections/i1.html (structure and classes only).

## Abstract vs manifest: discrepancies / nuances
1. Manifest facts match the abstract. Two abstract details not in the manifest, now used in HTML:
   (a) the DNN test conditions are ones "in which the trap parameters simultaneously took values not used in training"
       (interpolation vs extrapolation still unknown);
   (b) the conclusion restricts prediction to "the simulated lateral positions" (lateral position not generalized).
2. Manifest says "HV-class SiC power MOSFET"; the abstract only says "4H-SiC MOSFET" plus "JFET region". Vertical power
   MOSFET is my inference (labelled), planar vs trench unknown.
3. The abstract does not say on which side of the interface the trap region lies (SiC vs oxide). DDs are lattice defects,
   SiC side is the natural reading but kept UNKNOWN in HTML.
4. Abstract contains no digits at all except in "4H-SiC" (script check [0]). So no uncertainty propagation of source numbers was possible.

## My additions (all ENGINEERING_INFERENCE / EXTRAPOLATION_ONLY, checked in i4_checks.py)
- [3] planar depletion sheet-charge weight (1 - a/W0): exact + first order, SymPy assert. Point: electrostatics alone gives weak gap sensitivity.
- [4] occupancy decay lambda = kT/(qEs); illustrative Es grid 0.3/1/3 MV/cm -> 0.86/0.26/0.086 nm; kT/q(300 K) = 25.852 mV from sympy constants.
- [5] shallow/deep boundary dE* = kT ln(Nc/NA) (n_s = NA at 2 phi_B, asserted); 10-90 % width 2 ln 9 kT = 4.394 kT;
      illustrative Nc/NA = 10/100/1000 -> 0.0595/0.119/0.179 eV; d dE*/dT = kB(ln(Nc/NA) + 3/2) (Nc ~ T^1.5).
- [2]/[6] coaxial transfer: w_coax = ln[(1+x)/(1+xs)]/ln(1+x) < 1 - s (log concavity), slope x/ln(1+x); lambda ratio ln(1+x)/x.
  Supplementary Table 1 values copied from the script output.
- No Nc value for 4H-SiC typed from memory; only ratios used.

## Background statements used without primary-source re-check (flagged "background" in HTML)
- High near-Ec interface trap density at 4H-SiC/SiO2; displacement damage carrier removal raising Ron; TID oxide holes giving negative dVth;
  60Co gamma mostly ionizing; DD clustering along tracks; incomplete ionization of Al acceptors in p-body.

## UNKNOWN list (all from abstract-only access)
Structure (planar/trench, voltage class, pitch, L, tox, doping), TCAD tool and 2D/3D, trap side, energy reference and shallow/deep
threshold, concentration ranges, Vth criterion, Ion bias, temperature, time constants/steady state, mobility model (Coulomb scattering),
TID charge included?, DNN architecture/inputs/sample counts/error metric/values, regression models compared, interpolation vs extrapolation,
hardware comparison.

## Archive cross-refs used in "Change vs archive"
W37 i5 (SiC DGS trap competition), W40 i5 (SiC PWM TDDB), W41 i5 (SiC QBD), W43 i5 (SiC split-gate 2D TCAD), W42 i5 (CSC AOS
interface vs shallow-state separation). Taken from published report headings / opening text only; not re-read in depth.

Not self-certified. Independent review pending.
