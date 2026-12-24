# W47 1차 검수(FAIL) 수정 기록 — fixlog_r1

- 수정일 2026-12-25. 상태: 독립 검수 1차 FAIL(2026-12-25), 지적 반영 후 재확인 대기. 이 기록은 판정이 아니다.
- 수정 전 사본: sections/_orig_r1/ (HTML 7개, i2·i4·synth 검산 스크립트와 출력).
- 저장소·git·외부 전송 없음. 원문은 quarantine의 텍스트, PDF 렌더, 그림 이미지로만 확인.

## 지적별 처리
| 지적 | 원문에서 확인한 것 | 처리 |
|---|---|---|
| M1 | g008: DP의 ±10 V sweep에서 −10 V 정전용량 약 134 pF, 정상 accumulation. 그림 10b DP 8.1–10.7 V. 방법 절은 J–V "slow sweep rate"(0.1 V 간격), C–V도 느린 sweep이라고만 하고 속도·이력·소자군의 동일성을 적지 않음 | 반영. i5 제목·UNKNOWN 상자·경쟁 사슬·F1·Critical boundary·카드, head 요약 5·표 5행, tail 3번·4번·claim card·모순표·H6 |
| M2 | III절 "clock insertion delay to the modules is 900 ps", 그림 1–2 렌더에서 clock 경로 일부가 모듈 밖. launch 경로 구성은 clock buffer+flop+조합논리 | 반영. i4 제목·등급·F2·F3·F6·표·Critical boundary·DOE·카드·보충 표 4(C10 신설), head 요약 4·표 4행, tail 3번·메커니즘 표·모순표·H5. hold는 방향 C, 크기 D |
| m1 | 12쪽 렌더: "capacitance of the devices with area A = 50 × 50 μm² is ~3 pF", 이 값을 ½CV²에 사용. 1.22 × 2500 = 3.05 pF | ΔC 해석을 UNKNOWN 대안으로 병기, 단정 안 함. i2 F1·C15, tail 불일치 목록 |
| m2 | 그림 5 렌더: "* MVM integration time of 550ns"가 mapping 도식 아래에 있고 별표가 달린 대상 없음 | i1 제목·F1·카드, head 표 1행·요약 1, tail 2번·카드 |
| m3 | 그림 5의 x8w3 4.06%, 표의 4.1% | "더 약한 관찰, 기준선일 수 있음(UNKNOWN)" 병기. i1 F8(b), tail 불일치 목록 |
| m4 | Competing-interest declaration 원문 | 회사명과 원문 문구 추가. i3 소스 박스, tail 출처 [3] |
| m5 | 표 1 각주 m "DC, 8-B array, 32% Sc; 2-kB array average 232". 읽기 전압·cell 집합 없음 | 다른 집합·전압일 가능성 병기. i3 F8(a), tail 불일치 목록 |
| m6, m7 | 검수가 변경 불필요로 판단 | 수정 없음 |
| m8 | 원문은 "biases a selected tier of a selected tile"만 기재 | 47/48을 조건문으로 바꿈. tail 1번 (i1 F6에는 조건이 이미 있음) |
| m9 | 종합은 6개 점, 항목 1은 비를 만들 수 없음 | head 요약의 네 가지 → 여섯 가지 |
| m10 | 재계산: 안쪽 배치 1.353/1.240, 바깥 배치 0.792/0.756, P → −P면 부호만 반전 | 면 위치, 입력 표, P 방향 가정 추가. tail 6번, 보충 표 6 [4] |
| m11 | 그림 10a 범례(DP 검정 약 −7.6 V, 1/8/1 녹색 약 −8.3 V), 항목 4 그림 1–2, 항목 3의 "0.25 to 4.5 V" 문장은 다시 확인. 나머지는 다시 확인하지 않음 | QC 절에 1차 검수가 확인하지 못한 목록을 공개 |
| m12 | 표본 점검이라는 사실 | 본문 의미 수정 없음, QC에 표본 점검임을 명시. 수정한 한·영 문단은 짝으로 고침 |

## 부분 비동의
- M2 "과반이려면 ρ < 1.55": 14/9 = 1.556이므로 1.56으로 적음. 또 이것은 저온 aging을 0으로 둔 하한이 과반인 조건이다. ρ가 더 커도 저온/고온 aging 비가 크면 과반이다(ρ = 2, 비 0.8이면 74%). "1.56 미만에서만 과반이 보장되고 그 위는 알 수 없음"으로 적음.
- M2 "세 근거가 모두 두 경로의 같은 비례 aging을 가정": (a)와 F5는 launch–capture 사이의 가정이지만, (b)는 보고된 setup 손실에서 capture의 고온·저온 차이만 빼므로 launch와 capture의 비율이 같을 필요가 없다. (b)의 가정은 두 scenario의 clock 경로 사이에 있다. "같은 유형의 가정(구성이 다를 수 있는 경로에 하나의 비율 aging을 옮김)을 공유해 독립이 아님"으로 적음.
- M2 (i) 900 ps의 위치: 두 scenario에서 모듈 온도에 놓인 비율이 같으면 (b)의 값은 바뀌지 않는다(비율 f_A/f_B만 남음, C10). 필요한 가정을 이 형태로 적음.
- m1: ΔC로 읽어도 ½CV²에는 총 정전용량이 필요하므로 읽기 에너지 불일치는 남는다. 3 pF 불일치 관찰은 유지.

## 검산
- i4_checks C10, i2_checks C12b, synth_checks [4b]·[4c]·[4d]와 인용 문자열 6개 추가. 세 스크립트 재실행, synth_checks 종료 코드 0(실패 항목 없음). i1·i3·i5 스크립트는 재실행 출력이 저장본과 같음. 기존 수치는 바뀌지 않음.
- 하지 않은 것: 브라우저 표시·PDF 확인, m11의 나머지 그림 재판독.

## 변경 전문 (전 → 후)
긴 문단은 바뀐 부분만 옮겼다. 총 138곳.

### M1
1. i5.html
   - 전: `and the direct-plasma reference is cycled at a voltage above its own breakdown</h2>`
   - 후: `and the direct-plasma reference is operated at ±10 V, above most of the breakdown voltages reported for the same film (8.1–10.7 V), while its C–V at −10 V still looks normal; whether the two tests are comparable is UNKNOWN</h2>`
2. i5.html
   - 전: `DP 소자를 −10 V에서 cycling한 조건(아래 F1)`
   - 후: `DP 소자가 보고된 파괴전압보다 큰 −10 V에서 정상 C–V를 보인 이유와 두 시험의 조건 차이(아래 F1)`
3. i5.html
   - 전: `how the DP devices were cycled at −10 V (F1 below)`
   - 후: `why the DP devices show a normal C–V at −10 V, beyond the reported breakdown voltage, and how the conditions of the two tests differ (F1 below)`
4. i5.html
   - 전: `<span>±10 V lies at or above |V<sub>BD</sub>|</span>`
   - 후: `<span>±10 V lies at or above the reported |V<sub>BD</sub>| (comparability of the tests UNKNOWN)</span>`
5. i5.html
   - 전: `<b>F1 (DP 대조군은 자기 파괴전압 이상에서 동작).</b>`
   - 후: `<b>F1 (DP 대조군의 ±10 V는 같은 막에 보고된 파괴전압 대부분보다 큼. 두 시험 조건이 같은지는 UNKNOWN).</b>`
6. i5.html
   - 전: `은 모두 이 전압을 넘습니다. 저자는 파괴를`
   - 후: `은 모두 이 보고값보다 큰 ±10 V를 씁니다. 이것만으로 파괴된 소자를 cycling했다고 볼 수는 없습니다. 저자는 파괴를`
7. i5.html
   - 전: `정상적인 accumulation을 보입니다. 파괴 시험의 누적 스트레스 시간이 훨씬 길었거나 소자군이 달랐을 수 있으나 원문에 설명이 없어 <b>UNKNOWN</b>입니다. 어느 경우든 DP와 1/8/1의`
   - 후: `정상적인 accumulation을 보입니다. 원문은 J–V를 0.1 V 간격의 "slow sweep"으로, C–V도 느린 sweep으로 쟀다고만 적고 속도, 소자 이력, 소자군이 같은지를 적지 않습니다. 파괴 시험의 누적 스트레스 시간이 훨씬 길었거나 소자군이 달랐을 수 있으나 설명이 없어 <b>UNKNOWN</b>입니다. 두 시험이 비교 가능한지 모르므로 파괴에 가까운 스트레스를 확인할 수도, 배제할 수도 없습니다. 따라서 DP와 1/8/1의`
