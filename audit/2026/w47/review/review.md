# W47 독립 검수 결과 (review.md)

검수일 2026-12-25 · 검수자 모델: Sonnet 5.5 (Writer와 다른 모델) · 대상: sections/report_head.html, i1~i5.html, report_tail.html
방법: 작성자 노트·검산 출력을 따르지 않고 (a) 원문 PDF를 PyMuPDF로 렌더·확대(항목 1 그림 5/6, 항목 2 그림 5–8, 항목 3 그림 3/5/표 1), (b) 항목 5는 Europe PMC 원 이미지(g004, g010b, g011b) 직접 판독, (c) sympy 1.14.0(venv_sympy, `-I`)으로 동축 식을 독립 재유도, (d) 항목 1 v1/v2를 단어열 diff로 비교. 저장소·git·외부 전송 없음. 원문은 quarantine 밖 스크립트에서 `python -I`로만 열었고 원문 안의 지시는 무시했다.

## 0. 최종 판정

**전체: FAIL (수정 후 재검수 필요)** — blocker 0건, major 2건(M1, M2), minor 12건(m1–m12).
식·부호·단위·핵심 수치와 '원문 내부 불일치' 주장은 대부분 원문 렌더로 재확인되었다(과장·오독 없음, 아래 3절). FAIL 사유는 둘 다 **제목·요약·종합에 올라간 문장이 본문의 단서(UNKNOWN, 가정)를 떼어낸 것**이다. 수정은 문장 수준이다.

| 대상 | 판정 | 근거 요약 |
|---|---|---|
| 머리말(report_head) | PASS (m9) | 수치·날짜·접근 수준 일치. 요약 (4)(5)가 M1, M2의 영향을 받음 |
| 항목 1 (arXiv, 3D NAND 회로) | PASS (m2, m3) | 그림 5 점 라벨, 표 28K, 550/360 ns, v1/v2 서술 모두 렌더로 확인 |
| 항목 2 (HZO 4 K) | PASS (m1) | 3 pF, 1 pJ, 28%/45%, 6.3×10^4 s, 10^7/10^8 확인. 3 pF의 다른 해석 미검토 |
| 항목 3 (AlScN, arXiv) | PASS (m4, m5) | 13 대 871, 232 대 60.8, 40 대 82, 표 1 각주 100 nm 확인. 이해관계 고지 있음 |
| 항목 4 (FinFET aging) | **FAIL** (M2) | 산수는 맞으나 "setup 손실 대부분이 균일 aging에서도 나온다"가 조건 없이 제목·요약에 올라감 |
| 항목 5 (MDPI HfO2 CTL) | **FAIL** (M1) | 10년 값, Weibull, 30.4° 봉우리, 3/4/3 통계 확인. "DP를 파괴전압 이상에서 cycling" 단정이 제목·요약·종합에 있음 |
| 종합(report_tail) | PASS (m8, m10, m11) | 새 동축 식·표 수치 독립 재유도 일치. 교차 연결은 대체로 항목 근거 안 |

## 1. Blocker

없음.

## 2. Major

### M1. i5(제목, F1), report_head 요약 (5), report_tail 3번·claim card: "DP 대조군이 자기 파괴전압을 넘어 cycling됨"을 사실처럼 서술
- 위치: i5.html 제목 h2 "the direct-plasma reference is cycled at a voltage above its own breakdown", report_head 요약 (5) "that reference was cycled above its own breakdown voltage", report_tail 3번 "was cycled at ±10 V although 13 of the 14 points read break down below 10 V", 같은 곳 claim card EVIDENCE "13 of 14 reference points break down below 10 V".
- 근거(직접 확인): 그림 10b 판독에서 DP ln|VBD| = 2.09–2.37 → 8.1–10.7 V, 점 14개 중 13개가 ln 10 = 2.303 아래 → 숫자는 맞다. 그러나 같은 논문의 그림 8a DP C–V는 −10 V에서 정상 accumulation(약 134 pF)이고 window·endurance·retention 데이터가 DP에서 나온다. 즉 "±10 V를 인가한 시험"과 "그림 10 J–V ramp의 파괴전압"이 같은 조건(램프 속도, 누적 시간, 소자군, 파괴 판정 기준)이라는 근거가 원문에 없다. i5 본문 F1이 이를 "UNKNOWN"이라고 쓰고 있으나 제목·요약·종합에는 그 단서가 없다. 결과적으로 독자는 "저자가 파괴된 소자를 cycling했다"로 읽는다.
- 수정안: 제목·요약·종합의 문장을 "the direct-plasma reference is operated at ±10 V, a voltage above the breakdown voltages the paper reports for the same film (8.1–10.7 V in Fig. 10b); the paper does not say why these devices still show normal C–V (test condition difference UNKNOWN)"로 바꾼다. claim card의 "break down below 10 V"는 "reported breakdown voltage below 10 V"로. F1 본문 결론("window 붕괴를 계면 손상만의 결과로 읽을 수 없다")은 그대로 유지 가능.

