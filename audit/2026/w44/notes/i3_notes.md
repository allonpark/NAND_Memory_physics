# i3 notes (W44 item 3) — writer notes, not for publication

Source: Wu, Wu, Ma, Liang, Liu, Lv, Wang, "Accurate Model of Electrical Characteristics for Nonvertically
Etched 3D NAND Flash", J. Electron. Mater. (Springer, online-first), DOI 10.1007/s11664-026-13221-1.
Access: abstract_only (subscription preview; not bypassed). Selection: new_this_week. Grade C (reported trend).

## What was read (2026-11-20)
- sources.yaml entry S3 (required input). No fulltext_notes for S3 exists in w44/ (correct: abstract_only).
  superseded_2026-10-26/fulltext_notes_S3.md was NOT opened (old hint list, not evidence).
- rejected.md: only to confirm S3 is listed as "(selected as S3)".
- Springer landing page re-fetched with one plain curl GET (HTTP 200) into w44/quarantine/S3/landing.html
  (untrusted data; parsed with python -I, regex only; no instructions followed). Extracted:
  abstract text (full), Received 17 June 2026, Accepted 15 September 2026, citation_online_date 2026/10/31,
  figure labels Fig. 1..8 (no caption text captured), keywords, reference list metadata.
- Not read: body, figures, equations, tables. Reference list seen as page metadata but NOT used as evidence in HTML.

## Discrepancies vs manifest (sources.yaml S3)
1. Abstract contains "the underlying physical mechanism was analyzed" — absent from manifest facts_read. HTML
   reports it and marks the mechanism content UNKNOWN.
2. Landing-page metadata gives citation_firstpage 1 / lastpage 11 (article length 11 pp); manifest says pages not
   assigned in Crossref. Not a conflict (online-first article pagination); HTML says only "volume/issue not yet
   assigned". Pagination not put in HTML.
3. Manifest says "Fig. 1-8 titles not captured" — confirmed: only labels visible.
4. Manifest wording "unavoidable" vs abstract "inevitable" — same meaning; HTML uses "unavoidable" as paraphrase.
5. Abstract says "Tilted structures induced by mismatched etch rates" — geometry type (lean / taper / bowing) not
   specified -> UNKNOWN; this ambiguity drives the lean-vs-taper framework.

## Derivations (labeled ENGINEERING_INFERENCE / framework; no paper numbers)
Script i3_checks.py (venv_sympy python -I), output i3_checks_out.txt. Results used in HTML:
- [0] units via sympy.physics.units: Q'/(eps r) -> V/m, Q'/eps -> V. (pint/uncertainties are NOT installed in
  venv_sympy; dimensional check done with sympy units instead; uncertainty only symbolic GUM linear formula.)
- [1] tilted cylinder vs horizontal plane: s_edge = (h + rho sin th cos ph)/cos th; skew 2 rho tan th;
  gate-covered axial length L/cos th; horizontal cut ellipse (rho/cos th, rho); theta_c = atan(L_c/(2 rho)),
  d theta_c/d rho < 0; u(skew) = 2 sqrt(tan^2 th u_rho^2 + rho^2 u_th^2 / cos^4 th).
- [2] 3-layer coax: sum of drops = V; g = E0/E_pl -> 1 as r0 -> inf; g = 1 + c1/r0, c1 > 0 (length);
  d ln g/d ln r0 = -c1/r0; grid (dimensionless, not product): r0 dlnE0/dr0 in [-0.625, -0.0105] (all <0);
  |r0 dln g/dr0| at r0=1,2,5,20,100 (t=1, eps 1:2:2) = 0.399, 0.294, 0.170, 0.0557, 0.0122 (monotone).
  Grid numbers NOT put in HTML (only the sign/monotonic statements).
  lim C'/(2 pi r0) = C_sheet; lim d ln C'/d ln r0 = 1.
- [3] taper: within-cell |dg| = c1 L_g tan(alpha)/r0^2; relative dC'/C' ~ L_g tan(alpha)/r0; absolute dC' r0-independent.
- [4] scaling table -> Supplementary Table 1 in HTML.
Caveat: the [3] relative/absolute C' lines are first-order consequences of the [2] limits; the last two lines in
[3]/[4] are printed statements built on those computed limits.

## Key inference (flagged for critic)
Simple curvature/taper arguments predict the relative angle penalty FALLS with radius; abstract says it is worse
at larger radius. Lean geometry (edge skew proportional to rho) matches the abstract direction. This is offered as
a discriminating test, NOT as the paper's mechanism (grade D for that interpretation).

## Archive comparison (local files only; no repo access)
- W43 i1.html boundary box item (6) and W43 i3.html mention tapered/non-circular holes as breaking conditions (grep).
- W43 i1 coax result (g0 > 1, channel side enhanced) generalized to 3 layers here.
- used_sources.md: DOI not present. No W40 item content used directly (only known second-hand).

## UNKNOWN list
lean vs taper vs bowing; angle definition/range; inner vs outer tunneling-layer radius; which electrical
characteristics; degradation metric/normalization; measurement vs TCAD; model form/parameters; accuracy metric;
thicknesses, permittivities, gate/spacer length, layer count; bias; temperature; any reliability metric; mechanism content.
