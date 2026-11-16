# BG3 영→한 번역: Specialized MT vs. LLM

CS6120 NLP 수업 final project를 위한 폴더다. `main` 브랜치의 CS7200 stat 프로젝트와 게임(Baldur's Gate 3)과 언어쌍(영→한)을 공유하지만 설계와 일정은 따로 간다. stat 쪽 파일은 이 브랜치에서 건드리지 않고, NLP 작업은 모두 `nlp_project/` 안에서 한다.

지금은 토대만 있는 상태다. 방향 정리, 데이터 확인, 폴더와 스크립트 뼈대까지 되어 있고 모델 학습이나 평가는 시작하지 않았다.

마지막 정리: 2026-11-16

## 정해진 것

혼자 하는 class project이고, 어렵게 만들지 않고 심플하게 간다. 수업에는 토픽 22번(Specialized MT vs. LLMs)으로 방향을 냈다.

비교 대상은 두 시스템이다. 하나는 기존 MT 모델을 Baldur's Gate 3 데이터로 fine-tuning한 전용 영→한 번역기이고, 다른 하나는 범용 LLM이다. 화자 조건 같은 추가 비교는 넣지 않는다.

데이터는 Baldur's Gate 3 공식 영한 localization 대조 시트다. handle 기준으로 영어와 한국어가 정렬되어 있고 총 232,878줄이며 대사, UI, tooltip 등이 섞여 있다. stat 프로젝트는 약 100문장으로 실험하지만 NLP 쪽은 거기에 묶이지 않고 전체 데이터를 쓴다.

어떤 모델을 fine-tuning할지와 평가를 무엇으로 할지는 아직 정하지 않았고, 작은 pilot을 돌려 보고 정한다. 평가는 수업에서 배운 BLEU와 BERT 기반 지표를 쓰는 쪽으로 갈 것 같다.

제목 후보와 proposal에 쓴 문구는 `docs/proposal.md`에 있다.

## 빼기로 한 것

topic modeling 방향, 위키 용어집 조건, 화자 token 조건은 뺐다. 화자 정보(dialog 파일에서 뽑아 데이터에 더하는 것)는 한때 고려했지만 두 시스템만 비교하기로 하면서 뺐다. topic modeling은 교수에게서 topic modeling과 qualitative review 정도만 해도 괜찮다는 허락을 받아 둔 상태다.

## 아직 정하지 않은 것

fine-tuning할 MT 모델, 비교할 LLM과 prompt, 데이터에서 어떤 줄을 쓸지(대사만 쓸지, UI와 tooltip도 넣을지), train/dev/test 분할 방식, 평가 지표의 최종 구성은 아직 정하지 않았다. 수업의 final project 요구사항(제출물, 마감, 채점 기준)도 아직 여기에 정리되어 있지 않다.

## 데이터에서 확인한 사실

원본은 `data/raw/BG3_EN-KO_Bilingual.xlsx`의 `EN-KO 대조` 시트다. 아래 숫자는 2026-11-16에 확인했고 `python nlp_project/scripts/inspect_data.py`로 다시 뽑을 수 있다.

컬럼은 `번호`, `contentuid (핸들)`, `EN 버전`, `KO 버전`, `English`, `Korean`, `상태` 일곱 개다. 줄은 handle 순으로 정렬되어 있고 화자, 장면, 순서 정보는 없다. 그래서 이웃한 줄이 같은 대화에 속한다고 볼 수 없다.

| 상태 | 줄 수 | 내용 |
|---|---:|---|
| 번역됨 | 217,803 | 영어와 한국어가 모두 있음 |
| 한국어 없음 | 14,655 | 한국어가 비어 있음. 이 중 1,973줄은 pipe 기호로 감싼 개발용 문자열 |
| 영문과 동일 | 375 | 한국어가 영어와 같음 (개발용 label, 고유명사 등) |
| 버전 다름 | 45 | 영어와 한국어의 버전 번호가 다름. 대부분 `%%% EMPTY`인 빈 항목 |
| 합계 | 232,878 | |

아래는 `번역됨` 217,803줄 안에서 확인한 내용이다.

같은 문장이 여러 번 나온다. 서로 다른 영어 문장은 182,562개이고, 51,709줄은 같은 영어 문장이 다른 줄에도 있다. 영어는 같은데 한국어 번역이 둘 이상인 문장은 1,860개다(많게는 14개).

영어 길이는 중앙값 10단어, 95%가 25단어 이하이고, 가장 긴 줄은 3,167단어다. 영어 단어 수는 모두 약 246만이다.

markup이 섞여 있다. 16.0%의 줄에 `<i>`, `<b>`, `<br>`, `<LSTag>` 같은 inline tag가 있고, 1.1%에 `[1]` 형태의 placeholder가 있다. 줄 전체가 `*...*`로 감싸인 narration은 4.7%다.

텍스트 종류(대사, UI, tooltip)를 알려 주는 컬럼은 없다. 단순 규칙으로 대략 나눠 보면 tag나 placeholder가 있는 줄이 36,116, narration이 9,792, 3단어 이하의 짧은 줄(이름, UI, 짧은 대사)이 39,354, 그 밖의 문장형 줄이 132,541이다. 휴리스틱이라 실제 종류와 정확히 맞지는 않는다.

## 외부 자료

`data/raw/bg3-dialog-flowchart/`에 bg3-dialog-flowchart 레포에서 가져온 dialog 목록과 dialog JSON 구조 정의가 있다(2026-11-16). 원본 시트에 없는 화자, 장면, 순서 정보가 dialog JSON에 들어 있다는 것을 알 수 있다. dialog JSON 자체는 아직 없고, 이 자료를 쓸지도 정하지 않았다. 자세한 내용은 `docs/dialog-flowchart.md`에 있다.

## 폴더 구성

```
nlp_project/
  README.md            이 문서
  CLAUDE.md            이 폴더에서 일하는 agent용 메모
  requirements.txt     지금은 데이터 확인에 필요한 것만 있음
  docs/
    proposal.md          proposal에 쓴 제목 후보와 문구
    dialog-flowchart.md  bg3-dialog-flowchart에서 가져온 자료 정리
  scripts/
    common.py          원본 위치, 컬럼 이름, loader
    inspect_data.py    원본을 읽어 위 숫자를 출력 (동작함)
    prepare_data.py    줄 선택과 train/dev/test 분할 (뼈대)
    finetune_mt.py     MT 모델 fine-tuning (뼈대)
    translate_llm.py   LLM 번역 생성 (뼈대)
    evaluate.py        BLEU 등 지표 계산 (뼈대)
  data/                가공한 데이터. git에 올리지 않음
  outputs/             번역 결과, 점수, checkpoint. git에 올리지 않음
```

뼈대 스크립트에는 입력, 출력, 정해야 할 것만 적혀 있고, 실행하면 아직 구현되지 않았다고 알려 준다. 데이터 확인은 아래처럼 실행한다.

```bash
pip install -r nlp_project/requirements.txt
python nlp_project/scripts/inspect_data.py
```

## stat 프로젝트와의 경계

원본 데이터(`data/raw/`)는 두 프로젝트가 같이 쓰고 git에는 올리지 않는다. 게임 텍스트는 저작권이 있어서 가공한 데이터와 번역 결과도 올리지 않는다.

루트 `CLAUDE.md`의 3번부터 6번 규칙은 stat 실험(세 조건 비교, CLMM 분석)에 대한 것이다. stat 실험에서는 공식 한국어를 번역 모델에 주면 안 되지만, 여기서는 공식 한국어가 fine-tuning의 학습 데이터이자 평가의 reference다.
