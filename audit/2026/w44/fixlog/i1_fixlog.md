# i1 fixlog (W44 item 1) — response to independent review (review/review.md, 항목 1: FAIL, MAJOR 2 + MINOR)

Writer does not declare PASS. Re-review is required.

## Backups (before edit)
- sections/_orig/i1.html, i1_checks.py, i1_checks_out.txt, i1_notes.md (copied before any change; i1_notes.md not edited).

## Read-only references opened
- repo/reports/2026/w43/index.html: item 3 title "Impact ionization in silicon measured optically over four decades: an input-physics benchmark for HCI and GIDL, not a field-driven result".
- repo/reports/2026/w40/index.html: item 4 title "Cryogenic HCI in 180 nm NMOS: a contrast case for the temperature sign of hot-carrier damage"; summary row "temperature-sign contrast case (grade C)", cryogenic CMOS ROIC context.
- repo/reports/2026/w37/index.html: item 1 "Direct observation of lateral hole migration in Si3N4 CTL" (confirms the W37 item 1 reference that was previously taken second-hand).

## 1-M1 (MAJOR) W43 item 3 described as "coefficient itself"
- Change vs archive (KO/EN) rewritten: W43 item 3 = optical measurement of the Si impact-ionization rate (quantum yield), input-physics benchmark, not field-driven, not a direct alpha(E) measurement; the field dependence needed for this item cannot be taken directly from it.

## 1-M2 (MAJOR) temperature sign alone used to discriminate disturb mechanisms
- New equation block + KO/EN paragraphs (before the lateral-spreading block): M_d(T) ∝ G(T)·α(E(T),T); d ln M_d/dT = Ea/(kT^2) − B'(T)/E + B·E'(T)/E^2. Seed supply (thermal generation, BTBT/TAT leakage), ionization efficiency, and boosted channel potential/peak field all depend on T; net sign can be −, +, 0.
- Competing-mechanism table: impact-ionization row signature now "per unit seed at a fixed, measured channel potential"; BTBT/GIDL row notes it is both competitor and seed input.
- Critical boundary (a) KO/EN: temperature sign alone cannot locate the crossover; discrimination = seed-normalized, channel-potential-corrected T coefficient + hold-time + field-step dependence.
- DOE: Temperature row reworded; new rows "Seed supply" (CSL/BL current per T, fixed injected seed where possible) and "Field step" (hold-phase SWL bias levels, channel potential monitored).
- Expected signature and Falsification (a) KO/EN rewritten: rejection uses normalized disturb; raw increase with T is not grounds for rejection; inconclusive if seed current or channel potential cannot be measured.
- Card rows MODEL, CRITICAL BOUNDARY, Electrical signatures updated.
- Checks: i1_checks.py section [6] added (sympy derivative assert + four illustrative dimensionless sign cases: −1, +4, −3, 0). Sections [1]–[5] output unchanged except the D→M_d rename in one NOTE line (diff confirmed). Rerun exit 0.

## MINOR
- W40 reference now numbered "W40 item 4" and described as 180 nm NMOS for cryogenic CMOS ROICs (not "logic transistors").
- Symbol clash: disturb metric renamed D → M_d everywhere (eq block, variable list, assumption, falsification (e), Supplementary Table 1 note); D now only diffusivity.
- Supplementary Table 1: present in i1.html (h3 at the end of the section with the table); not re-added. Values unchanged.

## Structure checks after edit
- 58 <p lang> (29 KO/EN pairs), every KO immediately followed by EN; div 15/15, tr 33/33; one <section id="i1">.

## Proposals for synthesis (NOT applied; outside i1 scope — for the synthesis owner)
1. report_tail P2 row, "Decision" column (KO/EN): replace
   "hold disturb가 impact ionization인지(온도 부호)" / "Whether hold disturb is impact ionization (temperature sign)"
   with "hold disturb가 impact ionization인지(seed 전류 규격화·channel potential 보정 후의 온도 계수 + field step·hold time 의존)" /
   "Whether hold disturb is impact ionization (temperature coefficient after seed-current normalization and channel-potential correction, plus field-step and hold-time dependence)".
   P2 factors: add "hold 중 CSL/BL seed 전류 측정, hold SWL bias 3수준(channel potential 모니터)" / "hold-phase CSL/BL seed current measured; three hold-phase SWL bias levels (channel potential monitored)".
