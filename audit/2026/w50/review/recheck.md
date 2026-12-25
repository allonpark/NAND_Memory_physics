# W50 재검수 (recheck.md, 수정 라운드 r1)

검수자: Sonnet 5.5. 검수일 2026-12-25. 방법: sections/_orig_r1 대 수정본의 본문 텍스트 diff 전량(7개 파일)과 fixlog_r1.md 대조, 원문(s1~s5) 재확인, 한/영 쌍, 태그, 금지 토큰/누출 스캔 재실행. 대상 파일은 수정하지 않았다.

## 총평: PASS (blocker 0 / major 0 / minor 3)

| 항목 | 판정 | 근거 |
|---|---|---|
| M1 (i3 진단 조건) | PASS | i3 제목, 머리말 요약 (3), 종합 3 표, 5(e), 가설 H3, 카드 EVIDENCE/ASSUMPTION/CONFIDENCE에 "접점 단면 = 와이어 단면, 확산 수송, 진단이며 예측 아님"과 "원문은 길이와 함께 증가를 예상"이 모두 들어감. 원문 Sec. III의 "expected" 서술과 일치 |
| M2 (i2 58 V/11 V) | PASS | i2 제목, 요약 (2), 종합 2(a), F1~F3, 보충표 C4/C7, 카드에 "FG 중성, 그림 2d에서 추정한 2.4 pF(원문에 없음), 상한 12.9 pF로 약 11 V, 기생용량이 크면 약해짐" 명시. 값 58/11 V는 내 재계산(58.3, 10.9)과 일치 |
| m1 (0.63 V 프로파일 의존, λ/R0 해석) | PASS | i3 F4, C8, tail 불일치 (5)에 "프로파일 의존, 확정값 아님, 결론은 0.94 V가 인쇄된 식으로 안 나온다까지". 100 nm 비교도 프로파일 의존 표기. 내 0.55 V는 본문에 넣지 않음(지시대로) |
| m2 (판독값 표기) | PASS | head 표, tail 2(b), 불일치 항목 2(3)(4), 항목 3(6)에 "약/판독값" 추가 확인 |
| m3 (p 값 명세 의존) | PASS | i4 F2, C4, 카드, 종합 5(a), 보충표 6 [4]에 "이 보고서의 회귀 명세에서, 명세에 따라 달라짐" 추가. 단 "약 4×10^-4 (척도 분리)"는 Writer 값이며 나는 재현하지 않음(m-r3) |
| m4 (4.0–4.5 조건부 중앙값) | PASS | i4 결과 (i), F4, C7, C10, 종합 3 표, 보충표 6에 명시. 저자 보충자료(s4s)의 "conditional on reaching the reference shift" 문장 확인. 소자 수(400 V 6개 중 3–4개)는 Data_S1.xlsx 직접 읽은 값과 일치 |
| m5 (Crossref 참고문헌 제목) | PASS | i5에서 GAA nanosheet/CFET/참고문헌 인용 문장이 모두 삭제됨(정규식 0건). 초록 밖 사실 없음 |
| m6 ([new_this_week] 표지) | PASS | 7개 파일 어느 h2에도 없음. W49 관행(archive_gap에만 표지)과도 일치 |
| m8 (i2 PMC 경로) | PASS | i2 소스 박스에 NCBI PMC open-access 공개 저장소, 로그인 없음, Europe PMC PDF 403 명시. 머리말/출처 [2]와 일치 |
| 수정자 자체 수정 4건 | PASS (아래) | 초록 범위 내, 새 오류 없음 |
| 같은 유형 누락 재탐색 | PASS | 아래 |
| 한·영 쌍, 태그, id, 금지 토큰, 누출 | PASS | 아래 |

## 수정자가 지적 밖에서 자체 수정한 항목

1. i5 제목 "retention 회복" → "저장 노드 변동이 taper 없는 cell보다 작아짐". 초록 원문: "Reducing Tch from 5 to 4 nm suppresses the '1' and '0' state storage-node voltage fluctuations below those of the non-tapered cell while retaining a higher Ion". 제목의 문장이 초록과 일치하며 초록 밖 사실 없음. i5 카드/인과 사슬의 "restores GCC"는 저자 서술(초록의 "to restore GCC")이고 경쟁 사슬 문단이 "회복이 GCC 때문이라고 단정할 수 없음"으로 한정. PASS.
2. "early drift" 0.67: 600 V 소자의 값이라는 추가. 내가 Data_S1.xlsx에서 계산한 N*/Nf 중앙값은 600 V 0.667(IQR 0.50–0.76), 400 V 0.50이며 초록의 "early drift"는 600 V를 말하므로(s4 초록 "...early drift shortens the life by a factor of 0.82") 정확. i4 F3, tail 2(c), 불일치 항목 4 (3) 모두 일관. PASS.
3. 4° 대용 cell 5.7배와 누적 치수 0.987에 "곧은 옆벽, 같은 단 간격, 맨 아래 cell 중심 기준" 추가. 내 재계산(tan4°/tan0.7° = 5.72, 중심 기준 0.987, 상단면 기준 0.818, 전체 깊이 1.145)과 일치하며 기준에 따라 값이 달라지므로 전제를 붙인 것이 옳다. head 요약 (5), tail 5(c), 카드 EVIDENCE, i5 CONTRADICTING DATA 모두 반영. PASS.
4. 반경 20 % 감소 시 4.4 %, 3.5 %에 "예시 치수비(t/R = 0.5, Tch/R = 0.2)" 추가, β < 1 방향 반전에 "이 보고서의 최소 모델(한 종류의 결함, 누적 손상)" 추가, i2 제목의 window 문장 완화("these data do not show the window growing with injection"). 4.4/3.5 %는 내 재계산(λ비 0.9651, 전계 ×1.0439)과 일치하고 tail 종합 7, matrix 6행, i5 본문이 같은 전제를 말한다. i2 완화는 F6(300 K window 약 27/29/28 V)과 원문 렌더 읽기와 일치. 새 오류 없음. PASS.

