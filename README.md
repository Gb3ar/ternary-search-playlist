# Unit 2 Individual Project – Divide-and-Conquer Playlist Search

A search algorithm that finds a song in an alphabetically sorted playlist by
splitting the list into **three** sublists on each step (a *ternary search*),
instead of the two sublists used by binary search.

## Files

| File | Purpose |
|---|---|
| `ternary_search.py` | The algorithm (iterative + recursive), plus binary search as the baseline |
| `main.py` | Demo on a sample 24-song playlist |
| `test_ternary_search.py` | Unit tests |
| `benchmark.py` | Compares ternary vs. binary search on playlists of 10 to 1,000,000 songs |

## Running

```bash
python main.py                 # demo
python main.py "Hey Jude"      # search for one song
python -m unittest -v          # tests
python benchmark.py            # ternary vs. binary comparison
```

Requires Python 3.8+ and no third-party packages.

## Part 1 – The Algorithm

**Inputs:** `playlist` (a list of strings sorted alphabetically) and `song` (a string).
**Output:** the index of `song` in `playlist`, or `-1` if it is not there.

On each step, two split points divide the current range `[lo, hi]` into three parts:

```
m1 = lo + (hi - lo) // 3
m2 = hi - (hi - lo) // 3

lo ........ m1 ........ m2 ........ hi
   [  left  ]  [ middle ]  [ right  ]
```

1. If `playlist[m1] == song`, return `m1`. If `playlist[m2] == song`, return `m2`.
2. If `song < playlist[m1]`, search only the **left** third (`hi = m1 - 1`).
3. Else if `song > playlist[m2]`, search only the **right** third (`lo = m2 + 1`).
4. Otherwise search only the **middle** third (`lo = m1 + 1`, `hi = m2 - 1`).
5. If the range becomes empty (`lo > hi`), the song isn't in the list, so return `-1`.

```python
def ternary_search(playlist, song):
    lo, hi = 0, len(playlist) - 1
    while lo <= hi:
        third = (hi - lo) // 3
        m1, m2 = lo + third, hi - third
        if playlist[m1] == song:
            return m1
        if playlist[m2] == song:
            return m2
        if song < playlist[m1]:
            hi = m1 - 1
        elif song > playlist[m2]:
            lo = m2 + 1
        else:
            lo, hi = m1 + 1, m2 - 1
    return -1
```

Example output from `main.py`:

```
'All Along the Watchtower'  -> 0
'Imagine'                   -> 8
'Zombie'                    -> 23
'Stairway to Heaven'        -> -1 (not in playlist)
```

## Part 2 – Time Complexity

### What is the time complexity of the algorithm?

**O(log n)**, where *n* is the number of songs in the playlist.

Each step does a constant amount of work (at most four string comparisons) and
then throws away two of the three sublists, so the problem shrinks to about
*n/3*. This gives the recurrence:

```
T(n) = T(n/3) + O(1)
```

The list can be divided by 3 only about log₃ n times before it is down to one
element, so T(n) = O(log₃ n). Because log₃ n = log₂ n / log₂ 3, logarithms of
different bases differ only by a constant factor, and **O(log₃ n) = O(log n)**.
(By the Master Theorem: a = 1, b = 3, f(n) = O(1) = Θ(n^(log₃ 1)), so
T(n) = Θ(log n).)

- Best case: O(1) (the song is at the first split point checked)
- Worst / average case: O(log n)
- Space: O(1) for the iterative version, O(log n) for the recursive version (call stack)

### How does it compare to binary search?

**In Big-O terms they are the same: both are O(log n).**

- Binary search: T(n) = T(n/2) + O(1), so O(log₂ n) = O(log n)
- Ternary search: T(n) = T(n/3) + O(1), so O(log₃ n) = O(log n)

Ternary search needs fewer *iterations* (log₃ n ≈ 0.63 · log₂ n), but each
iteration does more comparisons (up to 4 vs. 2). In the worst case it makes
about 4 · log₃ n ≈ 2.52 · log₂ n comparisons, compared with about 2 · log₂ n for
binary search. So binary search usually does slightly **less** total work. The
difference is only a constant factor, which Big-O ignores. Splitting into more
pieces does not give a better asymptotic bound.

Measured with `benchmark.py` (playlist elements inspected, worst case / average):

| n | binary | ternary |
|---:|---:|---:|
| 10 | 7 / 4.8 | 9 / 5.1 |
| 1,000 | 19 / 17.0 | 25 / 19.5 |
| 1,000,000 | 39 / 36.9 | 49 / 42.3 |

Both grow logarithmically. Going from 1,000 to 1,000,000 songs, a 1000× increase,
adds only about 20 probes. Ternary search consistently does a little more work
than binary search.
