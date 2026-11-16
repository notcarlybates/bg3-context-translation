# bg3-dialog-flowchart에서 가져온 것

출처는 https://github.com/icepeng/bg3-dialog-flowchart 이고, 2026-11-16에 commit 02ad8ec(2023-10-02) 기준으로 확인했다.

## 어떤 레포인가

Baldur's Gate 3의 dialog 파일을 flowchart로 보여 주는 웹 viewer다(React, TypeScript). 화면 문구가 한국어이고 Weblate의 한국어 번역 단위와 연결되어 있어서, 한국어 번역 작업을 돕는 도구로 쓰인 것으로 보인다.

레포에는 viewer 코드와 dialog 목록만 있다. 대화 내용이 담긴 dialog별 JSON은 레포에 없고, viewer가 실행될 때 `https://waldo.team/bg3/dialog/<게임 내 경로>.json`에서 받아 온다. 줄별 음성도 같은 서버의 `bg3/voice/<handle>.mp3`에서 받아 온다. License 파일은 없다.

## 가져온 파일

`data/raw/bg3-dialog-flowchart/`에 원본 경로 그대로 두었다. License가 없는 레포라서 git에는 올리지 않고 로컬 참고용으로만 쓴다.

| 파일 | 내용 |
|---|---|
| `src/gustav/dialog_ids.json` | dialog 9,455개의 목록. dialog UUID와 게임 파일 안의 경로 |
| `src/gustav/types.ts` | dialog JSON 하나의 구조 (node, 화자, text handle, flag) |
| `src/gustav/utils.ts`, `floyd.ts` | node에서 text handle을 모으는 함수, dialog 그래프에서 경로를 찾는 함수 |
| `src/gustav/useGustav.tsx` | dialog JSON을 받아 오는 주소 규칙 |
| `src/gustav/useAudio.tsx` | 줄별 음성 파일을 받아 오는 주소 규칙 |
| `src/flowchart/useNodeData.tsx` | node의 화자 이름을 찾는 방법, Alias node 처리 |

화면 component, build 설정, Weblate 연동 코드(서버 token이 필요하다)는 가져오지 않았다.

## dialog JSON에 들어 있는 정보

`types.ts` 기준으로 dialog JSON 하나는 대화 하나에 해당하고 아래 정보를 담는다.

| 정보 | 위치 |
|---|---|
| 어느 대화인지 | `Path`, `Category`, `Synopsis` |
| 화자 | node의 `SpeakerNo`를 `SpeakerDict`에서 찾은 `SpeakerCharacter.DisplayName`. `-666`은 Narrator |
| 줄의 text handle | node의 `TaggedTextList[].TagTexts[].Text.Handle` |
| 대화 안의 순서와 분기 | `RootNodes`, node의 `Children`, Jump node의 `JumpTarget` |
| node 종류 | `Constructor` (TagQuestion, TagAnswer, TagGreeting, TagCinematic, ActiveRoll, PassiveRoll, RollResult, Jump, Alias, Nested Dialog 등) |
| 조건 | `CheckFlags`, `SetFlags`, `TaggedTextList[].RuleGroup` |
| 작성 메모 | `EditorData.NodeContext` 등 |

원본 시트에는 화자, 장면, 순서 정보가 없다. dialog JSON의 `Handle`은 시트의 `contentuid (핸들)`과 같은 종류의 값이라서, dialog JSON이 있으면 handle로 시트의 줄에 위 정보를 붙일 수 있을 것으로 보인다. 다만 dialog JSON을 실제로 받아 보지는 못했고, handle이 시트와 얼마나 맞는지는 아직 확인하지 못했다.

## dialog 목록에서 확인한 것

`dialog_ids.json`에는 dialog 9,455개가 있다. 경로에 act와 지역이 들어 있다 (예: `Act1/Chapel`, `Act3/LowerCity`, `Companions/Party_Banter`).

| 폴더 | dialog 수 |
|---|---:|
| Act3 | 3,369 |
| Act1 | 2,089 |
| Act2 | 1,262 |
| Companions | 1,013 |
| Camp | 339 |
| GeneratedNarratorADs | 255 |
| Act1b | 242 |
| Test | 168 |
| WorldCinematics | 148 |
| Global | 120 |
| Tutorial | 120 |
| Crimes | 88 |
| Act3i | 75 |
| Generics | 53 |
| CombatCinematics | 50 |
| Act2b | 45 |
| 그 밖 | 19 |
| 합계 | 9,455 |

파일 이름에는 `_AD`(3,482개), `_PAD`(1,026개), `PB_`(497개) 같은 표시가 반복해서 나온다. 각 표시의 뜻은 확인하지 않았다.

Tutorial 폴더의 120개 중 118개는 `TUT_`로 시작하고 `Start`, `TransformChamber`, `Lab`, `LowerDeck`, `UpperDeck`, `Helm` 같은 이름이 붙어 있다. stat 프로젝트가 다루는 Nautiloid 장면이 여기에 해당하는 것으로 보인다.

## 결정

2026-11-16에 이 자료는 쓰지 않기로 했다. 지금 가진 데이터로 수업 프로젝트를 하기에 충분해서 dialog JSON은 구하지 않는다. 가져온 파일은 `data/raw/bg3-dialog-flowchart/`에 로컬 참고용으로만 남아 있다.