## 같은 유형(조건이 제목, 요약, 종합, 카드, 가설에서 탈락) 재탐색

수정 후 문서에서 다음 주장을 전부 찾아 조건 동반 여부를 확인했다.
- 58 V/11 V: i2 F1, C4, tail 2(a)/불일치 목록 (2개 위치)에 모두 조건 동반(제목과 head 요약 (2) 포함).
- 0.63 V, 0.24–0.27 V/0.11–0.12 V, "길이에 거의 무관/원문과 반대": i3 제목, F5, 카드, head 요약 (3)과 "종합 주제", tail 종합 3 표 3행, 5(e), 모순 matrix 4행, H3, 보충표 6 [3]에 조건 동반. 잔여 무조건 문장 없음.
- 4.0–4.5배와 4.3→3.9, 4.1→3.1: 조건부 중앙값 표기 동반. 400 V "정보 없음": 25 °C 한정 유지.
- 5.7배, 0.987, 4.4 %/3.5 %: 전제 동반.
- 가설 H1~H7: H3은 가정부와 원문의 예상을 병기. H4, H6는 등급 D. H5, H7는 EXTRAPOLATION_ONLY. 반증 조건 모두 있음.

## 형식과 누출 재점검

- 한/영 `<p lang>`: 7개 파일 모두 ko 다음 en, 비쌍 0건(총 662개). 한/영 쌍의 수치 집합 비교에서 수정 전후 차이는 동일한 정규식 잡음(천 단위, 접미 0 등)뿐이며 신규 불일치 없음. 태그 균형 전부 일치, id 중복 0.
- 금지 토큰(claude/opus/anthropic/gpt/codex/gemini/copilot), 로컬 경로, quarantine/sources.yaml/w50-s*, 회사명, gmail, 기밀 표기: 7개 파일 0건. 저자의 AI 도구 이름은 "AI 도구"로만 표기.
- synth_checks_out.txt 말미 "FAILED: none / OPEN: none". 내가 확인할 수 있는 한 계산식은 변경되지 않았고 검산 출력은 이전과 동일하다는 fixlog 서술과 모순 없음(내가 스크립트를 재실행하지는 않음).

## Minor (잔여)

- m-r1. tail의 경쟁 메커니즘 표 i3 행은 "끝 온도 고정, 확산 수송 시"만 적고 "접점 단면 = 와이어 단면"은 F5 참조로 대신한다. 다른 모든 곳에는 있으므로 허용 범위지만 한 구절 추가하면 일관된다.
- m-r2. sources.yaml(s2: Europe PMC fullTextXML, figures/SI not read)과 synth_notes.md, i2_notes.md에 옛 서술이 남아 있다. 게시물이 아니므로 차단 사유는 아니나 fixlog가 audit 기록으로 남겼다. 편집자가 manifest를 갱신할 것.
- m-r3. i4의 p ≈ 7×10^-5와 "척도 분리 4×10^-4"는 Writer 값이다. 내 독립 구간절단 회귀는 LR 14.8, p 약 1.2×10^-4로 같은 자릿수이며, 본문이 "명세에 따라 달라짐, 정밀값으로 읽지 말 것"이라고 한정하므로 현재 서술은 정당하다. 또한 이전 지적(m9, m10)은 편집자 몫으로 남아 있다: 저장소 비교 주장은 UNKNOWN이고, 상태 줄 "독립 검수 대기"와 PDF 미확인 문구는 검수 후 편집자가 갱신해야 한다. green Actions run과 배포 URL 응답 없이 PUBLISHED로 쓰지 말 것.

## 한국어 결론

판정: PASS. blocker 0, major 0, minor 3. M1, M2와 m1~m6, m8이 모두 반영되었고, 수정자가 지적 밖에서 고친 네 가지도 초록과 원문, 내 재계산에 맞으며 새 오류를 만들지 않았다. 조건 탈락 유형의 잔여 사례는 없고, 한/영 쌍, 태그, 금지 토큰, 누출 점검을 통과했다. 사실(원문 대조와 재계산으로 확인)과 Writer 값 의존(항목 3 길이 의존 solver, 4×10^-4 p 값)을 구분해 본문이 한정하고 있다.
