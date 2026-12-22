# i4 notes (W46 item 4) — writer notes, not published
Source: APL 129(19) 193301, DOI 10.1063/5.0351216. abstract_only, new_this_week, online 2026-11-10.

## Read
- Manifest entry; Crossref record fetched 2026-12-22 (quarantine/w46-s4/crossref.json); OpenAlex and Europe PMC records (dates/copies only).
- NOT read: body, figures, tables, equations, supplement. Publisher site not requested by me (manifest: 403).

## Manifest / folder mismatches
1. fulltext_notes_w46-s4.md describes the WITHDRAWN JJAP charge-pumping paper. Not used. Should be renamed/archived so it is not mistaken for this source.
2. Manifest facts match the abstract. Nuance: temperature of the dynamic retention is not stated explicitly in the abstract; SRH is credited for static retention.
3. Manifest: "No PMC/Europe PMC copy checked". Checked: Europe PMC hitCount 0.
4. OpenAlex lists a Seoul National University repository record (hdl 10371/241168, marked not open, "submittedVersion"). Not opened, because this item is scoped to the Crossref abstract. Possible lead for a legitimate full text.
5. Crossref metadata outside the abstract, deliberately not used in the HTML: funders include K-CHIPS and Samsung Electronics; one of 26 references is a 2024 Synopsys entry (suggests a TCAD manual, so some simulation may be involved; unconfirmed).

## Own additions (i4_checks.py)
[1] arithmetic, [2] SRH limits, [3] activation sensitivity, [4] conditional latch, [5] read power, [6] censoring bounds, [7] coaxial floating-channel boost loss.
Illustrative inputs: tau_n = 1 us, Ea grid, beta/m grid, x/y grid. n_i ratios and the V_L grid are in the script output only, not in the HTML.

## Background statements not re-checked against primary sources (flagged in HTML)
Capacitorless 1T-DRAM concept, impact-ionization/bipolar latch, defect-dependent temperature sign of tau, cryogenic freeze-out and band tails.

Supplementary Table 4 is a temporary number. Independent review pending.
