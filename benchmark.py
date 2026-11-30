"""Measure the true runtime of ternary search and binary search.

For each playlist size, 1,000 random song titles are searched (half are in
the playlist, half are not). One round times both algorithms on the whole
batch; 15 rounds are run in alternating order and the median is reported,
as microseconds per search. Results are saved to runtime.csv.

Run with:  python benchmark.py      (then: python plot_comparison.py)
"""

import csv
import gc
import random
import statistics
import time

from ternary_search import binary_search, ternary_search

SIZES = [1_000, 10_000, 100_000, 250_000, 500_000, 750_000, 1_000_000]
QUERIES = 1_000
ROUNDS = 15


def time_batch(search, playlist, songs):
    """Seconds taken to search for every song in `songs`."""
    gc_was_on = gc.isenabled()
    gc.disable()
    try:
        start = time.perf_counter()
        for song in songs:
            search(playlist, song)
        end = time.perf_counter()
    finally:
        if gc_was_on:
            gc.enable()
    return end - start


def measure(n, rng):
    playlist = [f"song{i:07}" for i in range(n)]
    songs = [rng.choice(playlist) if i % 2 == 0 else f"song{rng.randrange(n):07}~"
             for i in range(QUERIES)]
    times = {"binary": [], "ternary": []}
    for r in range(ROUNDS):
        order = [("binary", binary_search), ("ternary", ternary_search)]
        if r % 2:
            order.reverse()                    # alternate who goes first
        for name, search in order:
            times[name].append(time_batch(search, playlist, songs))
    per_search = lambda ts: statistics.median(ts) / QUERIES * 1e6
    return per_search(times["binary"]), per_search(times["ternary"])


def main():
    rng = random.Random(42)
    rows = []
    print(f"{'n':>10} | {'binary (us)':>11} | {'ternary (us)':>12} | {'ternary / binary':>16}")
    print("-" * 60)
    for n in SIZES:
        b, t = measure(n, rng)
        rows.append({"n": n, "binary_us": round(b, 3), "ternary_us": round(t, 3)})
        print(f"{n:>10,} | {b:>11.2f} | {t:>12.2f} | {t / b:>16.2f}")

    with open("runtime.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["n", "binary_us", "ternary_us"])
        writer.writeheader()
        writer.writerows(rows)
    print("\nSaved runtime.csv")


if __name__ == "__main__":
    main()