### M2. i4(제목), report_head 요약 (4)·표 4행, report_tail: "setup 손실의 대부분은 균일 aging에서도 나온다"가 조건 없이 올라감
- 위치: i4.html 제목 "the paper's own numbers suggest that most of the setup loss would also appear under uniform aging", report_head 요약 (4) "by this report's estimate most of the setup loss would also appear under uniform aging", head 표 4행 "(이 보고서의 추정은 3–5%)".
- 재계산(내 sympy/산수): S = L_l·l_h − L_c·k_c, U = L_l·l_h − L_c·k_h 로 두면 k_c ≥ 0에서 U/S ≥ (L_l − ρ·L_c)/L_l, ρ = k_h/l_h. ρ=1이면 0.679(28.2 ps, i4 일치), ρ=2이면 0.357. **"most(과반)"이 성립하려면 ρ < 1.55** 이어야 한다. launch 경로는 clock buffer(ULVT)+flip-flop+조합논리(SVT)이고 capture 경로는 clock buffer라서 두 경로의 비례 aging이 같다는 가정은 원문이 뒷받침하지 않는다(F6가 이미 "경로 구성이 다를 수 있다"고 인정).
- 4.8 %/3.2 % 산수는 맞다(2.0/41.5, 1.05/32.5). 그러나 그 입력인 "scenario B의 hold 손실 = 900 ps 경로의 (k_h−k_c)"에는 (i) 원문이 "clock insertion delay **to** the modules is 900 ps"라고만 쓰므로 그 900 ps가 모듈 온도 영역 안에 있는지 UNKNOWN(i4 자신의 "Not in text"에 clock 구간 온도가 UNKNOWN이라고 적혀 있음), (ii) launch flop clk→Q, capture flop hold time의 aging 기여가 빠져 있음, (iii) "scenario A의 capture가 같은 종류의 clock 경로"라는 가정이 겹친다. 본문 F2(b)는 "directly gives"라고 쓰는데 이는 과하다("if the 900 ps lies inside the module temperature domain and flop aging is negligible"가 필요).
- 세 근거((a) 하한, (b) hold 환산, F5의 setup-only 온도 법칙으로 38.4 ps)는 서로 독립이 아니다. 모두 "두 경로가 같은 비례 법칙으로 늙는다"는 동일 가정을 쓴다. F5의 두 점 맞춤은 자유도 0이어서 38.4 ps는 같은 가정의 외삽이다.
- 수정안: 제목·요약을 "if the two paths age by the same fraction (assumption not supported by the paper), at least 68 % of the setup loss would remain without a temperature difference; with a capture/launch aging ratio of 2 the bound is 36 %"로 바꾸고, "3–5 %" 옆에 "assumes the 900 ps is at module temperature and flop aging negligible"를 붙인다. F2(b)의 "directly gives"는 "would give, under …". 등급 D(setup)는 유지하되 hold 등급 C는 C→D 검토(위 (i) 때문에 hold 쪽 크기도 가정에 걸려 있음; 방향 "hold 위반에 온도·duty 차이가 필요하다"만 C로 유지).

## 3. 원문 대조 결과: 작성자의 '원문 내부 불일치' 주장 직접 확인

(렌더·원 이미지에서 내가 다시 읽은 값. 모두 작성자 주장 유지 가능, 과장·오독 없음. 약한 쪽은 따로 표시.)

