# W47 재확인 결과 (recheck.md)

재확인일 2026-12-25 · 검수자 모델: Sonnet 5.5 · 대상: 1차 지적 수정본(fixlog_r1.md, sections/_orig_r1/ 대비). 범위: M1·M2·minor 해소 여부와 수정으로 생긴 새 오류만.
방법: 새로 쓴 문장과 수치를 원문(quarantine)과 sympy 1.14.0(venv_sympy, `-I`)으로 다시 계산하고, i4_checks·i2_checks·synth_checks를 다시 실행(모두 종료 코드 0, synth_checks "FAILED: none"). 저장소·git·외부 전송 없음.

## 0. 판정

**전체: PASS** — blocker 0, major 0, minor 3(r1–r3, 모두 선택적 문구 정리).
M1, M2는 해소됐고, 해소 과정에서 새로 생긴 수치·방향·한·영 불일치는 찾지 못했다.

## 1. 지적별 확인

### M1 (DP 대조군 "자기 파괴전압 이상에서 cycling") — 해소
- 제목·UNKNOWN 상자·F1·경계표·head 요약 5·표 5행·tail 3번 모두 "같은 막에 보고된 파괴전압 8.1–10.7 V 대부분보다 큰 ±10 V에서 동작, 그런데 C–V는 정상, 두 시험의 동일성 UNKNOWN"으로 바뀜. "above its own breakdown", "cycled above", "파괴되는데" 같은 옛 표현은 전 파일 grep에서 남지 않음.
- 새로 추가된 원문 서술 직접 확인: 원문 방법 절 "J–V … 0.1 V voltage step at a slow sweep rate", "C–V … sweeping the gate voltage slowly", 파괴전압 정의 "current reached 10^−3 A (compliance 0.042 A), beyond which the device was permanently and destructively damaged". 속도·소자군 미기재라는 서술 일치. 78 %, 65 %, 13/14 숫자는 변동 없음.
- 한·영 짝 대응 확인(F1, tail 3번, head 요약).

### M2 (항목 4 "대부분") — 해소, 작성자의 부분 비동의를 수용
- 경계 14/9: U/S ≥ 1 − ρ·450/1400 > 1/2 ⇔ ρ < 1400/900 = 1.556. 작성자 정정(1.56)이 맞고, 내 1차 표현 "ρ>1.55이면 과반 불성립"은 과했다. 하한이 1/2 아래라도 저온 aging이 크면 과반일 수 있다(내 재계산 U/S = (1400 − 900)/(1400 − 450·2κ): ρ=2, κ=0.8이면 0.735, κ=0이면 0.357; 작성자 0.74/0.36 일치). 따라서 "1.56 미만에서만 보장, 그 위는 알 수 없음"이 정확한 서술.
- "같은 유형의 가정 공유" 표현: (a), (c)는 launch–capture 사이, (b)는 두 scenario의 clock 경로 사이 가정이라는 작성자 구분이 맞다. 내가 "동일 가정"이라고 쓴 1차 서술보다 정확하며 수용.
- 새 문장·수치 재계산: 온도차 몫이 손실의 절반이 되려면 capture 경로의 hot−cool aging 차이 Δk = 20.75/450 = 4.61 %(case 1), 16.25/450 = 3.61 %(case 3) → 현재 추정 0.444 %, 0.233 %의 10.4배, 15.5배(본문 "약 10배, 15.5배"). 일치. flop aging 항: hold 손실 H = 900Δk − Δt_cq + Δt_h ⇒ 온도차 몫 = 450Δk = (H + Δt_cq − Δt_h)/2, 즉 launch flop aging 1 ps당 +0.5 ps(본문 일치, 부호 방향 맞음). hot/hot 손실이 약 21 ps(보고값의 절반) 미만이면 온도차가 과반이라는 DOE 기준도 S − U > S/2 와 같아 맞다. tail의 "28 ps 이상(두 비율 같을 때)" 일치(0.679×41.5).
- 원문 대조: 그림 1 렌더에서 capture 쪽 clk gate와 buffer 두 개가 Top Module B 밖에 그려져 있음 → "clock 경로 일부가 모듈 밖" 서술 일치. 원문 "clock insertion delay to the modules is 900 ps" 일치.
- 등급: setup D, hold 방향 C·크기 D로 head, i4, tail 전부 일관. "3–5 %"에 조건(900 ps 모듈 온도, 같은 종류 clock 경로, flop aging 무시)이 head 표·tail에 붙음.

