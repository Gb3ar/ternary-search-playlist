"""
Divide-and-conquer playlist search (ternary search).

Binary search splits the search range into 2 sublists on each step.
This module implements the assignment's variation: on each step the range
is split into 3 sublists using two midpoints, and only the one sublist
that can still contain the target is kept.

    lo ........ m1 ........ m2 ........ hi
       [  left  ]  [ middle ]  [ right  ]

The playlist must be sorted in ascending (alphabetical) order using the
same comparison that the search uses (Python's default string ordering).
"""

from typing import List, Optional


def ternary_search(playlist: List[str], song: str) -> int:
    """Return the index of ``song`` in the sorted ``playlist``, or -1 if absent.

    Iterative version: O(log n) time, O(1) extra space.
    """
    lo, hi = 0, len(playlist) - 1

    while lo <= hi:
        third = (hi - lo) // 3
        m1 = lo + third          # first split point
        m2 = hi - third          # second split point

        if playlist[m1] == song:
            return m1
        if playlist[m2] == song:
            return m2

        if song < playlist[m1]:
            hi = m1 - 1          # keep left third
        elif song > playlist[m2]:
            lo = m2 + 1          # keep right third
        else:
            lo, hi = m1 + 1, m2 - 1  # keep middle third

    return -1


def ternary_search_recursive(playlist: List[str], song: str,
                             lo: int = 0, hi: Optional[int] = None) -> int:
    """Recursive version of :func:`ternary_search` (same result).

    Shows the divide-and-conquer structure directly:
    T(n) = T(n/3) + O(1)  ->  O(log n) time, O(log n) call-stack space.
    """
    if hi is None:
        hi = len(playlist) - 1
    if lo > hi:                      # base case: empty sublist
        return -1

    third = (hi - lo) // 3
    m1 = lo + third
    m2 = hi - third

    if playlist[m1] == song:
        return m1
    if playlist[m2] == song:
        return m2

    if song < playlist[m1]:
        return ternary_search_recursive(playlist, song, lo, m1 - 1)
    if song > playlist[m2]:
        return ternary_search_recursive(playlist, song, m2 + 1, hi)
    return ternary_search_recursive(playlist, song, m1 + 1, m2 - 1)


def binary_search(playlist: List[str], song: str) -> int:
    """Standard binary search, kept here as the baseline for comparison."""
    lo, hi = 0, len(playlist) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if playlist[mid] == song:
            return mid
        if song < playlist[mid]:
            hi = mid - 1
        else:
            lo = mid + 1
    return -1
