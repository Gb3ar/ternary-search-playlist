"""Count the work done by ternary and binary search and check it against the formulas.

For each playlist size n, every song in the playlist AND every gap between
songs (the "not found" cases) is searched. The script records the worst case:

    passes       - how many times the while-loop body runs
    comparisons  - how many string comparisons (==, <, >) are made

and checks the worst-case passes against the formulas from the analysis:

    ternary search:  ceil(log3(n + 1))
    binary search:   ceil(log2(n + 1))

Run with:  python count_steps.py
"""

import math


class CountingSong(str):
    """A song title that counts every comparison made against it."""
    comparisons = 0

    def __eq__(self, other):
        CountingSong.comparisons += 1
        return str.__eq__(self, other)

    def __lt__(self, other):
        CountingSong.comparisons += 1
        return str.__lt__(self, other)

    def __gt__(self, other):
        CountingSong.comparisons += 1
        return str.__gt__(self, other)

    __hash__ = str.__hash__


def ternary_passes(playlist, song):
    """Same logic as ternary_search, but returns how many passes it took."""
    lo, hi, passes = 0, len(playlist) - 1, 0
    while lo <= hi:
        passes += 1
        third = (hi - lo) // 3
        m1, m2 = lo + third, hi - third
        if playlist[m1] == song or playlist[m2] == song:
            return passes
        if song < playlist[m1]:
            hi = m1 - 1
        elif song > playlist[m2]:
            lo = m2 + 1
        else:
            lo, hi = m1 + 1, m2 - 1
    return passes


def binary_passes(playlist, song):
    """Same logic as binary_search, but returns how many passes it took."""
    lo, hi, passes = 0, len(playlist) - 1, 0
    while lo <= hi:
        passes += 1
        mid = (lo + hi) // 2
        if playlist[mid] == song:
            return passes
        if song < playlist[mid]:
            hi = mid - 1
        else:
            lo = mid + 1
    return passes


def ceil_log(n, base):
    """ceil(log_base(n + 1)), computed exactly with integers."""
    k, reach = 0, 1
    while reach < n + 1:
        reach *= base
        k += 1
    return k


def queries(n):
    """Every song in a playlist of n songs, plus a title in every gap."""
    playlist = [f"song{i:07}" for i in range(n)]
    gaps = ["song"] + [p + "~" for p in playlist]   # before, between, after
    return playlist, playlist + gaps


def worst_case(n):
    from ternary_search import binary_search, ternary_search

    playlist, qs = queries(n)
    tp = max(ternary_passes(playlist, q) for q in qs)
    bp = max(binary_passes(playlist, q) for q in qs)

    def worst_comparisons(search):
        worst = 0
        for q in qs:
            CountingSong.comparisons = 0
            search(playlist, CountingSong(q))
            worst = max(worst, CountingSong.comparisons)
        return worst

    return tp, bp, worst_comparisons(ternary_search), worst_comparisons(binary_search)


def main():
    sizes = [1, 2, 3, 4, 8, 9, 10, 26, 27, 100, 1000, 10000, 100000]
    print(f"{'n':>7} | {'ternary passes':>14} {'formula':>7} | "
          f"{'binary passes':>13} {'formula':>7} | {'ternary cmp':>11} {'binary cmp':>10}")
    print("-" * 82)
    all_match = True
    for n in sizes:
        tp, bp, tc, bc = worst_case(n)
        ft, fb = ceil_log(n, 3), ceil_log(n, 2)
        all_match &= (tp == ft and bp == fb)
        print(f"{n:>7,} | {tp:>14} {ft:>7} | {bp:>13} {fb:>7} | {tc:>11} {bc:>10}")

    # Exhaustive check of the pass formulas for every n up to 2,000.
    for n in range(0, 2001):
        playlist, qs = queries(n)
        if (max((ternary_passes(playlist, q) for q in qs), default=0) != ceil_log(n, 3)
                or max((binary_passes(playlist, q) for q in qs), default=0) != ceil_log(n, 2)):
            all_match = False
            print("Mismatch at n =", n)
    print("\nFormulas match for every size checked (including all n from 0 to 2,000):",
          "Yes" if all_match else "NO")


if __name__ == "__main__":
    main()
