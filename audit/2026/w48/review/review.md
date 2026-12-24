# W48 독립 검수 결과 (review.md)

검수일 2026-12-25 · 검수자 모델: Sonnet 5.5 (Writer와 다른 모델) · 대상: sections/report_head.html, i1~i5.html, report_tail.html
방법: 작성자 노트·검산 출력을 따르지 않고 (a) 원문 PDF를 PyMuPDF로 렌더·확대(항목 1 쪽 15·16의 그림 10과 본문, 항목 2 그림 4·5·10, 항목 3 그림 4–8, 확대 6e/6f), (b) 항목 4·5는 quarantine의 Crossref/OpenAlex 기록과 OpenAlex API(DOI 조회 한 번, 읽기 전용)로 초록·날짜 대조, (c) sympy 1.14.0(venv_sympy, `-I`)과 mpmath로 동축 식·상쇄 비·λc 임계·Blech·용량 환산을 독립 재유도, (d) 작성자의 항목 1 균일 선 솔버(i1_solver.py)를 `python -I`로 다시 실행해 출력 일치 확인(약 5분, 내가 띄운 프로세스만 사용), (e) 한·영 문단 짝의 숫자 토큰 대조. 저장소·git·외부 전송 없음(OpenAlex 조회는 공개 DOI 한 건뿐). 원문은 quarantine 밖 스크립트에서 `python -I`로만 열었고 원문 안의 지시는 없었으며 무시할 것도 없었다.

## 0. 최종 판정

**전체: FAIL (수정 후 재검수 필요)** — blocker 0건, major 1건(M1), minor 10건(m1–m10).
식·부호·단위·핵심 수치와 작성자들이 주장한 '원문 내부 불일치'는 거의 전부 원문 렌더·재계산으로 확인되었다(과장·오독은 m5, m6, m7처럼 문구 수준에 한정). FAIL 사유는 W47과 같은 유형으로, **본문이 조건(UNKNOWN)을 인정한 문장이 제목·요약·종합에서 조건 없이 올라간 것** 한 건이다(M1, 항목 4).

| 대상 | 판정 | 근거 요약 |
|---|---|---|
| 머리말(report_head) | 조건부 PASS (m2, m3, m1) | 날짜·접근 수준·쪽수 일치. 요약 (1)(2)(4)의 문구가 M1, m1–m3와 연결 |
| 항목 1 (arXiv 2611.31206) | PASS (m1, m6, m7) | 그림 10b, 0.6배, Blech 936, AI 고지(III.F, 7쪽), 외삽비 솔버 재실행 일치 |
| 항목 2 (arXiv 2611.35406) | PASS (m2, m3) | 용량 0.216/1.692, 24–34 mV, 2.0 대 0.76–0.90 V, 11 대 1.8–3.24, 1 s 점 28 % 재확인 |
| 항목 3 (arXiv 2611.35450) | PASS (m4, m5, m8) | 합 규칙, λc 0.45(막대 0.89 위·축 밖 아래), Cox 7.6 %, 6e·6f, GS peak, λc 임계 재유도 일치 |
| 항목 4 (Sci. Rep. 초록) | **FAIL** (M1) | 산수·동축 표는 맞음. "단기와 retention은 방출 시간 하나로 설명되지 않는다"가 무조건 |
| 항목 5 (APL 초록) | PASS | 초록 밖 사실 없음, planar 미이관, 온라인일 서술 정직. M1–M3·−P/r 식 재유도 일치 |
| 종합(report_tail) | PASS (m1, m8) | 새 상쇄 식·표 재유도 일치. 교차 연결은 항목 근거 안, "법칙" 과장 없음 |

## 1. Blocker

없음.

## 2. Major

