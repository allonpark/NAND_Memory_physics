# W46 rejected / reserve candidates (search date 2026-11-20)

Searches: OpenAlex (title/abstract search with publication-date filter 2026-11-05..11-16), Crossref (filter online-pub-date 2026-11-09..11-15, rate-limited by 429 for several queries), arXiv API (submittedDate window 2026-11-09..11-15, keyword sets for NAND/TDDB/HCI/BTI/GIDL/BTBT/charge trap/Weibull/SOA), DataCite for repository items. OpenAlex hit 429 repeatedly in the later phase, so the search is NOT exhaustive. Queries contained no confidential values.

Direct-VNAND finding: only two in-window items directly on 3D NAND / CTF were found (w46-s1 abstract only, w46-s2 metadata only). No in-window open full-text paper directly on 3D NAND, GIDL, or poly-Si channel retention was found and readable.

| Candidate | DOI / id | Online date (source) | Reason not selected |
|---|---|---|---|
| 2-Terminal refresh-free memory for high-density and low power consumption during data retention (Sci Rep, Shin et al.) | 10.1038/s41598-026-79954-5 | 2026-11-14 (Crossref published-online; Nature page "Published: 14 November 2026") | Strong topical fit (Si/SiGe nanowire surrounded by polysilicon, 1T-DRAM retention, 4.5 pA standby, 220 mV/dec, <10 ns per abstract) but only the abstract was readable: nature.com redirected to an idp cookie challenge (303) for the article and the PDF, and it is an Accelerated Article Preview. Best reserve if a user-supplied PDF becomes available. Abstract numbers above are SOURCE_REPORTED from the abstract page only. |
| Effects of plasma modes on lateral step coverage and charge-trapping characteristics of ALD HfO2 | 10.1016/j.mssp.2026.111406 | OpenAlex 2026-11-16 | Outside window (Sunday 11-15 ends the week); Elsevier closed. |
| Accurate modeling of the electrothermal stability boundary in Power MOSFETs without internal device parameters | 10.1016/j.microrel.2026.116346 | no Crossref online date (issued 2026-12; created 2026-11-13) | HV SOA relevant, but Elsevier: metadata only, online date unverifiable, no abstract. Reserve. |
| Investigation of planar gate-oxide active electron detrapping for on-line VGS(TH) drift compensation (SiC MOSFET) | 10.1016/j.mee.2026.112548 | no Crossref online date (issued 2027-01; created 2026-11-11) | Elsevier, metadata only. |
| Co-optimization of switching loss and dynamic reliability for SiC MOSFETs | 10.1016/j.mssp.2026.111393 | created 2026-11-16 | Created after window; Elsevier metadata only. |
| A SiC JFET With Buffer Layer Design: Short-Circuit Failure Mechanism and Robustness Enhancement | 10.1088/1361-6641/aec18e | 2026-11-12 (Crossref) | Relevant to HV SOA (short-circuit), but IOP PDF request returned an HTML challenge page (not bypassed); abstract not read by this agent. Reserve. |
| Thermal annealing effects on total-ionizing-dose radiation hardness in HfO2/SiC MOS structures | 10.1088/1361-6463/aec0ab | 2026-11-11 | Radiation-hardness topic, off core; IOP PDF challenge page. |
| Thermal annealing-induced charge storage enhancement in WO3/beta-Ga2O3 nanowire heterostructures | 10.1088/1361-6528/aec020 | OpenAlex 2026-11-10 | Nanostructure charge storage, not NAND-class; IOP challenge page. |
| Hybrid physics-machine learning modeling of HZO-based ferroelectric FETs | 10.1016/j.rineng.2026.114078 | OpenAlex 2026-11-09 | FeFET compact modeling; Elsevier page not accessed (ScienceDirect not scraped); weak fit to the target topics. |
| Design of a novel dual-source III-V material-based junctionless line TFET | 10.1038/s41598-026-70062-y | OpenAlex 2026-11-12 | Pure design/performance TFET paper, not reliability; nature.com cookie challenge. |
| Accurate Model of Electrical Characteristics for Nonvertically Etched 3D NAND Flash | 10.1007/s11664-026-13221-1 | OpenAlex 2026-10-31 | Falls in W44 window (2026-10-26..11-01); belongs to the W44 agent. |
| Read-reference voltage adaptation for 3D NAND flash via RBER-aware few-shot transfer learning | 10.1038/s41598-026-78001-7 | OpenAlex 2026-11-03 | Falls in W45 window (2026-11-02..11-08); belongs to the W45 agent. |
| Statistically Robust Characterization of Polaron and Bipolaron Intrinsic Traps in Amorphous Silica R... | arXiv 2611.04652 | arXiv 2026-11-03 | W45 window. |
| Mutually reinforcing effect between ferroelectric polarization and charge trapping in FeFET (Sci China Inf Sci) | 10.1007/s11432-025-4989-8 | OpenAlex 2026-10-28 | W44 window. |
| Vertical NAND in a Ferroelectric-driven Paradigm Shift | arXiv 2512.15988 | 2025-12-17 | Already used in W42 (used_sources.md). |
| Experimental Study on System-Level Performance Impact of Read Disturbance in Modern SSDs | arXiv 2608.14073 | 2026-08-14 | Already rejected in W42; system level. |
| HBF-EventLab, SlipStream, CAMP, KVNAND-type architecture papers | arXiv 2611.19861, 2611.14776, 2611.07707 | 2026-11-05..15 | Architecture/system simulators with no device physics. |
| Dynamic ... Weibull-family statistics papers (Scientific African, IJAM, etc.) | multiple | 2026-11-10..16 | Generic statistics distributions, no semiconductor reliability data. |
| Project Janus Revisited (Zenodo) | 10.5281/zenodo.24250080 | OpenAlex 2026-11-15 | Unreviewed Zenodo upload with unverifiable claims; not a vetted source. |
| Impact of Charge Carrier Trapping on GaN-HEMT ... | 10.5445/IR/1000199117 | 2026-11-13 deposit | SELECTED as w46-s5 (archive_gap), listed here only to note the date caveat. |

Access notes (not bypassed): www.mdpi.com returned "Access Denied" (curl) and HTTP 403 (summarizing fetch tool); nature.com returned a 303 to idp.nature.com cookie authorization for both article and PDF; iopscience PDF requests returned a 14 KB HTML challenge for three DOIs, while one (s4) returned the Accepted Manuscript PDF; www.sciencedirect.com was never requested; no ELSEVIER_API_KEY is set.

## 2026-12-22 update
w46-s2 (metadata only) and w46-s4 (JJAP, Crossref online date changed to 2026-11-25) were replaced; see sources.yaml withdrawn_candidates. Original manifest kept as sources_2026-11-20_original.yaml. Also checked and not used: 10.1080/14686996.2026.2740253 (online date conflict 2026-10-12 vs 2026-11-09).
