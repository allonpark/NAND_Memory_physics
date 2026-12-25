# W49 수정 기록 r1 (검수 review.md의 지적 반영)
2026-12-25. 수정 전 원본은 sections/_orig_r1/ 에 36개 파일로 보존. 재검수 전이며 통과 여부는 검수자가 정한다.
수정한 파일: report_head.html, i1.html, i2.html, i3.html, i5.html, report_tail.html, synth_checks.py, synth_checks_out.txt. i4.html은 수정하지 않음.

## Major
### M1 (항목 3 F1의 조건 누락)
| 위치 | 전 | 후 |
|---|---|---|
| i3 제목 | 식을 풀면 얇을수록 약해짐(조건 없음) | 이 보고서의 단순입방 격자 계산(α 3.2–3.8, 높은 유효 온도)에서 약해짐, 읽지 않은 바탕 논문이 조건을 더하면 철회 |
| report_head 표 3행, 요약 (3) | "주장과 부호가 반대" | "이 조건에서 부호가 반대", 격자·α·유효 온도, 바탕 논문 UNKNOWN과 철회 조건(요약) |
| report_tail 종합 2(b), 카드 EVIDENCE | 같음 | 같은 조건과 UNKNOWN 추가 |

같은 유형으로 스스로 찾아 고친 곳:
- i3: New vs known, 인과 사슬 도입문, F1 제목과 본문(단순입방, T̂ ≫ 1, 다른 격자와 낮은 T̂는 계산하지 않음, 철회 조건), F2 제목과 추론 문장, 경쟁 메커니즘 표 1행, 카드 EVIDENCE·CONTRADICTING DATA·CRITICAL BOUNDARY·CONFIDENCE.
- i3 F1 기각 조건: 검수 수정안대로 바탕 논문의 벌크 합 보정 또는 고정 ρ 조건을 추가.
- report_tail: 경쟁 메커니즘 표, 모순 matrix 3행, 원문 불일치 목록 항목 3 (1).
- report_tail 종합 2(b): "기울기가 0에 가까워진다" 지적에 "s가 일정할 때" 추가(항목 3 F3에 있던 조건).

### M2 (항목 2 그림 9)
| 위치 | 전 | 후 |
|---|---|---|
| i2 제목 | 낮은 erase 전압이 늘리지 않고 줄임(자체 그림) | 부적절한 조건은 줄일 수도 늘릴 수도 있음, 초록의 서술과 그림 9가 그러함 |
| i2 F6 | 그림 9가 주장과 반대; "UR에서만 드러난다던 수렴" | 일반 문장은 연장만, 초록은 두 방향, 그림 9와 그 문단은 가속 쪽. 정정이 필요한 모순으로 보지 않음. "UR에서만" 삭제, 원문이 BR에서 수렴을 서술한다고 적음 |
| i2 카드 CONTRADICTING DATA (iii) | endurance를 줄임 | 두 방향 가운데 하나이며 원문과 모순 아님 |
| report_tail 종합 2(a) | 불일치 목록에 포함 | 목록에서 빼고 "불일치로 세지 않은 것"으로 서술 |
| report_tail 원문 불일치 목록 항목 2 (4) | 서술과 달리 14배 짧음 | 서술 범위의 차이, 정정이 필요한 모순 아님 |

F6의 원문 귀속(초록의 두 방향, −3.5 V에서 약 10^4 cycle 안 닫힘, −4 V에서 약 50 % 유지, BR 수렴)은 원문 PDF 1쪽과 15쪽의 글에서 확인함. 머리말 표 2행에는 그림 9 서술이 없어 M2로 고칠 것이 없었음.