2. report_tail decision-order paragraph (L73–74): replace "disturb 메커니즘을 온도 부호 하나로 가름" / "one temperature sign separates disturb mechanisms" with
   "disturb 메커니즘을 seed 규격화한 온도 계수와 field step·hold time 의존의 결합으로 가름(온도 부호 단독으로는 불가)" /
   "disturb mechanisms are separated by combining the seed-normalized temperature coefficient with field-step and hold-time dependence (not by the temperature sign alone)".
3. W44-H1 (tail L80):
   - Prediction: "seed 전류로 규격화하고 channel potential을 보정한 disturb가 온도와 함께 줄고, 고정 T·seed에서 hold 단계 SWL bias(field step)에 강하게 의존하며, hold 시간에 민감하고, set-up만 음 전압일 때가 가장 작습니다." / "Disturb normalized by seed current and corrected for channel potential falls with temperature, depends strongly on the hold-phase SWL bias (field step) at fixed T and seed, is sensitive to hold time, and is smallest with a negative bias in the set-up phase only."
   - Falsification: "규격화·보정한 disturb가 고정 field step에서 측정 불확도를 넘어 온도와 함께 늘거나, 고정 T·seed에서 field step에 둔감하거나, hold 시간과 무관하면 기각합니다. 규격화 전 순 disturb의 온도 증가만으로는 기각하지 않으며, seed 전류나 channel potential을 측정할 수 없으면 inconclusive." / "Rejected if normalized, corrected disturb increases with temperature beyond measurement uncertainty at a fixed field step, is insensitive to the field step at fixed T and seed, or is independent of hold time. A rise of raw disturb with temperature alone is not grounds for rejection; inconclusive if seed current or channel potential cannot be measured."
4. report_tail contrast table row (L53): "W43 item 3 ... optical measurement ... not field-driven" is already correct; change "W40 item 4 (...): 로직 소자 열화 / logic-transistor degradation" to "cryogenic CMOS ROIC용 180 nm NMOS의 HCI 열화, 온도 부호 대조 사례 / HCI degradation of 180 nm NMOS for cryogenic CMOS ROICs, a temperature-sign contrast case"; last column "방식 × CTL 2×2와 온도 부호로 판정하기 전까지" → "방식 × CTL 2×2와 seed 규격화 온도 계수·field step 의존으로 판정하기 전까지".
5. Symbol banner (head): D in item 1 = diffusivity only; disturb metric is M_d.

---------------------------------------------------------------------------------------------------
# Round 2 — response to recheck (review/recheck.md, item 1 FAIL: N-M1 MAJOR) — 2026-12-07

Writer does not declare PASS. Re-review required.

## Backups (before round-2 edit)
- sections/_orig/i1_r2.html, i1_checks_r2.py, i1_checks_out_r2.txt (round-1 state).

## N-M1: CSL/BL current used both as seed (denominator) and as generated-hole product (signature)
Problem accepted: product current I_p ∝ S·α·w, so M_d/I_p cancels the T and field dependence of α (no test power).
Changes in i1.html (KO/EN everywhere):
- Temperature-decomposition paragraph: added that dividing by the generated hole current cancels the multiplication's
  T/field dependence; normalization must use a seed calibrated independently of impact ionization (SymPy-checked).
- Competing-mechanism table, impact-ionization row: seed "calibrated separately where impact ionization is negligible";
  hole current = product signature, not the seed.
- Critical boundary (a): seed calibrated at a small field step v0 where II is negligible (first confirm no step dependence
  there) or as an injected seed on a separate test structure; CSL/BL hole current = signature only; inconclusive if seed and
  product cannot be separated (field-step-dependent BTBT/GIDL seed; seed inside a floating channel not visible at a terminal, UNKNOWN).
- DOE: "Seed supply" row replaced by "Seed calibration (separate from the product)" and a new "Product signature" row
  (hole current, ratio to calibrated seed, never the denominator); Temperature and Field-step rows say "calibrated seed".
- Expected signature: hole-current/seed ratio rises with field step and falls with T (where a conducting path exists).
- Falsification (a): normalization only by the separately calibrated seed; hole current not a denominator; inconclusive
  conditions listed.
- Cards CRITICAL BOUNDARY and Electrical signatures updated accordingly.
- Draft-history wording: searched i1.html for 이전 판/초안/철회/정정/draft/withdrawn/earlier|previous version: none present.

