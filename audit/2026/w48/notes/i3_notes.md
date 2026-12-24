# i3 작성자 메모 (발행 안 함)
- 출처: arXiv:2611.35450 v1 프리프린트. quarantine/w48-s3/2611.35450v1.pdf (sha256 6edb5dc0...). paper.pdf는 같은 파일의 사본.
- 읽은 범위: 16쪽 글 전체(본문 1-6절, 부록 A·B, 참고문헌 목록). 렌더 확인: 식 (1)-(3), 그림 1-9, 표 1-4. 인용 문헌 미열람(특히 모델 원 논문 [21]).
- 판독: i3_figread.py(PDF 벡터, 그림 5·6·8·9) -> i3_figread_out.json/.txt, i3_figread4.py(그림 4 래스터; quarantine/w48-s3/fig4_extracted.png) -> i3_figread4_out.json. 출력의 그림 5b/5d "2" 항목은 6 krad(파란색 키를 공유). 그림 9의 (-18.3, 7.3) 점은 범례 표시.
- 검산: venv_sympy python -I i3_checks.py i3_figread_out.json i3_figread4_out.json -> i3_checks_out.txt (sympy 1.14.0).
- C8의 1 mrad/s pre 값 -15.27 V는 겹친 측정/모사 곡선 두 교점(-15.55, -15.00)의 평균. 1e-8 A의 60 krad 측정값은 이웃 전류 두 점의 평균(그 행에서 색이 가려짐).
- 검수에서 특히 볼 곳: F2(가중치 없는 재맞춤, 저자의 가중치 미상), F3(-14 % 재현 불가는 접선 추정에 의존), F5(환산 계수 7.6 % 차이), F6(모사 peak 위치 읽기 +-0.5 V), F7(대전 비율은 배경 추정), F10(그림 9 대 6g).
- sources.yaml과의 차이: 방사선원은 60Co 감마(yaml key_conditions는 X-ray/gamma-type). yaml의 UNKNOWN(변수 불확도)은 그림 8에 오차 막대가 있음(정의는 없음). yaml read_ranges는 이번에 전체 정독으로 갱신 가능.
- 보충 표 번호 3은 임시. 자체 PASS 선언 없음.
