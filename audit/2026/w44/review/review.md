# W44 초안 독립 검수 (검수일 2026-12-03, 대상 HTML 미수정)

## 판정 요약
| 대상 | 판정 | BLOCKER / MAJOR |
|---|---|---|
| 항목 1 | FAIL | 0 / 2 |
| 항목 2 | FAIL | 0 / 2 |
| 항목 3 | PASS (초록 수준·자체 유도에 한함, MINOR만) | 0 / 0 |
| 항목 4 | FAIL | 1 / 4 |
| 항목 5 | FAIL | 1 / 3 |
| 종합·머리말 | FAIL | 0 / 3 (항목 오류 전파 별도) |
| 날짜(5 DOI) | PASS | 0 / 0 |
| KR/EN 대응 | 수치 PASS, 전문 의미 일치 UNKNOWN | - |
| **전체** | **FAIL** | 2 / 14 |

검산 코드와 출력: review/verify_independent.py, review/verify_independent_out.txt (새로 작성, sympy 1.14.0 + 표준 라이브러리, python -I -B).
작성자 검산 스크립트 6개(i1–i5, synth) 재실행: 모두 exit 0, 저장 출력과 diff 0줄(재현성 확인일 뿐 물리 검증 아님).
위치의 Ln은 w44/sections/ 해당 HTML의 줄 번호(KO 줄 기준, EN은 보통 다음 줄).

## 항목 4 (RTN jitter) — FAIL

**4-B1 BLOCKER. 식 (12)(13) 조판 오류 주장은 사실이 아님.**
- 위치: i4 L36–37(변수), L38–39(D3), claim card CONTRADICTING DATA(L100), report_tail QC "항목 4 (3)"(L99–100).
- 근거: PDF p.14를 렌더해 보면 식 (12)(13)은 분모가 BW_PLL·t_delay인 적층 분수 log(1/(BW_PLL·t_delay))이다. 두 번째 읽기로 PyMuPDF 벡터 선을 확인했고, 두 식 모두 "BW·t_delay" 폭의 분수선(x 381.7–438.8, 374.4–431.4)이 있다. 선형 표기 "1/BWPLL ⋅ tdelay"는 본문 인라인 문장과 텍스트 추출본에만 있다. 원문 식은 차원상 정상이다.
- 수정: "식 (12)(13)이 s²" 서술, D3, QC (3), card 문장을 삭제하거나 "본문 인라인 문장의 선형 표기는 식 (12)(13)의 분수로 읽으면 된다"로 교체. 원저자에 대한 거짓 오류 지적이므로 게시 전 필수.

**4-M1 MAJOR. F1의 1.5배/150배: 산술은 맞으나 그림이 둘 다 기각.**
- 위치: i4 L44–45, DOE arm C와 falsification, card, tail L99.
- 근거: 재계산 ln1000/ln100=1.5, 연속 조건 상수 20, 2000, 비 150(일치). 그러나 Fig. 9 렌더 판독(근사): absolute plateau 1 GHz 약 1.8–2.1e-4, 0.1 GHz 약 6.6e-3–1e-2, 비 약 31–50. period plateau 1.665e-5/1.365e-5 = 약 1.22(식 (13)의 1.5도 아님). 보고서 자신의 반증 조건("1.5도 150도 아니면")이 이미 충족되어 있다.
- 추가 누락: Fig. 5의 PLL absolute는 N 약 100–200에서야 약 6.5e-3 plateau에 접근하며 Fig. 9의 0.1 GHz 곡선과 비슷하다(본문은 1 GHz, 약 10주기). Fig. 5 period plateau(약 1.37e-5)는 1 GHz 쪽과 맞는다. 원인은 UNKNOWN.
- 수정: 그림을 읽고 비를 "그림 판독 근사"로 제시, "period는 두 경로 모두 1.5로 자기일관" 서술에 그림 1.22 병기, Fig. 5/9 불일치 기록. "그림 미열람"을 유지하려면 F1의 자기일관 판정을 UNKNOWN으로 낮출 것(권장하지 않음, PDF가 있음).

