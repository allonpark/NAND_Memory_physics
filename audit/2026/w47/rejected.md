# W47 rejected / reserve candidates (window 2026-11-16..11-22 KST, written 2026-12-25)

Method: Crossref (online/print date filters), OpenAlex (publication-date filter, about 45 topic queries; several 429s so NOT exhaustive), arXiv API (keywords and category sweeps for submittedDate 11-16..11-22). Queries held only generic topic words. Elsevier/ScienceDirect was not accessed (no ELSEVIER_API_KEY).

Selected: 10.48550/arXiv.2611.27479, 2611.23489, 2611.21381, 2611.25096 (new_this_week) and 10.3390/mi17080965 (archive_gap). Details are in sources.yaml.

| Candidate | DOI / id | Date evidence | Reason not selected |
|---|---|---|---|
| FeFET endurance degradation (Mater. Res. Express) | 10.1088/2053-1591/aec415 | Crossref online 2026-12-01 vs issued/print and OpenAlex 2026-11-13 | Date conflict between sources; excluded by rule. Outside window if 11-13 is right. |
| LK-model TCAD of HfO FE memcapacitors, radiation tolerance (Semicond. Sci. Technol.) | 10.1088/1361-6641/aec0c5 | Crossref online 11-20 vs print 11-01, OpenAlex 11-01 | Date conflict; IOP closed. |
| p-GaN HEMT gate stack optimization | 10.1088/1361-6641/aebef3 | Crossref online 11-18 vs print 11-01 | Date conflict, off topic. |
| Mechanism of polarization switching in IWO-based ferroelectric devices under trap states (Adv. Mater. Interfaces) | 10.1002/admi.70730 | Crossref online 2026-11-16, OpenAlex 11-16, CC BY | Date OK and topic OK, but Wiley PDF request returned a Cloudflare challenge page (HTTP 403, deleted, not bypassed). Would be abstract_only. Best reserve if a PDF is supplied. |
| Anneal-free HZO and ZrO2 resistive switching (Electronics, MDPI) | 10.3390/electronics15225367 | Crossref online 2026-11-18, CC BY | Resistive switching, not reliability; MDPI blocked earlier weeks; not fetched. Reserve. |
| Effects of depolarization field on leakage in leaky HfO2 FE FET (Microelectron. J.) | 10.1016/j.mejo.2026.107604 | Crossref has no online date (issued 2027-02, created 2026-11-20), OpenAlex 11-20 | Elsevier online date unverifiable without API key; abstract not read. |
| MFS HZO capacitors in-situ N2 (Appl. Surf. Sci.) | 10.1016/j.apsusc.2026.168988 | No Crossref online date (issued 2027-02, created 11-17) | Same reason. |
| HfO2/SiO2 ISFET electrical stability (Microelectron. Eng.) | 10.1016/j.mee.2026.112552 | No Crossref online date (issued 2027-01) | Same reason; ISFET off core topic. |
| Gate oxide degradation identification in SiC MOSFET with CNN (Power Electron. Devices Compon.) | 10.1016/j.pedc.2026.100156 | No Crossref online date (issued 2026-12, created 11-16) | Same reason; ML on SiC. |
| Plasma modes on step coverage and charge trapping of ALD HfO2 (Mater. Sci. Semicond. Process.) | 10.1016/j.mssp.2026.111406 | No Crossref online date (issued 2027-03, created 11-16) | W46 reserve; same Elsevier reason. s5 (same topic family, MDPI) used instead. |
| GaN IC wide-temperature design rules | 10.1016/j.mtcomm.2026.116682 | No Crossref online date | Same reason; not reliability. |
| Boron-related trap-assisted tunneling in p-type diamond (APL) | 10.1063/5.0353723 | Crossref online 11-17, print 11-16 | Diamond Schottky leakage, off core topic, closed access. |
| Solute-aware stochastic Korhonen EM model, Al-Cu lines | arXiv 2611.31206 | arXiv v1 2026-11-23T18:53Z | Outside window by one day; strong BL/metal reliability candidate for W48 (check not already used). |
| Gate-length dependence of trap passivation via deuterium annealing (APL) | 10.1063/5.0361690 | OpenAlex 11-23 | Outside window, closed. |
| On the mechanisms of wake-up and fatigue in TiN/HZO/TiN capacitors (APL) | 10.1063/5.0350260 | OpenAlex 11-23 | Outside window, closed. W48 candidate. |
| Exponential/log recovery in GaN GITs under hot-carrier stress | 10.1016/j.mee.2026.112561 | OpenAlex 11-25 | Outside window. |
| TDDB in SiC MOSFETs after heavy-ion irradiation | 10.1109/tns.2026.3757663 | OpenAlex 11-25 | Outside window, closed. |
| Hot-carrier reliability of LDMOS at deep-cryogenic temperatures | 10.1016/j.mee.2026.112549 | OpenAlex 11-17 | Already listed in W44/W45 rejected/reserve lists; not reused. |
| Breaking the Myth of Four-Tier Stacked Transistors (CFFET) | arXiv 2611.23806 | arXiv 11-18 | DTCO/PPA study, no reliability; PDF downloaded then deleted. |
| CAIMS, RE-CAM, FlashX, LaFlash, FOREST, Synapse, Mayfly (HBF/NAND-based architecture) | arXiv 2611.25141, 2611.25326, 2611.25580, 2611.22746, 2611.27701, 2611.29901, 2611.32264 | arXiv 11-18..11-24 | Architecture/system level, no device physics. |
| Scalable fault vulnerability analysis for ReRAM PIM | arXiv 2611.26307 | arXiv 11-19 | CNN fault-injection analytics, not device reliability. |
| Suffused NV-FETs; AlScN diode alternative | arXiv 2611.26771 | arXiv 11-19 | New device concept, no reliability. |
| Physics-based TCAD of nanowire cryotrons | arXiv 2611.33420 | arXiv 11-24 | Outside window; superconducting device. |
| REFlash (flash tiering endurance cost) | 10.1145/3828523.3857073 | OpenAlex 11-14 | Outside window, system level. |
| Zenodo uploads (Gravitational mass of trapped charge in flash; EM sign-off; dielectric breakdown energy density; Project Ouroboros etc.) | 10.5281/zenodo.24406897, 24537744, 24159439 and others | Zenodo 11-12..11-25 | Unreviewed uploads, unverifiable claims; not vetted sources. |
| W46 withdrawn trio | 10.1016/j.sse.2026.109442; 10.35848/1347-4065/aec1ea; 10.1080/14686996.2026.2740253 | sse: OpenAlex 11-12, no Crossref online date; aec1ea: OpenAlex 11-25 (W46 notes Crossref online 11-25); 2740253: not re-queried, W46 notes a 10-12 vs 11-09 conflict | Dates do not match the W47 window; not used. aec1ea is a W48 candidate (11-25). |

Access notes (nothing bypassed): Wiley pdfdirect returned a challenge page; www.mdpi.com, www.sciencedirect.com and iopscience were not requested for selected items; Europe PMC and arXiv were used for full text.