### M1. i4(제목), report_head 요약 (4), i4 claim card "CONTRADICTING DATA", report_tail 5번(마지막 문장)·모순표: "단기 응답과 retention은 하나의 방출 시간으로 함께 설명되지 않는다"가 조건 없이 올라감
- 위치: i4.html 제목 "…'short-term' and 'retention' cannot both come from one trap population with one emission time…", report_head 요약 (4) "'단기'와 'retention'은 방출 시간 하나로 함께 설명되지 않습니다", i4 claim card "해석상 긴장(추론): 단기 응답과 retention을 단일 방출 시간으로 함께 설명할 수 없고", report_tail 5번 "항목 4의 '단기'와 'retention'도 같은 문제".
- 근거(직접 재계산·원문): 모형 자체는 맞다. PPF 비 A2/A1 = 1 + (1−f)e^(−Δt/τ) ≤ 2, A∞/A1 = 1/[1−(1−f)e^(−Δt/τ)], e^−3 = 4.98 %, e^−10 = 0.0045 %, 0.1 s와 10⁴ s에서 50 %면 τ 비 1.44×10⁵, ΔE = kT ln(1.44×10⁵) = 0.307 eV, 로그 균일 분포의 손실 1/log10(τ2/τ1) = 16.7 %/decade 모두 일치. 그러나 초록(OpenAlex·Crossref 기록)은 "enabling endurance and retention under repetitive electrical stress"라고만 쓰며 retention 시간·판정 기준·온도가 전혀 없다. 긴장은 "retention 시간 ≫ PPF τ"일 때만 생긴다. 단기 메모리의 retention이 수 τ 이내(초 단위)라면 단일 τ로도 성립한다. i4 본문 "핵심 긴장"은 (a)(b)(c)를 나열하고 (c) "retention이 짧은 시간 또는 반복 자극 중 상태 유지"를 허용하며 DOE (g)가 이것이 긴장을 해소한다고 쓴다. 즉 본문은 조건을 인정하는데 제목·요약·종합은 떼어냈다.
- 수정안: 제목·요약·카드를 "if retention means a storage time much longer than the PPF decay time (the abstract gives neither), one emission time cannot explain both; the abstract does not say which applies"로 바꾼다. report_tail 5번과 모순표 4행도 같은 조건을 붙인다. 수식·표는 그대로.

## 3. 원문 대조 결과: 작성자의 '원문 내부 불일치' 주장 직접 확인