**4-M2 MAJOR. inverter filtering의 반대 데이터 누락, F3 추정이 불완전.**
- 위치: i4 SOURCE_REPORTED (iv) L7–8, F3 L48–49, card L100("명시적 반대 데이터 없음"), tail L99 (5).
- 근거: Fig. 6(p.9)에서 c2c jitter는 τ가 1 µs에서 100 ps로 빨라질수록 단조 증가(VCO 약 2e-9에서 3e-5). Fig. 8(a) VCO absolute는 τ가 빠를수록 감소(filtering과 방향 일치), Fig. 8(b) PLL은 약 0.3 ns에서 극대. p.11 본문의 "10 ps에 접근하면 VCO·PLL 모두 감소"는 Fig. 6과 방향이 맞지 않는다(100 ps까지만 모사). 축은 1e-10부터 시작(보고서의 UNKNOWN 해소 가능).
- 수정: "100 ps 이상 경향에 근거"를 지표별로 나눠 쓰고 Fig. 6을 경쟁/반대 데이터로 기록.

**4-M3 MAJOR. D11 부호.**
- 위치: i4 L59–61(D11), i4_checks [8c].
- 근거: 부호 있는 Q′(같은 보고서 항목 2의 V_FB 식 관례)로 독립 유도하면 ΔV_FB = −Q′ ln(r_g/r_t)/(2πε). 전자(Q′<0)는 V_FB를 올린다. 보고서 식은 +이고 Q′를 크기로 정의하지 않았다.
- 수정: 음부호를 넣거나 "Q′는 전자 선전하의 크기"를 명시. 미분 부호도 함께 정정.

**4-M4 MAJOR. 회로 경향 등급 B 부적정.**
- 근거: 시뮬레이션 단일 출처, 저자도 정성적이라 밝힘, 보고서 검산은 설계값 산술뿐, 위 그림 간 불일치와 filtering 직접 모사 부재. "문헌 + 같은 영역 계산"의 계산이 경향 자체를 재현하지 않는다.
- 수정: C. 머리말 "B는 두 가지"와 표 갱신.

MINOR: (a) D5/F5의 "Fig. 8(a) window = 가장 느린 trap τ": Fig. 8의 τ축은 1e-7까지다. 기본 분포(Fig. 5) 진술로 바꿀 것. (b) T가 발진 주기와 온도(DOE arm N, 경쟁표)에 중복. 온도는 T_K 등으로.

PASS 확인: 회로·W/L·10 GHz·0.5 V·0.25 V·1/10 BW·약 1 ns·Ngspice-42·trap 1개/nMOS·5 mV·τ 100 ps–1 µs·조화평균·t_min 규칙·α 약 2·식 (7)(9)(11)·10 ps·10/100 cycles·online 2026-10-30. D1, D2, D4, D9(25/75/7.5 %), D10(0.953/0.811/0.693), F2, F4.

## 항목 5 (reprogram, SONOS) — FAIL

**5-B1 BLOCKER. "2nd program이 빈 자리를 다시 채운다"는 원문과 반대.**
- 위치: i5 SOURCE_REPORTED L9–10, New(source claim, 따옴표 인용문 포함) L19–20, causal chain L23, 자체 도식 desc/텍스트 L30, L54, claim card L121. 종합의 trap-depth filter 서술도 점검.
- 근거: Sec. 3 본문 "While nDTL increases, nSTL does not increase significantly after the charge loss during the interval", Fig. 9 캡션 "during the 2nd program, the majority of the charges are trapped into DTL". 원문은 "replenishment of charge"라 쓰며 STL 빈 자리의 재충전이 아니다. Fig. 9 렌더 근사 판독: STL(reprogram) 약 4.5e18에서 interval 후 약 3.0e18, 최종 약 3.7e18(one-shot 약 4.6e18). DTL 약 2.2e19에서 2.4e19. R_Deep 약 0.866 대 0.828. STL이 원래대로 채워지면 약 0.842로 이득이 대부분 사라진다.
- 수정: "interval에 주로 STL에서 손실, 2nd program의 보충 전하는 대부분 DTL로 포획되어 STL은 크게 회복되지 않음"으로 전부 교체. 따옴표 문구는 원문에 없으므로 인용 부호 제거.

