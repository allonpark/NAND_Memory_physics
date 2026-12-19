# W45 1차 지적 수정본 재확인 (focused re-check)

## 판정: PASS (blocker 0, major 0, minor 4)

범위는 `sections\_orig_r1\` 대비 변경분과, 그 지적이 남아 있는지 보는 문자열 검색이다. 전체 재검수는 아니다.
minor 4건은 결론을 바꾸지 않는다. 발행 전에 고치는 것을 권한다(특히 R1).

## 1차 지적 해소 여부

| 지적 | 결과 | 확인 근거 |
|---|---|---|
| B1 | 해소 | PDF 내장 이미지(1985x1703)를 직접 추출해 측정. 아래 수치 일치 |
| M1 | 해소 | i4 제목·본문, head, tail에서 "power"는 추론 또는 배경 지식으로 표기. 1-D planar는 "국소 1차 근사"로 고쳐 자체 모순 제거 |
| M2 | 해소(잔여 R3) | i2 N2, i5 arm N, tail P3·H5가 전계(또는 J·fluence) 일치 조건과 stack·sheet 위치 예측 구간을 씀 |
| M3 | 해소 | i3 F1, CONTRADICTING DATA (ix), tail에 그림 7b·7c 반대 자료 추가 |
| m1-m9 | 해소(잔여 R2) | 아래 재계산과 diff 대조 |

## 직접 재계산·재판독한 값 (사실)

- 그림 7d FST 패널: 점선은 눈금 0보다 3 px = +0.045 V(1 V = 67.1 px). Writer 0.050과 일치. 7b +0.02 V 일치. REF는 +0.02 V로 Writer 0.03과 1 px 이내.
- 7d FST LVT(눈금 0 기준): 1 s +0.104, 10 s +0.07, 10^2 s +0.04, 10^3-10^4 s 0~+0.007, 5x10^4 s -0.04, 10^5 s -0.07 V. log fit 0 교차 10^3.48 s(Writer 10^3.41), 10년 -0.16 V. 일치.
- 7b FST LVT(1 V = 77.3 px): 첫 cycle -0.01, 10^4 +0.07, 10^8 +0.26 V. 일치. 7c와 REF 값은 원 이미지 육안 대조로 모순 없음.
- "사전 pulse 없는 DC sweep"은 원문 XML의 "No separate program or erase pulses were applied before these transfer-curve measurements"와 일치.
- 반경 stack 예시(1:1:1, eps_r 3.9/7.5/3.9, r_ch/t = 1 대 2): s = 0, 0.5, 1에서 0.766, 0.850, 0.892(단조). 단일층 g 비 0.855. 표면 전계비 1.170. 일치.
- 면적 기준별 exact/Eq.(5): 0.830, 0.575, 1.151. 방향 서술 일치.
- 같은 sigma: (1+xs)w = 0.6226, 절대 이동비 0.8630. 일치.
- 불완전 이온화: p0 < N_A이면 ln(N_C/p0) > ln(N_C/N_A)이므로 "더 깊어진다"는 방향이 맞다.
- KR/EN: 변경 문단에서 수치·방향 불일치를 찾지 못했다.

## 남은 minor

### R1. tail 바닥글의 검수 상태가 갱신되지 않음
- 위치: report_tail.html 140, footer.
- 문장: "independent physics review not yet made at the time of writing".
- 문제: 같은 파일의 검수 상태 문단(1차 검수 FAIL, 재확인 대기)과 head에 어긋난다. fixlog의 "everywhere"와 다르다.
- 수정: 현재 상태 문구로 바꾼다. 이번 재확인 결과를 반영하면 head 18-19, tail 90-92의 "재검수 전" 문구도 함께 갱신한다.

### R2. head의 g(x) 문장이 기준 이름을 바꿔 씀
- 위치: report_head.html 36-37.
- 문장: "같은 단위 길이당 전하 Q′의 V_FB 이동은 g".
- 문제: tail은 같은 비 g(x)를 "같은 면전하(channel 계면)"로 쓴다. planar 쪽 Q′는 면적 기준(channel 반경)을 정해야 정의된다.
- 수정: "channel 계면의 같은 면전하"로 통일하거나 planar 면적 기준을 적는다.

### R3. 전계 일치 조건이 tunnel oxide 안쪽까지는 맞추지 못함 (추론)
- 위치: report_tail.html H5(85), i2.html N2, i5.html arm N.
- 계산: channel 표면 전계를 맞춰도 깊이 s의 전계비(r_ch/t = 1 대 2)는 s = 0, 0.5, 1에서 1.00, 0.83, 0.75이다. blocking 쪽 전계도 반경에 따라 다르다.
- 영향: 깊은 위치의 전하에서는 재료가 같아도 회복 분율이 반경에 따라 다를 수 있다.
- 수정: "표면 전계만 맞춘 것이며 막 내부 전계 분포 차이는 남는다"를 한계로 적고, 회복 분율 동일 조건은 sheet 위치 가정과 함께 쓴다.

### R4. 교차 시점 구간 "10^4~5x10^4 s"가 자체 불확도보다 좁음
- 위치: report_head.html 14-15, 31; report_tail.html 27, 54; i3 본문.
- 문제: 500 s부터 10^4 s까지의 판독값(+0.007 V 이하)은 ±0.02 V 안에서 0이다. 같은 문단의 fit 10^3.4 s는 이 구간 밖이며, i3는 "교차 시점은 decade 단위 근사"라고 적었다.
- 수정: "약 10^3~10^5 s(fit 10^3.4 s), 10^5 s에는 0 V 아래"처럼 쓴다.

## UNKNOWN

- Writer의 check 스크립트 재실행 결과(출력 일치, 154개 문자열, 349/349 pairing)는 직접 실행해 확인하지 않았다.
- 조립된 웹 페이지와 PDF 렌더는 확인하지 않았다.
- 1차 검수에서 UNKNOWN이던 항목(층 순서, 원문 미열람 자료)은 이번 범위 밖이라 그대로다.