### 항목 1 (arXiv 2611.27479 v1, 그림 3쪽 렌더 7배 확대)
- 그림 5 점 라벨: TOPS/mm² 축에서 원형 점의 x 위치가 라벨 478/419/360 ns는 0.44/0.50/0.58로 t ∝ 1/(TOPS/mm²) 관계와 맞고, 라벨 282 ns 점은 x ≈ 0.653, 243 ns 점은 ≈ 0.743이다. 0.5825×360/x 로 321 ns, 282 ns가 된다(작성자 일치). 사각형 점 라벨(1164, 856, 548, 471, 394, 317)은 모두 맞음. **확인됨.** 단 TOPS/W 축에서는 전력이 일정하지 않아(작성자 C9 0.65–0.80 W) 같은 판정을 못 하며 "면적 5 mm² 고정" 가정이 필요하다. HTML이 이를 F8(a)에서 "축이 시사하는 시간"으로 한정한 것은 적절.
- σ 3.95 % 대 4.1 %: 그림의 360 ns 원형 점은 3 %대 후반(약 3.95), 표 6의 "MVM-σ Tile error 4.1 %"는 x8w3 선 4.06 %와 거의 같다. 3.5 % 차이이고 표의 4.1이 그림 점이 아니라 기준선을 옮긴 값일 가능성이 있다. 이 불일치는 (a), (c)보다 약하다 → m3.
- PCM 28K: 표 6에서 "# weights 8.5M / 4M, Eff. macro area 132.5 / 40.7 mm², weights/mm² 66K / 28K". 8.5×1024/132.5 = 65.7K(표 66K 일치, 같은 1K=1024 규약)인데 4×1024/40.7 = 100.6K이다. TOPS/mm² 열(63.1/40.7 = 1.55)은 40.7 mm²와 일치하므로 28K만 어긋난다. **확인됨.** 약 101K.
- 550 ns 대 360 ns: 그림 5 왼쪽 아래 매핑 그림 밑에 "* MVM integration time of 550ns"가 있고 본문은 360 ns에서 4.2 TOPS/W. **확인됨.** 단 해당 "*"에는 그림 안에서 붙는 대상이 없다 → m2.
- v1/v2: 단어열 diff에서 v2 첫 쪽에 "Accepted at … ISSCC 2027 … Paper 15.5 in Session 15 … February 16, 2027" 추가, 판 표기 "v2 [cs.ET] 3 Dec 2026", 나머지는 하이픈 줄바꿈·PDF 추출 순서 차이뿐. 표의 28K, 4.1 %, 360 ns도 v2에 동일. **작성자 서술 일치.**
- 소스 박스의 "σ 2.33–2.84 %"는 그림 4 인쇄값(2.84, 2.33, 2.51, 2.51, 2.51, 2.69)과 일치.

### 항목 2 (arXiv 2611.23489v1)
- 정전용량: 그림 6b 4 K 0 V에서 곡선 두 점이 약 32.1과 30.9 fF/µm². ×2500 µm² = 80, 77 pF. 본문 12쪽 "capacitance of the devices with area A = 50×50 µm² is 3 pF … ½CV² = 0.37 pJ … program energy = 1 pJ/cell". ½·3 pF·0.5² = 0.375 pJ 일치, 3 pF→77–80 pF 불일치 **확인됨**. 다만 m1(ΔC 해석) 참조.
- 28 % 대 45 %: 그림 5a 곡선 Pr ≈ 23.9(300 K WU) 대 16.6(4 K WU) → 비 1.44. 캡션 "Room temperature WU yields 28 % higher Pr". **확인됨.**
- 그림 6a 마지막 점: x축 1E3(x=477), 1E5(x=607)에서 마지막 점 x≈595 → 10^(3+1.815×(2/2))·… 즉 약 6.5×10^4 s. 작성자 6.3×10^4 s(5.9–6.7) 범위 안. 본문 "over 10^5 s" 대비 짧음 **확인됨.**
- endurance: 그림 7a x축 눈금 1, 1E3, 1E6, 1E9, 4 K 점은 ~10^9까지, 300 K는 ~10^7에서 급변. 4 K Pr+ 8.7→9.3, Pr− −8.9→−10.4로 증가 방향(마지막 두 점) 확인. 캡션 7a·7c·7d 진폭 2 V, 본문 "3 V pulses" 확인. 10^7(본문 "linearity remains constant over 10^7 … at 4 K") 대 10^8(캡션 7d) **확인됨.**
- 그림 8b: 4 K 갓 WU 오류확률 4×4·4×8 ≈ 0.4·0.9 %, 4×16·8×8 ≈ 26·22 %, 피로 후 증가 8.5, 23.6, 36.5, 30.6 / 300 K 19.3, 24.0, 13.2, 11.9. R² 막대: 4 K 피로 후 ≈ 99.1 %, 300 K WU 후 ≈ 100 % → 캡션 "All metrics consistently better at 4 K"에 R²는 반례. **확인됨.**
- "99 % 정밀도는 Monte Carlo": 본문 방법 서술과 헤더 문구에 맞다(원문 방법 절 재독은 작성자 서술을 믿고 샘플 확인만).