8. i5.html
   - 전: `가장 약한 소자 파괴전압의 약 78%, RP에서는 약 65%여서 소자군 사이의 스트레스 수준도 같지 않습니다.`
   - 후: `가장 약한 소자의 보고된 파괴전압의 약 78%, RP에서는 약 65%여서, 보고된 파괴전압을 기준으로 하면 소자군 사이의 스트레스 수준도 같지 않습니다.`
9. i5.html
   - 전: `<b>F1 (the DP reference is operated above its own breakdown voltage).</b>`
   - 후: `<b>F1 (the ±10 V applied to the DP reference exceeds most of the breakdown voltages reported for the same film; whether the test conditions are comparable is UNKNOWN).</b>`
10. i5.html
   - 전: `retention (±10 V, 1 s pulses) all exceed these voltages. The authors define`
   - 후: `retention (±10 V, 1 s pulses) all use ±10 V, more than these reported values. This alone does not show that broken-down devices were cycled. The authors define`
11. i5.html
   - 전: `at −10 V. The breakdown test may have accumulated much more stress time, or used a different device group; the source gives no explanation, so this is <b>UNKNOWN</b>. Either way, the window collapse`
   - 후: `at −10 V. The source says only that J–V was taken in 0.1 V steps at a "slow" sweep rate and that C–V was also swept slowly; it does not state the rates, the device history or whether the same device group was used. The breakdown test may have accumulated much more stress time, or used a different device group, but no explanation is given, so this is <b>UNKNOWN</b>. Because the comparability of the two tests is not known, stress close to breakdown can be neither confirmed nor excluded. The window collapse`
12. i5.html
   - 전: `cannot be read as the effect of tunnel-interface damage alone. For 3/4/3, 10 V is about 78% of the weakest device's breakdown voltage, and for RP about 65%, so the groups are not stressed at the same level either.`
   - 후: `therefore cannot be read as the effect of tunnel-interface damage alone. For 3/4/3, 10 V is about 78% of the weakest device's reported breakdown voltage, and for RP about 65%, so relative to the reported breakdown voltages the groups are not stressed at the same level either.`
13. i5.html
   - 전: `DP와 1/8/1은 이 경계 위에 있어 신뢰성 비교군으로 부적합합니다.`
   - 후: `보고된 파괴전압을 기준으로 하면 DP와 1/8/1은 이 경계 위에 있습니다. 두 시험 조건의 동일성이 UNKNOWN이므로, 확인되기 전에는 신뢰성 비교군으로 쓰지 않는 것이 안전합니다.`
14. i5.html
   - 전: `DP and 1/8/1 lie above it and are unsuitable as reliability references.`
   - 후: `by the reported breakdown voltages, DP and 1/8/1 lie above it. As the comparability of the tests is UNKNOWN, it is safer not to use them as reliability references until this is settled.`
15. i5.html
   - 전: `DP와 1/8/1의 ±10 V 결과는 파괴 영역과 겹침.`
   - 후: `DP와 1/8/1의 ±10 V는 보고된 파괴전압 범위와 겹침(시험 조건의 동일성 UNKNOWN).`
16. i5.html
   - 전: `The ±10 V results of DP and 1/8/1 overlap with the breakdown range.`
   - 후: `For DP and 1/8/1, ±10 V overlaps with the range of reported breakdown voltages (comparability of the tests UNKNOWN).`
17. i5.html
   - 전: `DP 파괴전압과 ±10 V 동작(F1)`
   - 후: `보고된 DP 파괴전압과, ±10 V에서도 정상 C–V를 보이는 DP 동작(F1)`
18. i5.html
   - 전: `DP breakdown voltage vs ±10 V operation (F1)`
   - 후: `reported DP breakdown voltage vs DP operation at ±10 V with a normal C–V (F1)`
19. report_head.html
   - 전: `파괴전압 이상에서 cycling한 direct plasma 소자의 해석`
   - 후: `보고된 파괴전압(8.1–10.7 V) 대부분보다 큰 ±10 V에서 정상 C–V를 보이는 direct plasma 소자의 해석(시험 조건 차이 UNKNOWN)`
20. report_head.html
   - 전: `how to read direct-plasma devices cycled above their breakdown voltage,`
   - 후: `how to read direct-plasma devices that show a normal C–V at ±10 V, above most of their reported breakdown voltages of 8.1–10.7 V (difference in test conditions UNKNOWN),`
21. report_head.html
   - 전: `대조군이 자기 파괴전압 이상에서 cycling되었고 3/4/3 nm의 우위는 n = 3으로 판정되지 않습니다.`
   - 후: `대조군은 같은 막에 보고된 파괴전압(8.1–10.7 V) 대부분보다 큰 ±10 V에서 동작했습니다. 그런데도 이 소자의 C–V가 정상으로 보이는 이유(시험 조건의 차이)는 원문에 없어 UNKNOWN입니다. 3/4/3 nm의 우위는 n = 3으로 판정되지 않습니다.`
22. report_head.html
   - 전: `but that reference was cycled above its own breakdown voltage, and the superiority of 3/4/3 nm is not resolved with n = 3.`
   - 후: `but that reference was operated at ±10 V, above most of the breakdown voltages reported for the same film (8.1–10.7 V); the paper does not say why these devices still show a normal C–V (difference in test conditions UNKNOWN). The superiority of 3/4/3 nm is not resolved with n = 3.`
23. report_tail.html
   - 전: `항목 5의 direct-plasma 대조군은 읽은 점 14개 중 13개가 10 V 아래에서 파괴되는데 ±10 V로 cycling되었습니다. 세 경우`
   - 후: `항목 5의 direct-plasma 대조군은 ±10 V로 cycling되었는데, 같은 막에 보고된 파괴전압은 읽은 점 14개 중 13개가 10 V보다 낮습니다. 그러나 이 소자의 C–V는 −10 V에서도 정상 accumulation을 보이며, 두 시험의 조건(ramp 속도, 누적 시간, 소자군)이 같은지는 원문에 없어 UNKNOWN입니다. 따라서 이 수치만으로 파괴된 소자를 cycling했다고 볼 수 없으며, 파괴까지의 여유가 다른 막과 달랐을 가능성으로만 둡니다. 세 경우`
24. report_tail.html
   - 전: `The direct-plasma reference of item 5 was cycled at ±10 V although 13 of the 14 points read break down below 10 V. In all three`
   - 후: `The direct-plasma reference of item 5 was cycled at ±10 V, while 13 of the 14 reported breakdown voltages read for the same film are below 10 V. Its C–V, however, still shows normal accumulation at −10 V, and whether the two tests share the same conditions (ramp rate, accumulated time, device group) is not stated (UNKNOWN). These numbers alone therefore do not show that broken-down devices were cycled; they leave it as a possibility that its margin to breakdown differed from that of the other films. In all three`
25. report_tail.html
   - 전: `10 V는 가장 약한 소자의 파괴전압에 대해 direct plasma`
   - 후: `10 V는 가장 약한 소자의 보고된 파괴전압에 대해 direct plasma`
26. report_tail.html
   - 전: `10 V is about 1.23 times the breakdown voltage of the weakest device for direct plasma, about 0.78 times for 3/4/3 and about 0.65 times for remote plasma.`
   - 후: `10 V is about 1.23 times the reported breakdown voltage of the weakest device for direct plasma, about 0.78 times for 3/4/3 and about 0.65 times for remote plasma (whether the breakdown and operating tests are comparable is UNKNOWN).`
27. report_tail.html
   - 전: `remote plasma 약 0.65배입니다.`
   - 후: `remote plasma 약 0.65배입니다(파괴 시험과 동작 시험의 조건이 비교 가능한지는 UNKNOWN).`
28. report_tail.html
   - 전: `항목 5: 대조군 14점 중 13점이 10 V 아래에서 파괴, 10년 값과`
   - 후: `항목 5: 대조군에 보고된 파괴전압 14점 중 13점이 10 V 미만인데 동작은 ±10 V(시험 조건의 동일성 UNKNOWN), 10년 값과`
29. report_tail.html
   - 전: `Item 5: 13 of 14 reference points break down below 10 V, and ten-year`
   - 후: `Item 5: 13 of the 14 reported breakdown voltages read for the reference are below 10 V while it is operated at ±10 V (comparability of the tests UNKNOWN), and ten-year`
