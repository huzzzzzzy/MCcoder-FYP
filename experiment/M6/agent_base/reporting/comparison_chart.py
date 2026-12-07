"""Render an MCCoder outcome chart from the accompanying chart_data.json."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


OUTCOMES = (
    ("pass", "Passed", "#287a66"),
    ("fail", "Failed", "#c74e44"),
    ("insufficient_evidence", "Insufficient evidence", "#e2a338"),
    ("unknown", "Unknown", "#8e98a4"),
)


def render_chart(data: dict, destination) -> None:
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    runs = data["runs"]
    unit = data["unit"]
    coordinates = list(range(len(runs)))
    labels = [f"{label}\n(n={run['matched']})" for label, run in runs.items()]
    fig, ax = plt.subplots(figsize=(max(6, min(16, len(runs) * 1.3)), 4.2), layout="constrained")
    try:
        bottoms = [0] * len(runs)
        for key, label, color in OUTCOMES:
            values = [row["counts"][key] for row in runs.values()]
            if unit == "percent":
                values = [count * 100 / row["matched"] for count, row in zip(values, runs.values())]
            ax.bar(coordinates, values, bottom=bottoms, label=label, color=color)
            bottoms = [bottom + value for bottom, value in zip(bottoms, values)]
        ax.set_xticks(coordinates, labels, rotation=30 if len(labels) > 6 else 0, ha="center")
        if unit == "percent":
            ax.set_ylim(0, 100)
        ax.set_ylabel("Share of matched tasks (%)" if unit == "percent" else "Matched tasks")
        ax.set_title(data["title"])
        ax.set_axisbelow(True)
        ax.grid(axis="y", alpha=0.2)
        ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False)
        fig.savefig(destination, format="png", dpi=150)
    finally:
        plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).with_name("chart_data.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("chart.png"))
    args = parser.parse_args()
    render_chart(json.loads(args.data.read_text(encoding="utf-8")), args.output)


if __name__ == "__main__":
    main()
