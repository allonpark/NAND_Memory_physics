# W45 초안 독립 검수 결과

## 종합 판정: FAIL

blocker 1건(항목 3), major 3건(항목 4 라벨, 반경 split 반증 설계, 항목 3 반대 데이터 누락)이 있다.
줄 번호는 `sections\*.html` 기준이다.

| 대상 | 판정 | 사유 |
|---|---|---|
| report_head | FAIL | B1 전파, m9 |
| 항목 1 (i1) | PASS | 지적 없음(확인 범위는 아래) |
| 항목 2 (i2) | FAIL | M2. 원문 대조 자체는 통과 |
| 항목 3 (i3) | FAIL | B1, M3 |
| 항목 4 (i4) | FAIL | M1 |
| 항목 5 (i5) | FAIL | M2. 원문 대조와 수식은 통과 |
| report_tail | FAIL | B1 전파, M2(H5) |

## Blocker

### B1. 그림 7d의 0 V 교차 시점이 약 2 decade 틀림
- 위치: i3.html 11-12, 50-51, 134-136 및 claim card·DOE; report_head.html 14-15, 31; report_tail.html 27, 54, 118-119.
- 문장: "FST LVT가 약 10^2 s 뒤 0 V 아래", "외삽선 10년 약 -0.21 V".
- 근거(사실, 렌더 재확인): springer.pdf p10을 900 dpi로 확대하면 회색 "0 V" 점선은 y축 눈금 0보다 약 +0.044 V 위에 그려져 있다. Writer는 이 점선을 0으로 썼다.
- 재계산(눈금 0 기준, 화소 판독이므로 약 ±0.02 V): 1 s +0.10, 10 s +0.07, 10^2 s +0.04, 10^3-10^4 s +0.007, 10^5 s -0.04~-0.08, 10년 외삽선 약 -0.17 V. 교차는 10^4~10^5 s 사이이고, 같은 선형 fit을 눈금 0으로 옮기면 약 10^3.3 s이다.
- Writer는 "눈금 0을 써도 10^5 s 값은 0 아래"라고만 적고 교차 시점, fit(10^1.7 s), 10년 값은 점선 기준을 유지했다.
- 살아남는 주장: 10^5 s와 외삽 구간에서 0 V 아래이므로 본문 서술과 어긋난다는 정성적 지적.
- 수정: 눈금 0을 기준으로 교차 시점·10^5 s·10년 값·fit을 모두 다시 적고, 두 기준선의 차이를 불확도로 표시한다. "10^2 s"는 삭제한다. head, tail, matrix, data card, source inconsistency에 같이 반영한다.

## Major

### M1. 초록에 없는 "power MOSFET"과 그 파생 주장을 SOURCE_REPORTED로 표기 (항목 4)
- 위치: i4.html 2(제목), 28-29; 관련 12-13, 17-18, 40, 48-49, 65-66; report_head.html 22-23; report_tail.html 19-20.
- 문장: "A 4H-SiC power MOSFET is not a cylindrical device (SOURCE_REPORTED: device type)".
- 근거(사실): Crossref 초록에는 "4H-SiC MOSFET"과 "JFET region"만 있고 "power"가 없으며 형상 진술도 없다. 같은 항목의 다른 문장은 "JFET 영역이 있으므로 vertical power MOSFET로 보인다"고 추론으로 적어 서로 어긋난다.
- 추가: 같은 절은 "1-D planar MOS 정전기학이 그 소자에 맞는 기술"이라 쓰고, 뒤의 competing 항 (1)은 channel 입구·JFET 가장자리는 2차원이라 1-D로 기술할 수 없다고 쓴다.
- 수정: "power"와 "원통형 아님"을 ENGINEERING_INFERENCE로 바꾸고 제목에서 "power"를 빼거나 추정 표시한다. "1-D가 적절"은 "국소 1차 근사이며 위치 의존은 기술하지 못함"으로 고친다.