### 항목 1 (arXiv 2611.31206 v1, 쪽 15·16 렌더, 그림 10b 확대)
- **narrow n2 음극 Cu**: 본문(16쪽) "in line n2 the lowest Cu, about 0.6 times the line mean, is a single area about 25 µm from the cathode, and the area at the cathode end is back near the mean [Fig. 10(b)]". 그림 10b(15쪽): 열 영역 점이 65, 64, 63, 68, 69, 65, 71, 141(225 µm), 17(255 µm), 22(285 µm), 열 평균 약 64.5. 0.26, 0.34 확인, 음극 끝(285 µm) 회복 없음 확인. 캡션 "cathode is at 280 µm", "areas centered about 30 µm apart"라 285 µm 점은 선 끝(280)에 걸침(작성자가 적은 한계와 일치). 0.6배가 어떤 평균 기준인지 원문에 없고 어느 쪽이 오기인지는 UNKNOWN이라는 서술이 정확. **주장 유지, 과장 없음.**
- **n = 2 사실상 항등**: Eqs. 1–3에서 x = X/j, t = τ/j²를 넣으면 j가 완전히 소거됨(내 계산도 동일, 반무한 선 한정). 원문은 n = 2.006–2.047(유한 선 효과)이라고 쓰며 작성자도 "길고 균일한 선, 정확"으로 한정. 일치.
- **Blech 936 A/cm**: 2σcritΩ/(eZ*ρ), σcrit 150 MPa, Ω 1.0×10⁻²⁹ m³, ρ 5.0 µΩ·cm(200 °C), Z*Al = 4(표 I) → 936.2 A/cm. GL = eZ*ρjL/Ω = 26.9 GPa(3 MA/cm², 280 µm)도 일치. 원문 인쇄값과 같음.
- **외삽 오차 표 1.07/2.18/0.60/0.58**: `i1_solver.py`를 `python -I`로 다시 실행해 전 행 일치(2 wt% 150 °C 예측/모사 = 2.184, D_Cu×1/40 1.066, ×1/6.3 1.573, ×6.3 0.600, ×40 0.579, f=0.25 1.354, 0.5 wt% 1.013/0.883, 모두 재현). '예측/모사 비'의 정의는 HTML(Supp. Table 1 앞 설명, C7·C8)과 코드에서 확인: 250 °C와 300 °C 두 점으로 Ea를 구하고 n = 2(이 극한에서 정확)로 j 보정, 150 °C의 Black 식 예측을 같은 온도 모사 중앙값으로 나눈 값, **반무한 균일 선·blocking 음극·σres = 0·즉시 평형·결정립 변동 없음·Cu 확산도를 모든 온도에서 같은 배수로 변경**이 가정. 원문 결과의 기본 입력(0.5 wt% 21.8/22배, 고갈 계수 1.15–1.20, 전량 이동 추가 단축 1.33–1.38과 2.24–2.36, 원문 "1.0 to 10.5")과도 맞는다(작성자 1.0–9.94). 원문이 "다시 계산하지 않았다"고 적은 항목을 균일 선에서 계산한 것이라는 점이 본문에 적혀 있다. 단 제목·요약에는 이 귀속이 빠져 있다 → m1.
- **0.5 wt% 10 % 이내가 상쇄 결과**: 원문 결론 "predicts the median at 150 to 200 °C … within about 10 % for cathode-limited lines with 0 or 0.5 wt% Cu". 균일 선에서 국소 Ea 0.678/0.778/0.725 eV, 150 °C 1.013, 200 °C 0.883. 곡률 상쇄 해석은 맞다(구간별 Ea 차의 부호가 반대). 다만 0.883은 원문 집단의 "약 10 %"보다 약 2 %p 바깥인 균일 선 값이므로 원문 값처럼 읽히지 않게 표기 필요 → m7.
- **AI 코딩 에이전트 사용 고지 위치**: 7쪽 "F. Use of AI tools", 코드 작성·시험, 시뮬레이션·통계 설계 제안(교신저자의 이전 실험 기반)과 구현, 시뮬레이션 실행, 문헌 검색·요약, 원고 초안; 자동 시험 200개 이상, 해석 검증, 회귀 가드, 별도 세션 코드 리뷰, "AI did not generate or alter data or images in any other way", 두 저자가 결과와 글을 확인하고 책임진다. 작성자 서술(III F, 도구명 생략, 결과는 저자 확인) 일치. 이해관계는 "The authors have no conflicts to disclose" 일치. 원문이 적은 검증 장치(자동 시험 등)가 HTML에는 "해석해와 격자 수렴 검증"으로만 반영되어 있으나 오독은 아님.
- 기타: F6의 11일 대 6일(264 h/144 h = 1.83), 16과 805, 28배는 원문 수치와 모사 표 II(wide 4.06/narrow 3.71 h 등)에서 재계산 일치. F8 σln narrow 0.15 → 로그정규 1 % 분위 0.705 대 원문 0.66(0.63–0.68), wide σ 0.20 → 0.628 대 0.60(0.58–0.64): wide는 구간 안, narrow는 밖 — 서술 일치.

