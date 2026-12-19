# W45 발행 전 마지막 확인 (recheck2)

## 판정: FAIL (blocker 0, major 1, minor 4)

범위는 `w45\sections_pre_editor\`와 `w45\sections\`의 diff, `repo\index.html`의 W45 홈 카드(origin/main 대비)이다.

## Major

### A1. 원문 보충자료 번호가 원문에 없는 "SI-n"으로 바뀜
- 위치: i2.html 전반(SI-1, SI-3, SI-4, SI-5, SI-8), report_head.html 26-27, report_tail.html 92, 117-118. 조립본 `repo\reports\2026\w45\index.html`에도 들어 있다.
- 근거(사실): W45-S2 PDF의 표기는 "TABLE S5", "Sec. S1 A 2", "FIG. S1"이다. PDF 텍스트에서 "SI-숫자"는 0건이고, 61쪽 표 제목 "TABLE S5"를 렌더로 확인했다.
- 문제: tail 92는 "the sources' own supplementary tables (item 2: SI-1–SI-5; ...) keep" 라고 적어 원문 번호를 그대로 둔 것처럼 말한다. 사실이 아니다. 독자는 원문에서 "Table SI-5"를 찾을 수 없다. 대응 설명 문구도 없다.
- 원인(추정): `repo\scripts\report_lint.py` 370의 source-id 규칙이 단독 S1-S9를 막는다.
- 수정: item 2 출처 상자와 tail의 번호 안내에 "본문의 SI-n은 원문의 S 접두 번호 n(보충 절·표·그림)을 뜻하며, 게시 검사 규칙 때문에 바꿔 적었다"를 한·영으로 넣고, "keep"을 "원문 번호를 SI-n으로 적음"으로 고친다. 게이트는 우회하거나 고치지 않는다.

## Minor

- A2. 치환이 잘못 걸림: report_tail.html 92의 `renamed from an "SI-3" label to 3`. 이 "S3"은 원문 표기가 아니라 항목 3 초안 자체의 옛 표 번호이다(`sections\_orig\`에 "Supplementary Table S3"). 옛 이름이 SI-3이었던 적은 없다. 옛 라벨 인용을 빼고 "항목 3 표를 3번으로, 항목 4 표를 1에서 4로 다시 번호 매김"으로 쓴다.
- A3. i2의 검산 표에 "Eqs. S23–S25"만 S 표기로 남아 SI-n 표기와 섞였다. A1의 안내 문구가 식 번호까지 포괄하게 하거나 한 방식으로 통일한다.
- A4. 앞선 R3(깊이 방향 전계는 안 맞음)의 한계 문장이 tail H5에만 있고 i2 N2, i5 arm N에는 없다. 계산값 0.75(r_ch/t = 1 대 2, s = 1)는 맞다.
- A5. 홈 카드의 논문 제목 2건이 잘렸다. 항목 2는 "...in Amorphous Silica Reveals the Role of Network Flexibility in Electron Localisation", 항목 3은 "...in HZO FeFET toward high-performance, energy-efficient in-memory computing"이 원제이다(`w45\sources.yaml`).

## 통과한 것

- 앞선 minor R1(바닥글), R2(head의 기준 명칭), R4(교차 구간 10^3-5x10^4 s, fit 10^3.4가 구간 안)는 반영이 맞고 KR/EN이 일치한다. sections와 조립본에 옛 구간 10^4~5x10^4은 남지 않았다.
- 검수 상태 문구의 수치(1차 blocker 1, major 3, minor 9, 재확인 PASS 0/0/4)는 기록과 일치한다. 이번 판정을 반영해 갱신해야 한다.
- 홈 카드: W45 날짜 2026-11-02, 5건(본문 4, 초록 1), 3D NAND 직접 항목 1건, 항목 1의 TLC·wordline 2개·직접 보간 우위, 항목 4 초록 수치 없음, 항목 5 archive-gap은 원문·manifest와 일치한다.
- 조립본은 현재 sections의 긴 줄을 모두 포함한다.
- PDF 링크 대상은 저장소에 없고 `pages.yml`이 배포 때 만드는 구조이다. 배포 전이라 링크 응답은 확인하지 않았다(UNKNOWN).
