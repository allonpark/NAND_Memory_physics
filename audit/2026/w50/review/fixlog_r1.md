# W50 수정 기록 r1 (검수 review.md의 지적 반영)
2026-12-25. 수정 전 원본은 sections/_orig_r1/ 에 31개 파일로 보존. 재검수 전이며 통과 여부는 검수자가 정한다.
수정한 파일: i1–i5.html, report_head.html, report_tail.html, synth_checks.py, synth_checks_out.txt.
새 주장은 넣지 않았다. 추가된 숫자는 모두 항목 본문, 원문 보충자료, 저장된 검산 출력에 이미 있던 값이다.

## Major
### M1 (항목 3 진단 재계산의 조건 누락)
공통으로 넣은 조건: 접점 단면 = 와이어 단면, 확산 수송, 진단용이며 예측이 아님. 원문이 길이와 함께 증가를 예상한다는 점은 v1 PDF의 글(그림 6 설명 문단)에서 다시 확인했다.

| 위치 | 전 | 후 |
|---|---|---|
| i3 제목 | 단위를 맞추면 전압은 길이에 거의 무관, 전류밀도는 감소, 원문과 반대 | 위 조건을 붙인 이 보고서의 진단 재계산에서 그렇다고 한정, 원문은 둘 다 증가를 예상한다고 서술 |
| report_head 요약 (3) | 조건 없음 | 원문의 예상과 재계산 결과를 나누고 조건 문장 추가 |
| report_tail 종합 3의 표 3행 | "진단용이며 예측이 아님"만 | 두 가정 추가 |
| report_tail 종합 5(e) | 조건 없음 | 조건 문장 추가 |
| 가설 W50-H3 | "길이에 거의 무관하다(C, 이 보고서의 재계산)" | 두 가정을 가설문의 전제로 넣고, 등급 C에 진단 재계산에서 나온 가설, 예측값 아님, 원문의 예상을 병기 |

같은 유형으로 스스로 찾아 고친 곳:
- report_head "종합 주제" 문단, report_tail 카드 EVIDENCE와 ASSUMPTION, 모순 matrix 4행(옆 열손실과 확산 수송 조건), 보충표 6 [3].
- i3: 인과 사슬 마지막 고리, 식 아래 설명(끝 온도 고정, 옆 손실 없음), F5 제목과 본문, 경쟁 메커니즘 표 1행, Critical boundary (2), electrical signature, 카드 ASSUMPTION·CRITICAL BOUNDARY·CONFIDENCE, 보충표 3 도입문과 C10.

### M2 (항목 2의 58 V / 11 V 조건 누락)
| 위치 | 전 | 후 |
|---|---|---|
| i2 제목 | 선형 C1에 두기 어렵다(조건 없음) | floating gate가 중성이고 이 보고서가 그림에서 추정한 용량을 쓸 때로 한정 |
| report_head 요약 (2) | 같음 | 같은 조건, 용량이 원문에 없음을 명시 |
| report_tail 종합 2(a) | "58 V(용량 상한으로도 11 V)" | 중성 floating gate 전제, 그림 2d에서 추정한 2.4 pF로 약 58 V, 상한 12.9 pF로 약 11 V, 기생용량이 크면 약해짐 |

같은 유형으로 고친 곳: i2 F1 제목과 본문, F2·F3의 전하값(추정 용량 기준), 경쟁 메커니즘 표 2행, 카드 ASSUMPTION·CONTRADICTING DATA (i)·CONFIDENCE, 보충표 2 C4·C7 라벨, report_tail 카드 ASSUMPTION.

## Minor
- m1: i3 F4와 보충표 3 C8의 0.63 V를 "약, 목 프로파일 가정에 따라 달라짐"으로 바꾸고, 결론을 "인쇄된 식으로 0.94 V가 나오지 않는다"까지로 한정. 100 nm 비교(0.14 대 0.11 V)도 프로파일 의존으로 표기. F3의 남는 1.25배가 λ/R0라는 해석은 "해석 후보, 확정하지 않음"으로 낮춤. report_tail 불일치 목록 항목 3 (5)에도 프로파일 의존 추가. 검수 재구성값 0.55 V는 지시에 따라 본문에 넣지 않음.
- m2: 판독값에 "약 / 판독값으로"를 추가. report_head 표 2행(1.2, 11.1 V), report_tail 종합 2(b)와 종합 3 표 2행(0.0053), 불일치 목록 항목 2 (3)(4)와 항목 3 (6), i2 F4·F6, i3 F3(0.82×10^5).
- m3: p ≈ 7×10^-5에 "이 보고서의 회귀 명세에서, 크기는 명세에 따라 달라짐"을 추가. i4 F2, 카드 ASSUMPTION, 보충표 4 C4, report_tail 종합 5(a), 보충표 6 [4]. 척도를 따로 둔 값 4×10^-4은 기존 C4의 값. 검수자의 1.2×10^-4와 3×10^-3, 0.823 재현값은 검수자 값이라 본문에 넣지 않음.
- m4: 4.0–4.5배가 이동에 도달한 소자만의 조건부 중앙값임을 명시(400 V는 6개 중 3–4개, 600 V는 6개 모두). i4 결과 (i), F4, 보충표 4 C7·C10, report_tail 종합 3 표 4행, 보충표 6 [4]. 저자의 보충자료 5.2절도 조건부라고 적고 있음을 PDF 글에서 확인. 소자 수는 저장된 i4_datacheck 출력과 일치.
- m5: i5 "New vs known"의 Crossref 참고문헌 제목 인용 문장을 한·영 모두 삭제. 접근 수준 선언은 그대로 성립.
- m6: i1 제목에서 [new_this_week] 제거. W49도 new_this_week 항목에는 제목 표지가 없고 archive_gap에만 붙임. 소스 박스의 선정 분류는 그대로.
- m7: 지적 사항 없음(참고).
- m8: i2 소스 박스에 NCBI의 PMC open-access 공개 저장소에서 로그인 없이 본문 PDF와 보충자료를 받았고 Europe PMC의 PDF 주소는 403이었음을 추가.
- m9, m10: 편집자 몫이라 변경하지 않음.

