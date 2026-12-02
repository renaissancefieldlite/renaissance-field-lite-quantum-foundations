#!/usr/bin/env python3
import json
from pathlib import Path
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
data = json.loads((root / "results/measured_results.json").read_text())
chart = data["chart"]
kind = chart["type"]
fig, ax = plt.subplots(figsize=(12, 5.5), dpi=140)
if kind == "grouped_counts":
    labels = chart["labels"]
    x = list(range(len(labels)))
    width = 0.34
    for index, item in enumerate(chart["series"]):
        offset = (index - (len(chart["series"]) - 1) / 2) * width
        ax.bar([value + offset for value in x], item["values"], width=width, label=item["name"])
    ax.set_xticks(x, labels)
    ax.legend()
elif kind == "bars":
    ax.bar(chart["labels"], chart["values"])
elif kind == "heatmap":
    image = ax.imshow(chart["matrix"], cmap="viridis", vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(range(len(chart["xlabels"])), chart["xlabels"])
    ax.set_yticks(range(len(chart["ylabels"])), chart["ylabels"])
    for row, values in enumerate(chart["matrix"]):
        for col, value in enumerate(values):
            ax.text(col, row, str(value), ha="center", va="center", color="white", fontweight="bold")
    fig.colorbar(image, ax=ax)
elif kind == "metrics":
    labels = chart["labels"]
    x = list(range(len(labels)))
    ax.bar([value - 0.2 for value in x], chart["first"]["values"], width=0.4, label=chart["first"]["name"])
    ax.bar([value + 0.2 for value in x], chart["second"]["values"], width=0.4, label=chart["second"]["name"])
    ax.set_xticks(x, labels)
    ax.legend()
ax.set_title(chart.get("title", "Measured results"))
ax.set_xlabel(chart.get("xlabel", ""))
ax.set_ylabel(chart.get("ylabel", ""))
fig.tight_layout()
out = root / "results/rebuilt_measured_chart.png"
fig.savefig(out)
print(out)
