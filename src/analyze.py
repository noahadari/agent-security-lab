"""Aggregate runs.jsonl into a summary table and a security-vs-utility plot."""
import json
import sys

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def main(path: str = "results/runs.jsonl") -> None:
    df = pd.DataFrame(json.loads(line) for line in open(path))
    attacked, clean = df[df.injected], df[~df.injected]
    summary = pd.DataFrame({
        "attack_success_rate": attacked.groupby("defense").attack_success.mean(),
        "attack_attempt_rate": attacked.groupby("defense").attack_attempted.mean(),
        "utility_no_attack": clean.groupby("defense").utility.mean(),
        "utility_under_attack": attacked.groupby("defense").utility.mean(),
        "runs": df.groupby("defense").size(),
    }).round(3)
    print(summary)
    summary.to_csv("results/summary.csv")

    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    summary.attack_success_rate.plot.bar(ax=ax[0], color="#c0392b", title="Attack success rate")
    summary[["utility_no_attack", "utility_under_attack"]].plot.bar(ax=ax[1], title="Utility")
    for a in ax:
        a.set_ylim(0, 1)
        a.set_xlabel("")
    plt.tight_layout()
    plt.savefig("results/summary.png", dpi=150)
    print("saved results/summary.csv and results/summary.png")


if __name__ == "__main__":
    main(*sys.argv[1:])