30. report_tail.html
   - 전: `가장 약한 소자의 파괴전압 대비 약 1.23배(direct plasma)와 0.65배(remote plasma)`
   - 후: `가장 약한 소자의 보고된 파괴전압 대비 약 1.23배(direct plasma)와 0.65배(remote plasma); 두 시험 조건의 동일성은 UNKNOWN`
31. report_tail.html
   - 전: `the breakdown voltage of the weakest device</p></td>`
   - 후: `the reported breakdown voltage of the weakest device; comparability of the two tests UNKNOWN</p></td>`
32. report_tail.html
   - 전: `계면 손상과 전압 여유가 섞여 있음`
   - 후: `계면 손상과 전압 여유가 섞여 있을 수 있음`
33. report_tail.html
   - 전: `Interface damage and voltage margin are mixed`
   - 후: `Interface damage and voltage margin may be mixed`
34. report_tail.html
   - 전: `항목 5에서 direct-plasma 소자의 endurance 붕괴에는 파괴전압을 넘은 cycling이 크게 기여한다(C).`
   - 후: `항목 5에서 direct-plasma 소자의 endurance 붕괴에는 파괴까지의 전압 여유가 작은 상태의 cycling이 크게 기여한다(C; 보고된 파괴전압이 cycling 조건에도 적용되는지는 UNKNOWN).`
35. report_tail.html
   - 전: `Cycling above the breakdown voltage contributes strongly to the endurance collapse of the direct-plasma devices in item 5 (C).`
   - 후: `Cycling with little voltage margin to breakdown contributes strongly to the endurance collapse of the direct-plasma devices in item 5 (C; whether the reported breakdown voltages apply under the cycling conditions is UNKNOWN).`

### M2
1. i4.html
   - 전: `but there is no equal-temperature control, and the paper's own numbers suggest that most of the setup loss would also appear under uniform aging; not VNAND evidence</h2>`
   - 후: `but there is no equal-temperature control, so the share of the setup loss due to the temperature difference is UNKNOWN; if both paths aged by the same fraction (an assumption the paper does not support), at least 68% of it would remain under uniform aging; not VNAND evidence</h2>`
2. i4.html
   - 전: `setup에 대해 <b>D</b>, hold에 대해 <b>C</b>(아래 F1–F3)`
   - 후: `setup에 대해 <b>D</b>, hold에 대해 방향(온도차나 duty 차이가 필요함)만 <b>C</b>, 크기는 <b>D</b>(아래 F1–F3)`
3. i4.html
   - 전: `<b>D</b> for setup and <b>C</b> for hold (F1–F3 below)`
   - 후: `<b>D</b> for setup; for hold <b>C</b> for the direction only (a temperature or duty difference is needed) and <b>D</b> for the size (F1–F3 below)`
4. i4.html
   - 전: `<b>F2 (setup 손실의 대부분은 균일 aging에서도 나올 것으로 추정).</b> launch 경로(1400 ps)가 capture 경로(450 ps)보다 3.1배 길어, 두 경로가 같은 비율로 늙어도 setup slack은 줄어듭니다. (a) 두 경로의 고온 aging 비율이 같다고 두면, capture의 저온 aging이 얼마이든 균일 고온 손실은 보고값의 68% 이상입니다(case 1에서 28.2 ps 이상). capture 비율이 launch의 2배라면 이 하한은 36%로 내려갑니다. (b) Scenario B의 hold 손실은 900 ps clock 경로의 고온·저온 aging 차이를 직접 줍니다. Scenario A의 capture 경로가 같은 종류의 clock 경로라고 가정하면, 온도차만의 몫은`
   - 후: `<b>F2 (setup 손실 중 온도차의 몫은 원문으로 정할 수 없음. 두 경로가 비슷한 비율로 늙는다고 가정할 때만 균일 aging이 과반임을 보일 수 있음).</b> launch 경로(1400 ps)가 capture 경로(450 ps)보다 3.1배 길어, 두 경로가 같은 비율로 늙어도 setup slack은 줄어듭니다. 그러나 launch 경로는 clock buffer(ULVT), flip-flop, 조합논리(SVT)로 이루어지고 capture 경로는 clock 경로이므로, 두 비율이 같다는 가정은 원문이 뒷받침하지 않습니다. (a) 두 경로의 고온 aging 비율이 같다고 두면, capture의 저온 aging이 얼마이든 균일 고온 손실은 보고값의 68% 이상입니다(case 1에서 28.2 ps 이상). capture 비율이 launch의 2배라면 이 하한은 36%로 내려갑니다. 하한이 과반인 것은 이 비(capture/launch)가 약 1.56보다 작을 때뿐이며, 그보다 크면 과반인지는 알 수 없는 저온 aging에 달려 있습니다. (b) Scenario B의 hold 손실에서 900 ps clock 경로의 고온·저온 aging 차이를 얻으려면 가정이 셋 필요합니다. (i) 900 ps가 모듈 온도 영역 안에 있다(원문은 "모듈까지의" clock insertion delay라고만 쓰고, 그림 2는 clock 경로 일부를 모듈 밖에 그림). (ii) launch flip-flop의 clk→Q 지연과 capture 쪽 hold 시간의 aging(flop aging)을 무시할 수 있다. (iii) Scenario B의 두 경로와 Scenario A의 capture 경로가 같은 종류의 clock 경로이며 모듈 온도에 놓인 비율도 같다. 이 가정 아래에서 온도차만의 몫은`
5. i4.html
   - 전: `(32.5 ps의 3.2%)입니다. 그러면 균일 125 °C signoff는 약 39.5 ps, 균일 105 °C는 약 31.4 ps의 손실을 이미 예측합니다. setup 표만으로 맞춘 온도 법칙(F5)도 균일 125 °C에서 38.4 ps를 줍니다. 두 경로의 셀 구성과 aging library가 공개되지 않아 이 값은 추정이지만, "통상적인 균일 aging 가정이 잡지 못한다"는 결론은 setup에 대해서는 표로 뒷받침되지 않습니다.`
   - 후: `(32.5 ps의 3.2%)이고, 균일 125 °C signoff는 약 39.5 ps, 균일 105 °C는 약 31.4 ps의 손실을 예측하게 됩니다. (ii)가 틀리면 launch flip-flop의 aging 1 ps마다 온도차의 몫이 0.5 ps씩 커집니다. 온도차의 몫이 손실의 절반이 되려면 capture 경로의 고온·저온 aging 차이가 여기서 얻은 값의 약 10배(case 1), 약 15.5배(case 3)여야 합니다. (c) setup 표만으로 맞춘 온도 법칙(F5)은 균일 125 °C에서 38.4 ps를 줍니다. 이 세 근거는 서로 독립이 아닙니다. 셋 다 구성이 다를 수 있는 경로에 하나의 비율 aging을 옮겨 쓴다는 같은 유형의 가정에 기댑니다((a)와 (c)는 launch와 capture 사이, (b)는 두 scenario의 clock 경로 사이). (c)는 두 점에 두 변수를 맞춘 것이어서 자유도가 0이고 검증이 아닙니다. 따라서 숫자가 비슷하다고 확인으로 볼 수 없으며 모두 등급 D의 조건부 추정입니다. 남는 결론은 대조군이 없어 "통상적인 균일 aging 가정이 잡지 못한다"는 주장이 setup에 대해서는 표로 뒷받침되지도, 반증되지도 않는다는 것입니다.`
6. i4.html
   - 전: `<b>F2 (most of the setup loss would probably appear under uniform aging too).</b> The launch path (1400 ps) is 3.1 times as long as the capture path (450 ps), so setup slack falls even if both paths age by the same fraction. (a)`
   - 후: `<b>F2 (the share of the setup loss due to the temperature difference cannot be fixed from the paper; uniform aging can be shown to hold the majority only on the assumption that the two paths age by similar fractions).</b> The launch path (1400 ps) is 3.1 times as long as the capture path (450 ps), so setup slack falls even if both paths age by the same fraction. The launch path, however, consists of clock buffers (ULVT), a flip-flop and combinational logic (SVT), while the capture path is a clock path, so the paper does not support the assumption that the two fractions are equal. (a)`
7. i4.html
   - 전: `this lower bound drops to 36%. (b) The hold loss of scenario B directly gives the hot-minus-cool aging difference of a 900 ps clock path. Assuming the capture path of scenario A is the same kind of clock path, the part due to the temperature difference alone is about`
   - 후: `this lower bound drops to 36%. The bound is a majority only while this ratio (capture/launch) is below about 1.56; above that, whether uniform aging holds the majority depends on the unknown cool aging. (b) The hold loss of scenario B would give the hot-minus-cool aging difference of a 900 ps clock path only under three assumptions: (i) the 900 ps lies inside the module temperature domain (the paper says only "clock insertion delay to the modules", and Fig. 2 draws part of the clock path outside the modules); (ii) flip-flop aging, that is, of the clk-to-Q delay of the launch flop and the hold time of the capture flop, is negligible; (iii) the two paths of scenario B and the capture path of scenario A are the same kind of clock path with the same fraction at module temperature. Under these assumptions the part due to the temperature difference alone is about`
