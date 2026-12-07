# fulltext_notes_S4: 10.1007/s10836-026-06265-y (J. Electronic Testing, OA CC BY 4.0)

Garcia and Wirth, "Time-Domain Jitter due to Random Telegraph Noise: An Analysis of the Charge Trapping Impact on the Variability of Oscillators". Online 2026-10-30 (Springer page and Crossref).

Source file: OA PDF fetched 2026-11-20 with plain curl, text by `pdftotext -layout` (quarantine folder `scratchpad/q4`, not in repo). Extraction is not UTF-8 clean: some symbols (Greek letters, minus signs, exponents) were lost.

Read ranges (pdftotext output): characters 0 to 78,367 (lines 1 to 799). That covers the abstract, Sections 1 to 7, Eq. 1 to 13, all figure captions, the Declarations, and references [1] to about [19]. NOT read: reference list after [19] (characters 78,367 to 96,341). Figures 1 to 11 are images and were NOT read; only captions and the text discussing them.

Evidence tags: SR = SOURCE_REPORTED, AI = AUTHOR_INTERPRETATION, EI = ENGINEERING_INFERENCE, UNK = UNKNOWN.

| # | Location | Condition | Reported content (paraphrase) | Number / unit | Tag |
|---|---|---|---|---|---|
| 1 | Sec 3.1.1, Fig. 3 caption | VCO: 5-stage RO, 16 nm PTM | p-MOSFET W/L 40/16, n-MOSFET 20/16, control n-MOSFETs 32/16 | nm | SR |
| 2 | Sec 3.1.1 | VCO design point | operating frequency, VDD, control voltage | 10 GHz, 0.5 V, 0.25 V | SR |
| 3 | Sec 3.1.1 | PLL | reference 10 GHz; loop bandwidth one-tenth of reference (cited ref [18]); response time about 1 ns | 10 GHz, 1 GHz, 1 ns | SR |
| 4 | Sec 3.1.2 | simulator | Ngspice-42, BSIM4v6 modified so that each trap's occupancy flips probabilistically per time step and shifts the Vth of that transistor | n/a | SR |
| 5 | Sec 3.1.2 | trap setup | one RTN trap per n-MOSFET; mean Vth shift per capture; trap time constants log-uniform | 5 mV; 100 ps to 1 µs | SR |
| 6 | Sec 2, Eq. 1 | RO | T = 2 sum(tdelay) = 2 s tdelay | s = number of stages | SR |
| 7 | Sec 2.1-2.3, Eq. 2-4 | definitions | absolute, period and cycle-to-cycle jitter as variances over N cycles, N cycles blocks, and consecutive pairs (N = 2) | n/a | SR |
| 8 | Sec 4.2.1, Fig. 5 | VCO vs PLL, window size | free-running absolute jitter grows with N; PLL plateaus when window reaches 1/BW | n/a (values are in a normalized plot, not read) | SR |
| 9 | Sec 4.2.1 | scaling statement | white noise linear in N, 1/f noise quadratic in N; attributed to refs [16,17,32,33] | n/a | SR (as cited) |
| 10 | Sec 4.2.2 | period jitter | PLL needs at least about 10 oscillation cycles for the 1 GHz loop; free-running period jitter proportional to log N | about 10 cycles | SR |
| 11 | Sec 4.2.3, Fig. 6 | cycle-to-cycle | VCO and PLL similar and N-independent; PLL slightly higher; traps with tau near the oscillation period contribute most (attributed to ref [34]) | n/a | SR |
| 12 | Sec 4.2.4, Fig. 7-8 | tau sweep, one equal tau per run | traps faster than inverter delay (about 10 ps in the text) give negligible jitter; closed-loop jitter rises as tau approaches 1/BW | about 10 ps | SR |
| 13 | Sec 4.2.4, Fig. 9 | BW 0.1 GHz vs 1 GHz | 0.1 GHz BW needs about 100 cycles to plateau; about 10 cycles for 1 GHz; narrower BW gives larger absolute/period jitter | 100 vs 10 cycles | SR |
| 14 | Sec 5.1, Eq. 5-11 | free-running model | variance proportional to s k^2 log(tmax/tmin) with tmin = tdelay; tmax = N T (absolute, period) or 4 s tdelay (cycle-to-cycle); in Eq. 6/7 an exponent symbol was lost in extraction | UNK for the symbol; text says "approximately equal to 2" | SR / UNK |
| 15 | Sec 5.2, Eq. 12-13 | PLL plateau | tmax = 1/BW_PLL gives variance proportional to log(1/(BW tdelay)); free-running Eq. 7 and 9 apply while N T < 1/BW | n/a | SR |
| 16 | Fig. 10-11 captions | fit vs SPICE | dashed = simulation, solid = fit using Eq. 7, 9, 11 (VCO) and Eq. 7/12, 9/13 (PLL) | goodness of fit not read (figure) | SR (captions only) |
| 17 | Sec 3.1.2, 4.1 | scope | analysis is qualitative; jitter normalized by T; goal is trend comparison, not quantitative jitter | n/a | AI |
| 18 | Sec 6 | literature context | area, VDD and temperature dependences are reported from other papers [3,10,35-46]; no own measurement | n/a | SR (as cited, refs not read) |
| 19 | Declarations | data | data available from corresponding author on request; CC BY 4.0 | n/a | SR |

## Short phrase quoted (one only)
"qualitative analysis of the RTN-induced jitter in CMOS oscillators" (abstract).

## Consistency check by me (EI)
- With s = 5 and T = 0.1 ns, tdelay = T/(2 s) = 10 ps. This matches the "10 ps propagation delay" in Sec 4.2.4.
- 1/BW = 1 ns equals 10 periods of 0.1 ns, and 0.1 GHz gives 100 periods. This matches Sec 4.2.4 and Fig. 9 text.

## Limits for use in the weekly report
- Evidence is simulation with a predictive 16 nm model. No own measurement, no NAND cell, no CTL, no poly-Si channel. Do not use as VNAND evidence.
- Useful only as a conceptual statement: which traps are visible depends on the observation window versus trap time constant. Any NAND read-noise mapping is an ENGINEERING_INFERENCE that needs a separate source.
- Figures (all 11) not read; no number was taken from a figure.