### 항목 2 (arXiv 2611.35406v1, 그림 4·5·10 렌더·확대)
- **용량·전하 환산**: 원문 Table 1 εr SiO2 3.9, HfOx 14.5, AlOx 5.6, InOx 8.9. C(SiO2 16 nm) = 0.2158, C(HfOx 5 nm/AlOx 1 nm) = 1.692 µF/cm², 비 7.84. 188.9 mV × C_SiO2/q = 2.54×10¹¹ cm⁻². 같은 전하를 5 nm 적층의 mV로: f=0(절연막 쪽) 24.1, f=0.5 29.1, f=1(반대쪽 면) 33.9 mV. **24–34 mV 확인.** 5 nm의 −69 mV 대비 0.35–0.49 → "약 1/3–1/2" 일치. 회복 뒤 SiO2 잔류 55–75 mV는 환산 7–13 mV, 0.10–0.19. 위치 가정과 ±5 mV 판독 오차에 걸려 있다는 단서가 본문과 종합 표에 있음.
- **overshoot 약 69 mV**: 그림 10d에서 5 nm(85 °C) 곡선이 1시간 끝에서 약 −0.07 V. 확인.
- **문턱 간격 2.0 V 대 0.76–0.90 V**: 그림 5b에서 SiO2 전계 상승이 −1.2 V 부근, 적층이 +0.8 V 부근(약 2.0 V 차). 그림 4(a)(b)에서 같은 전류의 게이트 전압 차가 약 0.8–0.9 V(눈으로 확인; 작성자 판독 1e-9 A 0.76, 1e-11 A 0.90). 방향·크기 일치. 해석(이동도 유사 가정, SS 76.3 대 102.9 mV/dec)에 단서가 있음.
- **85 °C에서만 두께 직접 제시**: 그림 10(c)(d)(f)가 85 °C뿐, 10(a)(b)는 9 nm의 온도별. 원문 결론 "similar residual negative shift in different HfOx thicknesses". 확인.
- **약 11배 대 1.8–3.24배**: 인쇄값 828.1/73, 370.5/34 = 11.3, 10.9. 균일 체적 밀도 (9/5)² = 3.24(sympy: n t²/(2ε)), 계면 면전하 9/5 = 1.8. 확인. 원문은 "더 많은 trap site와 낮은 용량"이라고만 쓰므로 비교는 작성자의 정량화.
- **100 ns와 28 %**: 원문 "delay … was set to 100 ns to minimize recovery", sweep 0.1 s. 그림 10b 확대: 로그 눈금에서 첫 회복 점이 1 s(10¹ 눈금 왼쪽 1 decade), 약 0.60 V(stress 끝 828.1 mV 대비 −28 %). 확인. **17–40 ms 추정의 sweep 가정**은 본문·종합 5번에 "한 번의 선형 상향 sweep, 표시 범위 −1~2 V"로 적혀 있으나 그림 4b의 축은 −2~2 V이고 그림 4에 상·하 화살표가 있어 방향이 불명 → m2.
- **무 stress 대조군**: 원문 본문에서 control, unstressed, drift 어느 표현도 없음(재검색). "보고되지 않음"이지 "수행하지 않음"은 아니다 → m3.
- 그림 5b/5c: EF−EC −5 V(SiO2)와 −3 V(적층) 모두 약 −4.0 eV, 밴드갭 2.9 eV보다 큼(정공 억제 가정). 식 EC−EF = −qVg + Φ − χ − qD/C: SiO2 3.99, 5 nm 3.98, 9 nm −3.115 V 재계산 일치.

