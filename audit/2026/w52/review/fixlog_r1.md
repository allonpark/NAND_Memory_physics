# W52 수정 기록 r1 (게시 금지)

작성 2026-12-29. 근거: review/review.md (FAIL: blocker 0, major 3, minor 9). 수정 전 원본: sections/_orig_r1/.
작성자의 수정 기록이며 검수 판정이 아니다. 재검수가 필요하다.

## Major

| 지적 | 파일 | 수정 |
|---|---|---|
| M1 i2 제목 | i2.html | 정전류 V_TH와 고른 저장 전하를 가정, 따라 나오는 것은 두 결과의 "방향", 100 % 초과의 크기는 설명 못 함 |
| M1 i3 제목 | i3.html | BDI 셀은 punch-through 방지 도핑도 뺐음, 기판 타격 두 곳에서 5.7·7.3배 이상(하한), 산화막과 도핑의 효과는 분리되지 않음 |
| M1 i4 제목 | i4.html | PZT 탈락은 양의 쪽 1.06 kHz, 진폭 부족일 수 있음 |
| M1 파급 점검 | report_head.html (한·영) | 요약 (2)에 "방향만 설명, 크기는 설명 못 함"; 요약 (4)에 PZT 조건; 표 3행에 하한과 도핑 |
| M1 파급 점검 | report_tail.html | 종합 2·3·5, 가설, DOE, 모순표에는 조건이 이미 있어 M1로 바꾼 곳 없음 |
| M2 | i2.html (한·영 각 1), i2_checks.py 주석, synth_notes.md | W49 항목 4의 DOI 문자열 삭제, "W49 항목 4 / W49 item 4"만 남김 |
| M3 | i2.html, report_head.html, report_tail.html QC (각 한·영 또는 영문 칸) | 확장 초록 문장 삭제. head의 유보는 항목 1만 남김 |
| M3 파급 | report_tail.html 다음 호 점검 (한·영) | "같은 저자의 확장 초록" 문장 삭제 |

### M3에 대한 사실 확인 (검수 의견과 다름)
저장된 출판사 페이지(quarantine의 항목 2 HTML)의 `citation_reference` 메타태그 30개 가운데 하나가 해당 항목이다: "Ext. Abstr. Int. Conf. Solid State Devices and Materials", 저자 Kim K., Verreck D., Trivedi K., Breuil L., Paul T., Lorant C., Van den Bosch G., De Boeck J., Rosmeulen M.(9명), 2026, p. B-7-01.
즉 "저장된 페이지로 재현되지 않는다"는 전제는 맞지 않는다. 화면 본문에는 없고 메타태그에만 있어 놓치기 쉽다.
지시대로 삭제했다. 결과로, 항목 2의 결과 일부가 먼저 공개되었을 수 있다는 유보가 게시문에서 빠졌다. 되살릴지는 편집자 결정이며 원문은 _orig_r1에 있다.

## Minor

| 지적 | 처리 |
|---|---|
| m1 | i1 제목에 같은 cell 치수, 고른 spacer 채움, 수직 손실 없음 추가 |
| m2 | i5 제목, 근거 등급 문장, 검산 문단, "남는 것 (i)", head 표 5행과 등급 문단: 재현된 것은 두께 곡선과 rms, 1200 °C 압력비 5.59 대 4.7은 불일치. 검산 문단에 1100 °C 2.92 대 2.8도 적음(기존 보충 표 5 C8의 값) |
| m3 | i5 접근 문단: 원문 보충자료의 "표 SI-1", "그림 SI-4"로 표기 |
| m4 | i5_checks.py, i5_modelruns.py, i3_checks.py의 출력 라벨을 보충 표의 C 번호에 맞춤. 표에 없는 줄은 aux. 계산식은 바꾸지 않음. i3의 C9는 i3_figread 출력에 있고 라벨 없음 |
| m5 | i4 F6: 3 kHz 곡선의 잡음, 20 % 감소는 잡음 폭 정도, 봉우리 읽기는 잠정적. ±0.6 V는 1 kHz 곡선의 값으로 한정. i4 제목, 카드, tail 불일치 목록에도 잡음 단서 |
| m6 | i2: "W49 항목 4의 공칭 평균", 33 nm는 25 + 8로 합산한 값(인쇄값 아님). 본문과 보충 표 2 주석, 한·영 |
| m7 | 손대지 않음(상태 문구, @@PAGES@@, 발행일은 편집자 몫) |
| m8 | 손대지 않음(i5 LOCOS 등급 B 대 C는 편집자 판단) |
| m9 | i2_checks.py 주석의 DOI만 삭제. sources.yaml의 로컬 경로와 도구 이름은 대상 밖이라 그대로 있음 |

synth_checks.py는 인용 문자열만 고쳤다: 삭제한 문장의 문자열 1개 제거, 치수 문자열 1개를 새 문구 2개로 교체. i3_notes.md, i5_notes.md는 C 번호 설명 한 줄씩 고침.

## 재실행 (2026-12-29)

- i1, i2, i4_checks.py: 저장 출력과 동일. i3, i5_checks.py: 라벨을 빼면 저장 출력과 동일, 출력 파일 갱신.
- i5_modelruns.py: 시스템 Python(numpy 2.5.4)으로 재실행, 종료 코드 0. 라벨을 빼면 저장 출력과 동일, 출력 파일 갱신.
- synth_checks.py: 종료 코드 0, FAILED none, 인용 문자열 누락 없음, 한·영 400쌍. i1 제목 조건과 i5 표 번호의 미결 표시가 사라짐. 남은 표시 1건은 i2의 인쇄 날짜 2026-12-31 두 곳(의도한 문구).
- 저장소 lint: 스크래치의 모의 사본에서만 실행. W52의 doi-duplicate PASS, doi-format PASS(고유 DOI 5개), 한·영 인접 400/400, vocabulary와 leak-check PASS.
- 상태 문구, 발행일, @@PAGES@@ 두 곳은 수정 전과 개수와 내용이 같음.
- 하지 않음: 그림 판독 스크립트 재실행, 브라우저 렌더링, PDF, publication_gate, 재검수.

## Editor note after recheck (2026-12-29)
Per the re-check recommendation (R1), one sentence pair was restored in item 2's access paragraph (KO then EN): the publisher page's reference metadata lists an SSDM extended abstract (2026) by the same nine authors, so part of the results may have been public earlier; not read. No DOI or page numbers were written. This edit was not re-reviewed.
