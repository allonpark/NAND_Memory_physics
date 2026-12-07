# i3 fixlog (W44 item 3) — 2026-12-03

Input: review/review.md, item 3 section (PASS limited, MINOR only). Pre-fix copy: sections/_orig/i3.html.
Changed file: sections/i3.html only. i3_checks.py / i3_checks_out.txt unchanged (no formula or number changed).

## Supplementary table number
- The table already exists inline in i3.html (section "Governing equations", after the taper block) and is already
  titled "Supplementary Table 2"; all 3 references in i3.html say "Supplementary Table 2"; no "Supplementary Table 1"
  remains. No table was added at the section end (the instruction applies only if the table is absent).

## MINOR 1: bibliographic data (vol/issue/pages)
- Verified myself: Crossref /works/10.1007/s11664-026-13221-1 queried 2026-12-03 -> volume 55, issue 12,
  page 11372-11382, published-online 2026-10-31, published-print 2026-12, deposited 2026-11-21.
- Source box KO/EN: "online-first, volume/issue not yet assigned" -> "55(12), 11372–11382 (per Crossref queried
  2026-12-03; not yet assigned when checked on 2026-11-20)". Online date unchanged (2026-10-31).

## MINOR 2: title
- "...and which geometric penalty actually grows with radius" -> "...and, in an ideal geometric model, which
  penalty grows with radius" (the radius-scaling result is an ideal-model derivation, not data).

## MINOR 3: archive comparison
- "W43 items 1 and 3 mentioned ... only as conditions where the ideal coaxial formula breaks" (KO/EN) ->
  "in the parts of W43 items 1 and 3 that were checked, ... are mentioned as conditions where the formula breaks
  (whether mentioned in any other context was not exhaustively checked; UNKNOWN)".
- Basis: grep over w43_recovered/sections/i*.html for taper|tilt|non-circular|비원형 hits only i1 L46 and i3 L61-62;
  other wordings were not searched exhaustively.

## Mechanical checks after edit
- KO/EN p pairs 27, pairing errors 0; tag balance OK for div/table/tr/td/th/p/section/h2/h3/b/sub/sup/i;
  no internal identifiers (S3, W44, sources.yaml, .md, .py, scratch, quarantine).
- Not done: render, independent re-review of the edits. No PASS declared by the writer.