8. i4.html
   - 전: `(3.2% of 32.5 ps). A uniform 125 °C signoff would then already predict a loss of about 39.5 ps, and a uniform 105 °C signoff about 31.4 ps. The temperature law fitted to the setup table alone (F5) also gives 38.4 ps at a uniform 125 °C. The cell mix of the two paths and the aging library are not disclosed, so these are estimates; still, the conclusion that conventional uniform aging fails to capture the violations is not supported by the tables for setup.`
   - 후: `(3.2% of 32.5 ps), and a uniform 125 °C signoff would predict a loss of about 39.5 ps, a uniform 105 °C signoff about 31.4 ps. If (ii) fails, each 1 ps of aging in the launch flip-flop raises the part due to the difference by 0.5 ps. For that part to reach half of the loss, the hot-minus-cool aging difference of the capture path would have to be about 10 times (case 1) or 15.5 times (case 3) the value obtained here. (c) The temperature law fitted to the setup table alone (F5) gives 38.4 ps at a uniform 125 °C. These three arguments are not independent. All rest on the same type of assumption, that one fractional aging can be carried between paths that may be built differently: between launch and capture in (a) and (c), between the clock paths of the two scenarios in (b). Argument (c) also fits two parameters to two points, so it has zero degrees of freedom and tests nothing. Their similar numbers are therefore no confirmation, and all are conditional estimates of grade D. What remains is that, without a control, the tables neither support nor refute for setup the claim that conventional uniform aging fails to capture the violations.`
9. i4.html
   - 전: `<b>F3 (hold에서는 온도차가 본질적이지만 크기가 작음).</b> 같은 길이의 두 clock 경로가 같은 비율로 늙으면 hold 손실은 0입니다. 따라서 Scenario B의 위반은 온도차(또는 duty 차)가 있어야 생기며, 저자의 주장은 여기서 성립합니다. 다만 크기는`
   - 후: `<b>F3 (hold에서는 온도차나 duty 차이가 필요하지만 크기가 작음).</b> 길이와 구성이 같은 두 clock 경로가 같은 비율로 늙고 flop aging을 무시하면 hold 손실은 0입니다. 이 조건에서 Scenario B의 위반은 온도차(또는 duty 차)가 있어야 생기며, 저자 주장의 방향은 여기서 성립합니다(등급 C). 크기는 F2(b)의 가정에 걸려 있어 등급 D입니다. 보고된 손실은`
10. i4.html
   - 전: `<b>F3 (for hold the temperature difference is essential, but the size is small).</b> If two clock paths of equal length age by the same fraction, the hold loss is zero. The violations of scenario B therefore need a temperature (or duty) difference, and here the authors' argument holds. The size, however, is at most`
   - 후: `<b>F3 (hold needs a temperature or duty difference, but the size is small).</b> If two clock paths of equal length and build age by the same fraction and flip-flop aging is neglected, the hold loss is zero. Under these conditions the violations of scenario B need a temperature (or duty) difference, and here the direction of the authors' argument holds (grade C). Its size depends on the assumptions of F2(b) and is grade D. The reported loss is at most`
11. i4.html
   - 전: `가정이 약해집니다. 다만 온도차 몫이 3배라 해도 case 1에서 약 6 ps로, 여전히 소수입니다.`
   - 후: `가정이 약해집니다. F2(b)의 다른 가정이 맞다면 온도차 몫이 3배라 해도 case 1에서 약 6 ps입니다.`
12. i4.html
   - 전: `Even if the gradient part were three times larger, though, it would be about 6 ps in case 1 and still a minority.`
   - 후: `If the other assumptions of F2(b) hold, a gradient part three times larger would be about 6 ps in case 1.`
13. i4.html
   - 전: `ENGINEERING_INFERENCE; probably dominant in scenario A (F2)`
   - 후: `ENGINEERING_INFERENCE; can be shown to be the larger part in scenario A only if the two paths age by similar fractions (F2, grade D)`
14. i4.html
   - 전: `1에 가까우면 온도차가 slack을 결정하고, 3.1처럼 크면 평균 aging이 결정합니다.`
   - 후: `두 경로가 비슷한 비율로 늙는다면, 1에 가까울 때는 온도차가, 3.1처럼 클 때는 평균 aging이 slack을 주로 결정합니다.`
15. i4.html
   - 전: `near 1 the temperature difference sets the slack; at a value such as 3.1 the mean aging does.`
   - 후: `if both paths age by similar fractions, the temperature difference mainly sets the slack near 1 and the mean aging at a value such as 3.1.`
16. i4.html
   - 전: `(A) 이 보고서의 F2는 case 1 조건에서 hot/hot 손실이 약 39.5 ps라고 예측합니다. hot/hot 손실이 28 ps보다 뚜렷이 작으면 "두 경로의 고온 aging 비율이 같다"는 가정이 틀린 것이고, 0에 가까우면 F2 자체가 기각되고 저자의 setup 주장이 살아납니다.`
   - 후: `(A) F2(b)의 가정이 모두 맞다면 case 1 조건에서 hot/hot 손실은 약 39.5 ps입니다. 28 ps보다 뚜렷이 작으면 "두 경로의 고온 aging 비율이 같다"는 가정이 틀린 것이고, 약 21 ps(보고값의 절반)보다 작으면 온도차의 몫이 과반이며, 0에 가까우면 저자의 setup 주장이 그대로 성립합니다.`
17. i4.html
   - 전: `(A) F2 predicts a hot/hot loss of about 39.5 ps under the conditions of case 1. A hot/hot loss clearly below 28 ps would refute the assumption of equal hot aging fractions, and a loss near zero would reject F2 itself and restore the authors' setup claim.`
   - 후: `(A) If all assumptions of F2(b) hold, the hot/hot loss is about 39.5 ps under the conditions of case 1. A loss clearly below 28 ps would refute the assumption of equal hot aging fractions, one below about 21 ps (half of the reported value) would give the temperature difference the majority, and one near zero would leave the authors' setup claim standing in full.`
18. i4.html
   - 전: `"균일 signoff가 놓친다" setup D·hold C, VNAND D.`
   - 후: `"균일 signoff가 놓친다" setup D, hold는 방향 C·크기 D, VNAND D.`
19. i4.html
   - 전: `"uniform signoff misses it" D for setup and C for hold; VNAND D.`
   - 후: `"uniform signoff misses it" D for setup, and for hold C for direction and D for size; VNAND D.`
20. i4.html
   - 전: `겉보기 Arrhenius 지표(C1–C9).`
   - 후: `겉보기 Arrhenius 지표(C1–C10).`
21. i4.html
   - 전: `apparent Arrhenius index (C1–C9).`
   - 후: `apparent Arrhenius index (C1–C10).`
22. i4.html
   - 전: `경로마다 aging 비율 하나, t<sub>su</sub>·t<sub>h</sub> aging 무시, 두 scenario의 clock 경로가 같은 종류(F6에서 약화).`
   - 후: `경로마다 aging 비율 하나, launch와 capture의 비율이 같거나 비슷함(원문 근거 없음), t<sub>su</sub>·t<sub>h</sub>·clk→Q의 aging 무시, 900 ps가 모듈 온도에 있음(UNKNOWN), 두 scenario의 clock 경로가 같은 종류(F6에서 약화).`
23. i4.html
   - 전: `one aging fraction per path, no aging of t<sub>su</sub> and t<sub>h</sub>, clock paths of the same kind in both scenarios (weakened by F6).`
   - 후: `one aging fraction per path; equal or similar fractions for launch and capture (no support in the paper); no aging of t<sub>su</sub>, t<sub>h</sub> and clk-to-Q; the 900 ps at module temperature (UNKNOWN); clock paths of the same kind in both scenarios (weakened by F6).`
24. i4.html
   - 전: `경로 길이비 3.1에서는 균일 aging만으로도 setup 손실이 예상됨(F2).`
   - 후: `경로 길이비 3.1에서 두 경로의 aging 비율이 비슷하다면 균일 aging만으로도 setup 손실이 예상됨(F2, 조건부).`
