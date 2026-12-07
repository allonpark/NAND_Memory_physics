# fulltext_notes_S5 (carried over from the 2026-10-26 pass; superseded where sections/i5_notes.md differs) — Lee & Shin, J. Comput. Electron. 25:146 (2026), DOI 10.1007/s10825-026-02599-0
Access: Springer OA PDF (CC BY 4.0), pdftotext. Read: whole body (9 pages). [Superseded 2026-12-07: some figures were later read from rendered pages and Table 1 is used; see the update below.]
Dates in PDF: Received 13 Feb 2026 / Accepted 22 Jun 2026 / Published online 7 Jul 2026.

| Location | Item | Condition | Value / statement | Tag |
|---|---|---|---|---|
| Sec 2.1, Fig 2 | structure | cylindrical GAA SONOS | oxide filler / poly-Si channel / TOX / CTL / BOX / gate, radial | SOURCE_REPORTED |
| Sec 2.1 | program | high gate V | FN tunneling TOX->CTL; emission by pure tunneling during program | SOURCE_REPORTED |
| Eq 1 | shallow trap density | Gaussian in E_T | prefactor 1.15e19 cm^-3 eV^-1, integrates to ~0.6e19 cm^-3 | SOURCE_REPORTED |
| Table 2 (scrambled) | trap levels | CTL | shallow E_T ~0.84 eV, width ~0.2 eV, N ~0.6e19 cm^-3; deep E_T 1.8 eV, N 3.5e19 cm^-3 | SOURCE_REPORTED (column assignment inferred) |
| Sec 2.2 | sampling | | shallow traps sampled uniformly into 20 discrete levels; one deep level | SOURCE_REPORTED |
| Eq 2 | program transient | per level | dn/dt = J_n/(q ...) * (n0 N - n) - e_n n; same capture cross section for all levels | SOURCE_REPORTED |
| Eq 3 | SEF | 2 mechanisms | dVth,total = sum_k dVth,mech(k) [1 - exp(-(t/tau)^beta)] | SOURCE_REPORTED |
| Eq 4 | emissivity | retention (no external field) | e_n = nu0 exp(-(E_T - field term)/kT), Poole-Frenkel | SOURCE_REPORTED |
| Eq 5-6 | charge loss, field | radial | dn_t/dt = -e_n n_t; F_n(r) from Poisson with trapped charge (negative feedback) | SOURCE_REPORTED |
| Eq 7 | dVth -> charge | | n_t = C_NG dVth,LM / (q V_CTL) | SOURCE_REPORTED |
| Fig 7 caption | calibration | PV7, 25 C, TLC | model vs measured Vth shift | SOURCE_REPORTED (curve not read) |
| Fig 8 / Sec 2.4 | ISPP | | start 10 V; step 600 mV (1st), 200 mV (2nd); tPGM,tVerify printed "10 s" (unit prefix lost) | SOURCE_REPORTED / UNKNOWN unit |
| Eq 8-9 | definitions | | n_STL = n_STL,initial - n_t(0) exp(-e_n t)...; R_Deep = n_DTL/(n_STL+n_DTL) | SOURCE_REPORTED |
| Sec 2.4 | scope | | highest PV level only; single LM SEF; TAT neglected for reprogram interval | SOURCE_REPORTED |
| Sec 3.1, Fig 9 | result | reprogram vs one-shot | loss mainly in STL during interval; DTL share higher after 2nd program | SOURCE_REPORTED |
| Sec 3.2, Fig 10 | R_Deep(t_interval) | | SEF-like, steep in ms range; TCAD symbols agree in ms range; TCAD nonlocal tunneling off during interval | SOURCE_REPORTED |
| Table 3 | R_Deep -> LM parameters | TCAD SEF fit | 0.82: tau 3575.4 s, dVth 0.27 V; 0.84: 3716.1 s, 0.2 V; 0.85: 4856.7 s, 0.18 V | SOURCE_REPORTED |
| Sec 3.3 | claim | | R_Deep 0.82->0.85 ~ "20%" reduction of STL electrons | AUTHOR_INTERPRETATION |
| own check | | | (1-0.85)/(1-0.82)-1 = -16.7% if R_Deep as in Eq 9 | ENGINEERING_INFERENCE |
| Sec 3.4, Fig 12 | proposal | | alternate among n cells to lengthen interval; values in figure, not read | SOURCE_REPORTED |
| Funding/Data | | | no specific grant; data on reasonable request | SOURCE_REPORTED |

Short quoted phrase (<=1): "R_Deep" is "newly introduced in the present work".
Figures 1-12: not read.

## 2026-12-07 update (page render check)
Step times are 10 us (not 10 s); Table 1 dimensions are confirmed by page render and are used in item 5. Earlier lines above about extraction loss are superseded.
