# Proposal에 쓴 내용

프로젝트 방향을 정하던 이전 채팅에서 마지막으로 정리한 문구를 그대로 옮겼다. 실제 제출본과 다른 곳이 있으면 제출본을 기준으로 고친다.

## 제목 후보

둘 중 하나로 하기로 했다.

- Specialized MT vs. LLMs for Game Dialogue: Fine-Tuned English-to-Korean Translation of Baldur's Gate 3
- A Baldur's Gate 3 Translator: Can a Small Fine-Tuned Model Match a General-Purpose LLM?

## Short description

> Topic 22 (Specialized MT vs. LLMs). General-purpose LLMs translate game dialogue fluently but have never seen the game's world, so names, terminology, and character voice often come out wrong. This project builds a specialized English-to-Korean translator for Baldur's Gate 3 by fine-tuning an open MT model on the game's official bilingual localization, and compares it against a general-purpose LLM on held-out dialogue. Data: about 100k aligned dialogue lines from the game files. Evaluation: chrF and COMET against the official Korean translation, plus error analysis of names, terminology, speech level, and character voice.

이 문구에는 chrF와 COMET, "about 100k aligned dialogue lines"가 들어 있다. 평가 방법은 정하지 않은 상태이고, Methodology와 Dataset에는 데이터를 약 230k 줄로 썼다.

## Methodology

> The project builds a translator specialized for Baldur's Gate 3 and compares it against a general-purpose LLM. The data is the game's official English-Korean text, about 230k aligned lines extracted from the game files. After cleaning the data and setting aside a test set, an existing open-source translation model is fine-tuned on the remaining lines so that it learns the game's vocabulary and style. The fine-tuned model and an LLM then translate the same test lines, and the two outputs are compared for translation quality. The specific model to fine-tune and the exact evaluation method are not fixed yet and will be decided after a small pilot run.

## Dataset

> The dataset is the official English-Korean text of Baldur's Gate 3, extracted from the game files and organized into a single table of about 230k rows (32 MB). Each row holds one line of in-game text with its unique ID, the English source, the official Korean translation, and the version number of each. The file is available at https://pixeldrain.com/u/5NG5xWft.

## References

본인 bib에서 고른 세 편이다 (MLA).

Hansen, Damien, and Pierre-Yves Houlmont. "A Snapshot into the Possibility of Video Game Machine Translation." Proceedings of the 15th Biennial Conference of the Association for Machine Translation in the Americas (Volume 2: Users and Providers Track and Government Track), 2022, pp. 257-69.

Kim, Jung Yon, et al. "Machine and AI Translation for English-to-Korean Game Translation: A Comparative Analysis of Papago, Google Translate, DeepL, and ChatGPT." Digital Translation, 2026, https://doi.org/10.1075/dt.25012.kim.

Zhao, Xiaojing, et al. "Can LLMs Help Sun Wukong in His Journey to the West? A Case Study of Language Models in Video Game Localization." Proceedings of the First Workshop on Natural Language Processing and Language Models for Digital Humanities, 2025, pp. 164-73.

Zhao 항목은 bib의 학회명에 "Workshop"이 빠져 있어서 넣은 것이다. 원문에서 학회명을 확인해야 한다.