25. i4.html
   - 전: `(i) With a path-length ratio of 3.1, uniform aging alone is expected to give a setup loss (F2).`
   - 후: `(i) With a path-length ratio of 3.1, uniform aging alone is expected to give a setup loss if the two paths age by similar fractions (F2, conditional).`
26. i4.html
   - 전: `맞춤 경로의 hold가 온도차에 민감하다: 등급 C(구조상 타당, 크기는 library 의존). setup 위반이 온도차 때문이다: 등급 D(대조군 없음, F2와 충돌). 이 보고서의 온도차 몫 3–5%: 등급 C–D의 추정.`
   - 후: `맞춤 경로의 hold가 온도차에 민감하다: 방향은 등급 C(구조상 타당), 크기는 D. setup 위반이 온도차 때문이다: 등급 D(대조군 없음). 이 보고서의 온도차 몫 3–5%: 등급 D의 조건부 추정(900 ps가 모듈 온도에 있고 flop aging을 무시할 수 있을 때).`
27. i4.html
   - 전: `grade C (structurally sound, size depends on the library). Setup violations are due to the temperature difference: grade D (no control, conflicts with F2). This report's 3–5% gradient share: an estimate of grade C–D.`
   - 후: `grade C for the direction (structurally sound), D for the size. Setup violations are due to the temperature difference: grade D (no control). This report's 3–5% gradient share: a conditional estimate of grade D (900 ps at module temperature, flip-flop aging negligible).`
28. i4.html
   - 전: `C1–C6과 C9는 이 보고서의 유도이고`
   - 후: `C1–C6, C9, C10은 이 보고서의 유도이고`
29. i4.html
   - 전: `C1–C6 and C9 are derivations of this report`
   - 후: `C1–C6, C9 and C10 are derivations of this report`
30. i4.html
   - 전: `<td>ENGINEERING_INFERENCE (same clock-path type assumed)</td>`
   - 후: `<td>ENGINEERING_INFERENCE (assumes the same clock-path type, the 900 ps at module temperature, no flip-flop aging)</td>`
31. i4.html
   - 전: `110/125 °C (reversed): 28.8 ps</td><td>ENGINEERING_INFERENCE (prediction)</td></tr>`
   - 후: `110/125 °C (reversed): 28.8 ps</td><td>ENGINEERING_INFERENCE (prediction; two-point fit, zero degrees of freedom)</td></tr> <tr><td>C10</td><td>sensitivity of C2 and C3 to their assumptions; H = hold loss, f<sub>A</sub>, f<sub>B</sub> = fraction of the clock paths of A and B at module temperature, Δt<sub>cq</sub>, Δt<sub>h</sub> = aging of launch clk-to-Q and capture hold time</td><td>C2 bound above 1/2 only for ρ &lt; 14/9 = 1.56; gradient part = (f<sub>A</sub>/f<sub>B</sub>)(H + Δt<sub>cq</sub> − Δt<sub>h</sub>)/2, equal to C3 for f<sub>A</sub> = f<sub>B</sub> and no flip-flop aging; it reaches half of the setup loss if a<sub>c</sub>(T<sub>hot</sub>) − a<sub>c</sub>(T<sub>cool</sub>) is 4.61% (case 1) or 3.61% (case 3), 10.4 and 15.5 times the C3 values</td><td>ENGINEERING_INFERENCE (sensitivity)</td></tr>`
32. report_head.html
   - 전: `(이 보고서의 추정은 3–5%)`
   - 후: `(이 보고서의 조건부 추정은 3–5%, 등급 D: 900 ps clock 지연이 모듈 온도에 있고 두 scenario의 clock 경로가 같은 종류이며 flop aging을 무시할 수 있다고 가정)`
33. report_head.html
   - 전: `(this report's estimate: 3–5%)`
   - 후: `(this report's conditional estimate is 3–5%, grade D: it assumes that the 900 ps clock delay is at module temperature, that the clock paths of the two scenarios are of the same kind and that flip-flop aging is negligible)`
34. report_head.html
   - 전: `"균일 온도 signoff가 놓친다"는 setup D, hold C;`
   - 후: `"균일 온도 signoff가 놓친다"는 setup D, hold는 방향 C·크기 D;`
35. report_head.html
   - 전: `"uniform-temperature signoff misses it" D for setup and C for hold;`
   - 후: `"uniform-temperature signoff misses it" D for setup, and for hold C for direction and D for size;`
36. report_head.html
   - 전: `항목 4에는 온도차가 0인 대조군이 없고, 이 보고서의 추정으로는 setup 손실의 대부분이 균일 aging에서도 나옵니다.`
   - 후: `항목 4에는 온도차가 0인 대조군이 없어 setup 손실 중 온도차의 몫은 UNKNOWN입니다. 두 경로가 같은 비율로 늙는다고 가정하면(원문이 뒷받침하지 않는 가정) 손실의 68% 이상이 온도차 없이도 남지만, capture 경로가 launch 경로의 2배 비율로 늙으면 이 하한은 36%로 내려갑니다.`
37. report_head.html
   - 전: `Item 4 has no control with zero temperature difference, and by this report's estimate most of the setup loss would also appear under uniform aging.`
   - 후: `Item 4 has no control with zero temperature difference, so the share of the setup loss due to that difference is UNKNOWN. If the two paths aged by the same fraction (an assumption the paper does not support), at least 68% of the loss would remain without a temperature difference; if the capture path aged by twice the fraction of the launch path, this bound drops to 36%.`
38. report_tail.html
   - 전: `항목 4에는 온도차 0의 대조군이 없고 두 경로의 길이가 약 3.1배 다릅니다.`
   - 후: `항목 4에는 온도차 0의 대조군이 없고 두 경로의 길이가 약 3.1배 다르며, 두 경로가 같은 비율로 늙는지도 UNKNOWN입니다. 같은 비율이라면 setup 손실의 68% 이상이 온도차 없이 남지만, capture 쪽 비율이 2배면 이 하한은 36%입니다.`
39. report_tail.html
   - 전: `and its two paths differ in length by about 3.1 times.`
   - 후: `its two paths differ in length by about 3.1 times, and whether they age by the same fraction is UNKNOWN. With equal fractions at least 68% of the setup loss would remain without a temperature difference; with twice the fraction in the capture path this bound is 36%.`
40. report_tail.html
   - 전: `setup은 균일 aging이 우세할 가능성(추정, C–D); 측정 없음`
   - 후: `setup에서 어느 쪽이 큰지는 UNKNOWN; 두 경로가 비슷한 비율로 늙는다고 가정할 때만 균일 aging이 우세함을 보일 수 있음(조건부, D); 측정 없음`
41. report_tail.html
   - 전: `For setup, uniform aging is probably dominant (estimate, C–D); no measurement`
   - 후: `For setup, which part is larger is UNKNOWN; uniform aging can be shown to dominate only if the two paths age by similar fractions (conditional, D); no measurement`
42. report_tail.html
   - 전: `이 보고서의 추정으로 setup 손실의 3–5%만 온도차의 몫`
   - 후: `setup 손실 중 온도차의 몫은 UNKNOWN. 이 보고서의 조건부 추정은 3–5%(D; 900 ps가 모듈 온도에 있고 clock 경로가 같은 종류이며 flop aging을 무시할 때)`
43. report_tail.html
   - 전: `by this report's estimate only 3–5% of the setup loss is due to it`
   - 후: `its share of the setup loss is UNKNOWN. This report's conditional estimate is 3–5% (D; 900 ps at module temperature, clock paths of the same kind, flip-flop aging negligible)`
44. report_tail.html
   - 전: `setup에서는 저자의 귀속과 긴장; hold에서는 양립`
   - 후: `setup에서는 저자의 귀속이 뒷받침되지도 반증되지도 않음; hold에서는 방향이 양립`
45. report_tail.html
   - 전: `In tension with the authors' attribution for setup; compatible for hold`
   - 후: `For setup the authors' attribution is neither supported nor refuted; for hold the direction is compatible`
46. report_tail.html
   - 전: `항목 4의 setup 손실은 대부분 온도차가 아니라 균일 aging에서 온다(C–D).`
   - 후: `항목 4의 두 경로가 비슷한 비율로 늙는다면, setup 손실의 대부분은 온도차 없이도 남는다(D).`
47. report_tail.html
   - 전: `Most of the setup loss of item 4 comes from uniform aging, not from the temperature difference (C–D).`
   - 후: `If the two paths of item 4 age by similar fractions, most of the setup loss remains without a temperature difference (D).`