## Checks
- i1_checks.py [6] closing lines reworded (pointer to [7]); new [7]: M_d/I_product = c (d/dT = d/dE = 0, asserted);
  M_d/S_calibrated keeps d ln/dT = −B′/E and d ln/dE = B/E² (asserted); I_product/S = A0·w·exp(−B/E) as multiplication
  signature; seed field dependence biases ln(M_d/S) by ln(S(E)/S(E0)).
- Rerun exit 0; outputs [1]–[6] unchanged up to the reworded lines (diff checked).
- Structure: 58 <p lang> in 29 KO→EN pairs, div 15/15, tr 34/34.

## Replacement text for synthesis (supersedes round-1 proposals 1–3; NOT applied, synthesis owner to apply)
P2, decision column:
- KO: "hold disturb가 impact ionization인지: impact ionization이 무시되는 조건에서 따로 보정한 seed로 규격화하고 channel potential을 보정한 disturb의 온도 계수, field step·hold time 의존을 결합해 판정(CSL/BL hole 전류는 산물 signature로만 사용, seed와 산물을 분리할 수 없으면 inconclusive)"
- EN: "Whether hold disturb is impact ionization: judged by combining the temperature coefficient of disturb normalized by a seed calibrated separately where impact ionization is negligible and corrected for channel potential, with field-step and hold-time dependence (the CSL/BL hole current is used only as a product signature; inconclusive if seed and product cannot be separated)"
P2, factors column (append):
- KO: "작은 field step(impact ionization 무시 조건) 또는 별도 test structure에서 T별 seed 보정; hold 중 CSL/BL hole 전류는 산물 signature로 측정; hold SWL bias 3수준(channel potential 모니터)"
- EN: "seed calibrated at each T at a small field step (impact ionization negligible) or on a separate test structure; hold-phase CSL/BL hole current measured as a product signature; three hold-phase SWL bias levels (channel potential monitored)"
Decision-order paragraph (P2 clause):
- KO: "P2(초록 수준; disturb 메커니즘 판정에 impact ionization과 독립인 seed 보정이 먼저 필요하며, 온도 부호 단독이나 산물 전류 규격화로는 가를 수 없음)"
- EN: "P2 (abstract level; deciding the disturb mechanism first needs a seed calibration independent of impact ionization, and neither the temperature sign alone nor normalization by the product current can separate the mechanisms)"
W44-H1, prediction:
- KO: "impact ionization이 무시되는 조건에서 따로 보정한 seed로 규격화하고 channel potential을 보정한 hold 단계 disturb는 온도와 함께 줄고, 고정 T·보정 seed에서 hold 단계 SWL bias(field step)에 강하게 의존하며, hold 시간에 민감하고, set-up만 음 전압일 때가 가장 작습니다. 전도 경로가 있으면 CSL/BL hole 전류와 보정 seed의 비가 field step과 함께 커집니다."
- EN: "Hold-phase disturb normalized by a seed calibrated separately where impact ionization is negligible, and corrected for channel potential, falls with temperature, depends strongly on the hold-phase SWL bias (field step) at fixed T and calibrated seed, is sensitive to hold time, and is smallest with a negative bias in the set-up phase only. Where a conducting path exists, the ratio of CSL/BL hole current to the calibrated seed rises with the field step."
W44-H1, falsification:
- KO: "그렇게 규격화·보정한 disturb가 고정 field step에서 측정 불확도를 넘어 온도와 함께 늘거나, 고정 T·보정 seed에서 field step에 둔감하거나, hold 시간과 무관하면 기각합니다. 규격화 전 순 disturb의 온도 증가만으로는 기각하지 않고, CSL/BL hole 전류는 규격화 분모로 쓰지 않습니다. seed를 산물과 분리해 보정할 수 없거나 channel potential을 측정할 수 없으면 inconclusive입니다."
- EN: "Rejected if disturb so normalized and corrected increases with temperature beyond measurement uncertainty at a fixed field step, is insensitive to the field step at fixed T and calibrated seed, or is independent of hold time. A rise of the raw disturb with temperature alone is not grounds for rejection, and the CSL/BL hole current is not used as the normalizing denominator. Inconclusive if the seed cannot be calibrated separately from the product or the channel potential cannot be measured."
Round-1 proposals 4 (contrast-table W40 wording) and 5 (symbol banner) still stand; in proposal 4's last column use
"방식 × CTL 2×2와 따로 보정한 seed 기준 온도 계수·field step 의존으로 판정하기 전까지" / "until judged with a method × CTL 2×2 and the temperature coefficient and field-step dependence referenced to a separately calibrated seed".
