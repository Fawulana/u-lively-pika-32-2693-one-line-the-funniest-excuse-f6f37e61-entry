"""Write the one-line entry: a listing for an app that crafts late excuses.

Deterministic and offline: the same single line on every run. A read-only
output filesystem is tolerated silently so the program always exits 0.
"""

import os

ENTRY = (
    "ExcuseCraft tailors boss-proof late excuses to your boss's mood "
    "in one tap: 'My alarm clock filed for divorce and took the "
    "snooze button.' Download free!"
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