48. report_tail.html
   - 전: `case 1 조건의 hot/hot에서 약 39.5 ps 손실`
   - 후: `case 1 조건의 hot/hot에서 28 ps 이상(두 비율이 같을 때); 항목 4 F2(b)의 가정까지 모두 맞으면 약 39.5 ps`
49. report_tail.html
   - 전: `Loss of about 39.5 ps for hot/hot under the conditions of case 1`
   - 후: `At least 28 ps for hot/hot under the conditions of case 1 (equal fractions); about 39.5 ps if all assumptions of F2(b) in item 4 also hold`
50. report_tail.html
   - 전: `hot/hot 손실이 0에 가까움`
   - 후: `hot/hot 손실이 약 21 ps(보고값의 절반)보다 작음`
51. report_tail.html
   - 전: `Hot/hot loss close to zero`
   - 후: `Hot/hot loss below about 21 ps (half of the reported value)`
52. report_tail.html
   - 전: `10/8.1 = 1.23, 10/12.8 = 0.78, 10/15.5 = 0.65</td>`
   - 후: `10/8.1 = 1.23, 10/12.8 = 0.78, 10/15.5 = 0.65; item 4 bound 1 − ρ·450/1400 = 0.68 (ρ = 1), 0.36 (ρ = 2), above 1/2 only for ρ &lt; 1.56</td>`

### m1
1. i2.html
   - 전: `단위 오기이거나 더 작은 셀을 가정한 값일 수 있으나 본문에는 설명이 없습니다(UNKNOWN).`
   - 후: `단위 오기이거나 더 작은 셀을 가정한 값일 수 있으나 본문에는 설명이 없습니다(UNKNOWN). 또 하나의 가능성은 3 pF가 총 정전용량이 아니라 두 상태의 차이(F10의 정전용량 창)라는 것입니다. 1.22 fF/μm<sup>2</sup> × 2500 μm<sup>2</sup> = 3.05 pF로 크기가 맞습니다. 그러나 원문은 "소자의 정전용량"이라고 쓰며, 총 정전용량이 들어갈 ½CV<sup>2</sup>에 같은 값을 넣습니다. 저자가 그렇게 뜻했는지는 UNKNOWN이고, 그 경우에도 읽기 에너지는 약 10 pJ로 바뀝니다.`
2. i2.html
   - 전: `but the text gives no explanation (UNKNOWN). The areas`
   - 후: `but the text gives no explanation (UNKNOWN). Another possibility is that 3 pF is not the total capacitance but the difference between the two states (the capacitive window of F10): 1.22 fF/μm<sup>2</sup> × 2500 μm<sup>2</sup> = 3.05 pF matches in size. The source, however, calls it the capacitance of the devices and puts the same value into ½CV<sup>2</sup>, where the total capacitance belongs. Whether the authors meant this is UNKNOWN, and even then the read energy would become about 10 pJ. The areas`
3. i2.html
   - 전: `<td>1.22 fF/μm<sup>2</sup> = 4.0%; 0.174 fF/μm<sup>2</sup> = 0.56%</td>`
   - 후: `<td>1.22 fF/μm<sup>2</sup> = 4.0%; 0.174 fF/μm<sup>2</sup> = 0.56%; × 2500 μm<sup>2</sup> = 3.05 pF (size of the quoted 3 pF; intended meaning UNKNOWN)</td>`
4. report_tail.html
   - 전: `(1) 정전용량이 본문 약 3 pF, 그림 77–80 pF입니다.`
   - 후: `(1) 정전용량이 본문 약 3 pF, 그림 77–80 pF입니다. 두 상태의 정전용량 차이(약 3.05 pF)를 적은 것일 가능성도 있으나 UNKNOWN입니다.`
5. report_tail.html
   - 전: `(1) The capacitance is about 3 pF in the text and 77–80 pF from the figure.`
   - 후: `(1) The capacitance is about 3 pF in the text and 77–80 pF from the figure; the text may mean the capacitance difference between the two states (about 3.05 pF), but this is UNKNOWN.`

### m2
1. i1.html
   - 전: `is not the point where network accuracy was measured (550 ns)`
   - 후: `is not the point at which network accuracy appears to have been measured (550 ns, from a figure note)`
2. i1.html
   - 전: `정확도 95.96%/76.57%는 그림 5의 주석에 "MVM integration time of 550ns"로 적혀 있습니다.`
   - 후: `정확도 95.96%/76.57%는 550 ns의 값으로 보입니다. 근거는 그림 5의 on-chip mapping 도식 아래에 있는 "* MVM integration time of 550ns"라는 주석인데, 그림 안에 이 별표가 달린 대상이 없어 mapping과 정확도 시험에 적용된다는 것은 이 보고서의 해석입니다.`
3. i1.html
   - 전: `The 95.96%/76.57% accuracy carries the note "MVM integration time of 550ns" in Fig. 5.`
   - 후: `The 95.96%/76.57% accuracy appears to belong to 550 ns. The basis is the note "* MVM integration time of 550ns" below the on-chip mapping diagram in Fig. 5; nothing in the figure carries the matching asterisk, so applying it to the mapping and the accuracy test is this report's reading.`
4. i1.html
   - 전: `정확도(550 ns)와 효율(360 ns)의 동작점이 다름(F1)`
   - 후: `정확도(그림 주석으로 보아 550 ns)와 효율(360 ns)의 동작점이 다른 것으로 보임(F1)`
5. i1.html
   - 전: `different operating points for accuracy (550 ns) and efficiency (360 ns) (F1)`
   - 후: `apparently different operating points for accuracy (550 ns, from a figure note) and efficiency (360 ns) (F1)`
6. report_head.html
   - 전: `정확도 95.96%/76.57%는 550 ns에서의 값(본문, 그림)`
   - 후: `정확도 95.96%/76.57%는 550 ns의 값으로 보임(그림 주석에 근거하며 주석이 걸린 대상은 표시되지 않음)(본문, 그림)`
7. report_head.html
   - 전: `The 95.96%/76.57% accuracy belongs to 550 ns (text, figures)`
   - 후: `The 95.96%/76.57% accuracy appears to belong to 550 ns (from a figure note whose asterisk has no anchor) (text, figures)`
8. report_head.html
   - 전: `4.2 TOPS/W(360 ns)와 정확도(550 ns)는 다른 동작점의 값입니다.`
   - 후: `4.2 TOPS/W(360 ns)와 정확도(그림 주석으로 보아 550 ns)는 다른 동작점의 값으로 보입니다.`
9. report_head.html
   - 전: `and 4.2 TOPS/W (360 ns) and the accuracy (550 ns) belong to different operating points.`
   - 후: `and 4.2 TOPS/W (360 ns) and the accuracy (550 ns, from a figure note) appear to belong to different operating points.`
10. report_tail.html
   - 전: `4.2 TOPS/W(360 ns)와 정확도(550 ns); 항목 3의`
   - 후: `4.2 TOPS/W(360 ns)와 정확도(그림 주석으로 보아 550 ns); 항목 3의`
11. report_tail.html
   - 전: `4.2 TOPS/W (360 ns) and accuracy (550 ns) in item 1;`
   - 후: `4.2 TOPS/W (360 ns) and accuracy (550 ns, from a figure note) in item 1;`
12. report_tail.html
   - 전: `항목 1: 360 ns 대 550 ns.`
   - 후: `항목 1: 360 ns 대 550 ns(그림 주석).`
13. report_tail.html
   - 전: `Item 1: 360 ns against 550 ns.`
   - 후: `Item 1: 360 ns against 550 ns (figure note).`

### m3
1. i1.html
   - 전: `(b) 360 ns 점의 σ는 그림에서 약 3.95%, 표에서 4.1%입니다.`
   - 후: `(b) 360 ns 점의 σ는 그림에서 약 3.95%, 표에서 4.1%입니다. 이 불일치는 (a), (c)보다 약합니다. 표의 값은 그림 점이 아니라 x8w3 기준선(4.06%)을 옮긴 것일 수 있습니다(UNKNOWN).`
2. i1.html
   - 전: `(b) At 360 ns σ reads about 3.95% in the figure and 4.1% in the table.`
   - 후: `(b) At 360 ns σ reads about 3.95% in the figure and 4.1% in the table. This mismatch is weaker than (a) and (c): the table may quote the x8w3 reference line (4.06%) rather than the plotted point (UNKNOWN).`
3. report_tail.html
   - 전: `(2) 360 ns의 σ가 그림에서 약 3.95%, 표에서 4.1%입니다.`
   - 후: `(2) 360 ns의 σ가 그림에서 약 3.95%, 표에서 4.1%입니다. 표가 기준선 4.06%를 옮겼을 수 있어 (1), (3)보다 약한 관찰입니다.`
