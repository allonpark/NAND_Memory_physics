# W52 독립 검수 (review.md)

검수자: Sonnet 5.5 (Writer는 opus와 별개 모델). 대상: sections/i1~i5.html, report_head.html, report_tail.html (검수일 2026-12-29). 대상 파일은 수정하지 않았고, 이 파일 외에는 쓰지 않았습니다. 원문(quarantine w52-s1..s5)은 비신뢰 데이터로 취급해 python -I로만 읽었습니다(s1, s2의 "pdf"는 실제 HTML). 저장소 lint는 스크래치패드의 모의 저장소 사본(work/repo 사본 + w52 합본)에서 돌렸고 저장소는 건드리지 않았습니다.

## 종합 판정: FAIL (blocker 0, major 3, minor 9)

물리와 수치는 독립 재계산으로 거의 모두 일치했습니다. 고칠 곳은 제목의 조건, DOI 문자열, i2의 초록 밖 사실(참고문헌 목록)에 한정됩니다. 지난 세 주(W50 M1, W51 M1·M2)에서 반복 지적된 "본문의 조건이 제목에서 빠짐"이 이번에도 i2, i3, i4 제목에서 재현되었고, W51 M3의 "W49 항목 4 DOI 재게재"도 그대로 남아 있습니다.

| 항목 | 판정 | 비고 |
|---|---|---|
| i1 (s1, abstract_only) | PASS (minor만) | m1 |
| i2 (s2, abstract_only) | FAIL | M1(제목), M2(DOI), M3(참고문헌 사실), m6 |
| i3 (s3, 전문) | FAIL | M1(제목) |
| i4 (s4, 전문) | FAIL | M1(제목), m5 |
| i5 (s5, 전문) | PASS (minor만) | m2, m3, m4, m8 |
| head/tail 수치 일관성 | PASS | m7, M3 전파(참고문헌 문장) |
| 원통 coaxial 기본 전제 | PASS | planar E=V/t 대체 없음, 평판식은 단위 점검과 대비용으로만 사용 |
| 근거 라벨과 등급 | PASS | abstract-only는 C 이하, 타 소자→VNAND는 D, EXTRAPOLATION_ONLY 표기 일관(m8만 권고) |
| 날짜 규칙 | PASS | s1 Accepted Manuscript이고 VoR 날짜가 다를 수 있다고 5곳에 명시, arXiv 시각 3건 재확인 |
| KO/EN 대응 | PASS | lint 400/400, 숫자 차이는 표현 차이(항목 번호, "4배" 대 "four" 등) |
| 누출 | PASS | 아래 참조 |
| 저장소 lint (합본 모의 실행) | doi-duplicate FAIL, 차단 3종 PASS | M2 참조 |

## Blocker

없음.

## Major

