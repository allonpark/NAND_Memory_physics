# W50 종합(머리말·꼬리말) 작업 노트 — 내부용, 게시 금지
작성 2026-12-25. 상태: 독립 검수 대기, PDF 미확인.

## 범위
- 읽음: sources.yaml, rejected.md, writer_prompt_template.txt, i1~i5.html(영문 전체, 국문은 일부), i*_notes.md, i*_checks_out.txt, i4_datacheck_out.txt, W49 head/tail/synth_checks/synth_notes. 이전 호 연결은 항목이 이미 인용한 W47~W49 것만(스크립트 [5]).
- 하지 않음: 원 논문 재대조, 브라우저·PDF 확인, 공개 저장소 대조(편집자가 했다는 통보를 그대로 적음), 서지 재조회. git·외부 전송 없음.

## 실행
- i1~i5_checks.py(venv_sympy, -I), i2_figread.py와 i4_xlsx2csv.py + i4_datacheck.py(시스템 python, -I) 재실행: 모두 종료 코드 0, 저장된 출력과 동일. 재실행 출력은 임시 폴더에만 둠.
- synth_checks.py -> synth_checks_out.txt: 실패 0, OPEN 0.
- 문자열 점검은 숫자·표현의 존재만 확인하며 의미의 일치는 보장하지 않음.
- [6]의 "not explained" 12건 가운데 종합부 것은 2건(선정 문단의 연도 반복, 종합 7의 "항목 5" 지칭)이고 문장 차이. 항목 쪽 10건은 영어 어순·지칭·"50만"/500,000 표기 차이로 보이며 수치 충돌은 못 찾음.

## 항목 파일(수정하지 않음)
1. 보충 표 번호: 항목 1~5에 1~5, 겹침 없음. 항목 안 참조도 자기 번호만 가리킴.
2. 수치 오류는 항목 간 대조에서 찾지 못함(원문 재대조 아님).
3. i1.html 제목에만 [new_this_week]가 붙어 있음. 형식 통일 여부는 편집자 판단.
4. i2.html 소스 박스는 "open copy at PubMed Central"이라고만 적음. NCBI 공개 버킷 경로와 403은 머리말 접근 수준 문단과 출처 [2]에 밝힘. 항목에도 적을지 편집자 판단.

## 새로 정리한 식(ENGINEERING_INFERENCE, 등급 C, VNAND 적용은 EXTRAPOLATION_ONLY)
- 항목 1(1/g), 2·4(g), 5(lambda^2에 g)의 보정이 같은 g(u)=ln(1+u)/u임을 sympy로 확인. 새 수치는 넣지 않음(1.233, 1.044, 0.965는 항목의 값 재현).

## 검수자가 볼 점
1. 종합 2(a)의 58 V(11 V)는 항목 2의 용량 추정과 중성 FG 가정에 의존.
2. 종합 3 표와 5(e)의 항목 3 재계산은 접점 단면 = 와이어 단면, 확산 수송 가정. 진단용.
3. 종합 7의 "gate 제어가 약해지지 않음"은 막 두께 고정, 층 전하 없음, 얇은 channel에 한정.
4. 근거 등급 B를 네 곳으로 센 것(항목 2 하나, 3 하나, 4 둘)이 항목의 CONFIDENCE 칸과 맞는지.
5. W50-H4, H6은 항목의 반증 조건에서 방향을 정해 만든 가설(D).

## sources.yaml과의 차이(본문은 항목을 따름)
- s2~s4의 "그림·보충자료 미열람"은 항목 작성에서 해소. s1 "직접 3D NAND"는 초록에 NAND가 없어 추론으로 표기. s5의 "vertical" 표현은 초록에 없어 쓰지 않음.

## 편집자가 갱신할 자리
- 검수 상태와 PDF 확인: 머리말 첫 문단(한·영), label, 검수 상태 문단, QC 도입 문단, QC 칸(Page structure, Independent review), footer. 바꾸면 synth_checks.py [9b]도 갱신.
- 발행일: kicker, 첫 문단, footer는 2026-12-25로 적음. 발행이 늦어지면 수정.
