# Guide for an agent working on this repo

Read `README.md` first. Key facts that are easy to get wrong:

1. **The raw export has no speaker, scene, or order data.** Rows are sorted by text handle. Scene order and speakers in `scripts/scene_lines.py` were reconstructed by hand from the reference video (https://www.youtube.com/watch?v=50xcF-9uXn4). Don't assume adjacent rows in the CSV belong together.
2. **Row number = the `번호` column**, not the CSV line index. Many English lines exist in near-identical variants (different origin characters); always check you picked the right variant.
3. **Never feed `Reference_KO` (official Korean) to a translation model.** It would leak the answer.
4. **Keep the three conditions identical except for the added context.** Same line IDs, same model, same prompt template apart from the context fields. Anything added to Condition 1 (e.g. previous lines, running summary) must also go into Condition 2.
5. **Condition 1 profiles and scene summary are AI-drafted.** Don't describe them as translator-written unless a human has reviewed them.
6. **Analysis is ordinal.** Use `analysis/clmm_analysis.R` (CLMM, logit link). Don't run a standard ANOVA or t-test on the 1–7 scores as the main analysis.
7. **Don't commit the raw export** (`data/raw/` is git-ignored). Keep the repo private; it contains copyrighted game text.

Rebuild the dataset with:

```bash
python scripts/build_scene_sets.py "data/raw/EN-KO 대조-Table 1.csv" data/BG3_Nautiloid_Scene_Sets.xlsx
```

## NLP branch

Work under `nlp_project/` is a separate class project (CS6120 NLP final project). For anything in `nlp_project/`, read `nlp_project/CLAUDE.md` and `nlp_project/README.md` first. Rules 3 to 6 above describe the CS7200 stat experiment and do not carry over to `nlp_project/` as written.
