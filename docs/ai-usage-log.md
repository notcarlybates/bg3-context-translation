# AI 사용 기록

수업의 AI Tool Usage Policy에 맞춰 final project에서 AI를 쓴 내용을 적는다. Report의 AI Usage Declaration은 이 기록을 보고 직접 쓴다. Claude와 작업한 세션마다 한 줄씩 더한다.

## 파일별 작성 주체 (2026-11-16 기준)

| 파일 | 작성 |
|---|---|
| `scripts/common.py` | Claude (agent). 원본 loader |
| `scripts/inspect_data.py` | Claude (agent). 데이터 확인 |
| `scripts/prepare_data.py`, `finetune_mt.py`, `translate_llm.py`, `evaluate.py` | Claude가 만든 뼈대만 있음 (설명과 빈 main). 내용은 아직 없음 |
| `README.md`, `CLAUDE.md`, `TODO.md`, `docs/*.md` | Claude가 정리. 방향과 결정은 본인 |
| `requirements.txt`, `.gitignore` | Claude (agent) |

직접 쓴 코드는 아직 없다.

## 세션 기록

### 2026-11-16, Claude (Cowork agent 세션, Claude Fable 5.2)

| 요청 | 종류 | 만들어진 것 |
|---|---|---|
| 파트너의 stat 프로젝트 레포에 NLP 브랜치를 만들고, 지금 있는 파일로 final project 토대를 준비 | infrastructure | 브랜치, `README.md`, `CLAUDE.md`, `scripts/common.py`, `scripts/inspect_data.py`, 스크립트 뼈대 4개, `requirements.txt`, `.gitignore` |
| bg3-dialog-flowchart 레포를 살펴보고 도움이 될 것을 가져오기. 이전 채팅 내역을 문서에 반영 | 자료 조사, 문서 정리 | `docs/dialog-flowchart.md`, `docs/proposal.md`, README 수정. dialog 자료는 쓰지 않기로 함 |
| 하위 폴더 대신 브랜치 자체를 NLP 프로젝트로 재구성 | infrastructure | 파일 이동, `CLAUDE.md`와 `.gitignore` 다시 작성 |
| 수업 AI policy 요약. BERT가 번역에 맞는지 질문 | 개념 설명 | 없음 (대화) |
| Proposal대로 가는 전체 계획과 현실적인 AI 사용 선 정하기 | 계획 정리 | `TODO.md`, 이 기록, README와 `CLAUDE.md` 수정 |
| AI 사용 선 조정: LLM API 호출 같은 기본 코드는 Claude가 생성하기로 함 | 계획 정리 | `TODO.md`, `CLAUDE.md`, README 수정 |

### 이전 세션 (날짜 미확인), Claude chat

프로젝트 방향을 논의했다. 제목 후보, short description, methodology, dataset 설명의 문구 초안을 Claude가 썼다 (`docs/proposal.md`). 토픽 22번 선택, 두 시스템만 비교, 뺄 조건은 본인이 정했다.