### M1. 제목에서 본문의 조건이 빠짐 (synth_notes 3번을 major로 올려야 한다는 판정)
- 판정: 올립니다. 근거는 W50 M1, W51 M1·M2, W51 m2·m7이 모두 같은 유형이며 같은 기준(본문에 있는 조건이 제목이나 요약에서 빠졌거나 문구가 본문보다 강하면 FAIL)을 적용해 왔기 때문입니다. 아래 세 항목은 본문과 head/tail에는 조건이 있는데 제목에만 없습니다.
- i3 제목: "bottom dielectric isolation raises the flip threshold most for strikes below the channel"만 있습니다. 본문 F7은 (a) 기판 타격의 > 0.1, > 0.2는 하한(5.7배, 7.3배 "이상")이고 (b) Table I에서 GAA-BDI가 산화막을 넣으면서 punch-through 방지 도핑을 뺐으므로 산화막 효과와 도핑 효과가 분리되지 않는다고 적습니다. head (3), tail 종합 5, DOE 팔 E에도 있습니다. 제목에만 없으며 이것이 이 항목에서 주장을 가장 크게 바꾸는 조건입니다. 수정안: "...bottom dielectric isolation (which also replaces the anti-punch-through doping) raises the flip threshold at least 5.7–7.3-fold for substrate strikes (lower bounds)...".
- i4 제목: "a real leaky PZT film fails the 'peak moves only slightly' test"라고 일반 문장으로 씁니다. 본문 F2는 이것이 양의 쪽, 1.06 kHz에서만이고(음의 쪽은 1.6배 이동) 진폭 부족이 원인일 수 있다고 적으며 tail 종합 2와 원문 불일치 목록 (2)에도 있습니다. 수정안: "...fails on its positive side at 1.06 kHz (sweep amplitude may be too small)...". head (4)에도 PZT 단서가 없으니 한 구절을 더하는 편이 좋습니다.
- i2 제목: "in this report's analysis both follow from sweeping the back gate together with the front gate"는 두 결과(100% 초과, V_TH 감도 하락)가 모두 따라 나온다고 읽힙니다. 본문은 (a) 항등식 s·g_tot = g_f가 정전류 V_TH, 고른 저장 전하, 정상 상태에서만 성립하고 (b) 100%는 최대 transconductance 값이라 V_TH 추출 전류와 다르며 s < 0.5를 논문에 대해 주장할 수 없고 (c) 100% 초과의 크기는 C2 > C1(좁은 극한)이거나 이동도 등 다른 원인일 수 있어 초록이 가르지 않는다고 씁니다. "both follow"는 방향에만 맞고 크기에는 맞지 않습니다. 수정안: "...in this report's analysis, assuming constant-current V_TH and uniform stored charge, the direction of both follows from moving the back gate along with the front gate; the size of the >100% is not explained...". 독립 확인: 제 재계산에서 항등식은 dI = g_f d(V_F−W) + α g_b dV_F = 0에서 s = g_f/(g_f+αg_b)로 직접 유도되고 s·g_tot = g_f입니다(sympy).
- i1 제목은 m1로 따로 둡니다(제목에 "in a linear diffusion limit"가 있어 조건 표지는 있으나 세부 가정이 없음).
- 같은 유형 점검: i5 제목의 "checked against measured cylinders and two LOCOS cross-sections"는 본문과 일치(Al2O3 마스크의 15.4 nm가 입력값임은 본문 F4, head, tail 종합 2에 있고 제목에는 LOCOS만 언급하므로 문제 없음). head/tail 종합 문단 중 본문에만 있는 조건은 위 세 건 외에 더 찾지 못했습니다.

### M2. W49 항목 4의 DOI 문자열이 i2에 다시 들어 있음 (저장소 lint doi-duplicate FAIL)
- 위치: i2 보충 표 2 주석의 KO와 EN 각 1곳("10.21203/rs.3.rs-11718451/v1").
- 합본 모의 lint(python -I scripts/report_lint.py all --report-only): doi-duplicate가 W49와 W52 양쪽 FAIL(W49 항목 4의 DOI가 W52에도 나옴). doi-format은 고유 DOI 6개로 PASS(5개여야 정상). kr-en-adjacency PASS(ko=400, en=400), vocabulary PASS(318 토큰), leak-check PASS, policy도 차단 3종 PASS. publication_gate check도 PASS입니다.
- W51 M3에서 같은 지적을 했고 W51 재검수에서 "DOI 문자열 삭제"로 해소되었는데, W52에서 재발했습니다. synth_notes 3-1이 이미 위험을 적어 두었으므로 Writer가 알고도 남긴 것입니다.
- 수정 요구: 두 곳 모두 DOI를 지우고 "W49 항목 4" / "W49 item 4"만 남기세요. KO 쪽의 "v1 , 에"처럼 DOI 뒤에 공백이 낀 표기도 함께 사라집니다. 조치 후 lint를 다시 실행해 확인하세요.
- 참고: i2_checks.py 3행 주석에도 같은 DOI가 있습니다(W51 n5와 같은 비게시 파일 문제, m9).

