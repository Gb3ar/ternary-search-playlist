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
| `count_steps.py` | Counts worst-case passes and comparisons and checks them against the formulas |
| `benchmark.py` | Times ternary vs. binary search on playlists of 1,000 to 1,000,000 songs (writes `runtime.csv`) |
| `plot_comparison.py` | Plots `runtime.csv` as `runtime_comparison.png` (needs matplotlib) |
| `Unit2_Report.docx` | The written report |

## Running

```bash
python main.py                 # demo
python main.py "Hey Jude"      # search for one song
python -m unittest -v          # tests
python count_steps.py          # step counts vs. formulas
python benchmark.py            # ternary vs. binary timing
python plot_comparison.py      # graph (pip install matplotlib)
```

Requires Python 3.8+. Only `plot_comparison.py` needs a third-party package (matplotlib).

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

Counted with `count_steps.py` (worst case over every song and every gap between songs):

| n | binary passes | ternary passes | binary comparisons | ternary comparisons |
|---:|---:|---:|---:|---:|
| 100 | 7 | 5 | 14 | 20 |
| 1,000 | 10 | 7 | 20 | 28 |
| 10,000 | 14 | 9 | 28 | 36 |
| 100,000 | 17 | 11 | 34 | 44 |

Worst-case passes are exactly ⌈log₃(n+1)⌉ for ternary and ⌈log₂(n+1)⌉ for binary (checked for every n up to 2,000).
In timing runs (`benchmark.py`), ternary search was 0–8% slower than binary search, and growing the playlist
1,000-fold (1K → 1M songs) made either search only about 2.6× slower.