## Minor
- m1: report_head 표 1행, i1 F3, report_tail 항목 1 (2)에 "모델 쪽 이동은 판독 분해능에 가까움, 초기값 −0.7164~−0.7172 V에서 부호 유지" 추가. 크기는 검수의 "약 2 mV" 대신 본문과 같은 약 −2.5 mV로 적음. 초기값 범위는 i1 검산 출력에 있던 값.
- m2: i1 F8과 보충표 1 C5에 11.6 h는 PINO 학습 1회, 3회면 14.6 h. 수치 모델 104회와 TCAD 22회 환산은 1회 기준임을 명시.
- m3: "alone / 만으로"를 "같은 cycling 조건에서 읽기 순서에 따라"로 완화하고 "같은 소자인지는 확인되지 않음" 추가. i2 제목·검산 문단·archive 비교, report_head 종합 주제·표 2행·요약 (2), report_tail 카드 EVIDENCE·모순 matrix 2행. 그림 5 설명은 "a FeFET"이라고만 적어 같은 소자인지 정해지지 않음. 1 μs와 1 ms의 SS가 겹친다는 서술에도 제목에 "같은 LVT에서", 요약 (2)에 "이 보고서가 읽은 전류 구간" 추가.
- m4: report_tail 종합 7과 보충표 6 [2]의 −0.071에 안쪽 반경 고정임을 명시. 수치는 그대로. 바깥 반경 고정이면 같은 u에서 −0.082(5)이며 synth_checks 출력에만 추가.
- m5: synth_checks.py를 수정 후 재실행, 종료 코드 0, FAILED none, OPEN none, 보충표 1–6 순서와 항목별 참조 일치. 이에 맞춰 보충표 6 [6]–[10]과 QC의 표 번호 문구를 갱신(PDF 문구는 그대로).
- m6: i5 핵심 질문과 report_tail 종합 3 표 5행에 "1.49배 크게 틀리는 것은 옳은 포획 비율이 약 0.67 이하일 때만 가능" 추가. 보충표 6 [4]에 e^0.4의 역수 0.67 추가.
- m7: 392쌍 전부의 숫자를 대조. 토큰이 다른 쌍은 48개. 41개는 한국어 숫자와 영어 수사(three, zero 등)의 차이로 스크립트가 설명. 남은 7개는 문맥을 읽어 확인:
  - 머리말 날짜: 영어가 연도를 한 번 더 적음.
  - i1 F6: "1 nm^2당 1.7개"와 1.7 per nm^2 표기 차이(0과 1의 범위는 양쪽에 같음).
  - i2 출처: "공동 제1저자"와 equal contribution.
  - i3 F3: "2차 계수"와 quadratic.
  - i3 falsification: F1 언급 횟수.
  - i4 RTN: "1 V 상승당"과 per volt.
  - i4 F2: "1/4"과 a quarter, P4 언급 횟수.
  내용이 다른 숫자는 찾지 못함. 이 점검은 숫자만 보며 문장 의미의 일치는 보장하지 않음. 수사 대응은 단어의 개수로 판정함.

## 검산 재실행
- i1–i5_checks.py(venv_sympy, -I)와 i3_solver.py(시스템 python, -I): 종료 코드 0, 저장된 출력과 동일. 계산식은 바꾸지 않아 출력 파일도 그대로 둠.
- synth_checks.py에서 바꾼 것: [2] 라벨과 바깥 반경 고정 값, [4] 0.67, [6] 숫자 대조를 전 쌍으로 확대하고 수사 대응 추가.

## 반영하지 않은 것
- 검수 상태와 PDF 문구(본문, label, QC, footer): 지시에 따라 편집자 몫.
- i1–i3, synth의 notes: 지적 대상이 아니어서 수정하지 않음. 임시 표 번호, 이전 F6 요지 등 옛 서술이 남아 있음(게시 대상 아님).
- 검수가 재현하지 못했다고 한 값(항목 2 F2의 SS, 항목 3의 95 % 구간과 층수 8 이상의 해, 항목 4 C9): 스크립트가 같은 값을 다시 내는 것만 확인했고 독립 재현은 아님.

## Editor steps after recheck.md (2026-12-25)
- Status wording updated to the recheck result (first round FAIL 0/2/7, recheck PASS 0/0/1 optional); issue date set to 2026-12-25; the public-repository duplicate check was done by the editor with git grep on origin/main (no match for the five identifiers); the PDF sentences state what was checked.
- Recheck minor n1 (add "author abstract wording, reading 3.5 decades" to the CLAIM card) not applied; body text and synthesis 2(c) already correct it.
- i3 supplementary table number was set to 3 before the review by the editor.
