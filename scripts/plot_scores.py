import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
d = pd.read_csv("data/synthetic/synthetic_scores.csv")
conds = ["Baseline", "C1", "C2"]
rng = np.random.default_rng(1)
fig, ax = plt.subplots(figsize=(7, 5.5))
data = [d.loc[d.condition == c, "score"] for c in conds]
ax.boxplot(data, positions=range(1, 4), widths=0.45, showfliers=False,
           medianprops=dict(color="black", linewidth=2), zorder=3,
           boxprops=dict(linewidth=1.3), whiskerprops=dict(linewidth=1.3), capprops=dict(linewidth=1.3),
           patch_artist=True, **{})
for b in ax.patches: b.set_facecolor((1, 1, 1, 0.35))
colors = ["#7f7f7f", "#1f77b4", "#d62728"]
for i, (c, col) in enumerate(zip(conds, colors), start=1):
    y = d.loc[d.condition == c, "score"].values
    ax.scatter(i + rng.uniform(-0.28, 0.28, len(y)), y + rng.uniform(-0.18, 0.18, len(y)),
               s=10, alpha=0.35, color=col, zorder=2, edgecolors="none")
ax.set_xticks(range(1, 4)); ax.set_xticklabels(["Baseline", "Condition 1", "Condition 2"])
ax.set_yticks(range(1, 8)); ax.set_ylim(0.5, 7.5)
ax.set_xlabel("Condition"); ax.set_ylabel("Ordinal score (1–7)")
ax.set_title("Synthetic translation scores by condition\n(118 lines × 3 graders per condition; points jittered)")
ax.grid(axis="y", alpha=0.3, zorder=0)
fig.tight_layout(); fig.savefig("docs/figures/scores_by_condition.png", dpi=200)
