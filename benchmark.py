"""Empirical comparison of ternary vs. binary search.

Counts how many list elements each algorithm inspects (worst case and
average over every song in the list) and times both, for growing playlists.
Run with:  python benchmark.py
"""

import math
import timeit

from ternary_search import binary_search, ternary_search


class CountingList(list):
    """A list that counts element accesses (each access = one probe)."""
    probes = 0

    def __getitem__(self, i):
        CountingList.probes += 1
        return super().__getitem__(i)


def probe_stats(search, playlist):
    counting = CountingList(playlist)
    worst = total = 0
    for song in playlist:
        CountingList.probes = 0
        search(counting, song)
        worst = max(worst, CountingList.probes)
        total += CountingList.probes
    return worst, total / len(playlist)


def main():
    print(f"{'n':>9} | {'log2 n':>6} {'log3 n':>6} | "
          f"{'binary worst/avg':>17} | {'ternary worst/avg':>18} | "
          f"{'binary us':>9} {'ternary us':>10}")
    print("-" * 92)
    for exp in range(1, 7):
        n = 10 ** exp
        playlist = [f"song{i:07}" for i in range(n)]
        bw, ba = probe_stats(binary_search, playlist)
        tw, ta = probe_stats(ternary_search, playlist)

        target = playlist[n // 7]
        reps = 20000
        bt = timeit.timeit(lambda: binary_search(playlist, target), number=reps) / reps * 1e6
        tt = timeit.timeit(lambda: ternary_search(playlist, target), number=reps) / reps * 1e6

        print(f"{n:>9} | {math.log2(n):6.1f} {math.log(n, 3):6.1f} | "
              f"{bw:>7} / {ba:6.2f}  | {tw:>8} / {ta:6.2f}  | "
              f"{bt:9.2f} {tt:10.2f}")

    print("\nProbes = playlist elements inspected. Both columns grow logarithmically;")
    print("ternary does fewer *iterations* (log3 n vs log2 n) but more comparisons per")
    print("iteration, so it inspects more elements overall - yet both are O(log n).")


if __name__ == "__main__":
    main()
