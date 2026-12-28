# W52 rejected / reserve candidates (window 2026-12-21 .. 2026-12-27, Asia/Seoul)

Written 2026-12-28 by the source-intake agent. Repo/git/work\repo not accessed. Dates are from Crossref/OpenAlex/arXiv/publisher pages as noted; "not read" means title/metadata screening only. Search was broad but NOT exhaustive (Crossref keyword queries are noisy; Europe PMC returned HTTP 500 for two queries; some arXiv keyword queries errored). See sources.yaml search_method.

| ID | Item | Reason not taken | Reserve? |
|---|---|---|---|
| 10.35848/1347-4065/aed164 | Crystal indium oxide FET with high mobility and excellent reliability (JJAP; IOP page 'Accepted Manuscript online 21 December 2026'; Crossref/OpenAlex 2026-12-21) | In window; the abstract reports positive-bias temperature stress stability (|dVsh| <= 100 mV at 4.6 MV/cm, 125 C, 2000 h). Best BTI-type item found, but abstract only (IOP PDF returns HTML), oxide-semiconductor channel not Si/NAND, and the 5-slot budget was filled by items with a readable body or direct NAND relevance. Landing page saved at quarantine/w52-r1. | Yes (abstract_only; best HCI/BTI-adjacent reserve) |
| arXiv:2612.41289 | SiC MOS capacitor surface-potential model (WiPDA) | Date conflict: arXiv 2026-12-24 but IEEE proceedings issued 2026-10. Listed in withdrawn_candidates. File in quarantine/w52-r2. | No |
| 10.3390/mi0004709781 | HCI in 4H-SiC MOSFETs under high-power microwave (Micromachines, Crossref online 2026-12-25) | www.mdpi.com HTTP 403; date unreadable; Crossref created 2026-12-28. | Weak reserve |
| 10.1360/nso/20260074 | Coupled ferroelectric-trap dynamics in MoS2/Ga2O3/P(VDF-TrFE) MFIS transistors (National Science Open, Crossref online 2026-12-21) | Crossref print/issued date is 2026-11-01 (earlier than the stated online date), no abstract or license in Crossref: date conflict; not read. | No |
| 10.35848/1347-4065/aeccf0 | Si/SiGe/Si quantum-well Schottky-barrier MOSFET for quasi-nonvolatile memory (JJAP, 2026-12-22) | Not a reliability topic; not read beyond title. | No |
| 10.1002/smtd.71336 | 4D-STEM phase mapping in HZO films (Small Methods, Crossref online 2026-12-25) | Materials characterization, not reliability; Crossref created 2026-12-26; not read. | No |
| 10.1002/adma.76176 | Freestanding Y:HfO2 membranes, piezoelectric inversion (Advanced Materials, 2026-12-22, CC BY) | Materials physics, not reliability or memory-device reliability; Wiley page not read. | No |
| arXiv:2612.33576 | First precursor shapes buried interfaces in ultrathin HZO (ALD, operando XPS; submitted 2026-12-20T19:09Z = 12-21 04:09 KST) | In window by KST; ALD chemistry, no reliability result in the abstract; not read. | Weak reserve |
| arXiv:2612.41058 | Metal-oxide interface modeling for phase-field analysis of memristive thin films (SPIE 2026) | arXiv comment says presented and published at SPIE 2026 (DOI 10.1117/12.3114860): first public date probably earlier than the arXiv date; memristor modeling, not read. | No |
| arXiv:2612.37942 | Voltage-controlled tunneling electroresistance in sliding ferroelectric tunnel junctions (2026-12-22) | Not reliability; not read. | No |
| arXiv:2612.34441 | Polarization switching kinetics in sliding ferroelectric CdI2 (2026-12-21) | Materials physics, not memory reliability; not read. | No |
| arXiv:2612.39128, 2612.38637, 2612.40375 etc. | HBF (high-bandwidth flash) architecture, sparse attention on flash, LLM-system papers | Architecture/system, not device reliability; not read. | No |
| 10.1016/j.mssp.2026.111573 | Defect formation and mitigation in a-IGZO TFTs (Elsevier) | Elsevier; no ELSEVIER_API_KEY; Crossref print 2027-04, no online date, no abstract; date unverifiable. | Only if key available |
| 10.1016/j.mee.2026.112592 | Nitridation impact on gate leakage and PBTI (Microelectronic Engineering) | Seen in W51 rejected list as well (Elsevier, no key, date unverifiable); OpenAlex 2026-12-19 is before this window anyway. | No |
| 10.1088/1361-6528/aec2ff | Frequency-dependent switching of feedback FETs (TCAD, Nanotechnology, online 2026-12-22) | In window, TCAD, but a logic/memory-switching dynamics paper with no reliability angle; Crossref created 2026-11-17 (accepted-manuscript posting risk, same IOP pattern as W46/W48); not read. | No |
| 10.1088/2631-8695/aed1b2 | Breakdown behavior in Pi-Gate GaN HEMTs (2026-12-21) | GaN power device breakdown (not gate-dielectric TDDB, not NAND); not read. | No |
| 10.1002/advs.79367 | Oxygen-vacancy engineering in ultrathin metal-oxide nanocoatings for dielectric breakdown strength (Advanced Science, CC BY, Crossref online 2026-12-27) | In window and OA, but polymer (PEI) capacitor dielectrics at high temperature, not semiconductor-device dielectric reliability; Crossref created 2026-12-28; not read. | Weak reserve |
| 10.21203/rs.3.rs-12102404/v1 | Topological metal MoP films for 3D interconnects (Research Square, 2026-12-21) | Preprint; interconnect materials, no reliability result evident; not read. | No |
| 10.1016/j.jmrt.2026.12.217 | Thermomigration in Cu/solder joints (2026-12-23) | Solder/packaging thermomigration, not on-chip BL/BEOL electromigration; Elsevier; not read. | No |
| 10.5281/zenodo.* (e.g. .25491503 HZO wake-up phase-field, .25577384 yield/reliability reproducibility package) | Zenodo self-deposits | Self-deposits without peer review; DataCite DOIs not in Crossref; not opened. Not suitable as primary sources. | No |
| 10.1088/1361-6463/aecea6 | Journal version of W50 s3 (nanowire electromigration) | Already used via its arXiv preprint in W50. | No |

## Coverage notes
- 3D NAND: two in-window items were selectable (s1 retention, s2 dual-gate CTF), both abstract only. Other NAND hits in the window were not found by Crossref/OpenAlex/arXiv screening.
- HCI/BTI: no in-window silicon HCI/BTI paper with a readable body. Reserve: aed164 (abstract only, oxide-semiconductor PBTS).
- TDDB/dielectric: no in-window gate-oxide TDDB paper found; the only breakdown items were polymer capacitors and GaN HEMTs.
- Electromigration/BL: no in-window BEOL/BL electromigration paper found (Crossref "electromigration" hits were capillary electrophoresis; OpenAlex hits were wastewater/materials). Interconnect hits were photonic or materials items. This may partly be a search limitation (OpenAlex answered without error this time but ranking is topic-noisy).
- FeFET/memory reliability: s4 (measurement hygiene) only; no FeFET endurance or retention paper with a readable body in the window.
- Reserve rule reminder: items marked Reserve must have their online date re-verified before use; none is reserved in used_sources.md yet (the caller decides).