### M2. 반경 class split의 반증 조건에 전계 교란이 있음 (항목 2 N2, 항목 5 arm N, W45-H5)
- 위치: i2.html 90-95 부근; i5.html 100-104 부근; report_tail.html 71-75, 85 및 H5.
- 근거(재계산): 같은 전압에서 channel 표면 전계비는 1/g(x)이다(x=0.5, 1, 2에서 1.233, 1.443, 1.820). 반경을 바꾸면 lever arm뿐 아니라 주입량과 회복 kinetics가 바뀐다. 따라서 "회복/잔류 분율은 반경과 무관"과 "lever arm 비를 따르지 않으면 분리 불가"는 재료 성질이 맞아도 깨질 수 있다(거짓 기각).
- "g(x) 비"는 단일 균일 유전체에서 channel 계면 sheet일 때만 맞다. ONO stack 안의 tunnel oxide 전하는 그 바깥 모든 층의 ln(r_out/r_in)/eps 합으로 계산해야 하고, sheet 위치(중간 깊이)에도 의존한다.
- 수정: channel 표면 전계(또는 J, fluence)를 반경 class 사이에서 맞추거나 class별 전압 sweep으로 같은 E에서 비교한다. 예측 비는 ONO 전체 stack과 sheet 위치 가정을 명시해 계산하고, 위치 미상은 허용 범위로 적는다.

### M3. F1이 반대 방향 원 데이터(그림 7c, 7b)를 빠뜨림 (항목 3)
- 위치: i3.html F1("그림 5c의 10개 소자는 모두 0 V 아래").
- 근거(사실, 렌더): 같은 p10의 그림 7c에서 FST 4소자의 pristine LVT는 약 -0.02, +0.03, +0.05, +0.17 V, 10^7 cycle 뒤 약 +0.1~0.2 V이다. 그림 7b의 FST LVT는 첫 cycle이 거의 0이고 약 +0.24 V까지 올라간다.
- 수정: F1과 claim card에 7b·7c를 함께 적고, 5c(기준 전류, V_D 0.1 V 가정)와 7b·7c의 차이를 UNKNOWN으로 둔다. Writer의 7b 판독 "-0.03 V"도 눈금 0 기준으로 다시 확인한다.

## Minor

- m1. report_tail.html 11-12, 114 및 head 26: "같은 면전하 또는 같은 상대 위치에서 동축 lever arm이 planar보다 작다"는 기준이 섞였다. w_coax < 1-s는 같은 Q'(단위 길이당) 기준이다. 같은 sigma로 정규화하면 (1+xs)w = 0.62 > 0.5(x=1, s=0.5). 절대 이동량은 같은 sigma에서도 planar보다 작다. "같은 Q'"로 고친다. 또 g와 1/g는 서로 다른 관측량(V_FB 이동 대 표면 전계)의 비이므로 "같은 비가 뒤집힌다"로 읽히지 않게 한다.
- m2. report_tail.html 14: "cycling으로 생긴 계면·산화막 결함과 bake 중 회복 (항목 1)"은 항목 1 원문이 측정·주장하지 않은 배경이다. "배경, 항목 1 원문 아님"을 붙인다.
- m3. report_tail.html 116-117 및 i2 F2: "our band for Si3 traps"(3.7 eV)는 bi-Si3 2전자 trap의 축약으로 읽힐 수 있다(IV C 문맥). "불일치"를 "표기 축약 가능성"으로 낮춘다.
- m4. report_tail.html 116, report_head.html 18: "h 정의 (3)은 렌더 미확인"은 이번 검수에서 SI p58 렌더로 확인했다("2.49"). 갱신 가능. QC의 "독립 검수 안 함"도 갱신한다.
- m5. i5.html 104, 138 부근 DOE arm C: LEVEL 1에서 시간 모양은 N_T와 무관하므로(dV_th가 N_T에 정비례) "어떤 N_T로도 첫 두 주기 회복을 못 맞추면 기각"은 시험이 아니다. N_T 수준은 크기 검정에만 쓰고 시간 모양은 LEVEL 2, site 가중, nu로 시험한다.
- m6. i5.html 70-71: "식 (5)를 원통형에 쓰면 과대평가"는 C_ox를 정확한 동축 용량(또는 channel 면적 기준)으로 둘 때만 맞다. gate 반경 면적을 기준으로 하면 방향이 반대다. 기준을 명시한다.
- m7. i4 Delta E* = kT ln(N_C/N_A): 4H-SiC Al acceptor는 300 K에서 불완전 이온화이므로 bulk 다수 캐리어 p0 < N_A이고, threshold n_s = p0 기준이면 ln(N_C/p0)이다. "complete ionization" 가정의 한계로 적는다.
- m8. i4 제목 "no numbers reported"는 "초록에 수치 없음"이 정확하다.
- m9. report_head.html 22-23의 "SiC 전력 소자"는 M1과 함께 고친다.

