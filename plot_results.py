"""Plot published GloVe classification results from Table 8."""
import csv
from pathlib import Path
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
with (root / "results.csv").open(newline="") as source:
    rows = list(csv.DictReader(source))
fig, axes = plt.subplots(1, 2, figsize=(10, 3), layout="constrained")
for ax, field, label, fmt in zip(axes, ["weighted_f1", "accuracy"],
                                 ["Weighted F1", "Accuracy"], [".4f", ".0%"]):
    values = [float(row[field]) for row in rows]
    colors = ["#70213f" if v == max(values) else "#c58ca3" for v in values]
    bars = ax.barh([row["model"] for row in rows], values, color=colors, height=.55)
    ax.bar_label(bars, labels=[format(v, fmt) for v in values], padding=5)
    ax.set_xlim(0, .62)
    ax.set_xticks([0, .2, .4, .6])
    ax.invert_yaxis()
    ax.set_title(label, loc="left", weight="bold")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
fig.savefig(root / "comparison.png", dpi=160)