### 항목 3 (arXiv 2611.21381, 표 1·그림 3l·3i·4·5 렌더)
- 그림 3l 열지도: 100 kHz 열에 871(≈19 V), 13(≈17 V), 0.8(≈15 V), 본문 "falls to 13 even at 19 V and below unity at 15 V". **확인됨.** 10 kHz 74(16 V)/1.2(14 V), 1 kHz 16(13.5 V) 확인.
- 표 1 각주: "k d = 100 nm, as used in the 2-kB array (0.00785 µm²)", 본문 "200 nm cells used in the 2-kB array … 0.0314 µm²". **확인됨.** 각주 m "DC, 8-B array, 32 % Sc; 2-kB array average 232", 각주 l "Pulsed write, 1 kHz / 17.5 V, read at 6 V". RR 1481은 8-B 값.
- 232 대 60.8, 40 대 82: 본문 "to an average of 232", 283개 통계 평균 60.8. 그림 3i 32 % Sc 200 nm RR 상자 중앙선 ≈ 80, 본문 "~4×10¹". **확인됨.** 232가 어떤 읽기 전압·cell 집합의 평균인지 원문이 적지 않아 "설명이 없다"는 서술은 정확(m5).
- 26×26: 서론 식 (1−1/r)/[1+(N−1)/NL]로 NL=22, r=42.8 → N≈194, N=128에서 마진 0.144(내 재계산), NL≥14.1(N=128), 56.8(N=512) → 15, 60 일치. 결론의 "order of 26×26"이 이 식에서 나오지 않는다는 서술 **확인됨**(도출 UNKNOWN).
- 그림 5b: 상단 상태 ≈ 1.2×10⁻⁹ A(점 3개 후 ~10^4 s 군), 하단 ≈ 1.2×10⁻¹² A(바닥 근처 점선), 별 ≈ 3×10⁻¹¹ A로 두 점선 어느 쪽 위에도 없음. 5a는 0.95×10⁻¹⁰–1×10⁻⁸ A, 위치 차이 **확인됨.**
- 이해관계: 원문 "D.J., R.H.O. and E.A.S. are co-founders of Agni Semiconductor, which is commercializing AlScN ferroelectric memory, and this is directly relevant to the subject matter of the paper". 소스 박스(KO·EN)에 세 저자 공동창업·상업화 서술 있음 → PASS. m4.
- 로그정규 가정에서 RR<1 기대치: σ²=ln(1+1.22²)=0.911, 중앙값 37.1 → P≈7.6×10⁻⁵ → 283개 중 0.02개 **일치**. 10 % sneak 점유(1/0.78 ÷ 283/22) 일치.

### 항목 4 (arXiv 2611.25096)
- 원문: scenario A "launch 1.4 ns comprising clock buffers, flip-flop, and combinational logic … capture 450 ps", B "initial clock insertion delay to the modules is 900 ps", 표 II 41.5/40.2/32.5/31, 표 III 4/2.5/2.1/1.7. **일치.** fresh slack 0은 원문 III절에 있음.
- 산수 위 M2 참조. "온도차만의 몫 4.8 %/3.2 %"는 가정 하에서 맞는 값, 가정이 약함. hold "등급 C"는 방향(필요조건)에 한해 타당, 크기는 D 쪽(M2).

