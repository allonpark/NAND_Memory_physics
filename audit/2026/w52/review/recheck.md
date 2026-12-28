# W52 재검수 (fix round r1) — recheck

검수자: 독립 검수자(Sonnet 5.5). 대상: work/w52/sections (수정본) 대 sections/_orig_r1 (원본). 대상 파일은 수정하지 않았다.
방법: 문장 단위 텍스트 diff, 합본 모의 lint(head, i1~i5, tail 순서), 저장된 IOP 페이지 메타태그 직접 확인, i1~i5·synth 검산 스크립트 재실행.

## 총평

**PASS (조건부). blocker 0, major 0, minor 3 (모두 편집자 판단 또는 권고, 게시 차단 아님).**
1차 검수의 major 3건(M1, M2, M3)은 모두 해소로 판단한다. 새 오류는 발견하지 못했다.

## 결과표

| 항목 | 판정 | 근거(위치, 재계산) | 요구 |
|---|---|---|---|
| M1 i2 제목 | PASS | h2에 "constant-current VTH, uniform stored charge" 가정, "direction of both follows", "size of the gain above 100% is not explained" 추가. 본문 i2.html 31행(가정), 100행(항등식 적용 범위)과 일치. head 요약 (2), tail 1.2·가정 표에도 같은 가정이 이미 있음 | 없음 |
| M1 i3 제목 | PASS | "at least 5.7 and 7.3 times ... (lower bounds; oxide and doping effects are not separated)". i3_checks C3 출력(sub1.5 > 5.7, sub20 > 7.3)과 일치, 재실행 출력 동일. head 표 3행도 "기판 타격 값은 하한, punch-through 방지 도핑도 뺌"으로 대응 | 없음 |
| M1 i4 제목 | PASS | "positive side at 1.06 kHz (possibly because the sweep amplitude was too small)", "noisy 3 kHz curve". i4_checks 재실행 출력 동일. head 요약 (4)에 같은 조건 반영, KO/EN 쌍 확인 | 없음 |
| M1 i1 제목(m1) | PASS | "equal cell dimensions, a uniformly filled spacer and no vertical loss" 추가. i1 본문 선형 확산 가정과 일치 | 없음 |
| M1 head 요약·표 | PASS | head diff: 요약 (2) 방향만 설명·크기 미설명, (4) PZT 조건, 표 3행 하한·도핑 반영. KO/EN 대응 유지 | 없음 |
| M2 DOI 삭제 | PASS | sections, i2_checks.py, synth_notes.md에서 `10.21203` 0건(grep). "W49 항목 4 / W49 item 4"만 남음. 합본 모의 lint doi-duplicate W52 PASS(전 주 PASS), doi-format W52 PASS(고유 DOI 5개) | 없음 |
| M3 확장 초록 문장 삭제 | PASS (삭제 자체는 타당) | 아래 "메타태그 직접 확인" 참조. 삭제 후 i2·head·tail 어디에도 "확장 초록" 잔존 없음. 미검증 주장은 남아 있지 않음 | 아래 권고 R1 |
| m2 i5 재현 표현 | PASS | 제목, 등급 문장, 점검 문단, "남는 것 (i)", head 행 5·등급 문단에 "두께 곡선·rms는 재현, 1200 °C 압력비 5.59 대 4.7 불일치" 반영. 1100 °C 2.92 대 2.8도 추가. 내 재계산(1차)과 i5_modelruns_out.txt 26~29행(1.74, 2.00, 2.92, 5.59)이 일치 | 없음 |
| m3 보충 표 표기 | PASS | i5 접근 문단 "원문 보충자료의 표 SI-1, 그림 SI-4"로 구분 | 없음 |
| m4 C번호 정렬 | PASS | i3_checks_out 2행, 9~14행에서 C번호는 보충 표 기준, 표에 없는 줄은 aux. i1·i2·i3·i4·i5·synth 스크립트를 venv로 재실행해 저장된 출력과 일치(i4는 json 인자, i5는 폴더 인자 필요). i5_modelruns.py는 인자·numpy 필요로 재실행 안 함(UNKNOWN, 1차에 C8 5.59를 독립 재현함) | 없음 |
| m5 i4 F6 잡음 | PASS | 카드 본문, (iii), tail 불일치 목록 (3)에 "잡음이 큰 곡선", ±0.6 V를 1 kHz 곡선으로 한정. 3 kHz 20 % 감소가 잡음 폭 수준이라는 단서 추가. KO/EN 짝 확인 | 없음 |
| m6 빌린 치수 | PASS | "공칭 평균값", 33 nm = 25 + 8 합산값임을 KO/EN 모두 명시. 원문(W49 항목 4)과 대조하는 부분은 1차에서 확인한 값(25, 8, 1.67, 1.67, 8, 1.69, 5 nm)과 동일 | 없음 |
| m7 상태 문구·@@PAGES@@·발행일 | 편집자 사항(미해결) | 합본에 `@@PAGES@@` 2곳 남음(head 22~23행 부근). publication_gate는 이 상태로도 PASS(1차와 동일) | 조립 시 치환, 발행일 12-28/12-29 결정 |
| m8 i5 LOCOS 등급 B/C | 미변경 | 수정자가 그대로 둠. 두 단면, 해상도 낮음 단서가 본문에 있으므로 차단 사유 아님 | 편집자 판단 |
| m9 비게시 파일 | 부분 해소 | i2_checks.py DOI 주석 삭제 확인. sources.yaml의 로컬 경로·도구명은 게시 대상 아님이므로 유지 가능 | 없음 |