### 항목 3 (arXiv 2611.35450 v1, 그림 4–8 렌더, 6e/6f 확대)
- **합 규칙**: Eq.(2) 두 줄의 합이 κgD^β이므로 λc, Dc가 소거(대수). 원문 추출식 N_total = (Cox/q)ΔVth, Not = (Cox/q)ΔVmg, Nit = N_total − Not (7쪽) 확인. 원문 서술상 "partially coupled"의 시험이 총합만으로는 안 된다는 해석은 타당.
- **λc 0.45(1 rad/s)**: 그림 8d에서 빨간 점 약 0.45, 막대 위로 약 0.9, 아래는 축(0.3) 밖. 확인. 비단조 Not의 임계 λc를 내가 mpmath로 다시 구함: β = 0.55, 0.67, 0.80에서 0.8165, 0.891, 0.949(HTML 0.82/0.89/0.95 일치).
- **예측 오차**: 원문 "(predicted − measured)/measured, is −14%", Vth는 "선형 전류 눈금에서 최대 gm 영역의 접선을 Ie = 0으로 외삽"(7쪽). 그림 4a에서 60 krad 예측(주황 점쇄선)이 측정(주황 실선) 오른쪽으로 약 2.3–2.5 V 일정(눈으로 확인), 측정 이동 10.7–11.7 V → 20–23 %. 접선 읽기(−28.4/−25.9 V)로는 −8.7 %. 작성자는 원인을 UNKNOWN으로 두었다. 다만 "그림에서 재현되지 않음"은 거친 접선 판독에 기댄 표현이다 → m5.
- **환산 계수 7.6 %**: Cox = 4.60×10⁻⁹ F/cm²(0.75 µm SiO2, 원문 인쇄)에서 Cox/q = 2.87×10¹⁰ cm⁻²/V. 작성자가 읽은 3.08–3.10과 비 1.077, 역산 Cox = 4.95×10⁻⁹(두께 0.698 µm). 재계산 일치.
- **그림 6e·6f**: 6e/6f 확대 렌더에서 검은 측정 점은 최대 5 krad(Not 약 2.8, Nit 약 20), 주황 예측점이 5와 10 krad. 캡션 "0–5-krad fitted and the 10-krad data reserved". **확인됨.** 단 그림 4d의 범례에는 "exp. 10 krad" 측정 I–V 곡선이 있으므로 "10 krad 측정이 없다"가 아니라 "Not/Nit 추출점이 없다"로 읽어야 한다 → m4.
- **GS peak 이동 2–3.6배**: 그림 5(a)(c)에서 모사 peak가 측정보다 훨씬 왼쪽(10 krad, 약 −18 대 −15 V 부근)으로 눈에 띄게 어긋남. 5.1/2.4 = 2.1, 5.8/1.6 = 3.6. 판독 오차 ±0.5 V가 문서에 있음.
- 도 4·6의 맞춤 구간 0–10(1 rad/s), 0–15(0.1 rad/s), 0–5(1 mrad/s)는 캡션과 일치. 원문 Weibull 없음, 소자 수 없음 확인(작성자 UNKNOWN과 일치).

### 항목 4·5 (초록 전용)
- 항목 4: quarantine/w48-s4의 OpenAlex 초록과 Crossref 기록(received 4 Aug 2026, accepted 18 Nov 2026, first_online 25 Nov 2026, 저자 7명, 라이선스 CC BY-NC-ND 4.0, content-version am/tdm)이 HTML과 일치. article.html과 ref_pdf_try.bin은 둘 다 Springer Nature 서버 장애 페이지(503). "planar", "volatile-like", "attribute"는 본문에 옮겨지지 않았고(기하 UNKNOWN, "consistent with" 사용) 초록 밖 사실은 SOURCE_REPORTED에 없음. 배경 서술(HfO2·PPF의 선행 연구, PPX-C 유전율 3, HfO2 20)은 C 또는 가정값으로 표기.
- 항목 5: quarantine에는 Crossref만 있어 OpenAlex를 직접 조회해 publication_date 2026-11-23, oa_status closed 확인(Crossref created 2026-11-23T07:52Z, published-online 2026-11-23). HTML이 "출판사 페이지에서 날짜 확인 못 함, 두 색인이 같을 뿐, 완전 독립이 아닐 수 있음"이라고 쓴 것은 정확. 단 AIP 403 응답 자체는 quarantine에 기록이 없어 내가 검증하지 못했다(UNKNOWN, 작성자 노트에 의존). "charged defects"를 산소 공공으로 옮기지 않았고, yaml의 "Planar"를 쓰지 않았음.
- 초록 문구 일곱 개 대조: 항목 4의 "consistent with", "structural buffer, enabling endurance and retention", "1 V memory window", 항목 5의 "without resolvable changes in phase composition", "directly visualize", "no systematic phase transformations or irreversible ferroelastic switching", "redistribution of pre-existing charged defects … charge accumulation … later by defect generation" 모두 일치.

## 4. 동축·국소 식 독립 재유도

