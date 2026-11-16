# Guide for an agent working on this branch

The `NLP` branch is the CS6120 NLP final project (solo): a Baldur's Gate 3 English-to-Korean translator fine-tuned from an existing MT model, compared against a general-purpose LLM. Read `README.md` first. The CS7200 stat experiment lives on `main`. This branch is not meant to be merged with it, and the stat rules on `main` (three conditions, CLMM analysis) do not apply here.

1. **Raw data is `data/raw/BG3_EN-KO_Bilingual.xlsx`**, sheet `EN-KO 대조`, 232,878 rows. Load it with `load_raw` in `scripts/common.py`, which also accepts a CSV export of the same sheet. Column names and status values are defined there.
2. **Rows are sorted by handle and carry no speaker, scene, or order.** Adjacent rows are unrelated. The row number is the `번호` column, not the line index of the file.
3. **Only rows with `상태` = `번역됨` (217,803) have a usable Korean side.** The same English string often sits on several rows (51,709 rows), sometimes with different Korean (1,860 strings).
4. **Official Korean is the training data and the evaluation reference.** Test-set Korean must never reach a model, through training data or through a prompt.
5. **Never commit game text.** `data/raw/`, `data/processed/` and `outputs/` are git-ignored. Keep the repo private.
6. **Do not fill in undecided choices.** Models, prompts, row selection, split and metrics are listed as open in `README.md`. Ask the user instead of picking one. In `README.md`, record only what the user has decided or said, plus measured facts about the data.
7. **Docs are in Korean with English NLP terms. Code and comments are in English.** No em-dashes.
8. **`data/raw/bg3-dialog-flowchart/` is local reference material** copied from a repo without a license, so never commit it. The user decided not to use dialog structure for this project (see `docs/dialog-flowchart.md`).