**5-M1 MAJOR. "측정 calibration은 한 조건/한 점" 오류.**
- 위치: 제목 L2, 등급 L5–6, UNKNOWN L14–15, EVIDENCE L122, Change vs archive L133, report_head L33, report_tail L17–18, 대조표.
- 근거: Sec. 2.1과 Fig. 3은 [14] 측정(두 직경, Vth–VPGM)과 모델을 비교한다(그림의 치수는 Table 1과 다름, rCh/tTOX/tCTL/tBOX = 22/6/6/6, 42/6/6/6 nm). Fig. 7은 PV7·25 °C의 시간 계열이지 한 점이 아니다.
- 수정: "program 모델: Fig. 3(두 직경, 문헌 측정, Table 1과 다른 치수); charge-loss 모델: Fig. 7(PV7, 25 °C 시간 계열); R_Deep 실측 없음".

**5-M2 MAJOR. 원문 식 (8) 결함 미지적, 등급 B 근거 약화.**
- 위치: 등급 L5–6, "Checks of reported numbers" 표, CONFIDENCE card, 머리말 등급 설명.
- 근거: 인쇄된 n_STL = n_STL,initial − Σ n_t(0)·exp(−e_n t)는 t=0에서 0이 된다. 물리적으로는 initial − Σ n_t(0)(1 − exp(−e_n t)) 또는 Σ n_t(0)exp(−e_n t)여야 한다.
- 수정: 원문 불일치로 기록. "식 내부 일관성 B"는 검산한 항목(Eq. 1, Table 3 산술)으로 한정하거나 C. MINOR: 부록 식 (10)의 전자 부호(∇²φ = +qn/ε, φ가 전자 에너지가 아니면)도 확인 표기.

**5-M3 MAJOR. 식 (6)의 경계조건이 보고서 동축 계산과 다른데 미공개.**
- 위치: i5 L62–70, 도식 L30–44, 머리말 "식 (6) 일부 조판 UNKNOWN".
- 근거: 렌더 PDF에서 C가 읽힌다. C = q n ε_TOX/(2ε_CTL² α)[r_TOX² ln(r_CTL/r_TOX) − ½(r_CTL² − r_TOX²)(1 + 2(ε_CTL/ε_BOX) ln(r_BOX/r_CTL))] − q n r_TOX²/(2ε_CTL), α = (ε_TOX/ε_BOX)ln(r_BOX/r_CTL) + ln(r_TOX/r_f) + (ε_TOX/ε_CTL)ln(r_CTL/r_TOX). 독립 Poisson 해(내측 등전위 r_f = 20 nm, 20–33 nm를 ε_TOX로 취급)와 상대차 1e-16으로 일치한다. 보고서는 28 nm(채널 표면)를 전극으로 둔다. 20 nm 조건(보고서 가정 유전율)에서는 TOX field 1.052/0.893 MV/cm(보고서 1.861/1.579), zero 반경 34.87 nm(36.24), 채널 쪽 유도 전하 29 %(52 %). "r 항의 형태가 같다"만으로는 식 (6) 확인이 아니다.
- 수정: 원문 경계(r_f, 채널을 유전체로 통과: 이 해석은 ENGINEERING_INFERENCE)를 명시하고 두 경계의 수치를 병기. 어느 경계가 맞는지는 채널 상태에 의존.