## 메타태그 직접 확인 (M3 판정)

- quarantine/w52-s2/iop_landing.html (Python -I, 정규식)에서 `citation_reference` 메타태그 30개를 확인했다.
- 그중 하나: `citation_conference_title=Ext. Abstr. Int. Conf. Solid State Devices and Materials`, 저자 Kim K., Verreck D., Trivedi K., Breuil L., Paul T., Lorant C., Van den Bosch G., De Boeck J., Rosmeulen M. (9명), `citation_publication_date=2026`, `citation_firstpage=p B–7`, `citation_lastpage=01`.
- 같은 페이지의 `citation_author` 9명은 Kwanyong Kim, Devin Verreck, Kruti Trivedi, Laurent Breuil, Tathagata Paul, Christophe Lorant, Geert Van den Bosch, Jo De Boeck, Maarten Rosmeulen이다. 성과 이니셜이 9명 모두 일치한다.
- 결론: 수정자의 보고는 사실이다. 1차 검수 M3의 "재현 불가" 판단은 화면 본문과 Crossref만 본 데 따른 오류였고, 이 자리에서 정정한다. 단 이 사실은 메타태그에만 있고(화면 본문에는 없음), 해당 초록 자체는 읽지 않았으며, 쪽 번호는 메타데이터 분해 결과(`p B–7`, `01`)다. "p. B-7-01"이라는 한 문자열이 아니라 두 필드이므로 인용 시 "메타데이터상"이라고 쓰는 편이 안전하다.
- 따라서 M3의 원래 지적(근거 불충분한 주장)은 "문장이 틀렸다"가 아니라 "문장이 근거가 있으나 본문에서 재현할 수 없는 위치(메타태그)에만 있어 근거 표시가 약했다"로 바뀐다. 삭제는 안전한 조치였지만 필수는 아니었다.

## 유보 삭제의 적절성 (날짜 규칙) — 권고 R1

