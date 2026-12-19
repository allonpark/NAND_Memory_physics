# fulltext_notes W45-S5 : RASP (arXiv 2603.12042v1; journal version doi 10.1016/j.microrel.2026.116340)

IMPORTANT: what was read is the arXiv v1 preprint (2026-03-12), not the Elsevier version of record. v1 vs VOR differences were not checked. The Elsevier API step was skipped (no ELSEVIER_API_KEY); ScienceDirect was not accessed. Journal online date is UNKNOWN (Crossref has no published-online; issue 2026-12; Crossref created/deposited 2026-11-02, which is not a publication date).

Source: arXiv PDF v1 via pdftotext (non-layout), quarantine copy; 120,962 chars total (approximate).
Ranges read: chars ~0-10,081 (title, abstract, Sec. I); ~70,948-72,888 and ~73,369-76,861 (Sec. VII B opening and Fig. 7 caption, Fig. 9/10 discussion); ~85,371-88,710 (Sec. VII C three trap classes, Sec. VII D); ~93,414-98,216 (Sec. VIII Conclusion, data availability).
Not read: Sec. II-VI (electrostatics, NMP rate, master equations, framework modules; all equations), Table I (parameter list), figures (Figs 1-13 not viewed), Supplementary Tables I-III, references beyond a skim of the list.
Short quoted phrase (only one): "available on request" (data availability). All else paraphrased.

| # | Location | Condition | Number / statement | Unit | Label |
|---|---|---|---|---|---|
| 1 | Abstract, Sec. I | model scope | all-state model: all defect configurations in amorphous gate dielectric and all NMP/thermal pathways; reduces to two- or four-state if restricted | n/a | SOURCE_REPORTED |
| 2 | Sec. I | VO in a-SiO2 (from authors' ref [22]) | neutral VO: 4 configurations (Si-dimer, left-/right-/double-back-projected); +1 VO: 7 configurations (adds left-in-plane, right-in-plane, twisted) | count | SOURCE_REPORTED (secondary, cites prior work) |
| 3 | Sec. VII A / Fig. 7a-b | two-state VO(Si-dimer) | (+/0) level 2.1 eV below Si-VBM -> high hole-capture barrier -> Vth shift negligible; consistent with ref [51] | eV | SOURCE_REPORTED |
| 4 | Sec. VII A / Fig. 7c | pre-charged defect | defects with level far above EF stay charged and do not contribute; only a window near Si-VBM matters | qualitative | SOURCE_REPORTED |
| 5 | Sec. VII B / Figs 8-10 | single O site, all configs | 8 NMP pathways; thermal barrier 0.87 eV for +1 VO metastable (left-in-plane) -> right-BP; all-state gives non-negligible Vth where two-state gives almost none | eV | SOURCE_REPORTED |
| 6 | Sec. VII C / Fig. 12 | ten O sites, 12 NMP paths per site | three classes: inactive (VO-9,10), quasi-permanent (VO-1..6), fast transient (VO-7,8) | count | SOURCE_REPORTED |
| 7 | Sec. VII D / Fig. 13 | 144 O sites of a 216-atom a-SiO2 supercell (from ref [22]) | VO concentration 8e17 cm^-3 (stated experimental range 1e16-1e18 cm^-3); comparison with experimental data of refs [52,53] | cm^-3 | SOURCE_REPORTED |
| 8 | Sec. VIII | performance | NMP rates: 10,000 defects in 87 ms; master equations: 10,000 defects in 1.5 s | ms, s | SOURCE_REPORTED (hardware not read) |
| 9 | Sec. VIII | architecture | four modules: device electrostatics, transition rate, defect occupation (continuous-time Markov chain), device reliability (LEVEL 1 weak / LEVEL 2 strong coupling) | n/a | SOURCE_REPORTED |
| 10 | Sec. VIII | conclusion | VO is a non-negligible NBTI source, contrary to four-state-model studies; HB and H-E centers expected to need the same treatment (not simulated) | n/a | AUTHOR_INTERPRETATION |
| 11 | Data availability | reproducibility | software and data available on request only | n/a | SOURCE_REPORTED |

Applicability (ENGINEERING_INFERENCE, grade C/D for VNAND): 1-D planar a-Si/SiO2 pMOS NBTI, one defect species, validation by comparison with published experimental data, no new measurements. Planar electrostatics must not be reused as VNAND coaxial results. Use only as modelling-framework context for oxide-trap Vth shift and recovery (fast vs quasi-permanent traps).