MINOR: (a) 식 (4)의 계수는 PDF에서 β√F_n으로 분명히 보인다. "소실/UNKNOWN" 삭제(값은 UNKNOWN 유지). β가 PF 계수와 SEF 지수에 중복. (b) Table 1(Rf 20, tChannel 8, tTOX 5, tCTL 6, tBOX 8, LWL 22 nm)은 렌더로 확인됨. "extraction order" 단서 제거 가능. (c) BOX쪽 CTL field는 −0.641(보고 −0.642), εr=4 PF 저하는 0.379 eV(보고 0.380). (d) Table 4 단위: 인쇄 단위로는 V·cm²(PASS)이나 부피를 면적당 값으로 읽는 대안도 있으므로 "cm^-3 표기 오류"로 한정. (e) "W41 item 1 same laboratory": 공저자 1명(Shin)과 동일 소속(SNU ECE/ISRC, Integra) 근거를 명기하거나 "공저자·소속 중복"으로. (f) "그림 미열람" 때문에 비운 값(Fig. 12 R_Deep 약 0.823/0.826/0.833, n=2/3/4; Fig. 10 약 0.822–0.875, 근사)은 읽을 수 있다. (g) fulltext_notes_S5/sources.yaml의 "Table 1 미사용", "10 s" 기록이 낡음.

PASS 확인: Eq. 1(5.765e18, −3.9 %), R_Deep 정의, tPGM=tVerify=10 µs(본문과 Fig. 8), ISPP 10 V·600/200 mV, Table 2, Table 3과 산술(+35.8 %, −33.3 %; +3.9 %, −25.9 %), −16.7 %/−19.6 %, calibration 서술 불일치(초록·서론·결론), 11/12, C_NG 2.558e-17 F, 전자 43.11/28.74, 1045/179, 28 nm 조건의 수치(위 반올림 제외), planar 1.651, 비 1.127/0.956, 5.9e-17·1.7e-7·0.020.

## 항목 2 (FeFET) — FAIL

**2-M1 MAJOR. short-circuit 잔류 field 식이 적힌 조건에서 틀림.**
- 위치: i2 L41(식), L42–43(result 4 (ii)).
- 근거: "full compensation, no GBL, y = t_F/r1"의 short circuit에서 IL이 없으면 정확해는 Eε_F/P0 = t_F/(r ln(1+y)) − 1, 즉 y(1/2 − u) + O(y²), u=(r−r1)/t_F. r1에서 +0.097(y=0.2), r2에서 −0.086이다. 보고식 −(r−r1)/r1은 0과 −0.2. 보고식은 flat band(Q_ch=0)의 field이며 V_G = 0.0177 P0r1/ε_F로 short circuit이 아니다. 작성자 i2_checks [6]은 IL 두께 w를 고정한 채 y만 0으로 보낸 전개다(y·ε_I/ε_F ≪ w에서만 성립). t_IL/t_F를 고정하면 1차 오프셋은 (y/2)·f, f=(t_F/ε_F)/(t_F/ε_F + t_I/ε_I)이다(t_I/t_F=0.25, ε_F=25, ε_I=3.9에서 f=0.38). 안쪽 영역의 field는 P와 같은 방향이므로 "분극 반대 방향 잔류 depolarization field"는 전 영역 서술로는 틀림.
- 수정: Eε_F/P0 = −(r−r1)/r1 + (y/2)f + O(y²)와 IL 조건을 쓰고 부호가 FE 안에서 바뀜(적분 0에 가까움)을 서술. 결과 4(i) 잔류 MW 1 − ln(1+y)/y는 PASS.

**2-M2 MAJOR. 제목이 초록을 넘는 단정.**
- 위치: i2 L2. "주입 쪽이 더할지 뺄지를 결정, 동축 cell이 균형을 이동".
- 근거: 초록은 gate 쪽 우세는 일관 확대, channel 쪽 우세는 "경쟁"(부호 미정)이다. 동축 이동은 보고서의 조건부 추론이고 초록은 원통형을 주장하지 않는다.
- 수정: "gate 쪽은 확대, channel 쪽은 경쟁(초록); 동축 효과는 이 보고서의 추론".

