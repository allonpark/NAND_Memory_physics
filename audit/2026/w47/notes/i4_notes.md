# i4 작성자 메모 (발행 안 함) — w47-s4, arXiv:2611.25096 v1
- 읽은 범위: PDF 3쪽 전체 텍스트. 렌더 확인: 1쪽 전체, 2쪽 본문·표 I-III·그림 1-2. 3쪽(참고문헌)은 텍스트만. 인용 원문 미열람.
- PDF: 기존 quarantine 사본 사용(재다운로드 안 함), sha256 67811eccdf970b7eaeeb24d35d1835d557709dd00f13b4360f2eed3e4f2e7a02.
- arXiv 초록 페이지 재조회(2026-12-25): v1 단독, 2026-11-18 19:34:18 UTC, comment "Accepted for publication at ICSEE 2026".
- sources.yaml과 다른 점
  1. yaml은 fresh-state slack을 UNKNOWN으로 적었으나 원문 III절에 "initially closed with zero slack in the fresh design"이 있음(렌더 확인).
  2. yaml venue는 "not peer reviewed as far as checked"이나 arXiv comment에 ICSEE 2026 채택 표기가 있음. 게재본은 미확인.
  3. yaml은 그림 미열람. 이번에 렌더로 봄: Scenario B는 조합논리 없는 직접 연결.
- 검산: i4_checks.py -> i4_checks_out.txt (sympy 1.14.0).
- 검수 요청 지점: F2(b)의 clock 경로 동일 가정과 F6의 약화, F5의 겉보기 에너지(두 점 맞춤), hold 등급 C, C4 반올림 폭(-31, -4를 ±0.5로 취급).
- Supplementary Table 번호 4는 임시.

## 1차 검수 뒤 수정 (2026-12-25)
- 등급: hold는 방향만 C, 크기 D. setup의 온도차 몫 3–5%는 조건부 D. 검산 C10 추가. 변경 전문은 review/fixlog_r1.md.