### M3. i2가 초록 밖의 사실(참고문헌 목록)을 쓰고, 그 내용이 재현되지 않음
- 위치: i2 접근 문단(KO/EN), head "선정 분류" 문단(KO/EN)의 "item 2의 참고문헌에 같은 저자 9명의 SSDM2026 확장 초록이 있다", tail QC "Bibliographic match" 행과 "다음 호 점검" 둘째 항목.
- 문제: (a) abstract_only 항목이 참고문헌 목록을 사용했습니다. i2 SOURCE TRACE의 "30 cited works ... were not read"와도 모순됩니다. W50 m5, W51 m5와 같은 유형이고 W51에서는 삭제로 해소되었습니다. (b) 내용을 재현하지 못했습니다. 저장된 IOP 페이지(quarantine/w52-s2)에는 참고문헌 본문이 없습니다. 제가 2026-12-29에 받은 Crossref 레코드의 해당 항목(jjapaecc54bib27)은 저자 "Kim", 연도 2026, 유형 conference-proceedings, "p B–7"뿐이고 제목, "SSDM", "extended abstract", 저자 9명이라는 정보가 없습니다. i2_notes는 "Reference titles/authors as registered on the page"라고만 적어 근거 파일이 w52에 남아 있지 않습니다.
- 수정 요구: 둘 중 하나. (1) 삭제(권장): 접근 줄, head, tail에서 이 문장을 지우고 new_this_week 분류는 논문 자체의 온라인 날짜 기준이라는 설명만 둡니다. (2) 유지하려면 근거(저장한 페이지나 Crossref JSON)를 quarantine에 남기고, 문구를 "Crossref에 Kim 2026, p. B-7의 학회 발표 항목이 있으나 내용은 모름"으로 낮추며 "같은 저자 9명", "확장 초록", "SSDM2026"은 확인되는 것만 쓰세요. UNKNOWN: Writer가 본 라이브 IOP 참고문헌 탭에 실제로 그 정보가 있었는지는 제가 확인하지 못했습니다.
- 아래 항목은 문제 없음(PASS): "Regular Paper", "Solid State Devices and Materials 2026 (SSDM2026)" 묶음, 권호 65(24) 24SP05, 인쇄일 2026-12-31은 저장된 IOP 페이지와 Crossref(published-print 2026-12-31)에서 확인했습니다.

## Minor

