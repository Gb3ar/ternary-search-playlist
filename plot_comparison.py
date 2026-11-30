"""Plot runtime.csv (from benchmark.py) as runtime_comparison.png.

Requires matplotlib:  pip install matplotlib
"""

import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    with open("runtime.csv") as f:
        rows = list(csv.DictReader(f))
    n = [int(r["n"]) for r in rows]
    binary = [float(r["binary_us"]) for r in rows]
    ternary = [float(r["ternary_us"]) for r in rows]

    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
    ax.plot(n, binary, marker="o", color="#7F7F7F", linewidth=2, label="Binary search")
    ax.plot(n, ternary, marker="s", color="#2E5C9A", linewidth=2, label="Ternary search")
    ax.set_xscale("log")
    ax.set_ylim(bottom=0)
    ax.set_xlabel("Number of songs in the playlist, n (log scale)")
    ax.set_ylabel("Median time per search (µs)")
    ax.set_title("Search time vs. playlist size")
    ax.grid(True, which="major", color="#DDDDDD")
    ax.legend()
    ticks = [1_000, 10_000, 100_000, 1_000_000]
    ax.set_xticks(ticks, ["1K", "10K", "100K", "1M"])
    fig.tight_layout()
    fig.savefig("runtime_comparison.png")
    print("Saved runtime_comparison.png")


if __name__ == "__main__":
    main()