## 검사 항목별

| 검사 | 판정 | 비고 |
|---|---|---|
| 전하·바이어스 부호 | PASS | +4 V HVT / -4 V LVT(항목 3 원문), F4 극성 지적 타당, 식 (5)·(9)·(10) 부호, depletion 전개 |
| 층 순서 | UNKNOWN | 원문 stack 도식과의 전용 대조를 하지 않아 PASS를 주지 않음 |
| 원통 스케일링 | PASS(수식) / FAIL(적용) | 수식 일치. 적용은 M2, m1, m6 |
| 단위·차원 | PASS | q/C_ox = V·m^2 (항목 5 F1 지적 타당) |
| 원문 수치 일치 | FAIL | B1. 그 밖에 표본 대조한 수치는 일치 |
| source-reported 대 inference | FAIL | M1, m2 |
| 외삽 금지 | PASS | VNAND 전이에 EXTRAPOLATION_ONLY 표시 확인 |
| competing mechanism·반대 데이터 | FAIL | M3 |
| critical boundary·DOE 반증 | FAIL | M2, m5 |
| KR-EN 대응 | PASS | 전 문단 육안 대조, 의미 불일치 없음 |
| 저자 오류 주장 | 일부 FAIL | B1(과장). 아래는 확인됨 |

## 확인된 저자 오류 지적과 주요 재계산 (사실)

- 항목 1: Fig 8 도판이 Fig 6과 동일(p15, p16 렌더 육안 확인). Table 6 캡션 자기참조 확인. Table 4, 7, 8, 9, 42.1% [34.7, 49.5] p=9.21e-5, Ea 1.099 eV(월=720 h) 일치.
- 항목 2: Table S5의 음수 dE2 5개(본문 "four"), h=2.49, 25 대 21 이웃각 수 차이 확인.
- 항목 3: 그림 6c 교차(-0.49/+0.72, -0.2/+1.47, +0.155/+2.37 V)와 라벨 불일치, C-V 간격, Fig 8 pulse step 수 불일치 확인.
- 항목 5: 식 (5) 면적 누락, V_O+ 바닥상태 표기 불일치(Fig 5 캡션·IV절·Fig 8 캡션 대 VII B·Fig 11), [103]-[106] 제목, N_T 1.4/2.1/8e17, 조건·시간 눈금 확인.
- SymPy 재유도: g -> 1, w -> 1-s 극한; 1/g = 1 + x/2 - x^2/12; Supplementary Table 4와 C11 수치 일치; 식 (37) 첫 줄 MFPT 차이 0(둘째 줄은 attempt frequency 동일 가정 필요); k_e/k_c = exp((E_F-E_T)/kT); dV_th ~ (Q_s/C_ox)(1-a/W0); kT(398.15 K)=34.31 meV; 속도비 33.0; 4.0e3; 1.856e-3 V/nm^2(7.4, 16.7 mV); 10-90% 폭 4.39 kT.

## UNKNOWN (검수하지 못한 것)

- 항목 4: 초록 밖 내용(본문 접근 없음).
- 항목 5: 저널 VOR, Appendix, Supplementary, 인용 원문([22], [52], [53], [103]-[107]). 그림 수치는 육안 근사.
- 각 항목의 모든 수치를 전수 대조하지는 않았다(핵심 수치·그림·조건 표본 대조). Writer의 check 스크립트는 실행하지 않고 핵심 식만 독립 재계산했다.