- m1 (i1): 제목의 "in a linear diffusion limit"는 조건 표지지만 본문의 세부 가정(모든 cell 치수가 같고, spacer가 고르게 차며, 수직 손실이 없음)과, 이것이 반증이 아니라 극한이며 전계 구동 이동이면 실제 이득이 생길 수 있다는 점이 제목에 없습니다. head (1)에는 있습니다. "in a linear-diffusion limit with equal cells, a uniformly filled spacer and no vertical loss"로 넓히세요.
- m2 (i5): 제목, head 표 5, "What stands (i)"가 1-D 곡률 모델이 "인쇄된 식만으로 재현된다"고 쓰지만, 1 μm 구멍의 계면 압력비(건식/습식)는 1100 °C에서 2.92(원문 2.8), 1200 °C에서 5.59(원문 4.7)로 맞지 않습니다. 이 불일치는 보충 표 5의 C8 한 줄에만 있습니다("원인 미해결"). 제가 i5_modelruns.py를 그대로 재실행해도 5.59가 다시 나오므로 잡음이 아닙니다(습식 압력이 0.07 GPa로 작아 비가 민감할 수는 있습니다). 곡선 159점 rms 0.0028, 101점 rms 0.0769는 재현되었습니다. 수정 요구: F 문단이나 "What stands (i)"에 "곡선과 rms는 재현, 고온 압력비는 일부 불일치" 한 문장을 더하세요.
- m3 (i5): 접근 문단의 "supplementary Table 1"은 원문 보충자료의 표(SI-1)를 가리키지만 이 보고서의 "Supplementary Table 1"(i1)과 혼동됩니다. 본문 나머지는 "Table SI-1"로 적으므로 통일하세요. tail 보충 표 6의 [7]-[10] 행 "each item referring to its own table"도 i5가 1과 5를 가리키므로 부정확해집니다.
- m4 (i3, i5): 본문 보충 표의 C 번호가 audit 폴더에 올라갈 i3_checks_out.txt, i5_checks_out.txt의 C 번호와 다릅니다(i3_notes가 이미 밝힘). i5 보충 표 5의 C6, C7, C8은 i5_checks.py가 아니라 i5_modelruns.py(M1~M4)의 결과입니다. "목록은 Supplementary Table N"이라는 문구가 대응되도록 번호를 맞추거나 "라벨은 스크립트와 다름" 한 줄을 달아 두세요.
- m5 (i4 F6와 제목의 "diode step leaves zero voltage at 3 kHz"): 그림 판독 의존 항목입니다. 그림 8(c)에서 3 kHz 곡선은 잡음이 뚜렷하고(약 ±0.1 µA) 최대 0.95 µA가 +3 V 부근, 이후 약 0.75 µA로 내려가 "약 20 %"는 잡음 폭 안팎입니다. 505 Hz 곡선의 판독 극값은 +0.3 V와 −11.4 V(평탄부)로 "1 kHz까지 ±0.6 V"는 1 kHz 곡선에만 해당합니다. i4_figread.py는 재실행하면 저장 출력과 같고(JSON 동일), 추출 이미지는 PDF의 임베디드 이미지와 픽셀 단위로 같음을 확인했습니다. "한계"는 본문에 이미 "figure reading"으로 표기되어 있으니, F6에 "3 kHz 곡선은 잡음이 크고 20 %는 잡음 폭 정도" 한 구절을 더하세요.
- m6 (i2): "W49 항목 4의 프리프린트에 인쇄된 치수"는 정확히는 그 논문의 구조 변수 분포의 평균(R_f 25 ± 2 nm, T_si 8 ± 1 nm, 유전막 평균 1.67/1.69/1.67/5/8 nm)이고 바깥 반지름 33 nm는 25+8로 합한 값입니다. "공칭 평균값"이라고 쓰고 합산 사실을 밝히세요. 빌린 치수라는 점과 back gate와 7.5 nm 산화막이 가정이라는 점은 이미 명확히 적혀 있어 해당 요건은 PASS입니다.
- m7 (head/tail, 편집자 몫): (a) 상태 줄 "독립 검수 대기"(6곳), "PDF 미확인"(5곳)과 @@PAGES@@ 두 곳은 검수 후 갱신해야 합니다. 합본에 @@PAGES@@가 남은 채로도 publication_gate가 PASS이므로 게이트가 걸러 주지 않습니다. (b) 발행일: kicker와 footer는 "issued 2026-12-28", 작성은 12-29입니다. 둘 다 본문에 밝혀 두었으므로 결함이 아니라 편집자 결정입니다. 12-28을 유지하면 사후 소급 발행이 된다는 점이 문구에 그대로 드러나 있습니다. (c) main과의 중복 대조는 하지 못해 UNKNOWN입니다(이번 검수는 work/repo 사본 w37~w51과 W52 합본 사이의 DOI 대조만 했습니다). PUBLISHED 문구는 어디에도 없고, green Actions와 배포 URL 증거가 없으므로 PUBLISHED는 보고할 수 없습니다.
- m8 (i5): LOCOS 일치와 1-D 모델에 등급 B를 주었습니다. 항목 스스로 "입력 불확실성이 남은 편차보다 크고, 두 단면으로는 응력 법칙의 옳고 그름을 가를 수 없다"고 적으므로 LOCOS 쪽은 C가 더 보수적입니다. 판단은 편집자에게 맡깁니다(B가 "문헌 + 같은 영역 계산"이라는 정의에는 맞습니다).
- m9 (비게시 파일): i2_checks.py 3행 주석에 W49 DOI, sources.yaml 4행에 로컬 경로(<local> 오픈소스 도구 이름이 있습니다. W51 assemble.py처럼 audit 폴더에 올린다면 로컬 경로는 <local>로 치환되지만 DOI 주석은 지우세요(W51 n5와 같은 문제). 합본 HTML 자체에는 로컬 경로, quarantine, sources.yaml, w52-s 식별자, AI 도구명, 상용 TCAD/플랫폼명이 없습니다(7개 파일 정규식 점검).

## 원문 대조와 독립 재계산

### i3 (s3, 전문; arXiv:2612.37929)
- Table II/III을 렌더 이미지(8쪽)로 직접 확인했습니다. 다섯 백분율은 구간 중점으로 모두 재현됩니다: 채널 0.0325/0.0235 → 38.3 %, 기판 1.5 nm 0.0215/0.0175 → 22.9 %, 기판 20 nm 0.0865/0.0275 → 214.5 %, 상부 0.0165/0.0085 → 94.1 %, 대각선 0.315/0.275 → 14.5 %. 14.55 %(중점)과 인쇄값 14.5 %는 반올림 차이입니다.
- BDI/GAA: > 0.1/0.0175 = 5.71, > 0.2/0.0275 = 7.27(둘 다 하한), 상부 0.075/0.0165 = 4.55(4.12–5.0), 대각선 1.07. 일치.
- 임계 LET 4.2배: 얇은 기둥 0.11–0.12(그림 14에 인쇄된 곡선 라벨)와 GAA 0.027–0.028 → 3.93–4.44, 중점 4.18. 폭 비 13/6 = 2.17, 17/6 = 2.83. "4.2배가 폭 비 2.2–2.8보다 크다"는 맞습니다. 깊이 1.5→20 nm의 증가량 비 0.065/0.010 = 6.5도 일치.
- 34.52 단위: 0.56 nm(ε 3.5) + 2 nm(ε 20)의 직렬 용량 = ε0/(0.16+0.10 nm) = 34.05 fF/μm²(34.52와 1.3 % 차), EOT(3.9) = 1.01 nm. "fC/μm → fF/μm² 오기로 보인다"는 근거 있는 추정이며 본문도 "looks like"로 완화했습니다(PASS).
- 그림 판독 궤적 반경 1.1–1.2 nm: i3_figread.py를 재실행해 저장 출력과 같음을 확인했습니다. 범례를 직접 보면 색 막대가 최댓값(예 2.008e22)에서 1.000e-30까지 로그 눈금이고, 가시 영역 반쪽 높이 약 11.8 nm가 막대 바닥(약 52 decade)에 닿는다고 보면 w = 11.8/√(52 ln10) = 1.08 nm로 독립적으로 비슷한 값이 나옵니다. 길이 기준(20 nm)을 눈으로 놓았다는 ±10 %가 본문에 밝혀져 있고 판독 한계 표기는 충분합니다.
- 가우스 점 표본 합 0.85–1.16(2 nm 격자), 0.99–1.01(1.5 nm), 1.00(1 nm)을 numpy로 재현했습니다. erf(W/2w): w 5/10 nm에서 6·13 nm 기둥 점유율 0.60/0.93, 0.33/0.64 일치. 1 pC/μm = 96.4 MeV·cm²/mg 일치. 1/(Cn²) = 263 ps(n = 1e20), 2.6 ps(n = 1e21)(C = 3.8e-31 cm⁶/s, 교과서 값)도 일치.
- 한계: 그림 지도의 최댓값과 LET의 불일치(F3, 5.4배)는 지도가 어떤 LET에서 그려졌는지 원문에 없어 단정하지 않는다고 본문이 밝혔고 적절합니다. Fig. 14의 FinFET 범례(7.447e22)가 Fig. 10과 같다는 점도 확인했습니다.

### i4 (s4, 전문; arXiv:2612.37576)
- 누설 전하: 삼각파 반주기 적분 σE_max/(4f), 겉보기 잔류 σE_max/(8f), 사인파 σE_max/(πf), σE_max/(2πf)를 직접 유도해 일치했습니다. PUND [(P−U)−(N−D)]/2 = 2P_R 일치.
- 바나나 껍질 12.4배: 0.1007/0.0081 = 12.43(60 Hz 대 3 kHz, f 비 50) → n = 0.64. 원문 "tenfold 이상"과 맞습니다. TGS 2.93→1.96, PZT 28.4→13.2, 다이오드 10.3→1.9 nC/cm²도 i4_figread 출력과 일치(그림 판독, 픽셀 ±1).
- 원문 확인: TGS 피크 약 ±1 kV/cm, 잔류 약 3 μC/cm², PZT 100 Hz의 150–200 kV/cm 단계, 바나나 > 10배 감소, 47 nF‖100 MΩ 회로, 470 nF 기준 커패시터, "AI proofreading" 문구가 모두 원문에 있습니다(AI 도구 이름은 게시문에 없음).
- F1 (PUND 지연): (P−U)/Q_T = F²θ, θ = exp(−t_d/τ)에서 10 % 감소는 t_d = 0.105τ, 90 %는 2.30τ. "가장 긴 지연의 약 10배보다 빠른 trap만 걸러냄"이 맞습니다.
- F2 (PZT): 그림 7(d)에서 음의 봉우리 −153 → −245 kV/cm(1.6배), 양의 쪽 최대 전류가 188 → 394 kV/cm(sweep 끝)임을 렌더 이미지로 확인했습니다. TGS 1.00 → 1.17(1.17배).
- F4: 감쇠 0.075 s(삼각)/0.070 s(사인), R = 0.12–0.16 MΩ, E_C 비 1.35와 2.27(그림 7(b), 7(c) 판독). F7: 47 nF × 4V0f = 1.1/2.3/6.8 mA와 3.6–4.3 pF 일치(삼각파 가정은 본문에 표기).
- F8: 그림 6(c)의 바탕선이 원점을 지나는 기울어진 선이며 직사각형이 아님을 렌더 이미지로 직접 확인했습니다(보충 노트 4의 "rectangle" 문장과 대조).
- Landau 모델 c=0에서 E_C = (2/(3√3))|a|P_S이고 χ ≈ 6500(= P_S/(3√3 ε0 E_C))도 일치.
- F1~F8 중 그림 판독 의존: F2, F3, F4(일부 눈판독), F5, F6, F7. 모두 "figure reading, ±1 pixel" 한계가 표기되어 있고 눈판독 2건은 "hand reading"으로 구분됩니다. 재현 가능한 것: F1(해석식), F4(감쇠식), F7(산술), F8(그림 대조). F6은 m5 참조.
- 로그 평균 반지름: P = Q′/(2π r_lm)은 ∫E dr = 0에서 직접 유도되며, 반경비 1.5에서 r_lm/r_in 1.233, r_lm/r_out 0.822 일치.

### i5 (s5, 전문; arXiv:2612.40772)
- i5_figread.py(벡터 좌표), i5_checks.py(sympy), i5_modelruns.py(독립 1-D 방사형 모델)를 재실행했고 세 출력 모두 저장본과 동일합니다(모델 실행은 약 6분).
- 그림 5의 18개 1-D 곡선 159점 대비 rms 0.0028(최대 0.0096) → "0.003" 일치. 측정 101점 대비 1-D rms 0.0769 → 원문 "0.077"과 같음. 2-D는 그림 5에서 다시 계산해 rms 0.0458, 평균 −0.0069 → 원문 0.046, −0.007 일치. 그룹별 0.056/0.037/0.062/0.036도 원문과 일치.
- 방사형 평형: dσrr/dr = 2s_θθ/r에서 P = ∓2ηK/b²(볼록 −, 오목 +), σnn(a) = −2ηK(b²−a²)/(a²b²)를 독립 유도해 본문과 일치했습니다.
- LOCOS 20.4/14.6 nm는 벡터 좌표에서 다시 계산한 값으로 원문 "20, 14 nm"와 일치. 33, 18 nm(이전 모델)는 원문 본문(결론부 이전 비교 문장)에 있습니다.
- Al2O3 마스크 15.4 nm가 입력값이라는 주장: 원문 보충 식 (S3) A_c = [Bt − (X_f² − x_n²)]/(X_f − x_n), γ = (A_c − A)/(2e_c)에 B = 0.0118 μm²/h, A = 0.0741 μm, t = 3 h, x_n = 1.8 nm, e_c = 11.5 nm, X_f = 15.4 nm를 넣으면 A_c = 2.586 μm, γ = 109.2로 원문과 같습니다. 즉 15.4 nm는 γ를 정하는 입력입니다. 전이 폭 128 대 46 nm(2.8배), 감쇠 길이 48.4 대 30.9 nm(1.6배)는 원문 문장과 일치합니다.
- 3-D 근거 한계: 113.4 대 79.9 nm는 5 nm 격자 값이고 격자 비교와 실측이 없음, 2-D에서 격자를 5→0.625 nm로 줄이면 필드 산화막이 145.2→141.5 nm(2.3 %→4.8 % 박화)임이 원문 보충(격자 비교) 문장과 일치합니다. 본문의 한계 표기는 충분합니다.
- 1200 °C 압력비 5.59 대 원문 4.7(1100 °C는 2.92 대 2.8)은 m2.
- 원문의 AI 도구 사용 문구는 게시문에서 "a generative AI tool"로만 썼고 도구 이름과 소프트웨어 이름(오픈소스 시뮬레이터)은 게시문에 없습니다.

### i1 (s1, abstract_only)
- 저장된 IOP 페이지의 초록과 날짜(접수 2026-10-27, 수정 12-03, 채택 12-21, Accepted Manuscript online 12-22)가 i1과 일치합니다. 초록 밖의 사실은 쓰지 않았고, 초록에 없는 것(원통 여부, 볼록 방향 등)은 UNKNOWN 목록에 명시했습니다. Crossref(license "am", published 2026-12-22)도 일치.
- 21.1 % 해석 한계: R = s·r_L + (1−s)·r_V에서 r_V = 0이면 r_L = 0.211/s = 21.1/42.2/84.4 % (s = 1, 1/2, 1/4). 수직 손실 10 % 증가 시 s = 0.5에서 필요한 r_L = 52.2 %. 일치.
- 세 수송 법칙 표(f = 0.211, 0.211/0.045/0.012, 닫힘 1.00/0.83/0.80, 최소 0.75/0.50)를 직접 계산해 일치했습니다.
- 활성화 에너지 가정: 85 °C 100 s는 40 °C에서 0.5/1.0/1.5 eV일 때 0.285/2.92/29.98 시간 → 본문 0.28/2.9/30 h. 1년, 10년까지 5.50, 6.50 decade, kT(85 °C) = 30.86 mV 일치.
- 곡률 전계: E_ch = V/∫dx/[(1+x/a)(1+x/Rz)]의 t/a = 1/3에서 직선 구멍 대비 비율을 sympy로 계산하면 R_z = +3a, +a, −3a, −a에서 1.052, 1.151, 0.946, 0.830 → 본문 1.05/1.15/0.95/0.83. exp(−B/E)의 5 %, 10 % 변화 계수 2.6–4.2, 6.2–15도 일치.

### i2 (s2, abstract_only)
- 초록 문장과 날짜(접수 10-26, 수정 12-04, 채택 12-08, 게재 12-21)가 저장된 페이지와 일치합니다. "validated experimentally on IGZO"를 100 % 수치에 붙이지 않고 UNKNOWN으로 남긴 처리가 정확합니다.
- 용량 계산: 빌린 치수로 C2/C1 = 0.992(동축), 1.976(평판), 동축에서 C2 = C1이 되는 뒷산화막 두께 7.45 nm(평판 14.82 nm), 1 + C2/C1은 두께 5/7.5/10/15 nm에서 동축 2.585/1.992/1.693/1.386, 평판 3.96/2.98/2.48/1.99, s_front/s_back = 0.559/0.444(α=1, 7.5 nm), α = 0.25/0.5/0.75에서 0.836/0.762, 0.717/0.615, 0.629/0.516 → 보충 표 2와 일치. 부스팅 몫 C1/(C1+C2) = 0.502 일치.
- V_B = αV_F + β가 논문 내용이 아니라 이 보고서의 해석이라는 점은 변수 문단, UNKNOWN 문단, falsification (g)에 세 번 명시되어 있습니다(PASS). 수치 예시가 W49 항목 4 치수를 빌린 것이라는 점도 "borrowed dimensions (grade D)"로 밝혔습니다(PASS, m6 참조).
- W49 항목 4의 평균값(R_f 25, T_si 8, 유전막 1.67/1.69/1.67/5/8 nm)을 저장소 W49 본문에서 확인했습니다.

### head/tail와 항목 간 수치 일관성 (PASS)
- head (1)~(5), 표 3행, tail 종합 2, 3, 6, 7, 가설 H1~H7, 보충 표 6의 인용값(38.3/22.9/214.5/94.1/14.5 %, 0.115/0.0275 = 4.2, 5.4배, 1.6배, 0.85–1.16, 141.5와 145.2 대 148.6, 5.5와 6.5 decade, 1.159/0.869·1.233/0.822, 0.99/1.98/0.50)을 항목 본문과 원문에 대조했고 모두 일치했습니다.
- tail 종합 7의 r_lm 식: C′ = 2πε r_lm/t, E(r) = (V/t)(r_lm/r), Q′ = 2πP r_lm을 독립 유도해 일치. 항목 2의 0.50 = r_lm 비(21.0/41.9 nm)도 맞습니다.
- 이전 주 인용(W49 1·2·4, W50 2·5, W51 1·2)은 저장소 사본의 해당 주 제목과 내용에 부합합니다.
- 보충 표 번호는 i1~i5가 1~5, tail이 6으로 중복이 없습니다(m3의 SI-1 혼동만 예외). 내용 번호 불일치는 m4.

### 누출, 명칭, DOI 표기
- 합본 7개 파일에서 로컬 경로, quarantine, sources.yaml, w52-s/r 식별자, .py/.md 파일명, 이메일/Gmail, 사용자 이름, Sentaurus/Synopsys/ViennaPS, AI 도구 이름이 없습니다. 원문 저자와 소속은 선행 주와 같은 방식으로 인용되어 있습니다. Crossref/OpenAlex/SymPy 언급은 W49~W51 본문에도 있는 관행입니다.
- DOI 뒤에 글자가 붙은 곳은 없습니다(쉼표, 마침표만). 6개 고유 DOI 중 하나가 M2의 문자열입니다.

## UNKNOWN (확인하지 못한 것)
- Writer가 본 라이브 IOP 참고문헌 탭의 내용(M3). main과의 실제 중복 대조, green Actions, 배포 URL 응답.
- i4 F3(고주파에서 다시 커지는 loop 상단 상승)의 원인과 F5의 "n 0.3 / 0.5 갈림"의 일반성: 시료가 종류당 하나라 본문이 일반 기준이 아니라고 이미 밝혔고, 저는 판독값 재현만 확인했습니다.
- i3 그림 지도가 어떤 LET과 시각에서 그려졌는지(원문에 없음), 상용 도구의 점 표본 방식. i5 공개 코드와 입력 파일 대조(열지 않음).
- i1/i2의 본문, 그림, 표(abstract_only이므로 대조 불가).

## synth_notes 편집자 확인 5건에 대한 판정
1. 발행일 12-28 대 12-29: 결함 아님, 편집자 결정(m7).
2. i2의 W49 DOI 중복: 맞는 우려이며 실제 lint FAIL입니다(M2). 삭제 권고에 동의.
3. i1~i4 제목 조건 누락: major로 올립니다(M1은 i2, i3, i4, i1은 minor m1).
4. i5 "supplementary Table 1" 혼동: minor(m3).
5. 검수 후 바꿀 상태 문구: 편집자 몫(m7). 추가로 M3(참고문헌 문장)가 head와 tail에도 걸려 있으니 같이 고쳐야 합니다.

## 요약 (한국어)
판정은 FAIL이고 blocker 0, major 3, minor 9건입니다. 사실과 수치는 대부분 독립 재계산과 원문 대조로 확인했습니다. s3 Table III의 다섯 백분율, BDI 하한 5.7·7.3배, 임계 LET 4.2배 대 폭 비 2.2–2.8, 그림 판독 궤적 반경 약 1.1–1.2 nm, 34.52 단위 오기 추정, s4의 누설 전하 σE/f 비례와 PUND 2P_R, 바나나 껍질 12.4배, s5의 1-D 모델 재현(그림 5 rms 0.003, 101점 rms 0.077/0.046), LOCOS 20.4/14.6 nm, Al2O3 마스크 15.4 nm가 입력값이라는 주장, s1의 21/42/84 %와 0.28~30 h, s2의 용량·감도 수치가 모두 맞았습니다. 고칠 곳은 (M1) i2, i3, i4 제목에서 본문의 조건이 빠진 것(synth_notes 3번을 major로 판정), (M2) i2의 W49 DOI 문자열(저장소 lint doi-duplicate FAIL), (M3) i2가 초록 밖의 참고문헌 사실을 쓰고 그 내용이 재현되지 않는 것입니다. i5는 1200 °C 압력비 불일치(5.59 대 4.7)를 본문에 올리고 "supplementary Table 1" 혼동을 정리하면 됩니다. 원통 coaxial 기본 전제, 근거 라벨과 등급, 날짜 규칙, KO/EN 대응(400/400), 누출 점검은 PASS입니다. 차단 lint 3종(kr-en-adjacency, vocabulary, leak-check)과 publication_gate도 PASS이고, 실패는 report-only인 doi-duplicate 한 건입니다. PUBLISHED로 보고할 증거(green Actions, 배포 URL)는 아직 없고 main 중복 대조도 UNKNOWN입니다.
