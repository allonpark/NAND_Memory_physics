# i1 작성자 메모 (발행 안 함)
- 소스: w47-s1, arXiv:2611.27479 v1 (quarantine/w47-s1/v1/paper.pdf, sha256 b5a2f6c9...). v2(53e342e9...)는 텍스트 diff와 내장 이미지 해시로 비교.
- 읽은 범위: v1 5쪽 본문과 참고문헌 목록 전체, 그림 1-7 렌더(그림 6은 비교표). 인용 원문 미열람. 보충자료 없음.
- sources.yaml과 다른 점: (1) "PDF footer says accepted at ISSCC 2027"은 v2에만 있음. v1 첫 쪽은 (c) 2027 IEEE 표시뿐. (2) "figures NOT viewed"였으나 이번에 모두 확인. (3) 정확도의 적분 시간 550 ns(그림 5 주석)와 효율의 360 ns가 다르다는 점이 yaml에 없음. (4) "four NAND arrays sharing row-line hybrid bonds"는 맞음.
- 그림 판독: i1_figread.py(시스템 python, numpy/PIL; 인자 = PDF 내장 이미지 n4/n5a/n5b.png 폴더, 출력 JSON). 겹친 원형 점 하나(그림 5 오른쪽, 약 5.0 TOPS/W)는 보이는 가장자리로 중심 추정. 검산은 i1_checks.py(venv_sympy)가 i1_figread_out.json을 읽음.
- 검수 요청 지점: F2 바닥(모델 p 의존), F4 상한 가정, F6 row-line=SSL 해석(본문은 row-line이라고만 함), F8a 시간 표기, 근거 등급 B(프리프린트 측정값), CIFAR 10,000장 가정.
- 보충 표 번호 1은 임시.
- 보충 표의 C번호와 검산 스크립트의 C번호는 C8 이후 서로 다름(스크립트 C8 = 표 C8, C9, C11 / C9 = C10 / C10 = C12 / C11 = C13; 스크립트 C12의 47/48은 F6 본문).
