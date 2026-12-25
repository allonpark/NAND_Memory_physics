# i5 notes (W49 item 5) — writer notes, not published
Source w49-s5, DOI 10.35848/1347-4065/ae9c13. abstract_only, archive_gap, online 2026-09-01 (first public date unsettled).

## Access
- Used only local intake copies: Crossref record, IOP landing page. No new network request; /pdf copy is HTML (checked). No bypass.
- NOT read: body, figures, tables, equations, supplement.

## Manifest vs source
1. Facts, dates and authors agree. Manifest omits article number 161002 and issue is 65(16): added from Crossref.
2. Manifest says created 2026-08-19 "suggesting" an accepted manuscript. Extra support: Crossref links carry content-version "am". Still not proof. created is 22:54 UTC, i.e. 08-20 KST.
3. Manifest why_fits "charge-trapping (capture cross section, mobility, field dependence)" is abstract wording; fine.
4. Abstract sentence "is applied to adjust DT capture these parameters" is ungrammatical; read as "DT capture parameters".
5. Baseline of x1500: abstract does not say IT or TCAD. Left UNKNOWN.

## Seen but deliberately not used in the HTML
- Reference titles on the landing page mention cylindrical / GAA charge-trap models by the same group. This does not establish the geometry of this paper's cell; geometry stays UNKNOWN.
- One author has a second affiliation at a company (Integra Semiconductor Ltd); no conflict statement was read.

## Own additions (i5_checks.py)
[1] density-to-flux CR, [2] capture depth planar/coaxial, [3] trapped-charge field, [4] ISPP offset/slope, [5] table, [6] 16 KB and Amdahl arithmetic.
Definitions of DT and IT in [1] are this report's guess at a minimal form; the paper may define them differently.
Illustrative inputs: x 0.3/1/3, L/a 1/4,1/2,1, s=1, W/V0=10, p 0.99/0.999.
Script-only (not in HTML): W/V0=5, p=0.9, loss of P for CR 4% low.

## Background not re-checked against primary sources (grade C)
Cross section as model-dependent effective parameter; list of competing mechanisms and signatures.

Archive comparison based on w46 i1, w47 i1, w48 i3 sections. Archive items before W46 not compared; W40 10.1088/2631-8695/aea754 (3D VNAND CTL/channel TCAD, abstract_only) is related by its ledger title, body of that issue not read here.
Supplementary Table 5 is a temporary number. Independent review pending.