- 사실: 분류는 논문 자체의 온라인 날짜(2026-12-21, 게재일)로 결정되며, 확장 초록의 존재는 분류를 바꾸지 않는다. 따라서 날짜 규칙상 유보를 반드시 유지할 의무는 없다. 삭제 후에도 분류와 날짜 서술은 틀리지 않는다.
- 추정: 항목 1은 같은 종류의 유보("SSDM 2026 발표를 확장")를 유지하고 있다. 항목 2만 빠지면 두 항목의 선행 공개 가능성 표기가 비대칭이 되고, 독자가 항목 2의 "이번 주 신규"를 더 강하게 읽을 수 있다. 메타데이터가 선행 초록의 존재를 뒷받침하므로 사실에 근거한 보수적 유보다.
- 권고(편집자 결정): 한 문장으로 복원하는 편을 권한다. 예: "출판사 페이지의 참고문헌 메타데이터에 같은 저자 9명의 SSDM 확장 초록(2026)이 있어 결과의 일부가 먼저 공개되었을 수 있으며, 그 초록은 읽지 않았습니다." EN 문장을 바로 뒤에 짝지어 둘 것. head에는 "두 항목에 유보" 문단을 원복하고, tail QC·다음호 점검의 해당 문장은 "정식으로 열릴 때만 확인" 형태로 복원할 수 있다(원본은 sections/_orig_r1). 복원하지 않는 선택도 허용되며 FAIL 사유는 아니다. 복원하면 근거 표기는 "메타태그, 본문 미확인"으로 한정하고 DOI·쪽 번호를 새로 쓰지 말 것.

## 새 오류와 같은 유형 누락 점검

- 새 오류: 없음. 신규 문장 수치(5.7, 7.3, 5.59, 4.7, 2.92, 2.8, 1.06 kHz, ±0.6 V, 25 + 8 = 33)를 스크립트 출력과 대조했고 일치한다. 신규 KO 문장은 모두 바로 뒤에 EN 짝이 있다.
- lint 재실행(합본 모의, `python -I scripts/report_lint.py all --report-only`): W52 doi-format PASS(고유 DOI 5개), doi-duplicate PASS(전 주 겹침 없음, 1차의 FAIL 해소), kr-en-adjacency PASS(ko=400, en=400, 누락 0), vocabulary PASS(318 토큰), leak-check PASS. 전체 SUMMARY: WARN=1(W40 기존), PASS=79, NA=34. `policy --offline` 실행 완료, `publication_gate.py check` W52 PASS(단 `@@PAGES@@`가 남은 상태에서도 PASS이므로 게이트는 이를 잡지 못함).
- 제목 조건 누락 같은 유형 재점검: i5 제목은 m2 수정으로 보완됨. i1~i4 제목, head 요약·표, tail 가설·불일치 목록 모두 본문 가정(i2 정전류·고른 전하, i3 도핑, i4 양의 쪽 1.06 kHz)과 일치. 남은 누락 없음.
- 제목은 영어 h2 하나만 있는 구조(이전 주와 동일)라 제목 KO/EN 짝 문제는 없다.

## 마이너 목록 (잔여)

1. R1: 항목 2 선행 공개 유보 복원 권고(위 참조, 편집자 결정).
2. m7: `@@PAGES@@` 치환, 상태 문구("검수 대기" 등) 교체, 발행일 12-28 대 12-29 결정은 조립 단계에서 처리.
3. m8: i5 LOCOS 등급 B 대 C는 편집자 판단.

## UNKNOWN

- i5_modelruns.py 재실행(인자·numpy 필요)은 하지 않았다. 5.59 등은 1차 독립 재계산과 저장 출력으로 확인.
- 그림 판독 스크립트, 브라우저 렌더링, PDF 쪽수는 이번 라운드에서 재확인하지 않았다.
- 확장 초록의 내용, 쪽 번호의 정확한 형식은 읽지 못했다(메타태그 분해값만 확인).

## 한국어 요약

수정 라운드 r1은 M1(i1~i4 제목, head 요약·표), M2(DOI 삭제), M3(확장 초록 문장 삭제), m1~m6을 의도대로 반영했고 새 오류는 없다. 합본 모의 lint는 doi-duplicate가 PASS로 바뀌었고 나머지도 모두 PASS다. 판정 PASS, blocker 0, major 0, minor 3(R1 유보 복원 권고, m7 조립 항목, m8 등급 판단). 사실: 저장된 IOP 페이지의 citation_reference 30개 중 같은 저자 9명의 SSDM 확장 초록(2026, p B–7)이 있어 수정자 보고가 맞고, 1차 M3의 "재현 불가" 판단은 내 오류였다. 권고: 항목 2의 "먼저 공개되었을 수 있음" 유보를 메타데이터 근거 한 문장으로 복원하되, 복원하지 않아도 FAIL은 아니다.
