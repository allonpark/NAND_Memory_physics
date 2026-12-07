# i2 notes (W44 item 2) — writer notes, not published

Source: Gong, Zhang, Hou, Zheng, Liu, Tang, Xia, Wang, Cai, Huo, "Mutually reinforcing effect between ferroelectric
polarization and charge trapping in FeFET-based NAND flash memory", Sci China Inf Sci 69(12) 222401,
DOI 10.1007/s11432-025-4989-8. Access: abstract_only (Springer "preview of subscription content"). Selection: new_this_week.

## Re-fetch (2026-11-20)
- Plain curl GET of https://link.springer.com/article/10.1007/s11432-025-4989-8 -> HTTP 200 (cookie redirect param only),
  saved to w44/quarantine/S2/landing.html (untrusted; only the abstract section and the dates block were extracted).
- Abstract read in full (verbatim text available in that file). Sentences: (1) goal: ferroelectric in 3D NAND, clarify coupling
  polarization <-> charge trapping that intensifies MW in a gate-stack FeFET; (2) Gauss's law -> mutual reinforcement
  (trapping efficiency boosted by ultrafast switching; trapped charge improves remanent polarization); (3) gate-side injection:
  MW consistently enlarged; channel-side: competition between trapping enhancement and MW-counteracting effect;
  (4) quantitative MW-parameter relationships, "crucial theoretical formulas" explain enlargement/narrowing;
  (5) engineering optimization -> MW intensified by more than 50%; (6) benefit hafnium-based NVM.
- No word on simulation / measurement / TCAD / experiment in the abstract (grep on the abstract section: none).
- Figure captions/body not used.

## Discrepancies vs manifest entry
1. Manifest omits the "Revised 08 January 2026" date shown on the Springer page (received 2025-10-31, revised 2026-01-08,
   accepted 2026-06-03, published 2026-10-28). HTML includes the revised date. Online date agrees.
2. Manifest facts omit abstract sentence (4) ("quantitative relationships ... theoretical formulas") and (6) ("hafnium-based").
   Both used in HTML as SOURCE_REPORTED; "hafnium-based" is the only material statement.
3. Manifest labels the >50% as SOURCE_REPORTED inside facts_read; HTML labels it AUTHOR_INTERPRETATION (a claim
   "can intensify ... with engineering optimization", baseline unknown). Wording difference only.

## Derivations (labeled ENGINEERING_INFERENCE; no paper numbers; symbolic/dimensionless only)
Script i2_checks.py, output i2_checks_out.txt (venv_sympy, python -I, sympy 1.14.0).
Stack assumption IL/FE/GBL (channel inside, gate outside) is borrowed from the W42 FeNAND Perspective, not this paper.
- [1] constant-|P| radial shell: rho_b = -P0/r, total bound charge 0; P ~ r1/r is divergence-free.
- [2] V_FB of coaxial stack; polarization term P0 tF/epsF (const |P|) or P0 r1 ln(r2/r1)/epsF (P~1/r);
      planar limit equals planar formula for both (difference 0).
- [3] sign table: compensating charge at r1 opposite sign to dV_P; at r2 same sign (both P states).
- [4] leverage ratios coax/planar: r1: 1 - x(b^2 e1 + 2 b e1 + 1)/(2(b e1+1)); r2: 1 - b x/2; grid max 0.9941 (<1).
      Order r1-loses-more iff 1 + b(2e1-1) > 0 (first order); counter-example e1=1/8, b=4, x=1/20 -> -0.0258.
      Grid numbers (0.9941, 0.0014) are generic dimensionless values, NOT in HTML.
- [5] full r1 compensation, tB=0: residual MW fraction 1 - ln(1+y)/y = y/2 - y^2/3 (const |P|), 0 for P~1/r and planar.
- [6] short circuit same case: E_F epsF/P0 = -rho*y + O(y^2) (rho = (r-r1)/(t_F)), i.e. ~ -(r-r1)/r1; antiparallel to P.
      Numeric sign check -0.083 at generic values (not in HTML).
- [7] switching-induced boundary field change coax/planar: channel side >= 1 (grid min 1.0175), gate side <= 1 (grid max 0.9832);
      both -> 1 as R -> oo. Proof via t/r_out <= ln(r_out/r_in) <= t/r_in.
- [8] dimensional checks via sympy.physics.units (pint and uncertainties NOT installed in venv_sympy; not installed by me).
- [10] planar full-compensation channel-side MW gain needs dP_r > P_r(1 + tB epsF/(tF epsB)).
- No uncertainty propagation: no measured inputs exist in the readable source.

## Archive comparison
- W42 item 2: FeNAND Perspective (arXiv 2512.15988) — GAA IL over-field / GBL under-field, coaxial E ratio with same Q', no P.
- W42 item 4: HZO capacitor access-rate endurance. W41 item 4: HZO capacitor TDDB.
- DOI s11432-025-4989 not in used_sources.md (per manifest; not re-grepped by me beyond reading the report headings).

## Grades
Reported coupling and injection-side classification C. 50%: not assessable. VNAND transfer D. Sign table/leverage/result 5 C.
Result 4 (residual MW / residual depolarization) D — depends entirely on constant-|P| assumption.

## Left out
- Any numeric P_r, eps, thickness, voltage (none in source; generic material values deliberately not quoted).
- Which state is "program" in the paper; carrier types; whether the 50% is the gate-side case.