## 검수 지적 밖에서 찾은 조건 누락
- i5 제목: "retention을 회복"은 초록의 서술보다 넓어 "저장 노드 변동이 taper 없는 cell보다 작아짐"으로 바꿈(초록 대조).
- i4 제목, report_tail 불일치 목록 항목 4 (3): 수명의 0.67 지점은 600 V 소자의 값임을 추가.
- i2 제목: "window가 주입으로 커지지 않는다"를 "이 자료에서는 커지는 것이 보이지 않는다"로 완화(F6과 일치).
- report_head 요약 (1): β < 1의 방향 반전은 이 보고서의 최소 모델(한 종류의 결함, 누적 손상)의 결과임을 추가.
- 4° 대용 cell의 5.7배와 누적 치수: 곧은 옆벽, 같은 단 간격, 맨 아래 cell 중심 기준을 추가. report_head 요약 (5), report_tail 종합 5(c)와 카드 EVIDENCE, i5 카드 CONTRADICTING DATA.
- 반경 20 % 감소의 4.4 %와 3.5 %: 예시 치수비(t/R 0.5, T_ch/R 0.2)임을 report_tail 종합 7에 추가, 모순 matrix 6행에는 "예시 치수비"로 표기.

## audit 기록 (sources.yaml은 수정하지 않음)
- s2의 "Europe PMC fullTextXML", "figures/SI not read"는 대체됨(superseded). 실제 경로는 NCBI의 PMC open-access 공개 저장소이며 본문 PDF 11쪽, 그림, Supporting Information을 읽음. Europe PMC의 PDF 요청은 403, 그 보충자료 zip은 잘린 파일이라 쓰지 않음. 이 경위는 i2_notes.md의 기록에 따른 것이며 이번에 다시 내려받지 않았음.

## 검산 재실행
- i1–i5_checks.py(venv_sympy, -I), i4_xlsx2csv.py + i4_datacheck.py(시스템 python, -I): 종료 코드 0, 저장된 출력과 동일. 계산식은 바꾸지 않아 출력 파일은 그대로 둠.
- synth_checks.py: 종료 코드 0, FAILED none, OPEN none. 바꾼 것은 [5]의 대조 문자열 9개 추가와 [5b] 신설. [5b]는 위 네 가지 주장이 나오는 제목·문단에 조건 낱말이 함께 있는지 본다. 문단 단위의 낱말 점검이라 문장 의미까지 보장하지 않으며, <p> 밖의 표 칸은 보지 않는다.
- [6] 숫자 대조: 382쌍 가운데 자동으로 설명되지 않는 것은 12쌍으로 수정 전과 같은 수. 새로 생긴 불일치 없음.
- i2_figread.py는 다시 실행하지 않음(그림 판독값을 바꾸지 않음).

## 반영하지 않은 것
- 검수 상태와 PDF 문구, 발행 관련 문구: 편집자 몫.
- 각 notes 파일: 게시 대상이 아니어서 수정하지 않음. synth_notes.md에는 i1 제목 표지와 i2 소스 박스에 관한 옛 서술이 남아 있음.
- 검수자가 재현하지 못한 항목 3의 길이 의존 결과: 저장된 스크립트가 같은 값을 다시 내는 것만 확인했고 독립 재현은 아님.
- 원문 그림 재판독, 브라우저와 PDF 확인은 하지 않음.

## Editor steps after recheck.md (2026-12-25)
- Status wording updated to the recheck result (first round FAIL 0/2/10, recheck PASS 0/0/3 optional); PDF sentences state what was checked; the editor's git grep of origin/main for the five identifiers found no match (2026-12-25); dates re-queried 2026-12-25 unchanged.
- Recheck minors m-r1 (add "contact area = wire area" to the competing-mechanism table row of item 3), m-r2 (stale notes) and m-r3 (p value wording already qualified) not applied.
- Item 2 files were obtained from the NCBI PMC open-access bucket (CC BY 4.0); the Europe PMC PDF address returned 403 and was not retried.
- Formatting only: a space was inserted before the closing parenthesis after the journal-version DOI in item 3 (two places) so the DOI-format lint reads the DOI correctly.
