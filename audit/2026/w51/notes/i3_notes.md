# W51 item 3 작성자 메모 (발행 안 함)
- 읽은 범위: arXiv 2612.27518 v1 PDF 3쪽 전부(본문 2쪽 + 참고문헌). 1쪽(그림 1 포함)과 2쪽을 렌더해 눈으로 확인. sha256 b5903ffd...919206.
- 읽지 않음: 원 논문(Science 393, 1134-1138), 보충자료, Zenodo 자료, 인용 문헌 13편, 원저자 반론 유무.
- sources.yaml과의 차이: (1) yaml은 그림 1 미열람 -> 이번에 열람. (2) yaml의 원 논문 DOI 10.1126/science.aec7337은 PDF 본문/참고문헌에 없음 -> 본문에 쓰지 않음(arXiv 레코드에서 온 값인지 이 작업에서는 확인 안 함). (3) yaml "about 2 pages, reference list included" -> 실제 PDF는 3쪽.
- 원문 내부 차이: Sc 금속 둘째 봉우리 본문 406 eV, 그림 극대 판독 약 407.0 eV(F6).
- 검산: i3_figread.py(그림 판독, 시스템 python + PyMuPDF/numpy) -> i3_figread_out.json/txt; i3_checks.py(SymPy 1.14.0) -> i3_checks_out.txt.
- 검수 때 볼 곳: F2/F3의 선형 혼합 가정과 기준 스펙트럼 대표성, C5의 이동 범위(±1 eV)는 작성자가 고른 값. F4는 원 논문이 피로/회복 추적을 주장했다는 Comment 문장에서 끌어낸 추론.
- 표 번호 Supplementary Table 3은 임시.