MINOR: "전자가 완전 보상"은 한 P 상태에만 해당(반대 상태는 hole). |σ|=Pr를 유지하며 Pr가 커지면 부분 보상이므로 "full compensation" 부등식의 문구 정리. "초록은 hafnium 기반이라고만"은 과귀속(초록은 hafnium NVM 연구에 도움이 된다고만 함).
PASS: 초록 SOURCE_REPORTED와 50 % 초과의 AI 라벨, ρ_b=−P0/r와 총 bound charge 0, V_FB 두 식의 부호와 planar 극한, 부호표, leverage 급수와 순서 조건, 경계 field 비(독립 난수 격자 min 1.016>1, max 0.988<1), planar ΔPr 조건.

## 항목 1 (HCI program) — FAIL

**1-M1 MAJOR. W43 항목 3을 "계수 자체의 측정"이라 함.**
- 위치: i1 L94(Change vs archive; EN "measured the silicon impact-ionization coefficient itself").
- 근거: 발행본 W43 항목 3 제목은 광학 측정의 impact ionization 입력 물리 benchmark, "field-driven 결과 아님". α(E) 계수 측정이 아니다. 이번 호 tail 대조표(rate의 광학 측정)와도 모순.
- 수정: "광학적으로 측정한 impact-ionization rate/yield(field 구동 아님)이며 α(E)의 직접 측정이 아님".

**1-M2 MAJOR. 온도 계수 부호 하나로 disturb 메커니즘을 판별한다는 경계·반증에 경쟁 요인 누락.**
- 위치: i1 L59–60(boundary a), L71(DOE), falsification (a), L88; tail L73–74(P2 "temperature sign separates"), W44-H1.
- 근거: floating boosted channel에서 impact ionization의 seed carrier(생성 전류, BTBT/TAT 누설)와 channel potential·전도, hot carrier 에너지 분포가 모두 T에 의존한다. 따라서 순 disturb의 dT 부호는 음이 아닐 수 있고, 양의 부호만으로 impact ionization을 기각할 수 없다. 발행본 W40 항목 4도 HCI 온도 부호를 대조 사례로만 다룬다.
- 수정: seed 전류를 별도 측정/통제(CSL·BL 전류 또는 주입 seed 일정 조건), channel potential 온도 의존 보정, 판별은 T 부호 + hold time + field step 의존의 결합으로. 기각 조건 (a)를 그에 맞게 수정.

MINOR: "W40 cryogenic CMOS HCI item"에 번호(항목 4) 누락. "logic transistors"는 부정확(180 nm NMOS, cryogenic ROIC 맥락). D가 disturb 지표와 확산계수에 중복.
PASS: 초록 문장과 46.3 %, 37.3 %(FN baseline), 실험 검증 future work; L=0.6218/0.4668, δ=L/(b+L) 역대입, Supplementary Table 1 값, u(L)≈5.4e-4/4.6e-4, escaped fraction 닫힌식=수치적분, 동축 급수와 planar 극한.

## 항목 3 (비수직 식각) — PASS (한정)
- 독립 유도: 3층 g→1, c1>0(난수 3000조), |∂ln g/∂ln r0| 단조 감소, skew 2ρ tanθ, ∂θc/∂ρ<0, dlnC′/dln r0→1, 불확도 편미분 일치. 초록 SOURCE_REPORTED와 "accurately predicted"의 AI 라벨 적정.
- MINOR: Crossref에 현재 vol. 55 issue 12, pp. 11372–11382 배정(보고서 "미배정"; 조회일 명기). 제목 "which geometric penalty actually grows"는 데이터가 아닌 이상 모델 결과이므로 "in an ideal model" 한정. W43 비교의 "breaking condition으로만 언급"은 전수 확인 못 함(UNKNOWN).

## 종합·머리말 — FAIL

