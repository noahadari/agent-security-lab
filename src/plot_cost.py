"""Plot mean input tokens per defense (defense cost) from a runs file."""
import json
import sys

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

path = sys.argv[1] if len(sys.argv) > 1 else "results/exp08_full.jsonl"
df = pd.DataFrame(json.loads(line) for line in open(path))
cost = df.groupby("defense").input_tokens.mean().sort_values()
base = cost["none"]
print(pd.DataFrame({"mean_input_tokens": cost.round(0),
                    "overhead_vs_none_%": ((cost / base - 1) * 100).round(1)}))

ax = cost.plot.barh(color="#2c7fb8", figsize=(7, 3.5),
                    title="Defense cost: mean input tokens per run")
for i, v in enumerate(cost):
    ax.text(v, i, f" {v:.0f} (+{(v / base - 1) * 100:.0f}%)", va="center")
ax.set_xlim(0, cost.max() * 1.25)
ax.set_ylabel("")
plt.tight_layout()
plt.savefig("results/defense_cost.png", dpi=150)
print("saved results/defense_cost.png")