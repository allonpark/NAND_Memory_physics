# W44 수정본 재검수 (2026-12-07, 대상 HTML 미수정)

## 판정
| 대상 | 판정 | 남은 BLOCKER / MAJOR / MINOR |
|---|---|---|
| 항목 1 | FAIL | 0 / 1 / 0 |
| 항목 2 | PASS (초록 수준·자체 유도) | 0 / 0 / 1 |
| 항목 3 | PASS (초록 수준·자체 유도) | 0 / 0 / 0 |
| 항목 4 | PASS (그림은 눈 판독 근사) | 0 / 0 / 2 |
| 항목 5 | FAIL (N-B1의 표 라벨) | N-B1 공유 / 0 / 3 |
| 종합·머리말 | FAIL (N-B1) | 1 / 0 / 1 |
| 공통·기록 | - | 0 / 0 / 1 |
| 날짜 | PASS | - |
| KR/EN | 수치 PASS, 전문 의미 일치 UNKNOWN | - |
| **전체** | **FAIL** | **BLOCKER 1, MAJOR 1, MINOR 8** |

1차 지적: BLOCKER 2/2 해소, MAJOR 14/14 해소. 남은 FAIL 사유는 수정에서 새로 들어간 2건이다.

검산: review/verify_recheck.py, verify_recheck_out.txt (새로 작성). 작성자 검산 6개 재실행 exit 0, 저장 출력과 diff 0줄. 보충 표 1, 3, 4, 5의 숫자를 검산 출력과 기계 대조했고 불일치는 입력값·지수 표기 차이뿐(보충 표 2는 기호 scaling이며 1차에서 확인).

## 새 지적

### N-B1 BLOCKER. 경우 B의 "안쪽 끝에서 평판보다 작다"는 방향이 반대
- 위치: report_tail.html L9–10(종합 "항목 2·3·5", KO/EN), i5.html L88(좌표 표 마지막 행).
- 근거: 경우 B(전극 20 nm, 20–33 nm를 ε_TOX)의 안쪽 끝은 filler 반경 20 nm이다. 그곳 field는 1.473 MV/cm, planar 1.103 대비 1.335배로 평판보다 크다. 보고서의 0.954는 28 nm(채널/TOX 표면)의 값이다(i5_checks 출력 [11d]도 "at 28 nm 0.9536"). 28 nm 0.954, 33 nm 0.809는 맞다. 전하 없는 동축 층의 field는 1/r이므로 안쪽 끝이 가장 크다.
- 영향: 종합이 "both at its inner edge (the filler radius) and at the TOX/CTL interface below planar"라고 쓰고 거기서 일반화 한계를 결론짓는다.
- 수정: "28 nm(채널/TOX 표면)와 33 nm에서 평판보다 작다(0.954, 0.809). 전극 위치 20 nm에서는 1.34배로 크다"로 KO/EN 모두. i5 표 행 라벨은 "at 28 nm / at 33 nm"로.

### N-M1 MAJOR. 항목 1 DOE에서 CSL/BL 전류를 seed(분모)와 생성물(signature)로 동시에 사용
- 위치: i1.html L63–64(boundary a), L76(Seed supply 행), L82–83(expected signature, falsification a), L98; tail의 P2, W44-H1로 전파.
- 근거: DOE는 hold 중 CSL/BL 전류를 seed 전류로 정의해 disturb를 나눈다. 같은 문단의 expected signature는 그 전류를 "생성 hole의 흐름"(impact ionization 산물)이라 한다. 산물 전류 ∝ seed × 증배(α)이므로 이것으로 규격화하면 α의 온도·field step 의존이 상쇄되어 falsification (a)가 시험력을 잃거나 오기각한다. 또한 floating boosted channel이면 select TR이 꺼져 channel 내부 seed가 CSL/BL에 나타난다는 보장이 없다(초록에 정보 없음, UNKNOWN).
- 수정: seed와 산물을 분리한다. 예: seed는 II가 무시되는 작은 field step에서의 누설/생성 속도(또는 test structure의 주입 seed)로 따로 보정하고, hole 전류는 산물 signature로만 쓴다. 분리할 수 없으면 온도 시험은 inconclusive로 명시.

### MINOR
1. i5 Fig. 9 판독이 낮게 치우침(i5 L24–25 causal chain, 확인 표, 보충 4 [13], 보충 5 [8]). 600 dpi 픽셀 측정: STL 4.53 → 3.04 → 3.70e18, one-shot 4.60e18, R_Deep 0.866 / 0.828 / refill 0.841. 보고 4.4/2.9/3.5, 0.873/0.835/0.845. 방향과 결론은 같음. 갱신 또는 불확도(±0.2e18) 표기.
2. i5 Fig. 7: 측정점은 약 2e-5 s부터(보고 "약 1e-4"). 약 1e-2–10 s에서 측정이 모델보다 눈에 띄게 높음(최대 약 30 %, 눈 판독)인데 언급 없음. interval 결론의 시간대이므로 기록 권장.
3. i5 제목: program 모델도 "calibrated"라 함. 원문은 Fig. 3을 "verified by comparison", Fig. 7만 calibration.
4. 항목 2: 제목은 고쳤으나 머리말 요약 (2)(report_head L37)와 대조표·H7의 "더할지 뺄지는 주입 쪽에 달림"이 남음. 초록은 gate 쪽 확대, channel 쪽은 경쟁(부호 미정). "gate 쪽은 확대, channel 쪽은 경쟁"으로.
5. i4 D11(L61, 보충 3 L128) "planar limit −σx/ε"의 x 미정의(sheet–gate 거리로 명시).
6. i4: "cycle-to-cycle은 N과 무관"(본문 인용)이지만 Fig. 5에서는 N 약 100 이하에서 증가(VCO 3.5→4.9e-6, PLL 5.3→7.6e-6). 그림 불일치 목록에 추가 권장.
7. 게시 본문에 초안 이력 문구("이전 판의 서술은 틀렸고 정정", "first-draft claim ... withdrawn")가 남음. 독자는 초안을 본 적이 없으므로 QC/내부 기록으로 이동.
8. 페이지 밖 기록 낡음: fulltext_notes_S5.md L2, L18("Figures not read", "Table 1 scrambled", "10 s").

