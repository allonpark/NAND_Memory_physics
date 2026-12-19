# fulltext_notes W45-S3 : Nano Convergence, doi 10.1186/s40580-026-00573-x (PMC13737376)

Source: Europe PMC fullTextXML for PMC13737376 (HTTP 200, 93,321 bytes, has body) -> plain text via jats_to_text.py (total ~58,044 chars; the Result and discussion block is ~38.5k chars). Figures are NOT in the text (figure labels are stripped in the conversion; captions partially embedded). Panel letters and equation bodies are missing from the plain text, so figure numbers below are inferred from caption order and marked "(cap.)".
Ranges read: Device design and experimental process (chars ~3,779-8,320, all); Result and discussion first ~15,500 chars (~8,375-23,875) and chars ~22,800-28,200 of that block (~31,175-36,575); Conclusion (~46,964-48,209).
Not read: Result block chars ~15,500-22,800 and ~28,200-38,544 (read-energy tail, synaptic LTP/LTD, NeuroSim CIFAR-10), Introduction, references.
Short quoted phrase (only one): "does not induce a measurable change" (TEM paragraph, regarding IL thickness). All else paraphrased.

| # | Location | Condition | Number / statement | Unit | Label |
|---|---|---|---|---|---|
| 1 | Methods / Fig. 1c (cap.) | gate stack | HZO ~10 nm on chemical SiO2 IL ~1.5 nm, TEM, no visible IL thickness change after FST | nm | SOURCE_REPORTED |
| 2 | Methods | FST recipe | CF4 plasma in RIE, 400 mTorr, 100 sccm, 200 W, 60 s; HZO thermal ALD 330 C (TEMA-Hf/TEMA-Zr/O3); W 35 nm; PMA 550 C 30 s N2; S/D As 1e15 cm^-2, 40 keV, RTA 950 C 10 s; APM 85 C 5 min | mixed | SOURCE_REPORTED |
| 3 | Methods | measurement | Keithley 4200-SCS, 4225-PMU for pulses; all measurements room temperature, ambient | n/a | SOURCE_REPORTED |
| 4 | Result A / Fig. 2a-b (cap.) | XPS depth profile | F concentration peaks at IL in FST sample; O 1s sub-oxide fraction 14.64% (REF) vs 8.57% (FST); authors say not a direct Vo concentration | % | SOURCE_REPORTED / AUTHOR_INTERPRETATION |
| 5 | Result A / Fig. 2d (cap.) | Hf-F bond fraction | 6.65% (REF), 4.42% (FST) -> F not increased in HZO | % | SOURCE_REPORTED |
| 6 | Result A / Fig. 2a-c (cap.) | MFIS capacitor P-V | triangular pulses 25 kHz, +/-6.5 V (nominal ~5.65 MV/cm across HZO/IL); wake-up PUND +/-6.5 V for 1e4 cycles | kHz, V, MV/cm, cycles | SOURCE_REPORTED (field = authors' nominal average, not a local field) |
| 7 | Result B / Fig. 3a | Id-Vg dual sweep -3.5 to 4 V, VD = 0.1 V, constant current 1e-7*W/L A, W/L = 40/10 um | Vt shift ~+0.5 V; MW 1.1 V (REF) -> 1.6 V (FST) | V | SOURCE_REPORTED |
| 8 | Result B / Fig. 3b (cap.) | sweep amplitude dependence | small sweeps: clockwise (charge-trapping) hysteresis; larger: anti-clockwise (FE) hysteresis, MW grows | qualitative | SOURCE_REPORTED |
| 9 | Result B / Fig. 3c-d (cap.) | 10 FeFETs same chip | 0 V leakage avg 800 nA (FST) vs 34 uA (REF), ~x40; MW +~0.5 V with good D2D uniformity | nA, uA, V | SOURCE_REPORTED |
| 10 | Result B / Fig. 3e (cap.) | read pulse 1.5 V gate, 10 us plateau, VD 0.1 V | channel-conduction read energy ~40 pJ (REF) vs ~1 pJ (FST) per event (device-level only, excludes gate charging/peripheral) | pJ | SOURCE_REPORTED |
| 11 | Result B text | Ion/Ioff | both Ion and Ioff lower with FST; mobility not extracted; authors flag a read-speed trade-off | qualitative | SOURCE_REPORTED |
| 12 | Reliability / Fig. 5a-b (cap.) | endurance pulses +4/-4 V, 1 us plateau, 1 us rise/fall | HVT/LVT distinguishable to 1e8 cycles; LVT moves up, HVT moves down (MW narrows); FST keeps LVT > 0 V, REF LVT stays < 0 V | cycles, V | SOURCE_REPORTED |
| 13 | Reliability / Fig. 5c (cap.) | D2D, 4 REF + 4 FST, before/after 1e7 cycles | consistent positive LVT / negative HVT shift in both groups; magnitudes vary per device | n/a | SOURCE_REPORTED |
| 14 | Reliability / Fig. 5d (cap.) | retention to 1e5 s, program +/-4 V 1 us, room temperature | states stay separated without abrupt MW loss; log-time linear extrapolation to >10 years; FST LVT stays > 0 V | s, years | SOURCE_REPORTED (measured) / EXTRAPOLATION_ONLY (10 yr) |
| 15 | Reliability text | cause of MW narrowing | polarization fatigue and interfacial charge trapping/screening suggested, not separated | n/a | AUTHOR_INTERPRETATION |
| 16 | Conclusion | system sim | CIFAR-10 accuracy ~78% -> ~83% (simulation from measured device data; section not read in full) | % | SOURCE_REPORTED (conclusion only) |

Applicability (ENGINEERING_INFERENCE, grade C): planar HZO FeFET at room temperature; the retention claim has no temperature acceleration and only 1e5 s of data. Useful as a counterexample/hygiene case for extrapolation (mechanism equivalence not tested) and for separating charge-trapping (clockwise) from ferroelectric (anti-clockwise) hysteresis. Not a charge-trap NAND or cylindrical-geometry result.
