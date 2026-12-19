# fulltext_notes W45-S2 : arXiv 2611.04652v1 (Delhomme, Cottom, Olsson)

Source file: arXiv PDF v1, converted with pdftotext -layout into a quarantine copy (not in repo). Offsets are in that text file (114,678 chars total; pdftotext output, so approximate).
Ranges read in full: chars ~0-43,893 (lines 1-709: abstract, Sec. I, II A-H, III start through III B opening, Tables I, II); chars ~59,329-75,109 (lines 940-1155: Table IV, Sec. IV A-C, Sec. V).
Not read: chars ~43,893-59,329 (rest of III B two-electron analysis, III C-E descriptors, Table III, Figs 3-7) and Supplementary Information (~75,109-end). Figures not viewed.

Short quoted phrase (only one): "statistically robust" appears in the title; all else paraphrased.

| # | Location | Condition | Number / statement | Unit | Label |
|---|---|---|---|---|---|
| 1 | Sec. II A, Table I | a-SiO2 model ensembles | 2512 candidate -> 1865 defect-free (PBE) -> 200 HSE06 subset | models | SOURCE_REPORTED |
| 2 | Sec. II B 1 | LAMMPS, BKS potential with SHIK-1 parametrisation, NpT | 192 atoms (64 Si, 128 O); melt 5000 K 50 ps; quench 5000->300 K at 1 K/ps | atoms, K, ps | SOURCE_REPORTED |
| 3 | Sec. II B 2 | PBE optimisation, CP2K | cutoff 550 Ry; avg density 2.26 (range 2.10-2.48) g/cm^3; Si-O RDF peak 1.63, O-O 2.66, Si-Si 3.16 | Ry, g/cm^3, angstrom | SOURCE_REPORTED |
| 4 | Sec. II E | HSE06, ADMM pFIT3, Gamma point | cutoff 650 Ry; exact exchange 25%; screening 0.11 bohr^-1; neutral gap 8.0-9.0 (avg 8.7) | Ry, %, eV | SOURCE_REPORTED |
| 5 | Sec. II F | Lany-Zunger correction, eps_static 3.88 | avg correction 0.27 eV (q=-1), 1.09 eV (q=-2); potential alignment +0.12 / +0.43 eV | eV | SOURCE_REPORTED |
| 6 | Eqs. (8), (9) | definitions | E_trap = E_initial - E_final (before/after relaxation); E_depth = E_CBM - eps_trap | eV | SOURCE_REPORTED |
| 7 | Table II, Sec. III A | 1 e-, 200 cells | 185 trap, 15 non-trapping; Ed 174 (3.1-4.3 eV below CBM); F 9 (3.1-3.4); F-F 1 (4.0); Si3 1 (4.8) | eV | SOURCE_REPORTED |
| 8 | Sec. III A | Ed relaxation | trapping angle 143-179 deg (avg 164); Si-O 1.64 -> 1.80 angstrom; stabilization 0.97-2.22 eV (avg 1.54); central Si Mulliken charge change avg -0.25 |e| | deg, angstrom, eV | SOURCE_REPORTED |
| 9 | Table II, Sec. III B | 2 e-, 200 cells | 195 bipolarons, 5 non-trapping; bi-Si3 136 (3.0-4.4 eV); bi-Si3-Ed/F 13 (5.4-6.5); bi-Ed 6 (2.8-3.5); bi-Ed-Ed/Ed-F/F-F 40 (4.5-5.8); relaxation energy 0.51-4.24 (avg 1.35) | eV | SOURCE_REPORTED |
| 10 | Sec. II G | Si3 criterion | critical Si-O length ~2.03 angstrom separates Ed-like strain from bond rupture | angstrom | SOURCE_REPORTED |
| 11 | Table IV | composite 5-descriptor score vs angle only | top-1: 60% vs 35%; top-5: 81% vs 65%; all within top 40 vs top 113 of 384 sites | % | SOURCE_REPORTED |
| 12 | Sec. IV A | precursor-rule test | rule angle >= 132 deg predicts only 5 of 174 polaron traps; smallest precursor angle 111 deg; authors expect ~144 deg as guaranteed-trapping angle | deg | SOURCE_REPORTED / AUTHOR_INTERPRETATION |
| 13 | Sec. IV A, Fig. 8 | quench-rate sensitivity | precursor-score tail density depends on quench rate, independent of cell size (192 vs 648 atoms); authors say too early to estimate precursor concentration from melt-quench | qualitative | AUTHOR_INTERPRETATION |
| 14 | Sec. IV B | spin treatment q=-2 | singlet lower than triplet in all 20 tested models (uncorrected, avg 1.01 eV); under most triplet-favourable correction 4 cells flip, near-degenerate | eV | SOURCE_REPORTED |
| 15 | Sec. IV C | optical bands | bi-Si3 <-> 3.7 eV band, bi-Ed-Ed/Ed-F/F-F <-> 4.7 eV, bi-Si3-Ed/F <-> 6.4 eV (authors: needs explicit optical-transition calculation) | eV | AUTHOR_INTERPRETATION |
| 16 | Sec. I | context | names charge trapping, SILC, TDDB, RTN/TDDS as reliability context; E = 3.7/4.7/6.4 eV bands from ref [30] | n/a | SOURCE_REPORTED |

Applicability to W45 (ENGINEERING_INFERENCE, grade C): supports that oxide electron traps are a distribution tied to network flexibility, so a single geometric rule or average-structure agreement should not be used to assert trap populations. No field, interface, temperature or nitride trap layer is modelled; cannot be mapped to VNAND tunnel/blocking oxide fields or cylindrical curvature.
