# Guide for an agent working under nlp_project/

This folder is a separate class project (CS6120 NLP final project, solo) that lives on the `NLP` branch. Read `nlp_project/README.md` first. The root `CLAUDE.md` was written for the CS7200 stat experiment on `main`: its rules 1, 2 and 7 still hold here, rules 3 to 6 do not carry over as written.

1. **Keep NLP work inside `nlp_project/`.** Leave the stat project files (`scripts/`, `analysis/`, `docs/`, root `README.md`) alone on this branch so `main` can be merged in without conflicts.
2. **Raw data is `data/raw/BG3_EN-KO_Bilingual.xlsx`**, sheet `EN-KO 대조`, 232,878 rows. Load it with `load_raw` in `nlp_project/scripts/common.py`, which also accepts a CSV export of the same sheet. Column names and status values are defined there.
3. **Rows are sorted by handle and carry no speaker, scene, or order.** Adjacent rows are unrelated.
4. **Only rows with `상태` = `번역됨` (217,803) have a usable Korean side.** The same English string often sits on several rows (51,709 rows), sometimes with different Korean (1,860 strings).
5. **Official Korean is the training data and the evaluation reference here.** The leak rule becomes: test-set Korean must never reach a model, through training data or through a prompt.
6. **Never commit game text.** `data/raw/`, `nlp_project/data/` and `nlp_project/outputs/` are git-ignored. Keep the repo private.
7. **Do not fill in undecided choices.** Models, prompts, row selection, split and metrics are listed as open in `nlp_project/README.md`. Ask the user instead of picking one. In `nlp_project/README.md`, record only what the user has decided or said, plus measured facts about the data.
8. **Docs are in Korean with English NLP terms. Code and comments are in English.** No em-dashes.
9. **External reference material sits in `data/raw/bg3-dialog-flowchart/`.** It was copied from a repo without a license, so never commit it. `nlp_project/docs/dialog-flowchart.md` explains what it contains. The per-dialog JSON files it describes are not downloaded, and whether to use dialog structure at all is undecided.