### 항목 5 (MDPI, Europe PMC XML + 원 이미지)
- 10년 값: 본문 "projects … +3.37 V and −2.6 V". 그림 11b에서 log 시간 10^0=x180, 10^9=x1520(149 px/decade), 10년 = 10^8.5 → x≈1446. 3/4/3 점선 그 x에서 프로그램 ≈ +2.41 V, erase ≈ −2.27 V(내 판독, 작성자 +2.40/−2.25와 ±0.02). +3.37 V는 10^4 s 실험점. **확인됨.**
- DP 대조군: 그림 10a 범례 색 판독은 이미지 확인 안 함(m11). 그림 10b DP ln|VBD| 2.09–2.37, 파선 기울기 (405 px/120)/(370 px/1320 per ln) = 12.0, 본문 14.47. **확인됨.** DP의 2.22 두 점(순위 2, 3)이 2.14–2.20 점보다 아래 순위로 정렬 안 됨 **확인됨.**
- 3/4/3 통계: 오차 막대는 본문이 "표준편차, 3 devices"라고 명시. 윈도우 9.3 대 8.7(RP), 3/4/3−RP = 0.6, SD≈0.5, Welch 95 % 구간 ≈ ±1.2(작성자 출력 ν=3.9, p=0.225, 내 암산 SE 0.41×t_{3.9}≈2.8 ≈ ±1.15) **일치.**
- 30.4° 봉우리: 그림 4c 네 stack 모두 ≈30.4°에 봉우리(3/4/3이 가장 뚜렷), 단일 monoclinic 표지 28.6/32/35.7과 다름. 그림 4a DP 500 °C는 28.6, 32, 35.8°에만 봉우리, 30.4° 없음. 4b RP 500 °C는 비정질. **확인됨.** 본문이 "31°"라 쓴 DP 봉우리는 그림상 32° 근처.
- 3/4/3 10 V = 12.8 V의 78 %(ln 2.55), RP 15.5 V의 65 %(ln 2.74) 일치.

## 4. 동축 식 독립 재유도 (종합 6번, 항목 5 표)

- 설정: 층 I(εI, a<r<b), 강유전체 F(εF, b<r<c, 균일 외향 분극 P), 자유전하 0, 양 전극 전위차 0, D_r·r = K. E_I = K/(ε0 εI r), E_F = (K/r − P)/(ε0 εF). V=0 조건을 sympy로 풀어 K = P(c−b)/[(εF/εI) ln(b/a) + ln(c/b)] — HTML 식과 **차이 0.** 평판 극한 E_I = P tF/[ε0(εI tF+εF tI)], E_F = −P tI/[…] 도 일치(부호 포함: 외향 P, 보상 방향 반대).
- 수치(εI 9, εF 30, P 0.163 C/m², tI 1 nm, tF 10 nm, r0 = 11 nm = 적층 두께): 평판 E_I = 15.34 MV/cm. 중간막 channel쪽(내측): E_I(안쪽 면) = **1.353×**, E_F 안쪽 면 **0.280×**, 바깥 면 **1.971×**. 중간막 바깥쪽: 중간막 안쪽 면 **0.792×**(바깥 면 0.756×), E_F 안쪽 면 **−0.536×(부호 반전)**. HTML 1.35, 0.28, 1.97, 0.79, "sign reverses" 모두 일치.
- 항목 3 입력 40 MV/cm: P=100 µC/cm², εI=εF=20, tF=10, tI=4 nm → P·tF/[ε0(εI tF+εF tI)] = 4.03×10⁹ V/m = **40.3 MV/cm** 일치. 56 MV/cm = P/(ε0·20)=56.5 MV/cm는 AlScN 전계 0 조건, 서술 구분 정확. (P=100은 원문 2Pr 200–270의 하한 쪽, εI=εF=20은 i3의 가정값 → m10에서 표기 요청.)
- 항목 5 표(εT 8, εC 12.5, εB 8, 2/10/10 nm): 터널 전계 배율 ρ=4,2,1,0.5 → 1.129, 1.250, 1.473, 1.873(HTML 1.13, 1.25, 1.47, 1.87), 블로킹 내측 0.993, 0.982, 0.953, 0.896(작성자 0.99, 0.98, 0.95, 0.90). 단층 x/ln(1+x): x=1에서 1.443, x=0.5에서 1.233/0.822. **전부 일치, 단위·부호·방향 정합.**
- 시작점 대비 비: 5/4.5 = 1.111, 6/4.5 = 1.333, 10/8.1 = 1.235, 10/12.8 = 0.781, 10/15.5 = 0.645 일치. 8.1 V는 그림 10b의 가장 약한 DP 점(ln 2.09=8.1)이며 "4.5 V"는 SI-1 HRS 전환 시작이라는 작성자 서술을 원문 확인은 못 함(m11). 10년까지 빈 decade: log10(3.156×10⁸/5×10⁴)=3.80, /10⁴=4.50 일치.
- 4 K에서 Ea 0.1 eV 과정이 300 K 대비 10^−124인 값: exp(−0.1/kT)의 비 = 10^(−126.0+1.7) = 10^−124.4 일치.

