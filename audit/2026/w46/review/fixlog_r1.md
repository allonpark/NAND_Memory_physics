# W46 1차 검수(FAIL) 수정 기록 — fixlog_r1

- 수정일 2026-12-22. 상태: 독립 검수 1차 FAIL(2026-12-22), 지적 반영 후 재확인 대기. 이 기록은 판정이 아니다.
- 수정 전 사본: sections/_orig_r1/(HTML), sections/_orig_r1/checks/(검산 스크립트·출력, i3_src.txt), review/sources_before_r1.yaml.
- i3.html은 tools_s3/i3_src.txt를 고친 뒤 build.py로 다시 생성했다. 보충 표 번호 4를 소스에 먼저 반영했으므로 소스와 HTML이 일치한다.

## Major
| 지적 | 확인한 근거 | 파일 | 전 → 후 |
|---|---|---|---|
| M1 | Crossref 초록: "Suppressed Shockley–Read–Hall recombination ... improves static retention". generation 없음 | i5.html Change vs archive(KR·EN), sources.yaml s4 why_fits | "generation/recombination 억제로 설명" → "저자는 static retention 개선을 SRH 재결합 억제로 돌림(AUTHOR_INTERPRETATION, 초록)". 항목 5의 방출 freeze-out과 다른 과정임을 명시. 종합의 항목 2↔4, 4↔5 문단은 이미 재결합만 말해 수정 없음 |
| M2 | 그림 7 렌더와 벡터 재판독: HS 최저 온도 90.8 K, 그려진 HS 최저값 10.60 mΩ | i5.html UNKNOWN 단락, 불확도 단락, 보충 표 6 C3; i5_checks | 한 덩어리 환산 → 범위 안(시작 97–99 K, 90.8 K까지 최소 약 6–8 K 냉각, 끝값이 그림 7의 모든 HS 값보다 낮음; ENGINEERING_INFERENCE)과 범위 밖(끝 81–83 K, 전체 13–20 K; EXTRAPOLATION_ONLY)으로 분리. "80 K대 초반까지 흘러간 셈" 삭제. ±는 외삽 오차를 포함하지 않는다고 명시. 머리말·종합에는 반복 없음 |

## Minor
| 지적 | 파일 | 처리 |
|---|---|---|
| m1 | report_head 요약, report_tail 온도 문단 | "다섯 항목 모두" → 항목 1·2·3·5는 없거나 어긋남, 항목 4는 표기 있으나 소자 온도와의 관계 UNKNOWN. 4 K가 stage 온도일 수 있다는 것은 이 보고서의 추론으로 표시 |
| m2 | report_tail 동축 문단, 보충 표 7 [4]; synth_checks | "네 항목은 g(x)로" → 항목 1·3·4만 g(x), 항목 5는 같은 ln 구조의 다른 비(0.415 대 g(1)=0.693). 검산 추가 |
| m3 | report_tail 항목 3↔2↔4 | "같은 형식의 문제" → 유비일 뿐(공유선 이력 대 cell 자신의 hold 마진), half-bias는 이 보고서의 가정이고 원문에 배열 bias 없음 |
| m4 | — | 본문 수정 없음(검수도 불필요로 판단). archive 원문 대조는 발행 전 남은 일. 저장소 접근 금지로 확인 못 함 |
| m5 | i2 헤드라인·F1·경쟁 메커니즘 표·보충 표 3 C7, report_head 요약(2), report_tail 모순표; i2_checks | "exceeds/맞지 않음" → "does not appear to fit/맞지 않아 보임". 인가 전압 0.5 V에 의한 상한 추가. **일부 비동의**는 아래 |
| m6 | i2 F2; i2_checks | "측정 바닥" → 1 pA는 산포(3×10⁻¹³–2×10⁻¹² A) 안, 4.5 pA는 약 2–15배 위. 0 V에서도 약 4×10⁻¹³ A라 장비 한계일 수 있으나 원문에 검출 한계 기재 없음(UNKNOWN). 검수의 "2~10배"는 재계산하면 2.25–15배 |
| m7 | — | 수정 없음. F7(b)(c)의 그림 쪽 값·화살표, (d) 축 표기, (e) "N3 (cathode)"는 p.7 렌더로, (b)(c)의 본문 문장은 텍스트 추출로 다시 확인. (f)는 다시 확인하지 않음(검수 확인에 의존). (a)의 "may be"는 가설 표현 그대로 유지 |
| m8 | — | 수정 없음. 검수의 독립 계산(0.144/0.341 V)이 본문 값과 일치하고 결론 등급 D 유지 |
| m9 | i3_src.txt → i3.html | F1–F7 → F1–F9(KR·EN). 보충 표 번호 3 → 4를 소스에 반영 |
| m10 | i3 F1, 보충 표 4 C2, report_tail 항목 2·3 문단; i3_checks | 19는 단일 마커 값이며 자기 fit보다 2.1배 위라고 병기. 추가 확인: 다음 마커(−0.173 V)는 fit 위에 있어 이 한 점의 어긋남임 |
| m11 | i3 F2, 보충 표 4 C3; i3_checks | 1e의 두 값 병기: 0.10–0.30 V 67–68, 0.40 V까지 6점 72 mV/dec(→ 88 °C까지 양립). 주 근거는 3g(65), 1e는 약한 보조로 낮춤 |
| m12 | i3 F5(제목 포함), 보충 표 4 C4, report_tail 원문 관찰 요약 (5); i3_checks | 100 nm 3.4 대 2.1×10⁶, 210 nm 4.8 대 2.7×10⁶(최대 1.8배)와 이유 추가. 17개 위치 표를 검산에 넣음: 160–190 nm 7% 이내, 어긋난 위치는 0.02 μV 이하의 판독 차이로 설명됨 |
| m13 | i3 F6(제목 포함), 경쟁 메커니즘 표, CONTRADICTING DATA | "지지/유리/favours" → "약하게 부합, 독립 시험 아님" |
| m14 | i4 | "온도점이 두 개뿐" → "초록이 window를 두 온도로만 보고"(본문 온도점 수 UNKNOWN) |
| m15 | — | 수정 없음(현 상태 유지 권고). SOURCE_REPORTED 칸과 조건부 모델이 분리되어 있음을 확인 |
| m16 | i5 F2 | 원문 서론 p.1의 비열적 방출 언급(인용 [11–13], 원문 미열람) 병기. 단 원문의 예는 gate bias·hot electron이고 여기 신호는 drain bias SS이므로 같은 경로인지는 UNKNOWN. "하나여야 합니다" → "하나일 수 있습니다" |
| m17 | report_head 등급 설명, i5 출처 박스 | 측정이지만 소자·모듈 수나 반복·오차가 없어 A가 아닌 B로 처리했음을 명시 |

