# fulltext_notes_w46-s4: JJAP 10.35848/1347-4065/aec1ea, charge-pumping geometric component in 4H-SiC nMOSFETs

Access: IOP Accepted Manuscript PDF (CC BY 4.0 reuse stated on cover), curl + pdftotext, retrieved 2026-11-20. Quarantine: nand-ops/work/w46/quarantine/c/.
Read ranges: entire extracted text (about 40.5k characters cleaned; 20 PDF pages): abstract, Sec. 1-5, references 1-32 skimmed, Figure captions 1-12, Tables I-III. Figure images NOT read. Equation glyphs were partly garbled in extraction (Greek/italic); equations were reconstructed from the surrounding text and the stated numeric results, and Eq. (10) was cross-checked by hand: 2*sqrt(2.59e-7 s*cm2/s) = 1.02e-3 cm = 10.2 um OK.
One short quoted phrase (permitted): the authors call Lcrit "an approximate indicator" (Sec. 4.3 / Conclusions) rather than a strict boundary.

| # | Location | Condition | Number / statement | Unit | Label |
|---|---|---|---|---|---|
| 1 | Sec. 3.1 | gate oxide | thermal oxidation 1200 C 170 min then NO anneal 1250 C 60 min | C, min | SOURCE_REPORTED |
| 2 | Sec. 3.1, Table I | devices | L = 2, 5, 10, 15, 20, 25, 50, 100 um; W = 200 um | um | SOURCE_REPORTED |
| 3 | Sec. 3.1 | doping | p+ body 1e20, n+ S/D 2e20 | cm-3 | SOURCE_REPORTED |
| 4 | Sec. 3.1, Table I | CP pulse | amplitude 20 V, 10 kHz, 50% duty, base -35 to 10 V step 0.5 V, tr 1 us, tf 100 ns or 1 us (B1500A + B1525A) | V, kHz, us | SOURCE_REPORTED |
| 5 | Sec. 3.2, Table II | TCAD (Sentaurus 2-D half-MOSFET) | oxide 50 nm, depth 5 um, p- 5e15, p+ 1e20, n+ 2e20 | nm, um, cm-3 | SOURCE_REPORTED |
| 6 | Sec. 3.2 | interface traps | donor-like 4e12*exp(-3.515*E1), acceptor-like 4e13*exp(-12.64*E2), E from band edges in eV | cm-2 eV-1 | SOURCE_REPORTED (input model) |
| 7 | Sec. 3.2, Table II | capture cross sections | electron 1e-17, hole 1e-14 | cm2 | SOURCE_REPORTED |
| 8 | Sec. 3.2 | fixed charge | -7e11 at SiO2/SiC interface (tuned to Vth) | cm-2 | SOURCE_REPORTED |
| 9 | Sec. 3.3 | I-V (L = 100 um, VD = 0.1 V) | Vth about 3.24 V; mu_FE,max about 29.6 cm2/Vs | V, cm2/Vs | SOURCE_REPORTED |
| 10 | Sec. 3.3 | split C-V (L = 20 um, W = 1000 um, 10 kHz) | VFB about -4.95 V | V | SOURCE_REPORTED |
| 11 | Sec. 4.1, Eq. (2)-(6) | 300 K, Eg 3.26 eV, m_e 0.394 m0, m_h 2.64 m0; t1 = t2 = 0.4095 us for tr = tf = 1 us, VA 20 V | accessible window EV+0.387 to EV+3.101 eV, delta E = 2.714 eV; vth,n 1.861e7, vth,p 7.188e6, geometric mean 1.156e7 cm/s; NC 6.206e18, NV 1.076e20 cm-3 | eV, cm/s, cm-3 | SOURCE_REPORTED (calculated) |
| 12 | Sec. 4.1, Table III | L = 2 um, tr = tf = 1 us, 10 kHz | peak CP current density 0.9785 (exp) and 0.8840 (TCAD) mA/cm2 | mA/cm2 | SOURCE_REPORTED |
| 13 | Sec. 4.1, Table III | same | average Dit: experiment 2.25e11, TCAD CP 2.03e11, TCAD input 2.63e11 | cm-2 eV-1 | SOURCE_REPORTED |
| 14 | Sec. 4.1 | same | TCAD CP is 9.8% below experiment and 22.8% below the input distribution average; authors say same order of magnitude, differences cannot be attributed to single factors | % | SOURCE_REPORTED |
| 15 | Sec. 4.1, Figs. 7-8 | tf 100 ns vs 1 us | CP current density increases with L at tf = 100 ns (esp. long channels); suppressed at tf = 1 us, in both experiment and TCAD | n/a | SOURCE_REPORTED (text) |
| 16 | Sec. 4.2, Figs. 9-11 | L = 25 um, midpoint of fall | residual electrons near channel center and bulk SRH recombination at tf = 100 ns; reduced at 1 us | n/a | SOURCE_REPORTED (TCAD) / AUTHOR_INTERPRETATION (mechanism) |
| 17 | Sec. 4.3, Eq. (8)-(10) | mu = 100 cm2/Vs, 300 K | Dn = 2.59 cm2/s; Lcrit = 2*sqrt(Dn*tf) = about 10.2 um (100 ns) and 32.2 um (1 us); averaged near-interface mobility about 108 cm2/Vs | um, cm2/s | SOURCE_REPORTED (model) |
| 18 | Sec. 4.3, Conclusions | limits | model omits drift and mobility variation; classification in Fig. 12 qualitative; tf also shifts accessible energy window; validity for other rise times unverified | n/a | SOURCE_REPORTED (authors' limitation) |

Not read: all figure images (Figs. 1-12), including the Fig. 12 point classification.
Accepted-manuscript caveat: the Version of Record may change wording or numbers.
Extrapolation: 4H-SiC nMOSFET specific (bandgap, mobility, capture cross sections); not Si HV or VNAND devices.
