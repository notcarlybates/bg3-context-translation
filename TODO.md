# TODO

CS6120 final project. Proposal대로 간다: fine-tuning한 전용 MT vs 범용 LLM, BLEU와 BERTScore로 공식 한국어 번역과 비교. 범위는 더 키우지 않는다 (조건, 모델, 지표 추가 없음).

마감은 12월 첫째 주. 아래 날짜는 12/4쯤 마감이라고 보고 잡은 목표이고, 정확한 마감일을 확인하면 맞춘다.

표시: **[나]** 직접 결정하거나 직접 작성. **[같이]** 내가 쓰고 Claude가 설명, debugging, review. **[Claude]** infrastructure와 boilerplate (API 호출 같은 기본 코드 포함). Claude가 쓴 코드는 한 줄씩 읽고 이해한 뒤 쓴다.

## M0. 토대 (완료, 11/16)

- [x] NLP 브랜치, 데이터 확인(`scripts/inspect_data.py`), 스크립트 뼈대
- [x] Proposal대로 가기로 결정

## M1. 데이터 확정 (목표 11/18 수)

- [ ] [나] 수업 요구사항 확인: 정확한 마감일, report 분량과 형식, 발표 방식, 코드 제출 방법
- [ ] [나] 결정: 쓸 줄의 범위 (대사만 또는 UI와 tooltip 포함), tag와 placeholder 처리
- [ ] [나] 결정: train/dev/test 나누는 방법과 test 크기 (같은 영어 문장이 양쪽에 들어가지 않게)
- [ ] [같이] `scripts/prepare_data.py` 작성

완료 기준: `data/processed/`에 train, dev, test 파일이 있고, 줄 수가 왜 그렇게 나왔는지 설명할 수 있다.

## M2. 환경과 pilot (목표 11/21 토)

- [ ] [Claude] `requirements.txt`에 필요한 라이브러리 추가
- [ ] [나] 내 컴퓨터에서 PyTorch가 GPU(12~16GB)를 쓰는지 확인
- [ ] [나] 결정: pilot에 쓸 MT 모델 후보 1~2개 (Claude가 후보와 차이를 설명)
- [ ] [같이] 작은 pilot: train 일부로 짧게 fine-tuning, test 200줄 번역, 걸린 시간 기록
- [ ] [나] 결정: 최종 MT 모델, 학습에 쓸 데이터 크기, 비교할 LLM과 prompt

완료 기준: 전체 학습에 걸릴 시간을 알고, MT 모델과 LLM이 정해졌다.

## M3. Fine-tuning (목표 11/25 수)

- [ ] [같이] `scripts/finetune_mt.py` 작성
- [ ] [나] 전체 학습 실행, dev 점수 확인
- [ ] [나] test 번역 저장

완료 기준: fine-tuning한 모델의 test 번역 파일이 `outputs/`에 있다.

## M4. LLM 번역과 평가 (목표 11/28 토)

- [ ] [Claude] `scripts/translate_llm.py`의 API 호출, 재시도, 결과 저장 부분 작성
- [ ] [나] prompt와 설정을 넣고 같은 test 줄을 LLM으로 번역
- [ ] [같이] `scripts/evaluate.py` 작성: BLEU, BERTScore
- [ ] [나] 결과 표 만들기, 두 시스템이 다르게 번역한 예시 고르기

완료 기준: 두 시스템의 점수 표가 있고, 같은 숫자를 다시 만들 수 있다.

## M5. Report, 슬라이드, 제출 (목표 12/2 수)

- [ ] [나] Report 작성, AI Usage Declaration 포함 (Claude는 교정과 피드백만)
- [ ] [나] 슬라이드 작성 (Claude는 구성 조언과 교정만)
- [ ] [Claude] `docs/ai-usage-log.md` 정리, 코드 제출 형태 정리
- [ ] [나] 제출

완료 기준: 제출했다.
