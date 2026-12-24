# W48 fixlog r1 (2026-12-25)

대상: 1차 독립 검수(FAIL: blocker 0, major 1, minor 10). 수정 전 파일은 sections\_orig_r1\. 자체 PASS 선언 없음, 재확인 대기.

## 지적별 처리
| 지적 | 원문·근거 확인 | 처리 | 고친 곳 |
|---|---|---|---|
| M1 | OpenAlex 초록: "enabling endurance and retention under repetitive electrical stress"뿐, 시간·기준 없음 | 동의. "retention 시간이 PPF 감쇠 시간보다 훨씬 길 때만"과 "초록에 두 시간 모두 없음(UNKNOWN)"을 붙임 | i4 제목, "핵심 긴장" 문단, 카드 CONTRADICTING DATA, Change vs archive; head 요약 (4); tail 종합 5, 가설 H6(전제와 반증) |
| m1 | i1 계산은 균일 선·blocking 음극·잔류응력 0. 원문은 외삽 오차의 입력 의존을 다시 계산하지 않았다고 적음 | 동의. "이 보고서의 균일 선 재계산에서" 명시, 2.33배는 "저자 모사"로 표기 | i1 제목, F3, critical boundary (5), 카드 3행; head 요약 (1), 표 1행; tail 카드 EVIDENCE·CRITICAL BOUNDARY, 모순표 1행 |
| m2 | PDF 렌더: 범위·방향은 글에 없음. 그림 3 모식도는 음에서 양으로 한 번 상승, 그림 7(stress 중)은 −1~2 V, 그림 4b(초기)는 −2~2 V에 왕복 화살표 | 동의. 가정을 명시하고 −2~2 V인 경우(37.5–55 ms)를 추가해 17–55 ms, 5.2–5.7 decade로 고침 | i2 F6, 보충 표 2 C7; head 요약 (2); tail 종합 5, 모순표 3행, 보충 표 6 [4] |
| m3 | 원문 전문 검색: 무 stress 대조군 언급 없음(수행 여부는 알 수 없음) | 동의. "원문에 보고되지 않음"으로 통일 | i2 F7, 메커니즘 표, 카드 EVIDENCE; head 요약 (2), 표 2행; tail 모순표 2행 |
| m4 | 그림 4d 범례에 exp. 10 krad 있음, 그림 6e·6f의 검은 점은 최대 5 krad | 동의. "Not/Nit 추출점이 없음(그림 4d에는 측정 곡선)" | i3 F4, 카드; tail 2(a), 불일치 절 항목 3 (3) |
| m5 | 원문 Vth 정의는 선형 눈금의 최대 gm 접선, 그림 4a는 로그 눈금 | 동의. "근사 판독 약 −9 %, −14 %는 확인하지 못함, 원인 UNKNOWN"으로 낮추고 직접 불일치 목록에서 뺌 | i3 F3, 카드; head 종합 주제 문단; tail 2(a), 불일치 절 항목 3 (1) |
| m6 | 원문 논의 절: "같은 쪽에서 시험 또는 solvus를 반영한 활성화 에너지". 결론: 실패 모드도 용해 비율도 불변일 때만 | 동의. 앞 선택지의 문구가 자체 사례를 포괄하지 못한다는 지적으로 한정하고 둘째 선택지를 적음 | i1 F2, 카드 (iv); tail 2(c), 불일치 절 항목 1 (2) |
| m7 | 원문 결론: 150–200 °C, 1–2 MA/cm²에서 집단이 약 10 % 이내 | 동의. 0.88은 이 보고서의 균일 선 값임을 명시 | i1 F4, 보충 표 1 C7; tail 종합 5의 1.01배에도 같은 귀속 |
| m8 | 원문 완전 결합 모델은 β = 1, λc = 1 | 동의. "β < 1 모델 안에서 λc 0.45–1이 구별되지 않음" | tail 경쟁 메커니즘 표 3행(검수서는 모순표로 적었으나 실제 위치는 이 표); i3 카드 CONFIDENCE. i3 DOE B arm은 이미 "λc = 1 with free β"라 그대로 둠 |
| m9 | w45~w47 항목 파일의 제목과 본문을 직접 대조 | 번호는 모두 맞음. 내용 표현 네 곳을 보정(아래) | i3, i4, i5, tail |
| m10 | - | 상태 문구를 "독립 검수 1차 FAIL(2026-12-25), 지적 반영 후 재확인 대기"로 통일. 검수서는 날짜 불일치 설명을 유지하라고 했으나 편집자 지시에 따라 발행일을 2026-12-25로 통일 | head(머리말 한·영, evidence 줄, 검수 상태 문단), tail(QC 문장, QC 칸, 푸터) |

## m9 교차 참조 대조
- W45 item 3 = 평면 HZO Si-FeFET 계면층 불소 처리. i5: 항목 이름 보강. 창 감소 원인에 빠져 있던 "분극 screening"을 추가.
- W45 item 4 = 4H-SiC MOSFET displacement defect TCAD(초록). "하드웨어 비교 없음"을 "초록에 보고되지 않음"으로 고침(i3, tail 모순표).
- W45 item 5 = RASP, a-SiO2 산소 공공 NBTI 모사. 맞음(i2, i3, tail).
- W46 item 2 = Si/SiGe floating-body cell TCAD. 맞음(i3, tail).
- W46 item 4 = 극저온 Gateless 1T-DRAM, retention은 하한만. 맞음, 이름 보강(i4).
- W46 item 5 = GaN HEMT 저온 trapping, 15분 창의 회복 부재로 Ea·trap 종류를 가르지 못함. 맞음(i2, tail).
- W47 item 5: 점검 규칙은 "10년 값을 외삽선과 마지막 측정점에서 다시 읽기". i4의 인용을 그에 맞게 고침.
- W47 item 2, 3, 4: 맞음. W45~W47에 electromigration, InOx 항목 없음도 검색으로 확인.

## 편집자 지시
- 발행일·작성일 2026-12-25로 통일(kicker, 첫 문단, 푸터).
- 공개 저장소 중복 대조: 편집자가 준 결과로 교체(head, QC). 작성자가 직접 확인한 것은 아님(저장소 접근 안 함).
- QC: 항목 1 수치 해는 1차 검수에서 재실행되어 같은 출력이 나왔다는 사실과, 그림 판독 일부를 다시 보았다는 사실을 검수서 근거로 반영.

## 동의하지 않아 고치지 않은 지적
- 없음. 세부 차이 두 가지: M1의 "모순표" 행은 해당 문장이 모순표에 없어 가설 H6을 고침. m2의 하한은 37이 아니라 37.5 ms(본문 38–55 ms, 표 37.5–55 ms).

## 재실행
- i2_checks.py(−2~2 V 경우 추가)와 synth_checks.py(발행일, 55 ms, 새 문구, 상태·옛 문구 점검 추가) 갱신 후 실행: 종료 코드 0, FAILED: none. 출력 파일 갱신.
- i1, i3, i4, i5 검산: 종료 코드 0, 저장된 출력과 동일. i1_solver.py는 이번에 다시 실행하지 않음.
- 브라우저 표시와 PDF는 확인하지 않음.

## Editor steps after recheck.md (2026-12-25)
- Status wording updated to the recheck result (PASS, 0 blocker, 0 major, 2 optional minor not applied); the i2 rounding (38-55 ms -> 37.5-55 ms) applied; PDF sentences state what was checked (160 pages, text layer, broken characters; layout viewed in part).
- Editor searched origin/main reports for the five identifiers on 2026-12-25: no match. Crossref/arXiv dates re-queried 2026-12-25 before assembly: unchanged.