**S-M1 MAJOR. 중복 검사 QC 기록이 사실과 다름.** report_tail L91 "five DOIs and titles were not found in the used-source ledger or any branch". nand-ops/used_sources.md L38–39에 S1(10.1088/1361-6641/aeb1e8)과 S5(10.1007/s10825-026-02599-0)가 W44 후보로 기재되어 있고, S1은 origin/main audit/2026/w41(fixlog.md, rejected.md, sources.yaml, scripts/selfcheck.py)에도 있다. S2–S5는 branch hit 없음. 수정: "발행 호에서 사용된 적 없음; ledger에는 S1·S5가 미사용 후보로, audit/w41에는 S1이 기록됨".

**S-M2 MAJOR. 보충 표 3, 4와 종합 검산 표가 없음.** i4 L38–39 "full script output in Supplementary Table 3", i5 L62–67, L135–136 "Supplementary Table 4 [5a][6], every checked number"가 참조하나 HTML에는 Table 1(i1 L97), 2(i3 L41)만 있다. tail L30의 종합 검산 표도 "첨부 대상"일 뿐. 수정: 조립에 포함하거나 참조를 저장소 파일 경로로 교체.

**S-M3 MAJOR. 항목 오류의 전파와 등급.** "one measured calibration condition"(head L33, tail L17–18, 대조표) = 5-M1; "temperature sign separates"(P2) = 1-M2; 항목 4 QC (3) = 4-B1; 항목 4 요약 "faster traps contribute little"은 Fig. 6 한정 필요 = 4-M2; B 등급 두 건은 4-M4, 5-M2에 따라 재평가. 항목 5 QC 목록에 식 (8) 추가, 항목 4 QC에 Fig. 5/6/9 불일치 추가.

MINOR: 기호 banner(head L26–27)는 "T는 항목 4에서 발진 주기, 다른 항목은 온도"라 하나 항목 4도 온도에 T를 쓴다. D(항목 1), β(항목 5) 중복 누락. "Figures not read" 배너는 작성 상태로는 일치하나, 그림 판독이 판정을 바꾸므로 보완 후 갱신.

PASS: full text 2 / abstract 3, 목표 미달 표기, archive_gap 1, 사후 작성(2026-11-20 / 12-03), 검수·render PENDING 표기, 항목 간 비교를 구조적 유비로 한정, Weibull 미생성, PUBLISHED 주장 없음. 보충 표 1, 2 번호·참조 일치.

## 날짜 — PASS
Crossref 재조회(2026-12-03): S1 online 10-26(print 10-01, accepted 10-08), S2 10-28(69(12) 222401), S3 10-31, S4 10-30, S5 07-07(print 2026-08, 25(4) 146). sources.yaml과 일치. W41 참조 10.1007/s10825-026-02647-9 online 09-29.

## KR/EN
309 쌍의 숫자 multiset 비교에서 차이 39건은 모두 단어/숫자 표기 차이. 수치·부호의 명백한 모순은 발견 못 함. 부정문을 포함한 전체 의미 동등성은 전수 판정하지 못해 UNKNOWN. 위 BLOCKER/MAJOR 문장은 KO·EN 동시 수정 필요.

## UNKNOWN 목록
1. S1–S3 본문·그림·식(초록 수준만). S1 출판사 페이지는 이번 검수에서 새로 받지 않고 저장 Crossref 기록으로 대조.
2. S4, S5의 인용 문헌([33], [34], S5 [14] 등) 원문.
3. 그림 판독값은 렌더 육안 근사(수치 데이터 아님). Fig. 5/9 불일치의 원인.
4. render/PDF, 자체 도식의 화면 배치.
5. archive 대조는 로컬 사본 기준(원격 갱신 안 함). W43 taper 언급 "only" 여부 전수.
6. 중복 검사가 2026-11-20 시점 ledger 상태에서 어땠는지.
7. "창 안 직접 후보는 모두 유료/차단"이라는 검색 완결성.
8. KR/EN 전문 의미 동등성.

## 게시 전 최소 수정 순서
5-B1, 4-B1, 5-M1, 5-M3/5-M2, 4-M1/M2/M3/M4, 2-M1/M2, 1-M1/M2, S-M1/M2/M3, 이후 재검수.