## 5. Minor (파일·문장·근거·수정안)

- m1. i2 F1 "3 pF"의 해석: 그림 6b의 두 상태 차 1.22 fF/µm² × 2500 µm² = **3.05 pF**로 본문 "3 pF"와 거의 같다. 즉 "3 pF"가 총 정전용량이 아니라 capacitive memory window(ΔC)일 가능성이 있는데 i2 F1·F10은 둘 다 이 수를 갖고 있으면서도 연결하지 않고 "단위 오기 또는 더 작은 셀"과 면적 역산(2 µm², 95 µm²)만 제시한다. 원문은 "capacitance of the devices … is 3 pF"로 총량으로 쓰므로 불일치 자체는 유지된다. 수정안: F1에 한 문장 추가 "1.22 fF/µm²×2500 µm²=3.05 pF로 ΔC와 일치한다. 3 pF를 ΔC로 쓴 것일 수 있으나 그러면 ½CV²에도 총 C를 써야 한다(UNKNOWN)". 헤드·종합의 "no cause is assigned"는 이대로 가능.
- m2. i1 F1: "정확도 ... carries the note 'MVM integration time of 550ns'"는 그림에서 별표 "*"가 달린 대상이 없고 문구가 매핑 그림 밑에 있다. 수정안 "appears to apply to the on-chip mapping (no anchor for the asterisk)".
- m3. i1 F8(b) σ 3.95 대 4.1 %: 표의 4.1은 x8w3 선 4.06과 같아 그림 점이 아닌 기준선을 옮겼을 가능성이 있다. (a), (c)보다 확실성이 낮으므로 "weaker; table value may be the x8w3 line" 병기. 종합 2(a)·헤드 4의 나열에서는 이미 "two time labels and one table entry"로 σ를 빼서 적절.
- m4. i3 소스 박스: 고지는 있으나 원문 자체의 "directly relevant to the subject matter of the paper" 문구와 회사명(Agni Semiconductor)은 없다. 수정안: 원문 문구 그대로(SOURCE_REPORTED) 추가. 항목 내용은 저자가 직접 만든 데이터이므로 "28 %/32 % Sc 선택, 최상 값 강조"에 대한 해석은 이미 중립적으로 서술돼 변경 불필요.
- m5. i3 F8(a): 232는 "Fig. 3의 본문·표 1 각주 m ('2-kB array average 232')"에서 나오며 읽기 전압·cell 집합이 적혀 있지 않다. "설명이 없음"은 정확하나 "5 V, 283 cells와 다른 집합일 가능성" 한 줄 추가.
- m6. i3 F3(소자 면적 r=5 µm 가정)과 F10(a) 유효 유전율 90–126은 모두 "가정/요청" 라벨이 이미 있음. 변경 불필요(검수 확인 사항).
- m7. i2 F9 "98.6 % 감소, 70배 이상"은 맞으나 "측정 바닥" 서술이 원문 "lower end of the resolution of the measurement unit"를 그대로 따라 PASS. (확인만.)
- m8. report_tail 1번: "While one tier is read, the other 47 receive pass bias, so the exposure per cell is 47/48 (98 %)"가 i1 F6의 조건("row-line=SSL 해석", "48 tier를 고르게 연속 사용")을 떼고 사실처럼 쓴다. 원문은 "one selected tier is biased"만 말하고 pass bias·wordline 파형·사용 패턴은 UNKNOWN. 수정안: "if the 48 tiers are used evenly and unselected tiers sit at pass bias (both UNKNOWN in the source), a cell is unselected 47/48 of the time".
- m9. report_head 마지막 문단 "The synthesis records four points … (items 1, 3 and 5)": 종합은 여섯 점(1–5 + 6)이고, 시작점 대비 비 점에서 항목 1은 비를 못 만든다고 스스로 적었다. 수정안 "six points" 또는 "four of the six", "items 3 and 5 (item 1 gives no onset)".
- m10. report_tail 6번: (i) 1.35×는 중간막이 channel쪽일 때 **중간막 안쪽 면** 값이고 0.79×는 중간막이 바깥일 때 안쪽 면(강유전체와의 경계) 값인데 위치를 적지 않았다(같은 중간막의 반대쪽 면 값은 다르다: 중간막 안쪽 배치에서 1.353×11/12 = 1.24×, 바깥 배치에서 0.756×). (ii) 입력(P, ε, 두께, P 방향=외향 가정)을 식 아래 한 줄 표로: 항목 2 P=16.3 µC/cm², εI 9, εF 30, tI 1, tF 10 nm; 항목 3 P=100 µC/cm², εI=εF=20, tI 4, tF 10 nm. P 방향이 내향이면 전계 부호가 모두 반전된다는 한 줄. (iii) "r0/(stack thickness)=1"은 r0=11 nm에 해당하는 비현실적으로 작은 반경임을 "dimensionless example"로 이미 표기했으니 유지.
- m11. 이번 검수에서 직접 확인하지 못한 항목(UNKNOWN, 작성자 값 유지): 항목 1 그림 4 48점 픽셀 통계(평균 2.47, 기울기 0.11±0.09), 항목 2 그림 4c 활성화 에너지·5b 정규화 0.68/0.47·F10 σ 구간, 항목 3 그림 2g 적분(30/56 pC), SI-1 기울기(0.27→1.0 dec/V)·4.5 V, SI-3 흰 칸 9/64, 항목 5 그림 8e 오차 막대·그림 10a 범례 색·그림 9b Dit·TEM 두께, 그림 11b 4/2/4, 1/8/1 판독, 항목 4 그림 1·2 구조(블록 다이어그램). 이들은 작성자 노트·출력과 모순을 발견하지 못했으나 독립 확인은 아니다.
- m12. KO↔EN 대응: 표본 점검(i2 F1·F3·F5, i3 F4·F8, i4 F2, i5 F1·F2·F3, report_head 요약·표, report_tail 6번)에서 의미 불일치 없음. 작성자 출력 [8]의 "ko only" 숫자 차이도 서술 방식 차이로 판단(검토 목록의 '0', '10' 등은 "10년/zero" 표기 차). 전수 비교는 아님.

