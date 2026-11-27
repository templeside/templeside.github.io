"""Render the portfolio figure. Run next to four-node-inference.csv with matplotlib installed."""
from collections import defaultdict
import csv
from pathlib import Path
from statistics import median

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    folder = Path(__file__).resolve().parent
    by_concurrency = defaultdict(list)
    with (folder / "four-node-inference.csv").open(newline="") as source:
        for row in csv.DictReader(source):
            by_concurrency[int(row["concurrent_requests"])].append(row)

    fig, ax = plt.subplots(figsize=(6.2, 4.65))
    fig.subplots_adjust(left=0.14, right=0.96, top=0.80, bottom=0.23)
    series = [
        ("aggregate_output_tokens_per_benchmark_s", "Server total over the full run", "#075e6e", "o", "-"),
        ("mean_per_request_decode_tokens_per_s", "Per request after the first token", "#a24b20", "s", "--"),
    ]
    xs = sorted(by_concurrency)
    for column, label, color, marker, style in series:
        samples = [[float(row[column]) for row in by_concurrency[x]] for x in xs]
        mids = [median(s) for s in samples]
        errors = [[m - min(s) for m, s in zip(mids, samples)],
                  [max(s) - m for m, s in zip(mids, samples)]]
        ax.errorbar(xs, mids, yerr=errors, label=label, color=color, marker=marker,
                    linestyle=style, linewidth=2, markersize=5, capsize=3)

    fig.suptitle("Serving more requests on four GPU nodes", x=0.12, y=0.96,
                 ha="left", fontsize=16, fontweight="bold")
    ax.set(xlabel="Concurrent requests", ylabel="Output tokens per second",
           xticks=xs, xlim=(0.5, 12.5), ylim=(0, 265))
    ax.spines[["right", "top"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#d6dcdf", linewidth=0.7)
    ax.legend(loc="upper left", frameon=False, fontsize=10)
    fig.text(0.14, 0.07, "Points show the median of three runs. Bars span the observed range.",
             fontsize=9)
    fig.text(0.14, 0.03, "Synthetic requests: ~2,000 input tokens and 192 output tokens each.",
             fontsize=9)
    fig.savefig(folder / "four-node-inference.png", dpi=190, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