### minor 해소
- m1(3 pF): i2 F1에 ΔC = 1.22 fF/µm²×2500 µm² = 3.05 pF 대안과 "½CV²에는 총 C가 필요, 읽기 에너지 불일치는 남음"이 들어감. 작성자 부분 비동의(관찰 유지) 타당.
- m2: i1 F1 "별표 대상이 그림에 없고 적용은 이 보고서의 해석" — 1차에서 내가 확인한 렌더와 일치.
- m3: σ 3.95 대 4.1이 (a), (c)보다 약하고 표가 x8w3 선 4.06을 인용했을 수 있다고 병기됨.
- m4: i3 소스 박스에 회사명(Agni Semiconductor)과 원문 문구 "directly relevant to the subject matter of the paper"가 SOURCE_REPORTED로 들어감(원문 대조 일치, D.J./R.H.O./E.A.S. = Jariwala/Olsson/Stach).
- m5: 232의 읽기 전압·cell 집합 미기재(표 1 각주 m) 병기됨.
- m8: tail 1번 47/48이 조건문("고르게 연속 사용, 비선택 tier는 pass bias, 둘 다 원문에 없음")이 됨.
- m9: head "여섯 가지"로 고쳐지고 항목 1은 비를 못 만든다고 명시됨.
- m10: tail 6번에 면 위치(안쪽 배치: 1.35×(안쪽 면)·1.24×(바깥 면); 바깥 배치: 0.79×(강유전체 쪽 면)·0.76×(게이트 쪽 면)), P 방향 가정, 입력 표(항목 2: P 16.3, εI/εF 9/30, 1/10 nm → 15.3 MV/cm; 항목 3: P 100, 20/20, 4/10 nm → 40.3 MV/cm)가 추가됨. 내 sympy 재유도(1.3526, 1.2397, 0.7920, 0.7560, 0.2805, 1.9712, 부호 반전, P→−P면 부호만 반전)와 전부 일치. 새 입력 표 수치도 일치.
- m6, m7(변경 불필요 확인) 미수정: 타당. m11, m12: QC 절에 미확인 범위와 표본 점검임을 공개했다는 서술 확인(내용 변경 없음).

## 2. 새 오류 점검
- 수치·방향: fixlog의 새 수치(1.56, 10.4배, 15.5배, 21 ps, 28 ps, 4.61 %, 3.61 %, 0.5 ps/ps, 1.24, 0.76)를 모두 독립 재계산으로 확인. 기존 수치는 변하지 않음(synth_checks, i2_checks, i4_checks 재실행 출력에서 이전 값과 동일, C10 신설분만 추가).
- head/tail/표/가설 일치: 옛 표현(`most of the setup loss`, `대부분`, `probably dominant`, `C–D`, `부적합`)을 전 파일에서 검색해 남은 것은 조건을 붙인 tail H5 한 곳뿐. head 요약 4·표 4행·tail 3번·경계표·메커니즘 표·모순표·H5·DOE가 같은 조건부 서술로 맞춰짐.
- 한·영: 점검한 변경 짝(M1, M2, m1, m4, m5, m8, m9, m10)에서 의미 불일치 없음.

## 3. Minor (선택)
- r1. report_tail H5와 i4 F2·표의 "비슷한 비율(similar fractions)"은 정량 경계(capture/launch 비 < 1.56에서만 하한이 과반)와 표현이 다르다. H5에 "(비가 1.56 미만일 때)"를 한 구절 붙이면 head·tail 3번과 일치한다.
- r2. tail 3번 끝의 "In all three the direction of the difference is compatible with the authors' reading"는 항목 4 setup이 "지지도 반증도 안 됨"으로 바뀐 서술(모순표)과 어긋난다. "항목 2·5는 방향이 양립하고 항목 4는 hold의 방향만 양립"으로 고치면 된다.
- r3. 항목 5 F1은 "저자가 파괴를 영구적·파괴적 손상으로 정의"한다고 쓴다. 원문 정의는 "전류가 10^−3 A에 도달하는 전압(compliance 0.042 A) 이후 영구 손상"이므로 전류 기준(10^−3 A)을 한 구절 병기하면 두 시험의 비교 가능성 논의가 더 구체적이다.

## 4. 이번 재확인에서 보지 않은 것
- 1차 검수와 같은 미확인 목록(항목 1 그림 4 픽셀 통계, 항목 2 그림 4c·5b 판독, 항목 3 SI-1·그림 2g, 항목 5 그림 8e·9b)은 다시 확인하지 않았고 수정으로 바뀐 곳도 아님.
- 브라우저 표시·PDF 조판은 확인하지 않았다.
