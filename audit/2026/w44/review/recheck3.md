# W44 발행 전 마지막 확인 (recheck3)

검수자: 독립 검수자(Claude Sonnet 5.5), 2026-12-08. 범위: recheck2 PASS 이후 편집분, index.html의 W44 카드, 조립 페이지 동일성. 대상 파일은 수정하지 않았다.

## 판정: PASS (BLOCKER 0, MAJOR 0, MINOR 2, 이월 1)

| 점검 | 결과 | 근거 |
|---|---|---|
| R-1 문장 (i1 DOE "Seed calibration" 행) | PASS | v1~v3 전이 가정과 "보이지 못하면 inconclusive"가 명시됨. 표는 영문 전용이며 KO falsification 문단의 inconclusive 조항과 모순 없음 |
| 날짜 | PASS | 2026-12-08은 창 종료 후 37일. synth_checks 재실행 exit 0, 저장 출력과 차이 0줄. "항목 스크립트 12-07 재실행"은 당시 사실이라 유지 가능 |
| 검수 상태 문구 | PASS (F-1 제외) | FAIL 2회, 12-08 초점 재확인 BLOCKER 0/MAJOR 0, 범위(텍스트·수식·수치)와 제외 범위(렌더, 초록 논문 본문, KO/EN 전체 의미)가 recheck2와 일치. 낡은 "재검수 대기/미통과" 문구 0건 |
| QC 'Numbers traced', 'Fact vs inference' 칸 | PASS | "변경 문단 재확인", "별도 패스로 감사하지 않음"은 검수 범위를 넘지 않음 |
| QC 'Render / PDF' 칸 | PASS | pages.yml에 "Validate PDF fonts and Korean text layer" 단계가 있고 deploy는 build 이후. 실행 결과(green run)는 확인하지 않음 |
| SVG 설명 줄바꿈 (i5) | PASS | 문구 동일, 4줄(y=212~251)이 viewBox 높이 262 안. PyMuPDF 렌더에서 겹침 없음. 브라우저 렌더는 UNKNOWN |
| index.html W44 카드 5개와 머리 문장 | PASS | 접근 수준(본문 2, 초록 3), 원 제목 5건, 시뮬레이션/추론/외삽 표시가 본문과 일치. 과장 없음 |
| reports/2026/w44/index.html = sections 7개 연결 | PASS (내용 동일) | 바이트는 다름: i2, i3, i4의 CR 330개(99+100+131)가 게시본에서 LF로 정규화됨. CR 제거 후 차이 0줄. 게시본은 HEAD blob과 같고 작업 트리 clean |

## 지적

- F-1 (MINOR, report_tail QC 설명 문단 KO/EN): "render/PDF는 ... 발행 절차에서 따로 점검" / "is checked separately in the publication procedure". CI가 확인하는 것은 PDF 글꼴과 한글 text layer이며 시각적 렌더(배치, 도식)는 아니다. 수정안: "발행 절차의 CI는 PDF 글꼴과 한글 text layer만 점검하며 시각적 배치는 점검하지 않는다." 같은 표의 'Render / PDF' 칸은 정확하다.
- F-2 (MINOR, synth_numcheck_out.txt, audit 사본 포함): 날짜 수정 전 출력이다. 재실행하면 한 줄(36 / 12-07 -> 37 / 12-08)이 다르다. unmatched 0은 유지. 출력을 다시 저장하면 된다.
- 이월 R-3 (MINOR): fulltext_notes_S5.md의 "Figures not read" 문장.
- 선택 사항(판정에 미포함): 카드 3의 "이상 모델에서 따로 유도한 결과"에 "이 보고서가"를 넣으면 초록의 보고와 구분이 분명해진다.

## 확인하지 않은 것

PR 상태, Actions run, Pages 배포와 URL 응답(따라서 PUBLISHED 아님), publication gate 로컬 실행, audit pack 전체 내용(로컬 사용자 경로·계정 문자열 검색만 수행, 해당 없음), 브라우저/PDF 시각 렌더.
