# i3 작성자 메모 (발행 안 함)
- 출처: arXiv:2611.17634 v1, 프리프린트. PDF는 quarantine/w46-s3/v1.pdf (sha256 42b15487..., 2026-11-20 사본 b/ax.pdf와 동일).
- 읽은 범위: 17쪽 전체 본문. 기존 노트가 읽지 못한 6쪽과 그림 1-7을 렌더로 확인. 인용 문헌 원문 미열람. 보충자료 없음(arXiv abs 페이지 기준).
- 그림 수치: i3_figread.py가 PDF 벡터 좌표를 읽음(출력 i3_figread_out.txt). RowPress 삼각형 기호는 무게중심 기준, +-200.
- 검산: i3_checks.py -> i3_checks_out.txt (sympy 1.14.0).
- 편집 소스: tools_s3/i3_src.txt -> tools_s3/build.py -> sections/i3.html. HTML을 직접 고치면 소스와 어긋남.
- 검수에서 특히 볼 곳: F1(그림 3g retention 측정점 공백), F2(SS 65 mV/dec 판독과 열이온 한계 논리), F3(그림 4a 축 하한), F5(그림 3c 순증분 해석은 추론), F8(양 끝 subarray).
- F2의 전제: 세로축 major tick 하나가 1 decade(minor tick 2-9 간격으로 확인), 통상 MOS 전도.
- 보충 표 번호는 4로 확정, 소스(i3_src.txt)에도 반영. 2026-12-22 1차 검수 수정은 소스에서 고친 뒤 build.py로 다시 빌드함.
- 자체 PASS 선언 없음.