- **종합 6번(면밀도 상쇄 비)**: 설정 — 채널 반경 r0(안), 게이트 Rg = r0(1+x)(밖), 면전하 σk가 rk = r0(1+uk x). 채널 쪽 전계 고정 가정에서 ΔVth = −Σ(σk rk/ε) ln(Rg/rk). 순이동 0 조건을 sympy로 풀면 |σ2/σ1| = ln(1+x)/{(1+ux) ln[(1+x)/(1+ux)]} (HTML 식과 **차이 0**, x→0에서 1/(1−u), u = 1/2에서 2). 수치: x = 1/4, 1/2, 1에서 1.8826, 1.7791, 1.6063 (HTML 1.88, 1.78, 1.61). 단위길이당 λ 비 = ln(1+x)/ln[(1+x)/(1+ux)]: 2.118, 2.224, 2.409 (HTML 2.12, 2.22, 2.41). 전하를 손실 없이 표면에서 가운데로 옮길 때 이동 비 ln[(1+x)/(1+x/2)]/ln(1+x): 0.472, 0.450, 0.415, 평판 0.5 (HTML 0.47, 0.45, 0.41–0.42). 부호·방향(채널 안, 게이트 밖, 양전하는 ΔVth 음)과 단위(C/m²·m / (F/m) = V) 정합.
- **항목 2 단일 유전체**: |ΔV| = (σ rs/ε) ln(1+h/rs)이며 평판 대비 ln(1+x)/x = 0.893, 0.811, 0.693 (HTML 0.89, 0.81, 0.69).
- **항목 3 환산**: 같은 이동을 주는 계면 전하는 평판의 x/ln(1+x)배 일치(위 식에서 u = 0).
- **항목 4 Supp. Table 4**(εL 3, εH 20, 두 층 두께 t): 낮은 ε 층 안쪽 전압 점유 0.891/0.904/0.919, 최대 전계/(V/2t) 2.00/2.23/2.65, 바깥쪽 0.845/0.825/0.796, 1.85/1.91/1.96, 높은 ε 층 0.240/0.223/0.199(안쪽 배치), 0.348/0.430/0.589(바깥쪽) 전부 일치. 평판 극한 0.870, 1.74, 0.261도 일치.
- **항목 5 속박 전하 식**: 반경 방향 P 일정이면 ρb = −∇·P = −P/r, Gauss r·D = Q′/2π, E = (Q′/2πr − P)/ε. V = 0에서 Q′/2π = P(b−a)/ln(b/a)이므로 E(r) = (P/ε)[(b−a)/(r ln(b/a)) − 1] (HTML 일치). (b−a)/a = 0.5에서 안쪽 +0.2332, 바깥쪽 −0.1779 P/ε (HTML +0.233, −0.178). M1: ⟨E²⟩ = (σ/ε)² u(1−u), 균일 1/12, 가운데 1/4 → 1/3, 임계 깊이 (1−√(2/3))/2 = 0.0918 (HTML 9.2 %), Supp. Table 5의 12u(1−u), 첨두 비 1/(2max(u,1−u)) 일치. 1 MV/cm에 3.3×10¹³ cm⁻²(ε = 30), 10¹² cm⁻²에서 0.030 MV/cm 일치. M3의 N* = ln[fw Na/(A Nw)]/(1/Nw − 1/Na) = 7.32×10³, 재결합 분율 0.146 % 일치. 통계: 139개, 0.06과 0.20 일치.
- **항목 4 식**: Neff = 6.24×10¹² × C(µF/cm²) × ΔV, 이항 상한 63, 26, 4.95 %, 0.31 eV, 17 %/decade, 필드비 6.67 일치.
- 동축 기본식 Ei = Q′/(2πεi r), ΔVi = Q′/(2πεi) ln(rout/rin)의 방향(내측 도체 양전하 → 바깥쪽 전위 하강)과 적용 조건(같은 Q′, 층 내부 체적 전하 없음, 축방향 균일)이 모든 곳에서 같게 적혀 있으며, 평판 식은 평면인 항목 2와 "평행판을 가정한다고 적은" 항목 5 M1에만 사용됨(CLAUDE.md 원통 기본 규칙 준수).