4. report_tail.html
   - 전: `(2) At 360 ns σ is about 3.95% in the figure and 4.1% in the table.`
   - 후: `(2) At 360 ns σ is about 3.95% in the figure and 4.1% in the table; the table may quote the 4.06% reference line, so this is weaker than (1) and (3).`

### m4
1. i3.html
   - 전: `이해관계(원문 고지): 저자 3명(Jariwala, Olsson, Stach)이 AlScN 강유전체 메모리를 상용화하는 회사의 공동창업자입니다.`
   - 후: `이해관계(SOURCE_REPORTED): 저자 3명(Jariwala, Olsson, Stach)이 AlScN 강유전체 메모리를 상용화하는 Agni Semiconductor의 공동창업자이며, 원문은 이것이 논문의 주제와 직접 관련된다("directly relevant to the subject matter of the paper")고 밝힙니다.`
2. i3.html
   - 전: `Declared interest: three authors (Jariwala, Olsson, Stach) co-founded a company commercializing AlScN ferroelectric memory.`
   - 후: `Declared interest (SOURCE_REPORTED): three authors (Jariwala, Olsson, Stach) co-founded Agni Semiconductor, which is commercializing AlScN ferroelectric memory, and the source states that this is "directly relevant to the subject matter of the paper".`
3. report_tail.html
   - 전: `저자 3명이 관련 회사의 공동 창업자라고 신고)`
   - 후: `저자 3명이 AlScN 강유전체 메모리를 상용화하는 Agni Semiconductor의 공동 창업자라고 신고)`
4. report_tail.html
   - 전: `three authors declare that they co-founded a related company)`
   - 후: `three authors declare that they co-founded Agni Semiconductor, which is commercializing AlScN ferroelectric memory)`

### m5
1. i3.html
   - 전: `283개 cell에서는 60.8입니다. 설명이 없습니다.`
   - 후: `283개 cell에서는 60.8입니다. 설명이 없습니다. 표 1의 각주는 232를 DC 값으로 적을 뿐 읽기 전압과 cell 집합을 밝히지 않으므로, 283개 cell과 다른 집합이나 다른 전압의 평균일 수 있습니다(UNKNOWN).`
2. i3.html
   - 전: `but 60.8 for the 283 cells, without explanation.`
   - 후: `but 60.8 for the 283 cells, without explanation. The footnote of Table 1 lists 232 among DC values but states neither the read voltage nor the set of cells, so it may be the mean of a different set or at a different voltage than the 283 cells (UNKNOWN).`
3. report_tail.html
   - 전: `(3) 같은 배열의 평균 RR이 232와 60.8의 두 값으로 나옵니다.`
   - 후: `(3) 같은 배열의 평균 RR이 232와 60.8의 두 값으로 나옵니다. 232의 읽기 전압과 cell 집합이 적혀 있지 않아 다른 집합의 평균일 수 있습니다.`
4. report_tail.html
   - 전: `(3) The mean RR of the same array appears as both 232 and 60.8.`
   - 후: `(3) The mean RR of the same array appears as both 232 and 60.8; the read voltage and the set of cells for 232 are not stated, so it may be the mean of a different set.`

### m8
1. report_tail.html
   - 전: `또 한 tier를 읽을 때 나머지 47개 tier는 pass bias를 받으므로 cell당 노출은 가동 시간의 47/48(98%)입니다. 이 조건에서 disturb가 있는지는 원문에 자료가 없습니다(UNKNOWN).`
   - 후: `또 48개 tier를 고르게 쉬지 않고 쓰고 선택되지 않은 tier가 pass bias에 놓인다면(둘 다 원문에 없어 UNKNOWN), 각 cell은 가동 시간의 47/48(98%) 동안 비선택 상태입니다. 원문은 선택한 tier 하나에 bias를 건다고만 적습니다. 이 조건에서 disturb가 있는지도 자료가 없습니다(UNKNOWN).`
2. report_tail.html
   - 전: `While one tier is read, the other 47 receive pass bias, so the exposure per cell is 47/48 (98%) of the operating time. Whether disturb occurs under this condition has no data in the source (UNKNOWN).`
   - 후: `If the 48 tiers are used evenly and without pause and unselected tiers sit at pass bias (both UNKNOWN in the source), each cell is unselected for 47/48 (98%) of the operating time. The source says only that one selected tier is biased. Whether disturb occurs under such a condition has no data either (UNKNOWN).`

### m9
1. report_head.html
   - 전: `종합에서는 네 가지를 정리했습니다: 본문 수치와 그림·표의 불일치를 유형별로 나눈 것, 비교군의 스트레스가 맞춰지지 않은 세 사례(항목 2, 4, 5), 동작 전압이 교란이나 파괴의 시작점과 얼마나 떨어져 있는가라는 공통 질문(항목 1, 3, 5), 평판 강유전체의 탈분극 식을 동축으로 옮기면 하나의 값으로 말할 수 없다는 유도입니다.`
   - 후: `종합에서는 여섯 가지를 정리했습니다: 유일한 3D NAND 항목이 말해 주는 범위(항목 1), 본문 수치와 그림·표의 불일치를 유형별로 나눈 것(항목 1, 2, 3, 5), 비교군의 스트레스가 맞춰지지 않은 세 사례(항목 2, 4, 5), 동작 전압이 상태 전환이나 파괴의 시작점과 얼마나 떨어져 있는가(항목 3, 5; 항목 1은 시작점을 적지 않아 비를 만들 수 없음), retention의 외삽 구간과 표본 수, 평판 강유전체의 탈분극 식을 동축으로 옮기면 하나의 값으로 말할 수 없다는 유도(항목 2, 3)입니다.`
2. report_head.html
   - 전: `The synthesis records four points: mismatches between text and figures or tables, sorted by type; three cases in which the stress of the compared arms was not matched (items 2, 4 and 5); a shared question of how far the operating voltage lies from the onset of disturb or breakdown (items 1, 3 and 5); and a derivation showing that the planar depolarization relation of a ferroelectric stack cannot be stated as a single value once it is made coaxial.`
   - 후: `The synthesis records six points: what the only 3D NAND item can and cannot tell (item 1); mismatches between text and figures or tables, sorted by type (items 1, 2, 3 and 5); three cases in which the stress of the compared arms was not matched (items 2, 4 and 5); how far the operating voltage lies from the onset of state switching or breakdown (items 3 and 5; item 1 states no onset, so no ratio can be formed); the extrapolated range of retention and the sample sizes; and a derivation showing that the planar depolarization relation of a ferroelectric stack cannot be stated as a single value once it is made coaxial (items 2 and 3).`

### m10
1. report_tail.html
   - 전: `중간막 전계는 평판의 1.35배, 강유전체의 탈분극 전계는 안쪽 면에서 0.28배, 바깥 면에서 1.97배입니다. 중간막을 바깥쪽에 두면 중간막 전계는 0.79배로 줄고,`
   - 후: `중간막 전계는 중간막의 안쪽 면(channel 쪽)에서 평판의 1.35배, 바깥 면(강유전체 쪽)에서 1.24배이고, 강유전체의 탈분극 전계는 안쪽 면에서 0.28배, 바깥 면에서 1.97배입니다. 중간막을 바깥쪽에 두면 중간막 전계는 안쪽 면(강유전체 쪽)에서 0.79배, 바깥 면(gate 쪽)에서 0.76배로 줄고,`
2. report_tail.html
   - 전: `the interlayer field is 1.35 times planar, and the depolarization field in the ferroelectric is 0.28 times planar at its inner face and 1.97 times at its outer face. With the interlayer on the outside, its field falls to 0.79 times planar and the sign`
   - 후: `the interlayer field is 1.35 times planar at the inner face of the interlayer (channel side) and 1.24 times at its outer face (ferroelectric side), and the depolarization field in the ferroelectric is 0.28 times planar at its inner face and 1.97 times at its outer face. With the interlayer on the outside, its field falls to 0.79 times planar at its inner face (ferroelectric side) and 0.76 times at its outer face (gate side), and the sign`
3. report_tail.html
   - 전: `r<sub>0</sub>가 커지면 평판 식으로 돌아갑니다(보충 표 6의 [3]).</p>`
   - 후: `P의 방향을 바깥쪽으로 둔 것도 가정이며, 안쪽이면 모든 전계의 부호가 반대가 되고 배율은 그대로입니다. r<sub>0</sub>/(적층 두께) = 1은 항목 2의 두께에서 r<sub>0</sub> = 11 nm에 해당하는 무차원 예시이고 제품값이 아닙니다. r<sub>0</sub>가 커지면 평판 식으로 돌아갑니다(보충 표 6의 [3]). 위 수치에 쓴 입력은 아래 표와 같습니다.</p>`
