# i2 fixlog (W44 item 2), response to review/review.md "항목 2 (FeFET) — FAIL" (2026-12-03)

Pre-fix copies: sections/_orig/i2.html, _orig/i2_checks.py, _orig/i2_checks_out.txt (cp -p, timestamps 2026-11-20).
Modified: sections/i2.html, sections/i2_checks.py, sections/i2_checks_out.txt only.
NOT modified (instruction limits edits to i2.html + check files): sections/i2_notes.md — its "[6]" bullet
("E_F epsF/P0 = -rho*y + O(y^2) ... antiparallel to P") is now stale; superseded by this fixlog and [6'] in the checks.
No self-PASS; re-review is pending.

## 2-M1 MAJOR (short-circuit residual field) — ACCEPTED, corrected
- Re-derived independently in i2_checks.py block [6'] (sympy 1.14.0, python -I, exit 0, rerun output identical to saved file).
  Setup: r1 = 1, FE 1..1+y, IL thickness t_I = kappa*t_F held fixed (r0 = 1 - kappa*y), constant |P| = P0 outward,
  free sheet +2*pi*r1*P0 at r1 (full compensation of r1 bound charge), no GBL, V_G = V_ch.
- Results:
  - exact: E_F*epsF/P0 = K/r - 1 with K independent of r (checked).
  - first order: E_F*epsF/P0 = y*(f/2 - u), u = (r - r1)/t_F, f = (t_F/eps_F)/(t_F/eps_F + t_I/eps_I) (identity check True),
    i.e. -(r - r1)/r1 + (y/2) f + O(y^2), matching the reviewer's form.
  - no IL (f = 1): exact t_F/(r ln(1+y)) - 1 (check True); thickness integral over the FE exactly 0.
  - with IL: mean FE field (first order) = -(y/2)(1 - f) P0/eps_F, balanced by the IL voltage.
  - sign changes inside the FE at u = f/2: parallel to P on the channel side, antiparallel (depolarizing) on the gate side.
  - the old reported expression -(r - r1)/r1 is the flat-band (Q_ch = 0) field; it needs V_G = (y^2/2) P0 r1/eps_F to
    first nonzero order, so it is not the short-circuit field (reviewer's point confirmed).
  - generic numeric checks reproduce the reviewer's values: (y=0.2, no IL) E(r1)=+0.09696, E(r2)=-0.08586;
    (y=0.2, t_I/t_F=0.25, eps ratio 6.41) E(r1)=+0.03459, E(r2)=-0.1378, first order (y/2)f=0.03842. Not put in HTML.
- Root cause of the error: the old series held the IL thickness w fixed while y -> 0 (valid only for y*eps_I/eps_F << w)
  and was written in the HTML as a "no GBL" result without the IL condition; the sign-change was missed.
- HTML changes: equation block (short-circuit line replaced by the IL-ratio-fixed first-order form + exact no-IL form);
  result 4 KO/EN paragraph (ii) rewritten (sign change, |f/2 - u| magnitude, zero integral without IL, mean -(y/2)(1-f)
  with IL, explicit statement that the earlier "antiparallel throughout" was wrong and was the flat-band field);
  MODEL card wording "depolarization field" -> "sign-changing residual FE field".
- Result 4 (i) residual MW 1 - ln(1+y)/y: unchanged (reviewer PASS).

## 2-M2 MAJOR (title overreach) — ACCEPTED
- Old: "...the injection side decides whether trapping adds to or subtracts from the memory window, and a coaxial cell shifts that balance"
- New: "...gate-side injection enlarges the memory window, channel-side injection is a competition (abstract); any coaxial
  shift of that balance is this report's conditional inference"

## MINOR
- (a) "electrons fully compensate" applied to one P state only: result 4 now says electrons in the channel-pointing state,
  positive charge in the opposite state. ACCEPTED.
- (b) "full compensation" inequality wording: critical-boundary KO/EN now say the trapped sheet equals the pre-trapping P_r
  (full compensation of the initial bound charge) and becomes partial once P_r grows. Inequality itself unchanged (reviewer PASS).
- (c) "the abstract says only hafnium-based" over-attribution: UNKNOWN box KO/EN now say the abstract only states the findings
  benefit hafnium-based NVM work and does not name the tested material. ACCEPTED.

## Supplementary tables
- i2.html references no Supplementary Table (grep "Supplementary" -> none), so nothing to add.

## Checks after edit
- KO/EN pairing: 28 pairs, all ko->en in order; one <section id="i2">.
- No internal identifiers added.

## Round 2 (2026-12-07), response to review/recheck.md (item 2 PASS with MINOR; general MINOR 4 and 7)
Only i2.html modified. Pre-round-2 copy kept outside the repo tree (scratch); _orig/ still holds the pre-review original.
- Recheck MINOR 7 (draft-history wording in published text): removed from result 4 KO/EN the sentences
  "이전 판의 ... 틀렸고, 정정합니다(...)" / "The earlier statement ... was therefore wrong and is corrected here (...)".
  Replaced with final-content statements only: the residual field is not depolarizing throughout the FE; the flat-band
  field -(r-r1)/r1*P0/epsF needs non-zero V_G and is not the short-circuit field. The correction history stays in this fixlog.
- Recheck MINOR 4 / beyond-abstract wording: "New vs known" KO/EN said the paper splits "whether the result adds to or
  subtracts from the MW" by injection side. Rewritten to the abstract's wording: gate-side dominant -> MW grows consistently;
  channel-side dominant -> MW depends on a competition (sign not fixed in the abstract).
- Competing-mechanism table row header "Channel-side injection and trapping (subtracts from MW)" changed to
  "(abstract: MW depends on a competition; this report's sign table: the trapped-charge term alone subtracts)".
- Kept (labelled as this report's ENGINEERING_INFERENCE/sign table, not attributed to the abstract): result 2 sign-table
  sentence, causal-chain last box, gate-side table row "(adds to MW in this report's sign table)".
- Checks: 28 KO/EN pairs in order; grep for draft-history words (이전 판, earlier statement, 정정, corrected, withdrawn,
  초안) -> only "earlier reports" (literature reference in CONTRADICTING DATA) remains.
- The report_head summary (2), the comparison table and H7 that the recheck also flags are outside i2.html and were not edited.