## 5. Minor (파일·문장·근거·수정안)

- **m1. i1 제목, F3, report_head 요약 (1)·표 1행, report_tail 6번 EVIDENCE·모순표 1행**: "부호도 바뀝니다/2.18에서 0.58/ conservative at 0.6"의 귀속. 근거: 이 값들은 저자 보고가 아니라 이 보고서의 균일 선(반무한, blocking 음극, σres = 0, f = 1, 두 온도 점 fit) 계산이고 저자 집단 값(2.1–2.3, 최대 2.33)과 다르다. 재실행으로 계산 자체는 재현됨. 수정안: 문장 안에 "이 보고서의 균일 선 재계산에서" 또는 "in this report's uniform-line recalculation"을 붙이고, 모순표 1행의 "in simulation"을 같은 방식으로 한정.
- **m2. report_head 요약 (2), report_tail 5번**: "Vth는 약 17–40 ms 뒤에 읽힙니다"를 요약에서 가정 없이 서술. 근거: sweep 범위·방향·Vth 위치가 원문에 없고(그림 4b 축은 −2~2 V이면 같은 Vth가 약 37–55 ms, 그림 4에 상·하 화살표), 17–40 ms는 "−1~2 V 한 번 상향"의 값. 제목의 "100 ns는 Vth 판독의 지연이 아님"은 어느 가정에서도 성립. 수정안: 요약에 "한 번의 선형 상향 sweep을 가정하면 수십 ms(17–55 ms, 범위 가정에 따라)".
- **m3. report_head 요약 (2), i2 F7, 종합 모순표 2행**: "무 stress 대조군이 없으며". 근거: 원문에 보고가 없을 뿐 수행하지 않았다는 증거는 없음(원문 control·drift 검색 0건). 수정안: "원문에 보고된 무 stress 대조군이 없다"로 통일(UNKNOWN 목록은 이미 적절).
- **m4. i3 F4**: "두 그림에는 10 krad 측정점이 없고". 근거: 그림 4d에는 10 krad 측정 I–V가 있음. 수정안: "그림 6e·6f에는 10 krad의 Not/Nit 추출점이 없고(그림 4d에는 측정 곡선이 있음)".
- **m5. i3 F3, report_head 요약 문단, report_tail 2(a)**: "−14 %(그림에서 재현되지 않음)"를 항목 1 F1(본문 대 그림의 직접 불일치)과 같은 목록에 둠. 근거: 항목 3은 접선 위치 추정(−28 V, −8.7 %)에 의존하는 파생 판독이며 Vth 정의(최대 gm 접선)의 재현이 안 되는 상태. 수정안: "근사 판독으로 −9 % 안팎, 인쇄 −14 %는 확인하지 못함(원인 UNKNOWN)"으로 낮추고, 종합 2(a)에서는 "직접 불일치"와 "확인하지 못함"을 구분.
- **m6. i1 F2, report_tail 2(c)**: 원문 권고 "same side of the solvus … or an activation energy that accounts for the solvus"의 앞 절만 반박. 근거: 원문이 둘 중 하나를 요구하는 선택 문장이고, 작성자가 인용한 엄격한 조건(결론의 "neither failure mode nor dissolved fraction change")도 함께 있다. 용해 온도 310/460 °C는 150–300 °C 자료를 벗어난 외삽(HTML에 표기됨). 수정안: "결론이 자료보다 넓다"를 "앞 절의 문구가 자체 사례를 포괄하지 못한다"로 바꾸고 선택지 표기.
- **m7. i1 F4·Supp. Table 1 C7**: 0.5 wt% 200 °C 예측비 0.88. 근거: 원문은 집단에서 "within about 10 %"라 쓰므로 균일 선 값 0.883(−11.7 %)은 원문 값이 아니라 이 보고서의 계산임을 한 줄 명시. 수정안: "(균일 선 계산; 원문 집단은 약 10 % 이내)".
- **m8. report_tail 모순표 3행·i3 DOE 명명**: "부분 결합과 완전 결합 비율이 구별되지 않음". 근거: 원문의 fully coupled 모델(β = 1, λ = 1)은 총합이 선형이라 60 krad에서 실패하며(i3 F1), 구별되지 않는 것은 β < 1 모델 안의 λc 0.45–1. 수정안: "λc 0.45–1이 구별되지 않음".
- **m9. 이전 호 교차 참조(W45·W46)**: i2 "W45 item 5, W46 item 5", i3 "W45 item 4, W46 item 2", i4 "W46 item 4", i5 "W45 item 3"은 검수 입력에 해당 호가 없어 확인하지 못함(UNKNOWN). W47 참조는 확인: W47 item 3(AlScN) 10년 retention, item 4(BTI 온도 차), item 5(HfO2 CTL 단일막 기준 값), item 2(4 K HZO, Al2O3 1 nm, Ti/Au 상부 전극, 원인 가설 나열)가 w47/sections와 일치.
- **m10. 머리말 상태 표기**: "독립 검수 전/before independent review"가 head 곳곳에 있음. 검수 반영 뒤 상태 문구(요약 Evidence level 줄, "검수 상태" 문단, 표지)를 한 번에 갱신하고 발행일(2026-12-26)과 시스템 날짜(2026-12-25) 불일치 설명은 유지.

