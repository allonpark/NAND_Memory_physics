# W44 2회차 수정본 초점 재확인 (recheck2)

- 검수자: 독립 검수자 (Claude Sonnet 5.5). 검수일 2026-12-08.
- 범위: recheck.md의 N-B1, N-M1, MINOR 1~8 해소 여부, 2회차 변경 문단의 신규 오류, 머리말·종합과 항목의 일치. 바뀌지 않은 부분은 다시 검수하지 않았다(i3.html은 변경 없음).
- 파일 수정은 이 보고서만 했다. HTML, git, 외부 전송 없음.

## 판정

**전체 PASS** (BLOCKER 0, MAJOR 0, MINOR 3).
이 PASS는 본문 텍스트·수식·수치의 검수 판정이다. 조립 페이지 렌더/PDF 확인(PENDING), merge 승인, 게시(PUBLISHED)를 뜻하지 않는다.

| 대상 | 판정 |
|---|---|
| 머리말 | PASS |
| 항목 1 | PASS (MINOR R-1) |
| 항목 2 | PASS |
| 항목 3 | PASS (변경 없음, 2회차 판정 유지) |
| 항목 4 | PASS |
| 항목 5 | PASS |
| 종합·보충표 | PASS (MINOR R-2) |
| 페이지 밖 기록 | MINOR R-3 |

## 이전 발견의 해소 여부

| ID | 상태 | 근거 |
|---|---|---|
| N-B1 | 해소 | report_tail "항목 2·3·5" KO/EN: 28·33 nm는 평판보다 작고(0.954, 0.809) 20 nm 전극에서 약 1.335배. i5 좌표 표 마지막 행도 "28 nm / 33 nm"로 바뀌고 20 nm 값 병기. sympy 재계산: E(20,28,33) = 1.4731, 1.0522, 0.8928 MV/cm (10^19 cm^-3당), 평판 1.103 대비 1.3355, 0.954, 0.8094 |
| N-M1 | 해소 | i1(경계 a, DOE 행, expected signature, falsification), tail P2·W44-H1: 산물 전류는 signature로만 쓰고 seed를 따로 보정, 분리 불가면 inconclusive. sympy: disturb/산물 = 상수(증배 의존 상쇄), disturb/seed = alpha. KO/EN 대응 확인. 잔여는 R-1 |
| MINOR 1 (Fig. 9) | 해소 | STL 4.58→3.09→3.72, DTL 2.19→2.39e19, one-shot 4.62/2.22. 검수자 600 dpi 판독(4.53/3.04/3.70, 4.60/2.216)과 기재 판독 불확도 ±0.2e18 안. 재계산 R_Deep 0.865/0.828/0.839, STL -32.5% |
| MINOR 2 (Fig. 7) | 해소 | 측정점 약 2e-5 s부터, 1e-2~10 s에서 측정/모델 최대 약 1.26을 항목 5·머리말·종합에 기재. 검수자의 2회차 눈 판독(최대 약 30%)과 정합 |
| MINOR 3 (제목) | 해소 | program은 문헌 측정과 비교(verified), charge-loss만 calibration |
| MINOR 4 (주입 쪽 부호) | 해소 | "gate-side는 확대, channel-side는 경쟁(부호 미정)"으로 통일. 잔류 표현 grep 0건(머리말, i2, 매트릭스, What changed, 가설표) |
| MINOR 5 (D11의 x) | 해소 | x = r_g - r_t, sigma = Q'/(2 pi r_t) 정의. sympy 평판 극한 차이 0 |
| MINOR 6 (c2c의 N 의존) | 해소 | 본문 진술과 Fig. 5 판독(N 약 100까지 상승) 구분. i4, 보충표, 종합 일치 |
| MINOR 7 (초고 이력 문구) | 해소 | "first-draft", "earlier statement", "withdrawn" 류 0건. 머리말의 검수 FAIL 이력은 상태 고지로 판단 |
| MINOR 8 (fulltext_notes_S5) | 부분 해소 | R-3 |

## 남은 MINOR

**R-1. seed 보정의 전이 가정이 명시되지 않음** (i1 critical boundary (a), DOE "Seed calibration" 행, falsification (a); tail P2)
- 사실: seed의 field step 무의존은 v0 이하에서만 확인한다. 판정은 v1<v2<v3에서 이 seed를 분모로 쓴다.
- 추론: v0 이하에서 열 생성이 우세해도 높은 step에서 BTBT/TAT seed가 켜질 수 있다. 그러면 field step 의존이 증배로 오인되거나, TAT의 양의 온도 계수 때문에 impact ionization이 잘못 기각될 수 있다.
- "seed가 field step에 의존하면 inconclusive" 조항이 이미 있어 논리 오류는 아니므로 MINOR. 다만 v0 이하 확인만으로는 이 조건의 성립 여부를 알 수 없다.
- 수정안(KO/EN 한 문장): "v0에서 보정한 seed가 v1~v3에서도 같다는 것은 가정이며 v0 이하 확인으로는 검증되지 않는다. 운용 step에서 따로 확인하지 못하면 판정은 조건부다."

**R-2. 실행·갱신 날짜** (report_tail QC 표, 보충표 5 머리와 [9], 하단 줄; report_head)
- 사실: synth_checks.py/_out.txt는 2026-12-08 03:32, synth_numcheck.py/_out.txt와 report_tail.html은 03:33(+0900)에 수정됐다. 본문은 "2026-12-07에 실행", "last updated 2026-12-07 (36일)"이라고 쓴다.
- 수정안: 실제 날짜 2026-12-08(창 종료 후 37일)로 맞추고 synth_checks의 날짜 계산도 같이 고친다.
- 참고(감점 없음): synth_numcheck는 숫자 문자열이 어느 항목에든 있는지만 본다. 문맥 일치 검사가 아니다.

**R-3. 페이지 밖 기록의 낡은 문장** (fulltext_notes_S5.md L2, L26, L30)
- 말미의 2026-12-07 갱신은 step time 10 us와 Table 1만 정정한다. "Figures not read"는 대체되지 않았는데 이후 그림 3, 7, 9, 10, 12를 읽었다. 기존 줄은 지우지 말고 갱신 절에 한 줄 추가하면 된다.

## 신규 오류·일치성 점검

- 작성자 검산 스크립트(i1~i5, synth) 재실행: 모두 exit 0, 저장 출력과 차이 0줄. synth_numcheck도 exit 0, 차이 0줄.
- KO/EN 변경 문단 35쌍: 유의한 수치 불일치 0. 핵심 정정 문단(N-B1, N-M1)은 의미 대응도 확인.
- 머리말 요약 (1)~(5), 그림 문단, 근거 등급과 항목 본문: 모순을 찾지 못함.
- 보충표 5 [10]: E(28)/E(20) = 20/28, 1.052, 0.954, 0.809 정합.

## 편집자 주의

- 본문의 "검수 미통과, 재검수 대기" 상태 문구는 이 판정 전 기준이다. 상태 문구를 고칠 때는 물리 서술을 바꾸지 않는다. R-1~R-3을 반영해 본문을 바꾸면 변경분을 확인해야 한다.

## UNKNOWN (유지)

S1~S3 본문, 인용 참고문헌 원문, 조립 페이지 렌더/PDF와 도식 배치, 눈·픽셀 판독의 정밀도(bounding-box 판독 0.863/0.837은 재측정하지 않음), 원격 아카이브 최신성, 전체 KO/EN 의미 동등성, floating channel의 seed가 단자에서 관측되는지 여부.

## 검산 코드

<local>\AppData\Local\Temp\claude\s\045137730327\scratchpad\scripts\v3.py (임시 경로)
