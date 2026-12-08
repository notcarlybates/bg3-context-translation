import numpy as np, pandas as pd
rng = np.random.default_rng()          # unseeded: hidden C2 effect is not recoverable from code
n_lines, graders = 118, ["G1", "G2", "G3"]
cuts = np.array([-1.6, -0.9, -0.3, 0.3, 0.9, 1.6])   # 6 cutoffs -> scores 1..7
shift = {"Baseline": 0.0, "C1": 0.8}
shift["C2"] = shift["C1"] + rng.uniform(-0.35, 0.35)  # roughly equal to C1, direction hidden
line_eff = rng.normal(0, 0.5, n_lines)                # some lines are harder than others
grader_eff = dict(zip(graders, rng.normal(0, 0.2, 3)))  # grader leniency
rows = []
for line in range(n_lines):
    for cond in ["Baseline", "C1", "C2"]:
        for g in graders:
            q = shift[cond] + line_eff[line] + grader_eff[g] + rng.normal(0, 1)
            rows.append({"line_id": line + 1, "condition": cond, "grader": g,
                         "score": int(np.searchsorted(cuts, q) + 1)})
pd.DataFrame(rows).to_csv("data/synthetic/synthetic_scores.csv", index=False)