## 6. 요청 항목별 요약

| 요청 | 결과 |
|---|---|
| (1) 항목 1 불일치 주장 | 전부 확인. 그림 10b 17/22 대 평균 64.5(0.26/0.34), 본문 0.6, Blech 936, n 항등(반무한), 외삽표 솔버 재실행 일치, 10 % 이내는 상쇄(균일 선), AI 고지 III.F 7쪽. 과장 없음, 귀속 보강 m1, m7 |
| (1) 항목 2 | 전부 확인. 24–34 mV, 69 mV, 2.0 대 0.76–0.90 V, 85 °C만 직접 비교, 11 대 1.8–3.24, 28 %(1 s 점 확인). 17–40 ms는 가정(m2), 대조군은 "보고 없음"(m3) |
| (1) 항목 3 | 합 규칙·λc 0.45·Cox 7.6 %·6e/6f·GS peak 2.1–3.6 확인. −14 %는 약한 쪽(m5), 10 krad 문구 정정(m4), 임계 λc 재유도 일치 |
| (1) 항목 4·5 | 초록 밖 사실 없음, planar/volatile-like 미이관, 항목 5 날짜 서술 정직(OpenAlex 직접 확인, AIP 403은 검증 불가). 항목 4는 M1 |
| (2) 동축 식 | 종합 6번 식·수치 차이 0, 항목 5 −P/r 식·표 일치, 항목 4 표·항목 2 계수 일치 |
| (3) 종합 교차 연결 | 항목 근거 안. "크기 부족" 표는 "법칙이 아니라 비를 계산하라는 근거"로 한정, 반대 방향(2, 3 GS) 사례와 모델이 핵생성에서 끝난다는 점을 명시. 3D NAND 직접 항목 없음 서술은 정직(검색 범위 한정 문구 포함) |
| (4) 한·영 대응 | 짝 문단 숫자 토큰 대조에서 실질 차이 없음(차이는 "항목 1"/"item 1", 첨자 표기). 의미 불일치는 찾지 못함 |

## 7. 수정 후 재검수 요청 범위

1. M1(항목 4 제목·head 요약 (4)·claim card·tail 5번·모순표)을 조건 문장으로 고친 뒤 해당 줄만 재확인.
2. m1–m8 문구 수정(수식·수치 변경 없음).
3. m10 상태 문구는 최종 승인 단계에서 일괄 갱신.
4. 본 검수가 확인하지 못한 것: AIP 403·Nature 503의 현재 응답, W45·W46 참조, 인용 문헌 원문, 저자 코드(미공개), 항목 2·3의 소자 수·산포(원문에 없음).
