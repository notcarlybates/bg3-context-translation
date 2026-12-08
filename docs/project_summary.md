# Project Summary: Effect of Gameplay Context on LLM Translation Quality of Game Dialogue

**Authors:** Hwi Joon Lee, Carly Bates. **Course:** CS7200 (Statistical Methods for Computer Science), Fall 2026.

## Project in one paragraph
We translate *Baldur's Gate 3* English dialogue into Korean with an LLM under three conditions and have human graders score each translation on an ordinal 1–7 scale. The statistical goal, set with the professor, is to analyze the scores **as ordinal data** (ordered probit model) and **compare that against treating them as continuous** (one-way ANOVA), checking whether the violated assumptions change the conclusions.

## Study design
- **Conditions:** Baseline (English text only); Condition 1 (text plus written game context: personality, tone, relationships); Condition 2 (multimodal engine: RAG over game lore/terminology plus gameplay frames).
- **Data:** 118 dialogue lines × 3 conditions × 3 graders = **1,062 scores** (synthetic data). The Methods text still says 100 lines and 900 scores, which needs updating.
- **Scale:** 1–7 ordinal. Graders see the original English scene, then grade blind in random order.

## Files
| File | What it is |
|---|---|
| `proposal.tex` | Full proposal; TODOs converted to `\todo{}`; bibliography with candidate sources |
| `methods_section.tex` | Latest Methods section (ordered probit, MLE, LR tests, visualization, ANOVA comparison) |
| `synthetic_scores.csv` | Simulated data: `line_id`, `condition` (Baseline/C1/C2), `grader` (G1–G3), `score` (1–7) |
| `generate_synthetic_scores.py` | Script that generated the CSV (rerunning gives *different* data) |
| `plot_scores.py` | Jittered scatter plus box plot per condition |
| `scores_by_condition.png` | The resulting plot |

## Statistical approach (notation matches the professor's board)
- **Y_i:** observed score (1–7). **Q_i:** latent (unobserved) quality. **c_1 … c_6:** cutoffs, with c_0 = −∞ and c_7 = ∞. **x_i1, x_i2:** 0/1 dummies for C1 and C2 (Baseline = reference). **Φ:** standard normal CDF.
- **Latent model:** Q_i = β1·x_i1 + β2·x_i2 + ε_i, ε_i ~ iid N(0, 1). The intercept is fixed at 0 and the SD at 1, because they cannot be separated from the cutoffs.
- **Cumulative probability:** P{Y_i ≤ k} = P{Q_i < c_k} = Φ(c_k − β1·x_i1 − β2·x_i2).
- **Estimation:** maximum likelihood over c_1–c_6, β1, β2; log L = Σ log P{Y_i = y_i}. There is no closed form, so it is solved iteratively.
- **Hypotheses:** C2 vs Baseline: H0: β2 = 0. C2 vs C1: H0: β2 = β1.
- **Likelihood-ratio test:** S = 2[log L(full) − log L(reduced)]; p = P(χ²_1 ≥ S). Reject when p < 0.05/2 (Bonferroni across two comparisons). S is never negative, so no absolute value is needed.
- **Interpretation:** β is a shift in latent standard deviations. It is probit, so there are no odds ratios.
- **Assumption check:** one shift applies at every cutoff; check by fitting a separate binary probit at each cutoff.
- **Visualization:** fitted probability of each score 1–7 per condition.
- **Continuous comparison:** one-way ANOVA on the same scores and the same two comparisons.
- **Terminology:** this is an **ordered probit** (normal errors, Φ), not "proportional odds", which is the logistic version.

## Synthetic data generation
The data come from the same ordered probit structure:
- **Latent quality:** condition shift + line effect (N(0, 0.5²)) + grader effect (N(0, 0.2²)) + N(0, 1) noise.
- **Cutoffs:** (−1.6, −0.9, −0.3, 0.3, 0.9, 1.6).
- **Shifts:** C1 is +0.8 above Baseline. C2 = C1 + a random amount in [−0.35, 0.35], drawn without a seed, so its direction is hidden from everyone, including the assistant. The team will discover it through analysis.
- **Caveat for the report:** the data were generated from an ordered probit model, which gives that model a built-in advantage over ANOVA in the comparison.

## Professor's guidance and constraints
- **Class scope:** univariate linear regression and ANOVA in depth. The ordinal model is the "expanding the scope" component.
- **Requirements:** the professor insists the scores be treated as ordinal, with a continuous comparison alongside.
- **Board notation:** latent variable with normal errors and Φ; the LR test written as −2 log LR compared to χ² with df = difference in number of parameters.
- **Open question for the professor:** the board appears to write LR = L(full)/L(reduced) together with −2[log L(full) − log L(reduced)], which would be negative. The correct form is 2[log L(full) − log L(reduced)]. A draft email asking about this exists.

## Writing preferences
- Make **minimal changes**: do not add to the authors' phrasing unless asked, and list recommended amendments separately.
- Keep explanations **brief**.
- In LaTeX, use `\todo{}` for TODOs, number and label equations, and keep equations separate from explanatory text.

## Open issues and TODOs
1. Update the Methods text from 100 lines / 900 scores to 118 lines / 1,062 scores, including the likelihood product bounds.
2. **Citation key mismatch:** Methods uses `\cite{zhao2025sunwukong}`, but `proposal.tex` defines `zhao2025`. Also verify that Zhao et al. actually treated their scores as continuous before citing them for that.
3. Condition 1 wording ("written by the game translators") conflicts with the proposal's "provided by the user". Decide who writes the context.
4. Independence (scores share lines and graders) was removed from the ANOVA critique by choice. Neither analysis models it.
5. In the proposal, confirm whether an official Korean BG3 localization exists (check the Steam language list), and check the licensing of the community translation if it is used as a baseline.
6. Proposal design flaw: Condition 2 adds both RAG and frames, so vision's contribution can't be isolated without a text-only RAG condition.

## Sources (verification status)
- **Hansen & Houlmont (2022)**, "A Snapshot into the Possibility of Video Game Machine Translation," *Proc. AMTA 2022, Vol. 2: Users and Providers Track and Government Track*, pp. 257–269, Orlando. **Verified** from the full paper. NMT (not LLM), English–French, Skyrim and Fallout 4. Supports "game text lacks context" qualitatively, not experimentally.
- **Zhao et al. (2025)**, "Can LLMs Help Sun Wukong…," LM4DH 2025, pp. 164–173. **Verified** via abstract.
- **Vincent et al. (2024)**, contextual MT in subtitling, arXiv 2407.00108. **Verified** via abstract; the venue still needs checking.
- **Taylor et al. (2023)**, *Behavior Research Methods* 55:2175–2196; **Syiem & Velloso (CHI '26)**; **Christensen & Brockhoff (2013)**: ordinal-analysis references. These are only needed if the CLMM framing is kept.
- **Sung et al. (WMT 2024)**, **Caglayan et al. (NAACL 2019)**, **Li et al. (EMNLP 2023)**: author lists and details are partly from memory, so verify them.
- **Gridly blog**: industry source, suitable only for describing RAG in practice.
- The ScienceDirect link in the original bibliography could not be accessed or identified.