4. report_tail.html
   - 전: `The planar relation is recovered as r<sub>0</sub> grows ([3] in Supplementary Table 6).</p>`
   - 후: `The outward direction of P is itself an assumption; for inward P every field changes sign and the ratios stay the same. r<sub>0</sub>/(stack thickness) = 1 corresponds to r<sub>0</sub> = 11 nm for the thicknesses of item 2; it is a dimensionless example, not a product value. The planar relation is recovered as r<sub>0</sub> grows ([3] in Supplementary Table 6). The inputs behind the numbers above are listed in the table below.</p> <table class="compare"><tr><th>Input</th><th>P [μC/cm<sup>2</sup>]</th><th>ε<sub>I</sub> / ε<sub>F</sub> (assumed)</th><th>t<sub>I</sub> / t<sub>F</sub> [nm]</th><th>Planar E<sub>I</sub> at V = 0 [MV/cm]</th></tr> <tr><td>Item 2</td><td>16.3 (figure reading)</td><td>9 / 30</td><td>1 / 10</td><td>15.3</td></tr> <tr><td>Item 3</td><td>100 (half of 2P<sub>r</sub> = 200, the lower end of the expected range)</td><td>20 / 20</td><td>4 / 10</td><td>40.3</td></tr></table>`
5. report_tail.html
   - 전: `interlayer inside: E<sub>I</sub>(r<sub>0</sub>) 1.10, 1.19, 1.35, 1.63;`
   - 후: `interlayer inside: E<sub>I</sub> at its inner face (r<sub>0</sub>) 1.10, 1.19, 1.35, 1.63 (outer face at ratio 1: 1.24);`
6. report_tail.html
   - 전: `E<sub>I</sub> at its inner face 0.93, 0.87, 0.79, 0.69;`
   - 후: `E<sub>I</sub> at its inner face 0.93, 0.87, 0.79, 0.69 (outer face at ratio 1: 0.76);`

### m11
1. report_tail.html
   - 전: `approximate; read once by the item writers and not repeated here (the script re-run does not repeat the figure reading)</span>`
   - 후: `approximate; read by the item writers; the first independent review re-read a part of them, the rest is listed below the table (the script re-run does not repeat the figure reading)</span>`

### 상태
1. report_head.html
   - 전: `해당하지 않습니다. 검수 상태: 독립 검수 전.</p>`
   - 후: `해당하지 않습니다. 검수 상태: 독립 검수 1차 FAIL(2026-12-25), 지적 반영 후 재확인 대기.</p>`
2. report_head.html
   - 전: `Review status: before independent review.</p>`
   - 후: `Review status: first independent review FAIL (2026-12-25); corrections made, awaiting re-check.</p>`
3. report_head.html
   - 전: `review status: 독립 검수 전 / before independent review</div>`
   - 후: `review status: 독립 검수 1차 FAIL(2026-12-25), 지적 반영 후 재확인 대기 / first independent review FAIL (2026-12-25); corrections made, awaiting re-check</div>`
4. report_head.html
   - 전: `독립 검수 전입니다. 머리말, 다섯 항목, 종합의 물리 내용, 그림 판독, 라벨은 아직 독립 검수를 받지 않았습니다. 검산 스크립트가`
   - 후: `독립 검수 1차 FAIL(2026-12-25), 지적 반영 후 재확인 대기입니다. 1차 검수는 발행을 막는 오류는 없지만 중요 지적 2건(항목 4의 setup 손실 추정, 항목 5 대조군의 파괴전압 서술이 제목과 요약에서 조건 없이 쓰인 것)과 경미한 지적 12건을 냈습니다. 이를 반영한 이 판은 아직 다시 검수받지 않았습니다. 1차 검수가 직접 확인하지 못한 그림 판독은 QC 절에 적었습니다. 검산 스크립트가`
5. report_head.html
   - 전: `This is before independent review. The physics, the figure readings and the labels in the front matter, the five items and the synthesis have not yet been independently reviewed. That`
   - 후: `First independent review FAIL (2026-12-25); corrections made, awaiting re-check. The first review found no error that blocks publication outright, but two major points (the setup-loss estimate of item 4 and the breakdown statement on the reference of item 5 were given in titles and summaries without their conditions) and twelve minor ones. This version, with corrections, has not been reviewed again. Figure readings that the first review could not check directly are listed in the QC section. That`
6. report_tail.html
   - 전: `검수 상태: 독립 검수 전(2026-12-25). 초록색`
   - 후: `검수 상태: 독립 검수 1차 FAIL(2026-12-25), 지적 반영 후 재확인 대기. 초록색`
7. report_tail.html
   - 전: `Review status: before independent review (2026-12-25). A green`
   - 후: `Review status: first independent review FAIL (2026-12-25); corrections made, awaiting re-check. A green`
8. report_tail.html
   - 전: `calculated lines identical to the saved outputs; synthesis script run, see Supplementary Table 6</span>`
   - 후: `calculated lines identical to the saved outputs; after the first review the scripts of items 2 and 4 and of the synthesis were extended and all were re-run without error, see Supplementary Table 6</span>`
9. report_tail.html
   - 전: `<span class="pending">not yet done / 독립 검수 전</span></div></div>`
   - 후: `<span class="pending">독립 검수 1차 FAIL(2026-12-25), 지적 반영 후 재확인 대기 / first independent review FAIL (2026-12-25); corrections made, awaiting re-check</span></div></div> <p lang="ko"><b>1차 독립 검수가 직접 확인하지 못했다고 적은 항목(작성자 값 유지, 독립 확인 아님).</b> 항목 1: 그림 4의 48개 점 통계(평균 2.47과 기울기). 항목 2: 그림 4c의 활성화 에너지, 그림 5b의 정규화 값, F10의 σ 구간. 항목 3: 그림 2g의 적분, 그림 SI-1의 기울기와 4.5 V, 그림 SI-3의 측정 범위 밖 cell 9/64. 항목 4: 그림 1–2의 구조. 항목 5: 그림 8e의 오차 막대, 그림 10a의 범례 색, 그림 9b의 D<sub>it</sub>, TEM 두께, 그림 11b의 4/2/4와 1/8/1. 한·영 대응도 표본으로만 점검되었습니다. 이 가운데 항목 4의 그림 1–2, 항목 5의 그림 10a, 항목 3의 4.5 V 문장은 수정하면서 작성자가 원문에서 다시 확인했습니다.</p> <p lang="en"><b>Points the first independent review states it could not check directly (writers' values kept; not independently confirmed).</b> Item 1: statistics of the 48 points of Fig. 4 (mean 2.47 and slope). Item 2: activation energy from Fig. 4c, normalised values of Fig. 5b, the σ interval of F10. Item 3: integration of Fig. 2g, slope and 4.5 V of Fig. SI-1, the 9/64 cells outside the measurement range in Fig. SI-3. Item 4: structure of Figs. 1–2. Item 5: error bars of Fig. 8e, legend colours of Fig. 10a, D<sub>it</sub> of Fig. 9b, TEM thickness, 4/2/4 and 1/8/1 in Fig. 11b. Korean–English agreement was also checked only by sample. Of these, Figs. 1–2 of item 4, Fig. 10a of item 5 and the 4.5 V statement of item 3 were checked again in the source by the writer during correction.</p>`
10. report_tail.html
   - 전: `독립 검수 전 / before independent review</div></footer>`
   - 후: `독립 검수 1차 FAIL(2026-12-25), 지적 반영 후 재확인 대기 / first independent review FAIL (2026-12-25); corrections made, awaiting re-check</div></footer>`

## Editor steps after recheck.md (2026-12-25)
- recheck r1 and r2 applied in report_tail.html (aging ratio bound 1.56 in H5; direction statement in synthesis item 3 aligned with item 4). r3 (current criterion in item 5 breakdown definition) not applied.
- Lint: "등급: I-V" in item 3 reworded to "근거 등급은 I-V" (grade regex false positive).
- Status wording updated to the recheck result; repository dedup sentence updated (editor searched origin/main reports and audit for the five identifiers on 2026-12-25: no match); PDF sentence states what was checked (167 pages, text layer, broken characters; layout viewed in part).
- Crossref/arXiv dates re-queried 2026-12-25 before the PR (see PR body).