## 비동의 또는 부분 비동의
- m5의 "+N1 축퇴 여분 ~0.1 eV": 넣지 않음. 0.5 eV는 이미 두 contact의 Fermi 준위 차이이므로 N1 축퇴는 최대 에너지를 더하지 않는다. 그림 5a도 이와 맞는다(E_C(N1) − E_C(N2) ≈ 0.34 eV로 0.5 eV보다 작음). 열적 초과분만 따로 두었고, 부족분은 0.92 − 0.50 = 0.42 eV(300 K 가정 시 8.8×10⁻⁸)이다.
- m6의 "측정 바닥이 아니라 흩어진 측정점일 뿐": 단정은 뺐지만, 0 V에서도 0이 아닌 전류가 읽히므로 장비 한계일 가능성은 UNKNOWN으로 남겼다.

## 번호 밖의 수정
- 검수 4절 표의 i3 F9 권고: 그림 1e의 ±0.3 V는 "capacitive-coupling disturbance range" 라벨까지만 확인됨(렌더). 이를 peak로 읽을 때만 불일치한다고 약화. 경쟁 메커니즘 표 CC 행과 보충 표 4 C10도 함께 수정.
- sources.yaml(검수 7절): s2 쪽수 9 → 11, s2 read_ranges·key_conditions, s3·s5 read_ranges 갱신. facts_read 등 11월 단계의 다른 문구는 그대로 둠.
- 검수 상태 문구: report_head(첫 문단, 근거 수준 라벨, 상태 문단), report_tail QC·footer. QC의 검산 재실행 문구도 실제 실행에 맞춤.
- i3_notes.md, synth_notes.md의 표 번호 관련 메모 갱신.

## 재실행
- i1–i5_checks.py, synth_checks.py(sympy 1.14.0, -I): 종료 코드 0. i1·i4 출력은 이전과 동일, i2·i3·i5는 줄 추가만 있고 기존 줄 동일.
- synth_checks: 인용 문자열 127개 누락 0, KR/EN 교대, 태그 균형, 보충 표 1–7 순서, 금지 문자열 0.
- i3_figread.py, i5_figread.py는 다시 실행해 저장본과 동일. i2_figread.py는 다시 실행하지 않음(i2_checks_out.txt 뒤의 판독 출력은 이전 것).

## 남은 일
- 재검수. archive 교차 참조 대조(m4). 조립 페이지와 PDF 렌더 확인.

## Editor steps after recheck.md (2026-12-22)
- Cross-references to W40, W42-W45 were compared with the titles of the published items by the editor (reviewer m4 had no repository access): W40 item 4, W42 items 1 and 3, W43 item 3, W44 items 1, 4, 5 and W45 items 1, 4, 5 match the topics cited. Title/topic level only.
- Status wording in report_head.html and report_tail.html updated from "re-check pending" to the recheck result; the PDF sentence now states what was checked (167 pages, text layer, broken characters; layout viewed in part).
- Recheck nits n1 (about 65 C basis), n2 (about 23 vs 23.6), n3 (140/215 nm) were not applied; they remain recorded in review/recheck.md.
- Crossref dates re-queried 2026-12-22 for items 1, 2, 4 and arXiv for item 3: unchanged. The proceedings DOI of item 5 does not resolve at Crossref (consistent with the UNKNOWN online date).