## 1차 지적별 판정
| ID | 판정 | 확인 근거 |
|---|---|---|
| 4-B1 식 (12)(13) 조판 | 해소 | p.14 렌더의 적층 분수와 일치. 철회 문구 정확 |
| 5-B1 STL 재충전 | 해소 | Fig. 9, Sec. 3.1과 일치. 본문·도식 문구·card·종합 반영 |
| 5-M1 calibration 한 조건 | 해소 | Fig. 3 범례 22/6/6/6, 42/6/6/6; Fig. 7 시간 계열 확인 |
| 5-M2 식 (8) | 해소 | p.5 렌더에서 인쇄식 확인, t=0에서 0 |
| 5-M3 식 (6) 경계 | 해소(파생 오류 N-B1) | 독립 해와 20개 난수 조건 상대차 2e-16. A/B/C field·zero 반경·image 비 모두 재현 |
| 4-M1 1.5/150 | 해소 | Fig. 5/9/11 렌더: 비 약 30–55, 1.22, 기준 BW 불일치 확인 |
| 4-M2 Fig. 6 반대 데이터 | 해소 | Fig. 6/7/8 렌더 판독 일치 |
| 4-M3 D11 부호 | 해소 | −Q′ln(r_g/r_t)/(2πε) |
| 4-M4 등급 | 해소 | C, 머리말 일치 |
| 2-M1 short circuit 식 | 해소 | 새 식, 부호 반전 위치 u=f/2, 평균 −(y/2)(1−f) 수치 확인 |
| 2-M2 제목 | 해소(잔여 MINOR 4) | |
| 1-M1 W43 item 3 | 해소 | 광학 rate 측정, α(E) 직접 측정 아님 |
| 1-M2 온도 부호 | 해소(새 N-M1) | d ln M/dT 식 sympy 일치, 순 부호 비고정 서술 적정 |
| S-M1 중복 검사 | 해소 | ledger(S1,S5), origin/main audit/w41(S1), S2–S4 0건 확인 |
| S-M2 보충 표 | 해소 | 표 3, 4, 5 존재, 번호·참조 일치 |
| S-M3 전파 | 해소 | "한 조건", "온도 부호 하나", 조판 오류 지적 제거 |
| 1차 MINOR | 대부분 해소 | W40 번호, D→M_d, β, T_K, Table 1 단서, 반올림, Table 4, 공저자·소속, 권호. 남은 것은 위 MINOR 8 |

## "원문이 틀렸다" 주장 렌더 재확인
- PASS: S4의 t_min 규칙 대 식 (7)(9)(11)(p.12, p.14), filtering 본문 진술 대 Fig. 6(p.9, p.11), Fig. 5/9/11 기준 BW 불일치. S5의 식 (8)(p.5), 약 20 %(p.7), Table 4 단위(p.8), calibration 서술(p.1, p.7), 식 (10) 부호 관례 미기재(p.7).
- 거짓 지적은 이번에는 발견하지 못함.

## 그림 판독 독립 확인
- S4 Fig. 5, 6, 7, 8, 9, 10, 11: 보고 값과 눈 판독 정밀도 안에서 일치.
- S5 Fig. 3, 7, 9, 10, 12: Fig. 10(0.822→0.875), Fig. 12(0.823/0.826/0.833) 일치. Fig. 9, 7은 MINOR 1, 2.

## KR/EN, 날짜
- 변경된 121쌍의 숫자 비교에서 유의한 차이 1건(i4 L38, 단어/숫자 표기). 새 핵심 문단(i1 falsification, i2 결과 4)의 부정·부호 일치 표본 확인. 전수 의미 일치는 UNKNOWN. N-B1은 KO/EN 모두 같은 오류.
- 날짜는 1차 Crossref 재조회(2026-12-03)에서 변경 없음. 이번에 재조회하지 않음.

## UNKNOWN
S1–S3 본문, 인용 문헌, 조립 페이지 render/PDF와 도식 배치, 눈 판독의 정밀도, 원격 archive 갱신 상태, KR/EN 전문 의미 일치, 2026-12-07 시점 Crossref 재조회.

## 게시 전 조치
N-B1과 N-M1 수정 후 해당 문단만 재확인하면 된다. MINOR는 함께 수정 권장.
