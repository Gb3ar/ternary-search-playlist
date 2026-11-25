"""Demo: search a sample alphabetical playlist with the 3-way split search.

Usage:
    python main.py                 # run the built-in demo searches
    python main.py "Song Title"    # search for a specific song
"""

import sys

from ternary_search import ternary_search

PLAYLIST = sorted([
    "All Along the Watchtower",
    "Bohemian Rhapsody",
    "Clocks",
    "Dancing Queen",
    "Everlong",
    "Fast Car",
    "Good Vibrations",
    "Hey Jude",
    "Imagine",
    "Jolene",
    "Karma Police",
    "Let It Be",
    "Mr. Brightside",
    "No Woman, No Cry",
    "One",
    "Purple Rain",
    "Respect",
    "Smells Like Teen Spirit",
    "Take On Me",
    "Under Pressure",
    "Viva la Vida",
    "Wonderwall",
    "Yesterday",
    "Zombie",
])


def show(song: str) -> None:
    index = ternary_search(PLAYLIST, song)
    if index == -1:
        print(f"  {song!r:32} -> -1 (not in playlist)")
    else:
        print(f"  {song!r:32} -> {index}")


def main() -> None:
    print(f"Playlist ({len(PLAYLIST)} songs, alphabetical):")
    for i, title in enumerate(PLAYLIST):
        print(f"  [{i:2}] {title}")
    print()

    queries = sys.argv[1:] or [
        "All Along the Watchtower",  # first item
        "Imagine",                   # somewhere in the middle
        "Zombie",                    # last item
        "Stairway to Heaven",        # not present
    ]
    print("Search results:")
    for q in queries:
        show(q)


if __name__ == "__main__":
    main()