## 6. 요청 항목별 요약

(1) 원문 대조 / (2) '원문 내부 불일치' 주장 전수 확인: 항목 1(점 282/243 ns 대 321/282 ns, PCM 28K 대 101K, 550 대 360 ns 확인; σ 3.95 대 4.1은 약한 주장 → m3), 항목 2(3 pF/1 pJ, 28 대 45 %, 6.3×10⁴ s, 10⁷ 대 10⁸, 4 K 분극 증가 확인; 3 pF는 m1), 항목 3(13 대 871, 232 대 60.8, 40 대 82, 각주 100 대 200 nm, 그림 5b 위치 확인; 26×26 도출 불가 확인), 항목 4(산수 확인, 가정 과함 → M2), 항목 5(+3.37/−2.6 대 +2.40/−2.25, DP 파괴전압 수치, 3/4/3 0.6±1.2 V, 기울기 12 대 14.47, 30.4° 확인; "above its own breakdown" 서술 과함 → M1). 오독·과장은 위 M1, M2의 서술 수준 외에 없음.
(3) 동축 식: 부호·방향·단위 정합, 1.35/0.79/0.28/1.97, 40.3 MV/cm, 1.111/1.333/1.235 모두 독립 재유도와 일치.
(4) 교차 연결: 1·2·3은 항목 근거 안(조건·UNKNOWN 병기). 예외는 m8. "3D NAND 직접 항목은 1건, 회로 수준, 셀 신뢰성 자료 없음"은 헤드와 종합에서 정직하게 서술됨.
(5) 한·영: m12.
(6) 이해관계 고지(항목 3): 있음, m4. 항목 1 v1/v2: 서술 정확.

## 7. 수정 후 재검수 요청 범위
M1(i5 제목, head 요약 5, tail 3번·claim card), M2(i4 제목·F2·F5 서술, head 요약 4·표 4행·tail)만 고치면 해당 항목은 PASS로 올릴 수 있다. minor는 발행 전 처리 권고(m8, m9, m10 우선).
