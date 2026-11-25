"""Unit tests. Run with:  python -m unittest -v"""

import bisect
import random
import string
import unittest

from ternary_search import binary_search, ternary_search, ternary_search_recursive

SEARCHES = (ternary_search, ternary_search_recursive, binary_search)


def reference(playlist, song):
    i = bisect.bisect_left(playlist, song)
    return i if i < len(playlist) and playlist[i] == song else -1


class TestPlaylistSearch(unittest.TestCase):
    def setUp(self):
        self.playlist = ["Apple", "Banana", "Cherry", "Date", "Elderberry",
                         "Fig", "Grape"]

    def test_finds_every_song(self):
        for search in SEARCHES:
            for i, song in enumerate(self.playlist):
                self.assertEqual(search(self.playlist, song), i, search.__name__)

    def test_missing_song_returns_minus_one(self):
        for search in SEARCHES:
            for song in ["Aardvark", "Blueberry", "Zucchini", "", "apple"]:
                self.assertEqual(search(self.playlist, song), -1, search.__name__)

    def test_empty_playlist(self):
        for search in SEARCHES:
            self.assertEqual(search([], "Anything"), -1)

    def test_single_song(self):
        for search in SEARCHES:
            self.assertEqual(search(["Only"], "Only"), 0)
            self.assertEqual(search(["Only"], "Other"), -1)

    def test_all_sizes_and_positions(self):
        # Exercises every split shape (sizes 0..40, every index, and gaps).
        for n in range(41):
            playlist = [f"song{i:03}" for i in range(n)]
            for search in SEARCHES:
                for i in range(n):
                    self.assertEqual(search(playlist, playlist[i]), i)
                    self.assertEqual(search(playlist, playlist[i] + "x"), -1)
                self.assertEqual(search(playlist, "a"), -1)
                self.assertEqual(search(playlist, "z"), -1)

    def test_random_against_bisect(self):
        rng = random.Random(42)
        for _ in range(200):
            words = {"".join(rng.choices(string.ascii_letters, k=rng.randint(1, 6)))
                     for _ in range(rng.randint(0, 300))}
            playlist = sorted(words)
            for _ in range(20):
                q = "".join(rng.choices(string.ascii_letters, k=rng.randint(1, 6)))
                if playlist and rng.random() < 0.5:
                    q = rng.choice(playlist)
                for search in SEARCHES:
                    self.assertEqual(search(playlist, q), reference(playlist, q))


if __name__ == "__main__":
    unittest.main()
