# i4 notes — W44-S4, DOI 10.1007/s10836-026-06265-y (J. Electronic Testing, online-first, CC BY 4.0)

Writer memo, not published. Inputs: sources.yaml S4 entry, fulltext_notes_S4.md, rejected.md (no S4 entry), W43 i1/i3 format.

## Access (done by me, 2026-11-20)
- `curl -L` of https://link.springer.com/content/pdf/10.1007/s10836-026-06265-y.pdf -> HTTP 200, application/pdf, 2,510,576 bytes,
  saved to w44/quarantine/S4/paper.pdf. No login, no challenge.
- `pdftotext -layout -enc UTF-8` -> paper.txt (936 lines). Math italic letters are emitted as CESU-8 surrogate pairs
  (e.g. bytes ED A0 B5 ED BC 87 = U+1D707 MATHEMATICAL ITALIC SMALL MU). Decoded with a scratchpad helper (python -I)
  into paper_u8.txt (U+1D4xx-1D7xx mapped by NFKC). Glyphs appear doubled ("μμ", "αα", "σσ", "ττ") = one symbol each.
- Read: lines 1-~800 of paper_u8.txt = abstract, Sec 1-7, Eq 1-13, all figure captions, Author contributions, Funding,
  Data availability, Declarations, reference list [1]-[26]. Not read: refs [27]-[55] list text, figure images (Figs 1-11),
  cited originals ([33], [34], [39], [40] ...).

## Verification table (manifest/notes vs my read)
| Item | Manifest / fulltext notes | My read | Used |
|---|---|---|---|
| Dates, licence | rcv 2026-04-11, acc 2026-10-09, online 2026-10-30, CC BY 4.0 | PDF header rcv/acc confirmed; online date not printed in PDF text read, taken from manifest (publisher page + Crossref) | yes |
| Circuit | 5-stage RO capacitive VCO, 16 nm PTM, W/L 40/16, 20/16, 32/16 nm | confirmed (Fig 3 caption) | yes |
| Design point | 10 GHz, VDD 0.5 V, Vctrl 0.25 V; PLL ref 10 GHz, BW = ref/10, ~1 ns | confirmed | yes |
| Simulator | Ngspice-42, modified BSIM4v6 | confirmed | yes |
| Trap setup | one trap per nMOS, 5 mV mean, tau log-uniform **100 ps to 1 s** | **100 ps to 1 μs** (μ lost in raw extraction; decoded). Also in Sec 4.2.4 sweep "100 ps to 1 μs" | **1 μs used — manifest/notes value wrong** |
| Eq 6/7 exponent | "symbol lost, text says approx 2" | recovered: N^α, α ≈ 2 "due to the correlated noise source nature of RTN [33]" | yes |
| Period jitter ∝ log N | SR | confirmed (Sec 4.2.2) | yes |
| c2c attribution [34] | SR | confirmed | yes |
| 10 ps inverter delay | SR | confirmed ("the 10ps propagation delay of an inverter") | yes |
| BW 0.1 GHz ~100 cycles | SR | confirmed | yes |
| Fit captions Fig 10-11 | SR | confirmed; no fit-quality number in text | yes |
| Qualitative scope | AI | confirmed (Sec 4.1: goal is not quantitative) | yes |
| tau definition | not in notes | "harmonic mean between the average capture and emission time constants" (Sec 1) | yes (F4) |
| tmin rule | not in notes | Sec 5.1: tmin = tdelay, or fastest trap tau if slower than tdelay | yes (F2) |
| Fig 8(a) window | not in notes | N = 1 × 10^4 cycles | yes (F5) |
| Eq 12/13 argument | notes: log(1/(BW tdelay)) | PDF typesets "1/BWPLL ⋅ tdelay"; text "tmax/tmin is equal to 1/BWPLL ⋅ tdelay" -> dimensionally must be 1/(BW·tdelay) | yes, flagged |
| Sec 6 trends | cited, refs not read | confirmed cited ([3,10,35-46], [49-55]); not checked | as cited |
| pMOS traps | — | only nMOS traps described | UNKNOWN in HTML |
| MC runs, duration, time step, occupancy, amplitude distribution, temperature, PTM flavour | — | not in text | UNKNOWN |

## Derivation label map (HTML -> i4_checks.py output line)
- D1 -> [1]; D2 -> [2]; D3 -> [4c]; D4 -> [4b]; D5 -> [3]
- D6 (F1 plateau ratio 1.5 vs 150, continuity constants 20 / 2000) -> [4d], [4e], [4f]
- D7 (F2 tmin rule: period ratio N vs 10N, c2c 2 vs 20) -> [5]
- D8 (F4 harmonic mean = 2 x corner tau) -> [7]
- D9 (F5 log-uniform fractions 0.25 / 0.75 / 0.0753) -> [6]
- D10, D11 (coaxial background) -> [8a]-[8c]
- "Supplementary Table 4" in HTML = full content of i4_checks_out.txt (to be attached by the assembler).
- pint / uncertainties are NOT installed in venv_sympy; units handled with sympy.physics.units (helper D() raises if a ratio is not dimensionless). No uncertainty propagation: source reports no uncertainties.

## Inconsistencies found
1. Manifest + fulltext_notes_S4 say tau range "100 ps to 1 s"; PDF says 1 μs (decoded U+1D707). 1 s would also need 1e10 cycles of a 10 GHz transient run. Manifest should be corrected (not edited by me: outside my write scope).
2. Eq 12 (absolute plateau) has no N^α factor -> BW scaling ambiguous: fixed constant gives ×1.5 (0.1 vs 1 GHz), continuity with Eq 7 gives ×150. Period form self-consistent (×1.5 both ways). Fig 9 values not read -> UNKNOWN which matches.
3. tmin rule (Sec 5.1) vs tmin = tdelay used in Eqs 7/9/11 for the baseline where tau_lo = 100 ps > tdelay = 10 ps.
4. Simulated tau range starts at 100 ps = 10·tdelay = T; "faster than tdelay are filtered" not directly simulated (unless figure axes extend lower: UNKNOWN).
5. Harmonic-mean tau definition = 2 × Lorentzian corner time constant.
6. Typesetting of Eq 12/13 argument dimensionally inconsistent as printed.

## Boundaries kept
- No number from figures. No curve or Weibull value created. Coaxial formulas labelled as background, not from source.
- NAND mapping (sense time ~ tmin, verify/read interval ~ tmax) labelled EXTRAPOLATION_ONLY; periphery-oscillator link ENGINEERING_INFERENCE.
- No confidential numbers; DOE levels symbolic.
